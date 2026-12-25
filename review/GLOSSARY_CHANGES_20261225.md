# GLOSS_CHANGES: Godspawn

CoTerm glossary pass. Sources: src/Godspawn overlaid with restructure/Godspawn (restructure wins).

**CoTerms used in the reader-facing text: 6.** CME, CoCivium, CoGoldenBraid+, CoScendence, FU, IA.

## Files changed

- `appendices/APPENDIX_4_GLOSSARY.md`

## Edits

1. `appendices/APPENDIX_4_GLOSSARY.md`: Appendix D (Glossary): existing entries unchanged; added a closing sub-section "CoTerms in this book" (6 terms, alphabetical, book's own senses) and the register line. Novel text untouched.

## First-use check: no edit needed or possible

- No edits to the novel text, Foreword or other appendices. manuscript/PARTS_I_II__FIXED.md matches the fixed-core sha256 in GODSPAWN_RELATIONALS_R0.json; successors/ unchanged; the built book is identical up to the end of the existing glossary and from Appendix E onward.
- CME, FU, Golden Braid and CoScendence are explained in the novel where they appear; CoCivium and IA appear only in Appendix F.

## Verification (scripted)

- Every CoTerm used in the body is in the glossary: yes.
- Diff against the merged source: only the files and edits above changed.
- Build: build script, then pandoc with the workflow flags plus cobook.css and cobook.lua: exit 0, no warnings.
- Nav: glossary entry present (Appendix D. Glossary; CoTerms in this book); last entries: From Part IV, Thirsty Root | Appendix F. How this book was made | Appendix G. If this book gave you something.
- Register line present: yes.
