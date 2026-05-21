#!/usr/bin/env python3
"""
Edgeless Skills Validator

Validates that every SKILL.md in the repo has:
- Valid YAML frontmatter
- Required fields: name, version, description
- Valid markdown body

Usage:
    python scripts/validate.py [path/to/skills/]
    # Defaults to ./skills/
"""

import sys
import os
import re
from pathlib import Path

try:
    import yaml
except ImportError:
    print("ERROR: PyYAML is required. Install: pip install pyyaml")
    sys.exit(1)


REQUIRED_FIELDS = {"name", "version", "description"}
SKILL_FILENAME = "SKILL.md"


def find_skill_files(root: Path) -> list[Path]:
    """Recursively find all SKILL.md files under root."""
    skills = []
    for path in root.rglob(SKILL_FILENAME):
        skills.append(path)
    return sorted(skills)


def parse_frontmatter(content: str) -> tuple[dict | None, str, list[str]]:
    """
    Extract YAML frontmatter from markdown content.
    Returns (frontmatter_dict, body, error_messages).
    """
    errors = []

    # Must start with ---
    if not content.startswith("---"):
        errors.append("Missing opening '---' for YAML frontmatter")
        return None, content, errors

    # Find closing ---
    match = re.search(r"\n---\s*\n", content[3:])
    if not match:
        errors.append("Missing closing '---' for YAML frontmatter")
        return None, content, errors

    frontmatter_raw = content[3:3 + match.start()]
    body = content[3 + match.end():]

    try:
        frontmatter = yaml.safe_load(frontmatter_raw) or {}
    except yaml.YAMLError as e:
        errors.append(f"Invalid YAML frontmatter: {e}")
        return None, body, errors

    if not isinstance(frontmatter, dict):
        errors.append("YAML frontmatter must be a mapping (dict), not a list or scalar")
        return None, body, errors

    return frontmatter, body, errors


def validate_skill_file(path: Path) -> list[str]:
    """Validate a single SKILL.md. Returns list of error strings."""
    errors = []

    try:
        content = path.read_text(encoding="utf-8")
    except Exception as e:
        errors.append(f"Cannot read file: {e}")
        return errors

    if not content.strip():
        errors.append("File is empty")
        return errors

    frontmatter, body, fm_errors = parse_frontmatter(content)
    errors.extend(fm_errors)

    if frontmatter is None:
        return errors

    # Check required fields
    missing = REQUIRED_FIELDS - set(frontmatter.keys())
    if missing:
        errors.append(f"Missing required frontmatter fields: {', '.join(sorted(missing))}")

    # Check field types
    for field in REQUIRED_FIELDS:
        value = frontmatter.get(field)
        if value is not None and not isinstance(value, str):
            errors.append(f"Field '{field}' must be a string, got {type(value).__name__}")
        elif value is not None and not str(value).strip():
            errors.append(f"Field '{field}' cannot be empty")

    # Basic markdown body checks
    if not body.strip():
        errors.append("Markdown body is empty")

    return errors


def main() -> int:
    skills_dir = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path("skills").resolve()

    if not skills_dir.exists():
        print(f"ERROR: Skills directory not found: {skills_dir}")
        return 1

    skill_files = find_skill_files(skills_dir)

    if not skill_files:
        print(f"ERROR: No {SKILL_FILENAME} files found under {skills_dir}")
        return 1

    print(f"Found {len(skill_files)} skill file(s) to validate\n")

    exit_code = 0
    for skill_path in skill_files:
        try:
            rel_path = skill_path.relative_to(Path.cwd())
        except ValueError:
            rel_path = skill_path
        errors = validate_skill_file(skill_path)

        if errors:
            print(f"FAIL  {rel_path}")
            for err in errors:
                print(f"  - {err}")
            exit_code = 1
        else:
            print(f"PASS  {rel_path}")

    print()
    if exit_code == 0:
        print("All skills passed validation.")
    else:
        print("Validation failed. Please fix the errors above.")

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
