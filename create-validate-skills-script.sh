cat << 'EOF' > /home/remote/EDDIE/scripts/validate_skills.py
#!/usr/bin/env python3
"""Validate SKILL.md files under ~/EDDIE/skills/."""

from pathlib import Path
import re
import sys
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = REPO_ROOT / "skills"


def validate_skill_md(path: Path) -> list[str]:
    errors: list[str] = []
    raw_bytes = path.read_bytes()
    if not raw_bytes.startswith(b"---\n") and not raw_bytes.startswith(b"---\r\n"):
        errors.append("YAML frontmatter does not start at byte 0 with '---'")
        return errors

    text = raw_bytes.decode("utf-8")
    parts = text.split("---", 2)
    if len(parts) < 3:
        errors.append("Missing closing '---' for YAML frontmatter")
        return errors

    frontmatter_raw = parts[1]
    body = parts[2].strip()

    try:
        meta = yaml.safe_load(frontmatter_raw)
    except yaml.YAMLError as exc:
        errors.append(f"Invalid YAML frontmatter: {exc}")
        return errors

    if not isinstance(meta, dict):
        errors.append("Frontmatter must parse to a YAML mapping")
        return errors

    name = meta.get("name")
    desc = meta.get("description")
    if not isinstance(name, str) or not name.strip():
        errors.append("Missing required 'name' field")
    if not isinstance(desc, str) or not desc.strip():
        errors.append("Missing required 'description' field")
    else:
        if len(desc) > 60:
            errors.append(f"'description' exceeds 60 chars ({len(desc)} chars)")
        if not desc.endswith("."):
            errors.append("'description' must end with a period")

    if not body:
        errors.append("Markdown body after frontmatter is empty")

    skill_dir = path.parent
    for rel_path in re.findall(r"\$\{HERMES_SKILL_DIR\}/([A-Za-z0-9_./-]+)", body):
        target = skill_dir / rel_path
        if not target.exists():
            errors.append(f"Referenced path does not exist: ${{HERMES_SKILL_DIR}}/{rel_path}")

    return errors


def main() -> int:
    skill_files = sorted(SKILLS_ROOT.rglob("SKILL.md"))
    print(f"Found {len(skill_files)} SKILL.md file(s) under {SKILLS_ROOT}")

    failed = []
    for path in skill_files:
        errs = validate_skill_md(path)
        if errs:
            failed.append(path)
            for err in errs:
                print(f"[FAIL] {path}: {err}")
        else:
            print(f"[PASS] {path}")

    if failed:
        print(f"\n{len(failed)} file(s) failed validation.")
        return 1
    print("\nAll SKILL.md files passed validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
EOF
chmod +x /home/remote/EDDIE/scripts/validate_skills.py