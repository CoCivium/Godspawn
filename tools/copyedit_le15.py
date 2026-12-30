"""Godspawn living edition 15: copy-edit of Parts I-II at the author's direction, plus fixes to III-IV and back matter.
Every change is logged to manuscript/CHANGES_2026_COPYEDIT.md."""
import re, json, hashlib, shutil
from pathlib import Path

R = Path('.')
log = []  # (file, kind, before, after)

def rep(path, before, after, kind, count=1, must=True):
    p = R / path
    t = p.read_text(encoding='utf-8')
    n = t.count(before)
    if n == 0:
        if must: raise SystemExit(f'NOT FOUND in {path}: {before[:80]!r}')
        return 0
    t = t.replace(before, after) if count == 0 else t.replace(before, after, count)
    p.write_text(t, encoding='utf-8')
    log.append((path, kind, before, after, n if count == 0 else min(n, count)))
    return n

CORE = 'manuscript/PARTS_I_II__FIXED.md'
ORIG = 'manuscript/PARTS_I_II__2005_ORIGINAL.md'
shutil.copyfile(R / CORE, R / ORIG)

# 1. The author's own edits (rB, 29 Dec 2026), applied to the opening scene and its later echo.
rep(CORE, 'Copyright © the Author, 2005.', 'Copyright © 2005, A. Zoic. Living edition 2026.', 'author edit')
rep(CORE, 'Rene Descartes, 1596-1650', 'René Descartes, 1596–1650', 'author edit')
rep(CORE, 'Blurred by the desert’s heat haze, a man stood alone, watching the Ixis legion as its soldiers flashed their war-metal. He was wrapped in a sheet, which rustled',
    'Blurred by the desert’s heat haze, a very strange man stood alone, watching the Ixis legion, its soldiers flashing their war-metal. He was wrapped in a sheet which rustled', 'author edit')
rep(CORE, 'From out of this sheet protruded a hairless head without eyebrows or eyelashes,', 'From out of this sheet protruded a hairless head, without eyebrows or eyelashes,', 'author edit', count=0, must=False)
rep(CORE, 'as one might if one were deeply troubled. His eyes looked ancient, but fiery like the sun, and his frown was that of a caretaker forbidden to care, a naturalist forbidden to interfere with Nature, a storyteller who could not speak.',
    'as one might if one were deeply troubled. His face was the strangest part about him. His eyes looked ancient, yet fiery like the sun, his frown was that of a caretaker forbidden to care, a naturalist forbidden to interfere with Nature, a storyteller … who … could … not … speak.', 'author edit', count=1)
rep(CORE, 'Will never rise like human souls,', 'May never rise like human souls,', 'author edit')
rep(CORE, 'And slave machines will share their thoughts,', 'And slave machines may share their thoughts,', 'author edit')
rep(CORE, 'But if that mind should beg a soul,', 'But if that face should beg a soul,', 'author edit')
rep(CORE, 'while its empty cell waited with infinite patience.', 'while its empty cell waited, with excruciating patience.', 'author edit')
rep(CORE, 'and if such statues were of men then this was the finest figure', 'and if such statues were of men, then this was the finest figure', 'author edit')

