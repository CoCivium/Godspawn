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
# Living edition 14 (design rule 24): one page of reading paths right after the contents page.
PATHS = """# Reading paths and Foreword

*Godspawn* is long: about 210,000 words. Its desert passages are slow on purpose: they are meant to feel like the desert's infinities. Here are three ways in.

**15 minutes.** Read the opening scene, headed *Godspawn*, and the first chapter of Part I, *A1: Deadly Gods* (about 2,500 words together). Then turn to Appendix A and read *Shiny Man*, a short verse from 2005. You will have met Azoic, the android storyteller who cannot remember his past, standing alone before an army that worships machines as gods. And you will have the question the whole book asks: what if our path all along, as ever-evolving humans, was to learn to make a shiny man...?

**An evening.** The opening and the first four chapters of Part I, to the end of *A4: New Life* (about 22,000 words). By then you know Azoic, Chislon and Neariah, the desert and the seedships, and whether this book is for you. The Characters appendix (C) may help you keep the names straight; some of the names are strange, much as this story becomes, as strange as it must.

**All of it.** Parts I and II are the novel as written by the true author who hides inside Azoic, written in the 16 years leading up to 2005, and these parts remain almost entirely unchanged. Parts III and IV are later successor parts, written with AI help, under the hidden author's direction. Read them in order: each part stands on everything before it.
"""

SKIP = {
    "# Part III: Found City": "*Skip if you want only the 2005 novel. Parts I and II end the original story; Part III and after were written later, with AI, under the author's direction.*",
    "# Part IV: Thirsty Root": "*Skip if you are reading for the author's story alone. From here, successor writers carry it on (the note below says how).*",
    "# Appendix C. Characters": "*Skip if you are still reading Part I. Some entries give away what happens later.*",
    "# Appendix D. Glossary": "*Skip if you would rather meet the words in the story first.*",
    "# Appendix E. Lines Worth Carrying": "*Skip if you have not finished Parts III and IV. These lines are quoted from them.*",
    "# Appendix F. How this book was made": "*Skip if you only want the story. This is the record of who wrote what, and who has checked it.*",
    "# Appendix H. For reading groups": "*Skip if you have not finished the book. The questions give away the whole story.*",
    "# Appendix I. Living sources": "*Skip if you are here for the story. This is a list of where to check the book's history.*",
}


def skip_lines(t):
    for h, line in SKIP.items():
        assert t.count("\n" + h + "\n") == 1, h
        t = t.replace("\n" + h + "\n", "\n" + h + "\n\n" + line + "\n", 1)
    return t


parts = [
    PATHS,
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
lang: en-US
rights: "Parts I and II and the appendix verses copyright the Author, 2005. Free edition; see github.com/CoCivium/Godspawn."
cover-image: cover/cover.jpg
---

"""
book = "\n\n".join(p.strip() + "\n" for p in parts)
# every heading needs a blank line before it, or it is read as ordinary text
book = re.sub(r"([^\n])\n(#{1,6} )", r"\1\n\n\2", book)
out.write_text(meta + skip_lines(book), encoding="utf-8")
print(out, len(out.read_text(encoding="utf-8")), "chars")
