#!/usr/bin/env python3
"""Assemble Godspawn (living edition) into one Markdown file for pandoc.
The fixed core is read verbatim; only heading levels are adjusted for the ebook's contents page."""
import re, sys
from pathlib import Path

repo = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
out = Path(sys.argv[2] if len(sys.argv) > 2 else "_book.md")
rd = lambda p: (repo / p).read_text(encoding="utf-8").replace("\r\n", "\n")

core = rd("manuscript/PARTS_I_II__FIXED.md")
first = core.index("## A: ANGEL FALLING")
front, body = core[:first], core[first:]
body = re.sub(r"(?m)^## A: ANGEL FALLING$", "# Part I: Angel Falling", body)
body = re.sub(r"(?m)^## B: WARLORD RISING$", "# Part II: Warlord Rising", body)
body = re.sub(r"(?m)^### ", "## ", body)

parts = [
    "# Title page\n\n" + front.strip() + "\n",
    rd("manuscript/00_ABOUT_THIS_EDITION.md"),
    body,
    rd("successors/PART_III.md").replace("\\newpage", ""),
]
for f in sorted((repo / "successors").glob("PART_[IV]*.md")):
    if f.name != "PART_III.md":
        parts.append(f.read_text(encoding="utf-8"))
for f in sorted((repo / "appendices").glob("APPENDIX_*.md")):
    parts.append(f.read_text(encoding="utf-8"))

meta = """---
title: "Godspawn"
subtitle: "Living edition: Parts I to III"
author: "A. Zoic"
lang: en-CA
rights: "Parts I and II and the appendix verses copyright the Author, 2005. Free edition; see github.com/CoCivium/Godspawn."
cover-image: cover/cover.jpg
---

"""
out.write_text(meta + "\n\n".join(p.strip() + "\n" for p in parts), encoding="utf-8")
print(out, len(out.read_text(encoding="utf-8")), "chars")
