Majors: 2. Minors: 6.

Both majors were found in the cold self-review and are fixed. Open majors: 0.

# Cold self-review: *Godspawn*, living edition 14 (W38, 26 December 2026)

Reviewer: the Claude session that drafted the edition 14 back matter, reading the built book cold afterwards. Not independent.

## What changed in edition 14 (back matter and editorial only)
- A page of **reading paths** right after the contents: *15 minutes* (the opening scene, chapter A1 and the 2005 verse *Shiny Man*; about 2,800 words, self-contained), *an evening* (to the end of A4, about 22,000 words), *all of it*.
- A **"skip if" line** at the top of Parts III and IV and of Appendices C, D, E, F, H and I. These are added by the build script; no story file was edited.
- **Appendix F**: edition 14 noted; a **"Reviewed and read by"** section listing only traceable reviews (LE11 cold reviews, four rounds, 21 Dec; restructure and glossary reviews, 25 Dec; edition 14 checks, 26 Dec), all by Claude sessions, with undeclared readers thanked as a group.
- **Appendix I, *Living sources***: the repository and log, the world's rules, the archived *Buried City*, the successor rules, and CoCivium's list of guesses. Live and archive links. No essay sources.
- `companion/book.json` (parts, fixed-core fingerprint, cards CS-26 to CS-28 with labels, CoTerms, sources) and `companion/llms.txt` (10 lines).
- Foreword: edition 14; points to the paths page and Appendix I. `index.html`: "Parts I to III" corrected to "Parts I to IV". Successors log: edition 14 entry.

## The 2005 core
`manuscript/PARTS_I_II__FIXED.md` sha256 `fd904029a930b6c539827d35d1d0243a9759c07d3d82b5065870614a6ce11bbb`, before and after: unchanged, matching `GODSPAWN_RELATIONALS_R0.json`, and byte-identical to the base. The two fixed verse appendices (A and B) are byte-identical too. A line diff of the built book against the base build, from the opening through Part IV, shows only the two added "skip if" lines (before Part III and Part IV); the verse appendices in the build are identical.

## Majors (fixed)
1. **Privacy: pen name linked to a real name.** `review/REVIEW_REQUEST.md` said the steward, by name, gives the go-ahead; `review/GLOSSARY_REVIEW_20261225.md` and `review/RESTRUCTURE_REVIEW_20261225.md` named the steward while checking that the name was absent. All three redacted in the tip.
2. **False credit risk.** "The human author, who has read every edition, this draft included" (Foreword) and "Edition 13 is a draft: the author has read it" (Appendix F) would, carried forward, claim a read of edition 14 that has not happened. Both now say the author has read every edition so far and reads each draft before release.

## Minors
1. Git history still holds the unredacted review notes (steward's call on a history rewrite).
2. *Where We Diverge* (Part IV's opening note, successor text) says Parts I and II were "written by hand", meaning human-written. Left alone: story-frame text is outside this wave's scope. A future edition could say "written by a human hand".
3. The README calls the fixed verse appendices "Appendix 1" and "Appendix 2"; the book letters them A and B (pre-existing).
4. Archive links follow the `web.archive.org/web/2026/<url>` pattern; snapshots could not be checked from this workspace.
5. New back matter first used two CoTerms without plain twins ("CoSpeculations", "CoTerm"); both were replaced with plain words.
6. All reviews so far are Claude sessions; a reviewer from another AI lineage, and a human reader, are still invited (Appendix F).

## Readability
- Main chapters (opening and Parts I to IV): before 16,272 sentences, average 13.0 words, 1.8% over 35; after 16,276 sentences, average 13.0, 1.8% (the only change is the two "skip if" lines). Targets met.
- Back matter (Foreword and Appendices C to H/I): before average 15.3, 3.1% over 35; after 15.1, 3.2%.

## Build
pandoc 3.1.3 with the workflow flags (`--split-level=2`), `tools/epub.css`, `tools/cobook.css`, `tools/cobook.lua`; the workflow's fingerprint check passes. EPUBCheck 5.1.0: 0 fatals, 0 errors, 0 warnings, 0 infos.