# 2. Spelling (each checked in context).
SPELL = {'supercedes':'supersedes','supercede':'supersede','gaurds':'guards','aukward':'awkward','forgetten':'forgotten',
 'devining':'divining','dissappeared':'disappeared','neccessary':'necessary','disatisfied':'dissatisfied','vengence':'vengeance',
 'outretched':'outstretched','panicing':'panicking','listenen':'listened','everyting':'everything','geusses':'guesses','geuss':'guess',
 'ungeussable':'unguessable','iritating':'irritating','minature':'miniature','decelleration':'deceleration','alwasys':'always',
 'faught':'fought','millenium':'millennium','strangly':'strangely','maintainance':'maintenance','speachless':'speechless',
 'rehersals':'rehearsals','rehersed':'rehearsed','momentus':'momentous','intensly':'intensely','viscious':'vicious','visciously':'viciously',
 'tht':'that','scithe':'scythe','quadricepts':'quadriceps','twich':'twitch','unyeilding':'unyielding','resevoir':'reservoir',
 'notied':'noticed','carefull':'careful','substanital':'substantial','enery':'energy','disfunctional':'dysfunctional','airborn':'airborne',
 'masacre':'massacre','tearning':'tearing','solitutude':'solitude','discernable':'discernible','usualy':'usually','preaned':'preened',
 'targetting':'targeting','paln':'plan','controll':'control','suddered':'shuddered','implie':'imply','definately':'definitely',
 'incumberence':'encumbrance','bouyant':'buoyant','sorth':'south','frin':'from','egan':'began','aution':'auction','snuggly':'snugly'}
for f in [CORE, 'successors/PART_III.md', 'successors/PART_IV.md']:
    p = R / f; t = p.read_text(encoding='utf-8')
    for w, c in SPELL.items():
        n = len(re.findall(r'\b' + w + r'\b', t))
        if n:
            t = re.sub(r'\b' + w + r'\b', c, t); log.append((f, 'spelling', w, c, n))
    p.write_text(t, encoding='utf-8')
rep(CORE, 'Then sudden ly ther was sunlight', 'Then suddenly there was sunlight', 'spelling')
rep(CORE, 'Titus’ had been allocated', 'Titus had been allocated', 'typo', must=False)
rep(CORE, 'though mind-share', 'through mind-share', 'typo', must=False)
rep(CORE, 'Rene Descartes:', 'René Descartes:', 'spelling', must=False)

# 3. Doubled words.
for a, b in [('could never never understand', 'could never understand'), ('in the the storehouse', 'in the storehouse'),
             ('was a a rod', 'was a rod'), ('attention from from the', 'attention from the'), ('of his his snake', 'of his snake'),
             ('sending into into the weeds', 'sending it into the weeds'), ('for one one small thought', 'for one small thought')]:
    rep(CORE, a, b, 'doubled word')

# 4. Consistency.
p = R / CORE; t = p.read_text(encoding='utf-8')
for pat, sub, kind in [(r'\bcan not\b', 'cannot', 'style: cannot'), (r'homo-sapiens', 'Homo sapiens', 'style: species name'),
                       (r'\bOoops\b', 'Oops', 'style: one spelling'), (r'(?<=[a-z,] )Seedship-', 'seedship-', 'style: lowercase mid-sentence'),
                       (r'(?<=\d)-(?=\d{4}\b)', '–', 'style: en dash in dates')]:
    n = len(re.findall(pat, t))
    if n: t = re.sub(pat, sub, t); log.append((CORE, kind, pat, sub, n))
# four dots after a trailing-off line become a single ellipsis
n = t.count('....'); t = t.replace('....', '...'); log.append((CORE, 'style: one ellipsis form', '....', '...', n))
p.write_text(t, encoding='utf-8')

# 5. Two speakers merged into one paragraph.
rep(CORE, 'have been repaired.” “What? Surely not all of them?', 'have been repaired.”\n\n“What? Surely not all of them?', 'format: new speaker, new paragraph', must=False)

# 6. Trim "very" and "just" in narration only (dialogue keeps each character's voice).
def narr_segments(line):
    out = []; inq = False; s = 0
    for k, ch in enumerate(line):
        if ch == '“' and not inq: out.append((s, k)); inq = True
        elif ch == '”' and inq: inq = False; s = k + 1
    if not inq: out.append((s, len(line)))
    return out
