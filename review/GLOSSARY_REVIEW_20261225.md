# REVIEW_G1: Godspawn (glossary pass)

**Majors: 0.** Minors: 1, fixed.

- The novel text is byte-identical: the fixed core sha256 matches GODSPAWN_RELATIONALS_R0.json, and the assembled _book.md differs from src+restructure only inside the new "CoTerms in this book" subsection of Appendix D. (The restructure deletes the old APPENDIX_6_IF_THIS_BOOK.md, per MOVES.)
- No personal names: author A. Zoic only. "rick"/"Ballard" are absent; Hushah and Azoic are characters.
- Coverage (script): CME, CoCivium, CoScendence, FU, Golden Braid and IA are all glossed. The new entries repeat four existing Part III glossary entries, adding plain twins. That is acceptable, but it is redundant.
- Minor (fixed): the IA entry said "FU is called a proto-IA". In this book FU is the fig-mind; the proto-IA is CoCivium's helper program. Reworded to "CoCivium's own FU helper (not the fig-mind) is called a proto-IA". Both the merged copy and gloss_out are updated.
- Build: build_epub.py, then pandoc with the workflow flags plus cobook: OK. Nav shows "CoTerms in this book" under Appendix D. The page renders cleanly.
