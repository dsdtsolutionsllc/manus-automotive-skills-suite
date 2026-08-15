#!/usr/bin/env python3
"""Validate every skill directory in this repository.

Checks performed per skill:
  1. SKILL.md exists and opens with a closed YAML frontmatter block.
  2. Frontmatter is a mapping containing only Manus-recognized keys
     (name, description, license, allowed-tools, metadata) and carries both
     name and description.
  3. name is hyphen-case, at most 64 characters, and equals the directory name.
  4. description is at most 1024 characters and contains no angle brackets.
  5. Every scripts/, references/, templates/, or examples/ path quoted in SKILL.md
     resolves to a real file, except the documented upstream gaps.
  6. Every bundled Python file parses, except the documented upstream defect.

Suite-level checks:
  7. Every BASE-builder has a paired reviewer, honoring the alias registry.
  8. No reviewer is left orphaned.

Requires only the standard library. Exit status is 0 when all checks pass.

Usage:
    python3 tools/verify_skills.py
"""
from __future__ import annotations

import ast
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS = REPO / "skills"

ALLOWED_KEYS = {"name", "description", "license", "allowed-tools", "metadata"}

# Canonical alias registry: reviewers that ship under a shortened base name.
ALIASES = {
    "item-definition-builder": "item-def-checklist-reviewer",
    "ppap-package-builder": "ppap-checklist-reviewer",
}

# Paths cited by upstream SKILL.md bodies that were never shipped inside the source
# .skill archives. Carried forward unpatched so instructions stay verbatim.
KNOWN_MISSING_PATHS = {
    ("cdd-checklist-reviewer", "references/methodology.md"),
    ("cdd-checklist-reviewer", "references/cdd_checks.md"),
    ("dtc-catalog-checklist-reviewer", "references/methodology.md"),
    ("dtc-catalog-checklist-reviewer", "references/dtc_checks.md"),
    ("dtc-catalog-builder", "examples/sample_input.json"),
    ("dem-config-builder", "examples/sample_input.json"),
    ("odx-builder", "examples/sample_input.json"),
}

# Script truncated mid-statement in the upstream archive; see MANIFEST.md.
KNOWN_UNPARSABLE = {
    ("bus-load-analysis-checklist-reviewer", "scripts/check_definitions.py"),
}

PATH_RE = re.compile(r"`((?:scripts|references|templates|examples)/[A-Za-z0-9_./-]+)`")


def parse_frontmatter(text: str):
    """Return (mapping, error). Minimal parser so PyYAML is not a dependency."""
    if not text.startswith("---"):
        return None, "SKILL.md does not open with a frontmatter delimiter"
    m = re.match(r"^---\n(.*?)\n---", text, re.DOTALL)
    if not m:
        return None, "frontmatter block is not closed"
    mapping: dict[str, str] = {}
    key = None
    for line in m.group(1).split("\n"):
        if not line.strip():
            continue
        km = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):\s*(.*)$", line)
        if km and not line[0].isspace():
            key = km.group(1)
            mapping[key] = km.group(2).strip().strip('"').strip("'")
        elif key is not None:
            mapping[key] = (mapping[key] + " " + line.strip()).strip()
        else:
            return None, f"cannot parse frontmatter line: {line!r}"
    return mapping, None


def main() -> int:
    if not SKILLS.is_dir():
        print(f"error: {SKILLS} not found", file=sys.stderr)
        return 1

    errors: list[str] = []
    dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    names = {d.name for d in dirs}
    py_count = 0

    for d in dirs:
        md = d / "SKILL.md"
        if not md.exists():
            errors.append(f"{d.name}: SKILL.md missing")
            continue
        text = md.read_text(encoding="utf-8")

        fm, err = parse_frontmatter(text)
        if err:
            errors.append(f"{d.name}: {err}")
            continue

        extra = set(fm) - ALLOWED_KEYS
        if extra:
            errors.append(f"{d.name}: unrecognized frontmatter key(s) {sorted(extra)}")

        name = fm.get("name", "")
        desc = fm.get("description", "")
        if not name:
            errors.append(f"{d.name}: frontmatter has no name")
        else:
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
                errors.append(f"{d.name}: name {name!r} is not hyphen-case")
            if len(name) > 64:
                errors.append(f"{d.name}: name is {len(name)} characters, limit is 64")
            if name != d.name:
                errors.append(f"{d.name}: frontmatter name {name!r} differs from directory name")
        if not desc:
            errors.append(f"{d.name}: frontmatter has no description")
        else:
            if len(desc) > 1024:
                errors.append(f"{d.name}: description is {len(desc)} characters, limit is 1024")
            if "<" in desc or ">" in desc:
                errors.append(f"{d.name}: description contains angle brackets")

        for rel in sorted({m.group(1) for m in PATH_RE.finditer(text)}):
            if rel.endswith("/"):
                continue
            if not (d / rel).exists() and (d.name, rel) not in KNOWN_MISSING_PATHS:
                errors.append(f"{d.name}: SKILL.md cites missing path {rel}")

        for py in sorted(d.rglob("*.py")):
            py_count += 1
            rel = py.relative_to(d).as_posix()
            try:
                ast.parse(py.read_text(encoding="utf-8", errors="replace"))
            except SyntaxError as e:
                if (d.name, rel) not in KNOWN_UNPARSABLE:
                    errors.append(f"{d.name}: {rel} fails to parse at line {e.lineno}: {e.msg}")

    builders = sorted(n for n in names if n.endswith("-builder"))
    reviewers = sorted(n for n in names if n.endswith("-reviewer"))
    paired: set[str] = set()
    for b in builders:
        base = b[: -len("-builder")]
        for candidate in (ALIASES.get(b), f"{base}-checklist-reviewer", f"{base}-reviewer"):
            if candidate and candidate in names:
                paired.add(candidate)
                break
        else:
            errors.append(f"{b}: no paired reviewer found")
    for r in reviewers:
        if r not in paired:
            errors.append(f"{r}: reviewer is not paired with any builder")

    print(f"skills checked        : {len(dirs)}")
    print(f"builders / reviewers  : {len(builders)} / {len(reviewers)}")
    print(f"pairs resolved        : {len(paired)}")
    print(f"python files parsed   : {py_count}")
    print(f"documented exceptions : {len(KNOWN_MISSING_PATHS)} missing paths, "
          f"{len(KNOWN_UNPARSABLE)} unparsable script")

    if errors:
        print(f"\nFAILED with {len(errors)} error(s):")
        for e in errors:
            print(f"  {e}")
        return 1
    print("\nAll checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
