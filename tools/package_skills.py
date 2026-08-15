#!/usr/bin/env python3
"""Package skill directories into uploadable archives.

Manus accepts a `.skill` file, a `.zip` archive, or a folder in the
Skills -> + Add -> Upload a skill dialog. This script produces one archive per skill
directory, with the skill name as the archive-root directory, which is the layout both
Manus and Claude Code expect.

Usage:
    python3 tools/package_skills.py                       # package all 152 skills
    python3 tools/package_skills.py hara-builder fsc-builder
    python3 tools/package_skills.py --ext zip             # emit .zip instead of .skill
    python3 tools/package_skills.py --out /tmp/bundles    # choose output directory

Output defaults to dist/ at the repository root.
"""
from __future__ import annotations

import argparse
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS = REPO / "skills"

EXCLUDE_NAMES = {"__pycache__", ".DS_Store"}


def iter_files(root: Path):
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in EXCLUDE_NAMES for part in path.parts):
            continue
        if path.suffix == ".pyc":
            continue
        yield path


def package(skill_dir: Path, out_dir: Path, ext: str) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / f"{skill_dir.name}.{ext}"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in iter_files(skill_dir):
            arcname = Path(skill_dir.name) / f.relative_to(skill_dir)
            zf.write(f, arcname.as_posix())
    return target


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*", help="skill directory names; default is all")
    ap.add_argument("--ext", choices=["skill", "zip"], default="skill",
                    help="archive extension to emit (default: skill)")
    ap.add_argument("--out", default=str(REPO / "dist"), help="output directory")
    args = ap.parse_args()

    available = {p.name: p for p in sorted(SKILLS.iterdir()) if p.is_dir()}
    if args.names:
        missing = [n for n in args.names if n not in available]
        if missing:
            print(f"error: unknown skill(s): {', '.join(missing)}", file=sys.stderr)
            return 1
        selected = [available[n] for n in args.names]
    else:
        selected = list(available.values())

    out_dir = Path(args.out)
    total = 0
    for d in selected:
        if not (d / "SKILL.md").exists():
            print(f"error: {d.name} has no SKILL.md", file=sys.stderr)
            return 1
        target = package(d, out_dir, args.ext)
        total += target.stat().st_size
        print(f"{target.relative_to(Path.cwd()) if target.is_relative_to(Path.cwd()) else target}")

    print(f"\npackaged {len(selected)} skill(s), {total / 1024:.0f} KiB total, into {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