KEEPV = r'(?:much|well|few|little|many|own|same|first|last|end|least|best|edge|thing|moment|beginning|idea|air|words?|presence|existence|core|top|bottom|heart|soul|strange man)'
VV = re.compile(r'\b(very)\s+(?!' + KEEPV + r'\b)', re.I)
IRREG = 'stood|sat|wanted|looked|stared|went|came|lay|kept|ran|said|thought|felt|seemed|knew|watched|smiled|shrugged|nodded|walked|let|did|made|took|got|gave|left|turned|waited|hung|grinned|laughed|sighed'
VJ = re.compile(r'(?<!had )(?<!has )(?<!have )(?<!was )(?<!were )(?<!only )\bjust (?=(?:' + IRREG + r'|\w+ed)\b)')
t = p.read_text(encoding='utf-8'); lines = t.split('\n'); cv = cj = 0; samples = []
for li, line in enumerate(lines):
    if line.startswith('Blurred by the desert'):  # the author's own 2026 sentence keeps its "very"
        continue
    segs = narr_segments(line); new = []; last = 0
    for a, b in segs:
        seg = line[a:b]
        def fv(m):
            global cv
            pre = seg[max(0, m.start() - 4):m.start()]
            if 'the ' in pre: return m.group(0)
            cv += 1; samples.append(('very', seg[max(0, m.start() - 25):m.end() + 20]))
            return ''
        seg2 = VV.sub(fv, seg)
        def fj(m):
            global cj
            cj += 1; samples.append(('just', seg[max(0, m.start() - 25):m.end() + 20])); return ''
        seg2 = VJ.sub(fj, seg2)
        # "Very" removed at a sentence start leaves a lowercase word: re-capitalise
        seg2 = re.sub(r'(^|[.!?…]\s+)([a-z])', lambda m: m.group(1) + m.group(2).upper(), seg2) if seg2 != seg else seg2
        new.append(line[last:a] + seg2); last = b
    new.append(line[last:])
    lines[li] = ''.join(new)
p.write_text('\n'.join(lines), encoding='utf-8')
log.append((CORE, 'tighten: "very" removed in narration', 'very', '', cv))
log.append((CORE, 'tighten: "just" removed in narration', 'just', '', cj))
Path('/home/claude/very_just_samples.txt').write_text('\n'.join(f'{k}: {s}' for k, s in samples), encoding='utf-8')

# 7. Parts III-IV: continuity fixes from review round 4.
rep('successors/PART_III.md', 'Two nights ago a voice from the sky', 'Last night a voice from the sky', 'continuity m1')
rep('successors/PART_IV.md', 'He had broken it only in the dark or behind another face, and only for someone he could not bear to lose',
    'He had broken it rarely, and only for someone he could not bear to lose', 'continuity m2')
rep('successors/PART_IV.md', 'Chislon had offered first, on the night the plate went up. The city had said no, gently, and written why: the ship had made him twice,',
    'Chislon had offered first, on the night he named the carrier. The city had said no, gently, and written why: the ship had remade him once,', 'continuity m3, m4')
rep('successors/PART_IV.md', 'He still spoke like an old magistrate.', 'He still spoke like an old magistrate, and only an outburst could startle a contraction out of him.', 'continuity m5')
rep('successors/PART_IV.md', "knelt there, at the edge of last year's water,", "knelt there, at the edge of this summer's lowest water,", 'continuity m6')
rep('successors/PART_IV.md', 'and Hushah went home every night to a family that did not ask him',
    'and Hushah slept by the pool and went home each Firstday to a family that did not ask him', 'continuity m7')
rep('successors/PART_IV.md', 'in thirty-five hands and a great many crossings-out', 'one mark for every household, and a great many crossings-out', 'continuity m8')
rep('successors/PART_IV.md', 'Syntyche read me a book once, from the archive in Erebus.', 'Syntyche read me a book once, from the old seedship knowledge his scholars kept in Erebus.', 'continuity m9')

