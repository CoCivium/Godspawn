# REVIEW_S1: Godspawn (cold editor, 2026-12-25)

**Majors: 1 (fixed in place). Verdict: NOT SHIP this round. Fixed, but it had a major, so it needs a fresh check.**

## Checks
- (a) Integrity: `manuscript/PARTS_I_II__FIXED.md` sha256 is fd904029…bb6, which matches the relationals record. A paragraph-level diff of the built book against the source changes only the About text, the appendix headings and the new Appendix F. All novel paragraphs (Parts I–IV) are byte-identical. In the verse appendices only the heading changed.
- (b) Cross-references: "Appendices A and B" and "Appendix F" resolve. There are no numbered-appendix references in the novel text.
- (c) The Foreword is honest (AI co-writers for Parts III–IV, AI cold readers, adult content warning) and fits on one phone screen.
- (e) No personal names. Author is A. Zoic only. The gratitude is broad. The only words matching "rick" are inside other words (trick, prickly…).
- (f) The build passes. Renders of the Foreword, title/opening and an appendix are clean.

## MAJOR 1 (continuity, against the brief): fixed
The build put `# Title page` first. That page holds the copyright, the epigraph, the title and the novel's opening scene ("Blurred by the desert's heat haze…"). Then came "About this living edition", then Part I. So the editorial note cut the opening scene off from Part I, the Foreword was not first, and the TOC called story text "Title page".
**Fix:** a new `tools/build_epub.py` in the restructure (assembly order only; the fixed core is still read verbatim) puts the Foreword first, then `# Godspawn` (the front matter plus the opening scene), then Part I. In `00_ABOUT_THIS_EDITION.md` the heading is now "Foreword: about this living edition". In Appendix F, "*About this living edition*" is now "the Foreword". nav: Foreword | Godspawn | Parts I–IV | Appendices A–G.

## Deployment note
When the overlay is applied, `appendices/APPENDIX_6_IF_THIS_BOOK.md` must be deleted, as MOVES says. If it is left in place, the closing page appears twice ("If this book gave you something" and "Appendix G. …"). This was confirmed in a test build.

## Minors
1. The copyright line now follows the Foreword. The EPUB rights metadata still carries it.
2. The TOC uses depth 2 (the repo flag), so chapters appear under Parts. That is useful for a novel.

# Review S2 (second cold editor, 2026-12-25)

**Majors: 0. Verdict: SHIP.**

## How it was checked
- Overlay simulated in /tmp: src copied, restructure laid over it, `appendices/APPENDIX_6_IF_THIS_BOOK.md` deleted. Built with the overlaid `tools/build_epub.py` and the workflow flags (`--toc --toc-depth=2 --split-level=2 --css=tools/epub.css --resource-path=.`), plus the kit's cobook.css and cobook.lua. Pandoc 3.1.3 built it without errors. EPUBCheck was not run because no jar is available here.
- Fixed core sha256 fd904029…bb matches the relationals record. PART_III/PART_IV are not in the overlay and are byte-identical to src.
- Script: the novel span of `_book.md`, from "Copyright © the Author" up to the first "# Appendix", was compared between the src build and the overlay build. The only difference is the old About block, which has moved out of the novel. All Parts I–IV text is byte-identical. Appendices 1–5 differ from src only in their heading line.
- "If this book gave you something" appears once. No page is duplicated. No emails, no personal names. The author is A. Zoic only, and Appendix F gives the broad gratitude.
- Order: cover, title page, Foreword, Godspawn (the opening scene), then Parts I–IV, then Appendices A–G. The TOC is clean.
- Cross-references: "Appendices A and B" and "Appendix F" (Foreword), "Appendices A and B" and "the Foreword" (Appendix F) all resolve. The novel text has no appendix references.
- The Foreword keeps the required sentence and fits on one phone page. Its claims (2005 Parts I–II unchanged, AI co-writers, four cold AI review rounds) match review/LE11_REPORT.md.
- Rendered at phone size: the Foreword, the opening, Appendices A and B (verse) and Appendix G (closing). The verse has no paragraph indent; wrapped lines hang as intended.

## Minors (not fixed)
1. The appendices are lettered (A–G), but the repo's README.md and successors/README.md still say "Appendix 1/2/3/5". Those files are outside the ebook. Update them when convenient.
2. On the opening page the epigraph's line breaks collapse ("I think, therefore I am— Therefore I am to think."), and so does "GODSPAWN / An adventure by A. Zoic". This was already the case before the restructure. A build-side fix is possible; the fixed core must not be edited.
3. The TOC entry "Godspawn" for the opening section is a little vague, and it comes right after the title page, which carries the same name.
