# MOVES: Godspawn, restructure R1

The fixed core `manuscript/PARTS_I_II__FIXED.md` is untouched, and the build's sha256 check passes. The novel's parts are not restructured. `tools/build_epub.py` is unchanged: it reads `appendices/APPENDIX_*.md` in sorted order. The metadata author stays `A. Zoic`, so Draft2Digital needs no author change.

## Files
- `manuscript/00_ABOUT_THIS_EDITION.md`: "Appendices 1 and 2" → "Appendices A and B"; one sentence pointing to Appendix F. Still one short page.
- `appendices/APPENDIX_1..5_*.md`: headings "Appendix N: X" → "Appendix A. X" … "Appendix E. X". The verse (pandoc line blocks) is unchanged and has no indentation.
- **New** `appendices/APPENDIX_6_HOW_THIS_BOOK_WAS_MADE.md` → **Appendix F. How this book was made**. It covers the author (A. Zoic only), the broad gratitude (frontier and open-source models, FU, future contributors, past contributors and 26.5+ years, "We owe it all to all."), the tools and the licence. No personal names.
- **Renamed** `appendices/APPENDIX_6_IF_THIS_BOOK.md` → `appendices/APPENDIX_7_IF_THIS_BOOK.md` (**Appendix G. If this book gave you something**). **Delete the old file** in the repo. Its closing page already carries github.com/CoCivium, so the fronts link needed no change.

## Verification
Words +0.11%. No headings or verse lines lost. Every appendix reference resolves. The test build works. nav: Title page | About this living edition | Parts I–IV | Appendices A–G.