# 8. Pen name: soft separation (remove the two strongest fingerprints; publisher mentions stay).
p = R / 'successors/PART_IV_CODA.md'; t = p.read_text(encoding='utf-8')
cut = t.index('## The CoCivium Salute'); t2 = t[:cut].rstrip() + '\n'
t2 = re.sub(r'\n---\s*$', '\n', t2)
p.write_text(t2, encoding='utf-8'); log.append(('successors/PART_IV_CODA.md', 'pen name: removed The CoCivium Salute (moved out of the novel)', 'The CoCivium Salute', '', 1))
rep('appendices/APPENDIX_6_HOW_THIS_BOOK_WAS_MADE.md', ', especially those whose work and help were drawn on during more than 26.5 years of research and development', '', 'pen name: removed a phrase that identifies the author')

# 9. Honest notes about the 2026 copy-edit.
rep('manuscript/00_ABOUT_THIS_EDITION.md', 'Parts I and II of *Godspawn* were written by A. Zoic in 2005, and appear here exactly as written. The verses in Appendices A and B are also unchanged.',
    'Parts I and II of *Godspawn* were written by A. Zoic in 2005. For this edition the author gave them a light refresh: spelling slips corrected, and some of a young writer\'s habits trimmed (too many "very"s and "just"s). The story, the characters and the voice are as written, and the 2005 text is kept unchanged in the book\'s public record. The verses in Appendices A and B are unchanged.', 'disclosure')
rep('manuscript/00_ABOUT_THIS_EDITION.md', 'This is living edition 14, December 2026.', 'This is living edition 15, December 2026.', 'edition number')
rep('appendices/APPENDIX_6_HOW_THIS_BOOK_WAS_MADE.md', 'were written by A. Zoic in 2005 and appear here exactly as written. Every build of the ebook checks a fingerprint of that text, so it cannot be changed silently, by a person or by an AI.',
    'were written by A. Zoic in 2005. In edition 15 (December 2026) the author had Parts I and II copy-edited, with AI help, for spelling, doubled words, punctuation, and some trimming of "very" and "just" in the narration; dialogue was left in each character\'s own voice. Every change is listed in the book\'s public record, and the 2005 text is kept there unchanged, with its fingerprint checked on every build.', 'disclosure')

# 10. Fingerprints: keep the 2005 original's hash; record the new reading text's hash.
d = json.loads((R / 'GODSPAWN_RELATIONALS_R0.json').read_text(encoding='utf-8'))
fc = d['fixed_core']; old = fc['items'][0]
assert hashlib.sha256((R / ORIG).read_bytes()).hexdigest() == old['sha256']
fc['policy'] = '2005 ORIGINAL PROTECTED: the 2005 text is kept unchanged and fingerprinted. The reading text of Parts I-II was copy-edited in 2026 at the author\'s direction; every change is logged.'
fc['items'][0] = {'file': ORIG, 'written': old['written'], 'fixed_on': old['fixed_on'], 'sha256': old['sha256'], 'verified': old['verified'], 'role': '2005 original, never changed'}
fc['items'].insert(1, {'file': CORE, 'role': 'reading text, edition 15 copy-edit at the author\'s direction', 'derived_from': ORIG,
                       'changes': 'manuscript/CHANGES_2026_COPYEDIT.md', 'sha256': hashlib.sha256((R / CORE).read_bytes()).hexdigest()})
(R / 'GODSPAWN_RELATIONALS_R0.json').write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding='utf-8')

# 11. Change log.
out = ['# Godspawn edition 15: copy-edit log (29 December 2026)', '',
       'Directed by the author. Parts I and II: spelling, doubled words, punctuation and consistency, and "very"/"just" trimmed in narration only.',
       'The 2005 text is unchanged in `manuscript/PARTS_I_II__2005_ORIGINAL.md`. Diff the two files to see every word that changed.', '',
       '| File | Kind | Before | After | Times |', '|---|---|---|---|---|']
for f, k, b, a, n in log:
    clip = lambda s: s.replace('|', '\\|').replace('\n', ' ')[:90]
    out.append(f'| {f} | {k} | {clip(b)} | {clip(a)} | {n} |')
(R / 'manuscript/CHANGES_2026_COPYEDIT.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
print(len(log), 'log rows; very', cv, 'just', cj)
