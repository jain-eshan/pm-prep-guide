#!/usr/bin/env python3
"""Zip each skill in skills/ into dist/downloads/skills/<skill>.zip.

Each zip has the skill folder at its root (<skill>/SKILL.md), which is what claude.ai's skill
upload expects. The buddy also gets the blank templates in <skill>/templates/, so it can set up a
learner's files in the first session. Entries are sorted and dated 1 Jan 2026, so the same input
always gives the same zip.

Usage:  python3 scripts/pack_skills.py
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "dist" / "downloads" / "skills"
EXTRA = {"pm-prep-buddy": {"templates": ROOT / "templates"}}
STAMP = (2026, 1, 1, 0, 0, 0)


def files(folder):
    return sorted(p for p in folder.rglob("*") if p.is_file() and not p.name.startswith("."))


def add(z, path, arcname):
    info = zipfile.ZipInfo(arcname, STAMP)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    z.writestr(info, path.read_bytes())


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for skill in sorted(p for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").is_file()):
        target = OUT / f"{skill.name}.zip"
        with zipfile.ZipFile(target, "w") as z:
            n = 0
            for f in files(skill):
                add(z, f, f"{skill.name}/{f.relative_to(skill).as_posix()}"); n += 1
            for sub, src in EXTRA.get(skill.name, {}).items():
                for f in files(src):
                    add(z, f, f"{skill.name}/{sub}/{f.relative_to(src).as_posix()}"); n += 1
        print(f"{target.relative_to(ROOT)}  {n} files  {target.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
