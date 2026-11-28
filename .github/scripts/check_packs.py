#!/usr/bin/env python3
"""Check the conference packs that GitHub Actions runs on every push."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PACKS = ROOT / "packs"
errors = []


def fail(message):
    errors.append(message)


def frontmatter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    return text[4:end]


for pack in sorted(p for p in PACKS.iterdir() if p.is_dir()):
    if pack.name == "by-rank":
        continue
    if not (pack / "README.md").is_file():
        fail(f"{pack.name}: missing pack README.md")
    skills = pack / "skills"
    if not skills.is_dir():
        fail(f"{pack.name}: missing skills/")
        continue
    found = False
    for skill in sorted(p for p in skills.iterdir() if p.is_dir()):
        found = True
        path = skill / "SKILL.md"
        if not path.is_file():
            fail(f"{skill.relative_to(ROOT)}: missing SKILL.md")
            continue
        if not (skill / "README.md").is_file():
            fail(f"{skill.relative_to(ROOT)}: missing README.md")
        if not (skill / "references" / "sources.md").is_file():
            fail(f"{skill.relative_to(ROOT)}: missing references/sources.md")
        fm = frontmatter(path.read_text(encoding="utf-8"))
        if fm is None:
            fail(f"{path.relative_to(ROOT)}: frontmatter must start and end with ---")
            continue
        name = re.search(r"^name:\s*(\S+)\s*$", fm, re.M)
        description = re.search(r"^description:\s*\S", fm, re.M)
        if not name:
            fail(f"{path.relative_to(ROOT)}: frontmatter needs a name")
        elif name.group(1) != skill.name:
            fail(f"{path.relative_to(ROOT)}: name is {name.group(1)}, folder is {skill.name}")
        if not description:
            fail(f"{path.relative_to(ROOT)}: frontmatter needs a description")
    if not found:
        fail(f"{pack.name}: skills/ has no skill folders")

rank = PACKS / "by-rank" / "README.md"
if not rank.is_file():
    fail("packs/by-rank/README.md is missing")
else:
    for target in re.findall(r"\]\(\.\./([^)/]+)/\)", rank.read_text(encoding="utf-8")):
        if not (PACKS / target).is_dir():
            fail(f"packs/by-rank/README.md links to missing pack {target}")

if errors:
    print(f"{len(errors)} pack check(s) failed:")
    print("\n".join(errors))
    sys.exit(1)
print("pack check passed")
