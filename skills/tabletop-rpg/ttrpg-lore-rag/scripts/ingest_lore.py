#!/usr/bin/env python3
"""Chunk user-supplied lore files and index them locally using Ollama embeddings."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import numpy as np
import requests

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[3]
DEFAULT_LORE_DIR = REPO_ROOT / "user-data" / "lore"
DEFAULT_OLLAMA_URL = os.environ.get("OLLAMA_HOST", "http://127.0.0.1:11434")
DEFAULT_EMBED_MODEL = os.environ.get("EDDIE_EMBED_MODEL", "nomic-embed-text")
SUPPORTED_EXTS = {".md", ".txt", ".pdf"}


def read_lore_file(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        try:
            from pypdf import PdfReader
        except ImportError as exc:
            raise RuntimeError(
                f"pypdf is required to parse '{path.name}'. Install via requirements.txt."
            ) from exc
        reader = PdfReader(str(path))
        return "\n\n".join(page.extract_text() or "" for page in reader.pages).strip()
    
    # Try multiple encodings gracefully
    encodings_to_try = ["utf-8", "utf-8-sig", "cp65001", "latin-1"]
    for enc in encodings_to_try:
        try:
            return path.read_text(encoding=enc).strip()
        except UnicodeDecodeError:
            continue
    
    raise RuntimeError(f"Cannot decode {path.name} with any available encoding")


def split_sections(text: str) -> list[tuple[str, str]]:
    """Split Markdown by headings while tracking section titles."""
    lines = text.splitlines()
    sections: list[tuple[str, str]] = []
    current_heading = "Overview"
    buffer: list[str] = []

    for line in lines:
        heading_match = re.match(r"^(#{1,4})\s+(.+)$", line.strip())
        if heading_match:
            if buffer and "\n".join(buffer).strip():
                sections.append((current_heading, "\n".join(buffer).strip()))
            current_heading = heading_match.group(2).strip()
            buffer = []
        else:
            buffer.append(line)

    if buffer and "\n".join(buffer).strip():
        sections.append((current_heading, "\n".join(buffer).strip()))

    return sections if sections else [("Overview", text)]


def chunk_text(text: str, chunk_words: int = 240, overlap_words: int = 40) -> list[dict]:
    chunks: list[dict] = []
    step = max(1, chunk_words - overlap_words)

    for heading, section_body in split_sections(text):
        words = section_body.split()
        if not words:
            continue
        if len(words) <= chunk_words:
            chunks.append(
                {
                    "section": heading,
                    "text": f"[{heading}]\n{section_body}",
                }
            )
            continue

        for start in range(0, len(words), step):
            slice_words = words[start : start + chunk_words]
            if not slice_words:
                break
            chunk_body = " ".join(slice_words)
            chunks.append(
                {
                    "section": heading,
                    "text": f"[{heading}]\n{chunk_body}",
                }
            )
            if start + chunk_words >= len(words):
                break
    return chunks


def get_ollama_embedding(text: str, ollama_url: str, model: str) -> list[float]:
    url = f"{ollama_url.rstrip('/')}/api/embeddings"
    resp = requests.post(
        url,
        json={"model": model, "prompt": text},
        timeout=60,
    )
    if resp.status_code != 200:
        raise RuntimeError(
            f"Ollama embeddings failed ({resp.status_code}): {resp.text[:240]}"
        )
    data = resp.json()
    embedding = data.get("embedding")
    if not embedding:
        raise RuntimeError(
            f"Empty embedding returned by model '{model}'. Run: ollama pull {model}"
        )
    return embedding


def file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(65536), b""):
            h.update(block)
    return h.hexdigest()


def select_target_files(lore_dir: Path, files_arg: str | None) -> list[Path]:
    if not lore_dir.exists():
        raise FileNotFoundError(f"Lore directory does not exist: {lore_dir}")

    if not files_arg:
        return sorted(
            [
                p
                for p in lore_dir.iterdir()
                if p.is_file()
                and not p.name.startswith(".")
                and p.suffix.lower() in SUPPORTED_EXTS
            ],
            key=lambda p: p.name.lower(),
        )

    selected: list[Path] = []
    for raw in [item.strip() for item in files_arg.split(",") if item.strip()]:
        candidate = (lore_dir / raw) if not Path(raw).is_absolute() else Path(raw)
        if not candidate.exists():
            raise FileNotFoundError(f"Lore file not found: {raw}")
        selected.append(candidate)
    return selected


def ingest(
    lore_dir: Path,
    files_arg: str | None,
    ollama_url: str,
    model: str,
    chunk_words: int,
    overlap_words: int,
) -> dict:
    index_dir = lore_dir / ".index"
    index_dir.mkdir(parents=True, exist_ok=True)
    meta_path = index_dir / "chunks.json"
    vecs_path = index_dir / "vectors.npz"

    existing_records: list[dict] = []
    existing_vectors: np.ndarray | None = None
    if meta_path.exists() and vecs_path.exists():
        with meta_path.open("r", encoding="utf-8") as f:
            existing_data = json.load(f)
            existing_records = existing_data.get("chunks", [])
        loaded = np.load(vecs_path)
        if "vectors" in loaded:
            existing_vectors = loaded["vectors"]

    target_files = select_target_files(lore_dir, files_arg)
    if not target_files:
        return {
            "status": "no_files",
            "lore_dir": str(lore_dir),
            "indexed_files": [],
            "total_chunks": len(existing_records),
        }

    target_names = {p.name for p in target_files}

    # Retain untouched files already in the index
    kept_records: list[dict] = []
    kept_indices: list[int] = []
    for idx, rec in enumerate(existing_records):
        if rec.get("source_file") not in target_names:
            kept_records.append(rec)
            kept_indices.append(idx)

    new_records: list[dict] = list(kept_records)
    new_vectors_list: list[np.ndarray] = []
    if existing_vectors is not None and kept_indices:
        new_vectors_list.append(existing_vectors[kept_indices])

    indexed_summary = []
    for path in target_files:
        text = read_lore_file(path)
        digest = file_sha256(path)
        raw_chunks = chunk_text(text, chunk_words=chunk_words, overlap_words=overlap_words)
        file_vecs: list[list[float]] = []

        for c_idx, ch in enumerate(raw_chunks):
            emb = get_ollama_embedding(ch["text"], ollama_url=ollama_url, model=model)
            file_vecs.append(emb)
            new_records.append(
                {
                    "id": f"{path.name}::{c_idx}",
                    "source_file": path.name,
                    "sha256": digest,
                    "chunk_index": c_idx,
                    "section": ch["section"],
                    "text": ch["text"],
                }
            )

        if file_vecs:
            arr = np.asarray(file_vecs, dtype=np.float32)
            norms = np.linalg.norm(arr, axis=1, keepdims=True)
            norms = np.where(norms == 0, 1.0, norms)
            arr = arr / norms
            new_vectors_list.append(arr)

        indexed_summary.append(
            {"file": path.name, "chunks": len(raw_chunks), "sha256": digest[:12]}
        )

    if new_vectors_list:
        final_vectors = np.vstack(new_vectors_list).astype(np.float32)
    else:
        final_vectors = np.zeros((0, 0), dtype=np.float32)

    np.savez_compressed(vecs_path, vectors=final_vectors)
    with meta_path.open("w", encoding="utf-8") as f:
        json.dump(
            {
                "updated_at": datetime.now(timezone.utc).isoformat(),
                "embed_model": model,
                "total_chunks": len(new_records),
                "chunks": new_records,
            },
            f,
            indent=2,
        )
        f.write("\n")

    return {
        "status": "indexed",
        "lore_dir": str(lore_dir),
        "embed_model": model,
        "indexed_files": indexed_summary,
        "total_chunks": len(new_records),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="EDDIE Local Ollama Lore Indexer")
    parser.add_argument(
        "--lore-dir",
        default=str(DEFAULT_LORE_DIR),
        help="Path to lore directory (default: ~/EDDIE/user-data/lore)",
    )
    parser.add_argument(
        "--files",
        default=None,
        help="Optional comma-separated filenames to ingest (default: all supported files)",
    )
    parser.add_argument(
        "--ollama-url",
        default=DEFAULT_OLLAMA_URL,
        help="Ollama base URL (default: http://127.0.0.1:11434)",
    )
    parser.add_argument(
        "--model",
        default=DEFAULT_EMBED_MODEL,
        help="Ollama embedding model (default: nomic-embed-text)",
    )
    parser.add_argument("--chunk-words", type=int, default=240)
    parser.add_argument("--overlap-words", type=int, default=40)
    args = parser.parse_args()

    try:
        result = ingest(
            lore_dir=Path(args.lore_dir).expanduser(),
            files_arg=args.files,
            ollama_url=args.ollama_url,
            model=args.model,
            chunk_words=args.chunk_words,
            overlap_words=args.overlap_words,
        )
        print(json.dumps(result, indent=2))
        return 0
    except (FileNotFoundError, RuntimeError, OSError, requests.RequestException) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())