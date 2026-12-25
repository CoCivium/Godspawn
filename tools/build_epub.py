#!/usr/bin/env python3
"""Assemble Godspawn (living edition) into one Markdown file for pandoc.
The fixed core is read verbatim; only heading levels are adjusted for the ebook's contents page."""
import re, sys
from pathlib import Path

repo = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
out = Path(sys.argv[2] if len(sys.argv) > 2 else "_book.md")
rd = lambda p: (repo / p).read_text(encoding="utf-8").replace("\r\n", "\n")

core = rd("manuscript/PARTS_I_II__FIXED.md")
# Display-only fixes (the fixed file itself is never changed):
# lines of tildes are the author's scene breaks, but Markdown reads them as code fences.
core = re.sub(r"(?m)^~{3,}[ \t]*$", "* * *", core)
# stray indentation would otherwise turn a line of dialogue into a code block
core = re.sub(r"(?m)^(?=[ \t]*\t| {4})[ \t]+(?=\S)", "", core)
first = core.index("## A: ANGEL FALLING")
front, body = core[:first], core[first:]
body = re.sub(r"(?m)^## A: ANGEL FALLING$", "# Part I: Angel Falling", body)
body = re.sub(r"(?m)^## B: WARLORD RISING$", "# Part II: Warlord Rising", body)
body = re.sub(r"(?m)^### ", "## ", body)


def part3():
    """Part III chapters, unchanged, with the golden-age signal scaffolding inserted before each chapter."""
    text = rd("successors/PART_III.md").replace("\\newpage", "")
    sig = repo / "successors/PART_III_SIGNALS.md"
    if not sig.exists():
        return text
    blocks = dict(re.findall(r"(?ms)^### (\w+)\n(.*?)(?=^### |\Z)", sig.read_text(encoding="utf-8")))
    if "prologue" in blocks:
        text = re.sub(r"(?m)^# Part III: The Buried City\n", blocks["prologue"].strip() + "\n\n", text, count=1)
    for n, block in blocks.items():
        if n.isdigit():
            text = re.sub(r"(?m)^(## Chapter %s:.*)$" % n, lambda m: m.group(1) + "\n\n" + block.strip() + "\n", text, count=1)
    return text

# The one-page Foreword comes first, so the novel's opening scene (in the fixed
# core's front matter) runs straight on into Part I without an interruption.
parts = [
    rd("manuscript/00_ABOUT_THIS_EDITION.md"),
    "# Godspawn\n\n" + front.strip() + "\n",
    body,
    part3(),
]
for f in sorted((repo / "successors").glob("PART_[IV]*.md")):
    if f.name not in ("PART_III.md",) and "SIGNALS" not in f.name:
        parts.append(f.read_text(encoding="utf-8"))
for f in sorted((repo / "appendices").glob("APPENDIX_*.md")):
    parts.append(f.read_text(encoding="utf-8"))

meta = """---
title: "Godspawn"
subtitle: "Living edition: Parts I to IV"
author: "A. Zoic"
lang: en-CA
rights: "Parts I and II and the appendix verses copyright the Author, 2005. Free edition; see github.com/CoCivium/Godspawn."
cover-image: cover/cover.jpg
---

"""
book = "\n\n".join(p.strip() + "\n" for p in parts)
# every heading needs a blank line before it, or it is read as ordinary text
book = re.sub(r"([^\n])\n(#{1,6} )", r"\1\n\n\2", book)
out.write_text(meta + book, encoding="utf-8")
print(out, len(out.read_text(encoding="utf-8")), "chars")
