#!/usr/bin/env python3
"""Build dist/downloads/core-pack.zip: the files a learner adds to a Claude Project or folder.

Contents, under pm-prep-core-pack/: README.md, project-instructions.md, learn/ and look-up/.
Entries are sorted and dated 1 Jan 2026, so the same input always gives the same zip.

Usage:  python3 scripts/pack_core.py
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "dist" / "downloads" / "core-pack.zip"
TOP = "pm-prep-core-pack"
STAMP = (2026, 1, 1, 0, 0, 0)

README = """# The PM Prep Guide: core pack

Everything the two Claude skills need from the guide, for your own prep. From The PM Prep Guide, eshanjain.com/pm-prep. Free to use for your own prep; all other rights reserved (see the licence on the site).

What is inside:
- `learn/`: one module per question type (a1, a2, b1 to b15, r7) and the tech labs.
- `look-up/`: the reference shelf: question map, frameworks, formulas, glossary, interviewer rubrics.
- `project-instructions.md`: paste it into your Claude Project's instructions, or save it as CLAUDE.md in your prep folder.

Set up a Claude Project:
1. Install the two skills, pm-prep-buddy and pm-case-interviewer (see eshanjain.com/pm-prep/coach).
2. Create a Project. Paste the part of project-instructions.md below its line into the Project's instructions.
3. Add the files in learn/ and look-up/ to the Project's files. Claude's help page lists TXT among the accepted types and does not name Markdown. If a file is refused, change its ending from .md to .txt and upload it again; the content is the same.
4. Start a chat in the Project and type: start. The first chat ends with an EXPORT block holding your four starting files (profile, plan, progress and session log, made from the templates in the buddy skill). Add each one to the Project as a new file, with the same .md or .txt ending as the rest. After each later session, replace the files the EXPORT block gives you.

Set up a folder (Claude Code or Cowork): the folder this pack unzips to (pm-prep-core-pack) is your prep folder. Rename project-instructions.md inside it to CLAUDE.md, open Claude in that folder, and type: start

Casebooks and handbooks are cited by name and page, not included in this pack. Ask for a copy through the contact section on eshanjain.com.
"""


def add(z, arcname, data):
    info = zipfile.ZipInfo(f"{TOP}/{arcname}", STAMP)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    z.writestr(info, data)


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    n = 0
    with zipfile.ZipFile(OUT, "w") as z:
        add(z, "README.md", README.encode()); n += 1
        add(z, "project-instructions.md", (ROOT / "templates" / "project-instructions.md").read_bytes()); n += 1
        for section in ("learn", "look-up"):
            for f in sorted((ROOT / "content" / section).glob("*.md")):
                add(z, f"{section}/{f.name}", f.read_bytes()); n += 1
    print(f"{OUT.relative_to(ROOT)}  {n} files  {OUT.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
