#!/usr/bin/env python3
"""Validate SKILL.md files under ~/EDDIE/skills/."""

import os
import re
from pathlib import Path

HERMES_SKILL_DIR = os.environ.get("HERMES_SKILL_DIR", "/home/remote/EDDIE/skills")


def read_yaml(content: bytes) -> dict:
    """Parse YAML from bytes using a simple parser or yaml if available."""
    try:
        import yaml
        content = content.decode("utf-8-sig")
        return yaml.safe_load(content)
    except ImportError:
        # Manual YAML parser for simple frontmatter
        pass
    
    text = content.decode("utf-8-sig").strip()
    
    # Check if there's frontmatter
    if not text.startswith("---"):
        return {"_raw": text}
    
    frontmatter_end = -1
    parts = text.split("---")
    if len(parts) >= 2:
        fm_end_idx = 0
        for i, part in enumerate(parts[1:], start=1):
            # Find end of YAML block (newlines followed by more content or EOF)
            lines = part.split('\n')
            for j, line in enumerate(lines):
                if not line.strip():
                    fm_end_idx = i + j + 1
                    break
            else:
                fm_end_idx = i + j + 1
        
        try:
            # Parse simple YAML - extract key-value pairs
            yaml_str = '\n'.join(lines[:fm_end_idx])
            doc = {}
            
            # Simple YAML parsing for our needs
            for line in lines[:fm_end_idx]:
                if ':' not in line or '#' in line:
                    continue
                
                line = line.split('#')[0].strip()
                key, _, value = line.partition(':')
                key = key.strip()
                value = value.strip().strip('"\'')
                
                if value == '':
                    doc[key] = ''
                else:
                    # Try to convert types
                    try:
                        doc[key] = int(value)
                    except ValueError:
                        try:
                            doc[key] = float(value)
                        except ValueError:
                            doc[key] = value
        
        except Exception as e:
            print(f"[FAIL] {Path(filepath).name}: Failed to parse YAML - {e}")
            return None
    
    return doc


def validate_skill(filepath: Path) -> bool:
    """Validate a single SKILL.md file."""
    try:
        with open(filepath, "rb") as f:
            content = f.read()
        
        # Frontmatter must start at byte 0
        if not content.startswith(b"---"):
            print(f"[FAIL] {filepath}: YAML frontmatter does not start at byte 0")
            return False
        
        doc = read_yaml(content)
        
        # Required 'name' field
        if "name" not in doc or not doc.get("name"):
            print(f"[FAIL] {filepath}: Missing required 'name' field")
            return False
        
        description = doc.get("description", "")
        
        # Description <= 60 chars and ends with period
        if len(description) > 60:
            print(f"[FAIL] {filepath}: 'description' exceeds 60 characters ({len(description)} chars)")
            return False
        if not description.endswith("."):
            print(f"[FAIL] {filepath}: 'description' does not end with a period")
            return False
        
        # Non-empty Markdown body (after frontmatter)
        if filepath.suffix == ".md":
            md_start = 3
            md_end = content.find(b"---", md_start)
            if md_end == -1:
                print(f"[FAIL] {filepath}: No closing YAML frontmatter")
                return False
            body = content[md_start:md_end].decode("utf-8").strip()
            if not body.strip():
                print(f"[FAIL] {filepath}: Empty Markdown body")
                return False
        
        return True
    
    except Exception as e:
        print(f"[FAIL] {filepath}: Unexpected error - {e}")
        return False


def main():
    """Validate all SKILL.md files under ~/EDDIE/skills/."""
    skills_dir = Path(HERMES_SKILL_DIR)
    
    if not skills_dir.exists():
        print(f"Error: Skills directory not found at {skills_dir}")
        return
    
    md_files = list(skills_dir.glob("**/*.md"))
    
    print(f"Found {len(md_files)} SKILL.md file(s) under {HERMES_SKILL_DIR}")
    
    failed = []
    for filepath in md_files:
        if not validate_skill(filepath):
            failed.append(str(filepath))
    
    if failed:
        print(f"\n{len(failed)} file(s) failed validation:")
        for path in failed:
            print(f"  - {path}")
        exit(1)
    else:
        print("\nAll SKILL.md files passed validation.")
        exit(0)


if __name__ == "__main__":
    main()
