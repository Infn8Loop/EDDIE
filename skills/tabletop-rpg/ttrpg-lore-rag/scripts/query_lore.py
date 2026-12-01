#!/usr/bin/env python3
"""Query indexed world lore via cosine similarity over Ollama embeddings."""

import argparse
import json
import os
from pathlib import Path
import sys
import numpy as np
import requests

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[3]
DEFAULT_LORE_DIR = REPO_ROOT / "user-data" / "lore"
DEFAULT_OLLAMA_URL = os.environ.get("OLLAMA_HOST", "http://127.0.0.1:11434")
DEFAULT_EMBED_MODEL = os.environ.get("EDDIE_EMBED_MODEL", "nomic-embed-text")


def get_query_embedding(query: str, ollama_url: str, model: str) -> np.ndarray:
    url = f"{ollama_url.rstrip('/')}/api/embeddings"
    resp = requests.post(
        url,
        json={"model": model, "prompt": query},
        timeout=60,
    )
    if resp.status_code != 200:
        raise RuntimeError(
            f"Ollama embeddings failed ({resp.status_code}): {resp.text[:240]}"
        )
    emb = resp.json().get("embedding")
    if not emb:
        raise RuntimeError(
            f"Empty embedding returned by model '{model}'. Run: ollama pull {model}"
        )
    vec = np.asarray(emb, dtype=np.float32)
    norm = float(np.linalg.norm(vec))
    return vec / norm if norm > 0 else vec


def query_lore(
    lore_dir: Path,
    query: str,
    files_filter: str | None,
    top_k: int,
    ollama_url: str,
    model: str | None,
) -> dict:
    index_dir = lore_dir / ".index"
    meta_path = index_dir / "chunks.json"
    vecs_path = index_dir / "vectors.npz"

    if not meta_path.exists() or not vecs_path.exists():
        raise FileNotFoundError(
            f"Lore index not found at {index_dir}. Run ingest_lore.py first."
        )

    with meta_path.open("r", encoding="utf-8") as f:
        meta = json.load(f)
    chunks = meta.get("chunks", [])
    embed_model = model or meta.get("embed_model") or DEFAULT_EMBED_MODEL

    loaded = np.load(vecs_path)
    vectors = loaded["vectors"]

    if not chunks or vectors.size == 0:
        return {"query": query, "matches": []}

    allowed_files: set[str] | None = None
    if files_filter:
        allowed_files = {
            Path(item.strip()).name
            for item in files_filter.split(",")
            if item.strip()
        }

    candidate_indices = [
        idx
        for idx, ch in enumerate(chunks)
        if allowed_files is None or ch.get("source_file") in allowed_files
    ]
    if not candidate_indices:
        return {
            "query": query,
            "filtered_files": sorted(allowed_files) if allowed_files else [],
            "matches": [],
        }

    q_vec = get_query_embedding(query, ollama_url=ollama_url, model=embed_model)
    sub_vectors = vectors[candidate_indices]
    scores = sub_vectors @ q_vec

    ranked_order = np.argsort(scores)[::-1][: max(1, top_k)]
    matches = []
    for rank_idx in ranked_order:
        global_idx = candidate_indices[int(rank_idx)]
        ch = chunks[global_idx]
        matches.append(
            {
                "score": round(float(scores[int(rank_idx)]), 4),
                "source_file": ch["source_file"],
                "section": ch.get("section", "Overview"),
                "text": ch["text"],
            }
        )

    return {
        "query": query,
        "embed_model": embed_model,
        "matches": matches,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="EDDIE Local Lore Vector Search")
    parser.add_argument("query", help="Natural language lore lookup query")
    parser.add_argument(
        "--lore-dir",
        default=str(DEFAULT_LORE_DIR),
        help="Path to lore directory (default: ~/EDDIE/user-data/lore)",
    )
    parser.add_argument(
        "--files",
        default=None,
        help="Optional comma-separated active lore filenames to filter search",
    )
    parser.add_argument("--top-k", type=int, default=4, help="Number of results to return")
    parser.add_argument("--ollama-url", default=DEFAULT_OLLAMA_URL)
    parser.add_argument("--model", default=None, help="Override embedding model")
    args = parser.parse_args()

    try:
        result = query_lore(
            lore_dir=Path(args.lore_dir).expanduser(),
            query=args.query,
            files_filter=args.files,
            top_k=args.top_k,
            ollama_url=args.ollama_url,
            model=args.model,
        )
        print(json.dumps(result, indent=2))
        return 0
    except (FileNotFoundError, RuntimeError, OSError, requests.RequestException) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())