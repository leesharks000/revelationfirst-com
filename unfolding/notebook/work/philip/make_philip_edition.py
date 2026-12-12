#!/usr/bin/env python3
"""Assemble THE-EPISTLE-OF-PHILIP-v0.1.md, the combined critical edition, from the working files (custody 5.19gu):
body/EDITION-INTRO.md (Part 1); PHILIP-GREEK-v0.1.md §0–§3.2 and §4 (Part 2), its letter (Part 4); PHILIP-FRAME-v0.1.md §1–§5
(Part 3); PHILIP-ENGLISH-ANTIOCH-v0.1.md §0–§3 (Part 5); body/EDITION-INSTRUMENTS.md (Part 6); the versions of each.
Run make_philip_greek.py first. The phrase "Letter of Philip" is given as "Epistle of Philip" throughout (Lee Sharks, 2026-12-12 04:03).
Usage: make_philip_edition.py"""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent
OUT = H / 'THE-EPISTLE-OF-PHILIP-v0.1.md'
def cut(text, start, end=None):
    a = text.index(start); b = text.index(end, a) if end else len(text)
    return text[a:b].rstrip()
def main():
    G = (H / 'PHILIP-GREEK-v0.1.md').read_text(encoding='utf-8')
    Fr = (H / 'PHILIP-FRAME-v0.1.md').read_text(encoding='utf-8')
    A = (H / 'PHILIP-ENGLISH-ANTIOCH-v0.1.md').read_text(encoding='utf-8')
    parts = [(H / 'body' / 'EDITION-INTRO.md').read_text(encoding='utf-8').rstrip(),
             '# Part 2. The edition: its layers, sources, rules and audits, and the body read as a letter',
             cut(G, '## 0. What is reconstructed', '## 5. The letter'),
             '# Part 3. The frame and its reasoning',
             '*From PHILIP-FRAME (working file v0.2). Every word of the frame is reconstructed, and stands in ⟦ ⟧ in Part 4.*',
             cut(Fr, '## 1. Where Philip fits', '## 6. Next'),
             '# Part 4. The Epistle: the Coptic, the Greek, a facing English, and the reasoning for each unit',
             '*The marks are those of Part 2, §0.1 and the sigla of §3: **bold**, the Coptic\'s own Greek words; plain, read off the Coptic; ᴿ, chosen by rule R; ᴱ, a join by rule E; [ ], received restorations; ⟦ ⟧, fills and the frame. Each unit\'s notes give the reasoning for each choice and fill; its count of words by layer is in the Appendix.*',
             cut(G, '### The prescript (frame §4.1)', '## Versions'),
             '# Part 5. The Epistle in the voice of Antioch',
             '*From PHILIP-ENGLISH-ANTIOCH (working file v0.2): a second English, translated from the Greek of Part 4, with the same marks.*',
             cut(A, '## 0. What this is', '## Versions'),
             (H / 'body' / 'EDITION-INSTRUMENTS.md').read_text(encoding='utf-8').rstrip(),
             'APPENDIX',
             '# Versions',
             '- The edition v0.1, 12 December 2026: assembled from the Greek v0.3.1, the frame v0.2 and the English in the voice of Antioch v0.2, with Part 1 and Part 6 written for it.',
             '- The edition v0.2, 12 December 2026: after DeepSeek\'s and ChatGPT\'s reports on v0.1 (Part 2, §3.2). The Greek is now v0.3.2: rule E is restated as composition, its joins are audited (E-AUDIT-01), and unit 73 is read as an attribution. Part 6 is revised with PHIL-REL-01c and E-AUDIT-01 and the narrowed Catholic–Pauline wording. The per-unit layer counts move from Part 4 to the Appendix. Part 1 says that the letter\'s features stand in the Coptic without the joins.',
             '## The Greek', cut(G, '## Versions').replace('## Versions', '').strip(),
             '## The English in the voice of Antioch', cut(A, '## Versions').replace('## Versions', '').strip()]
    # the per-unit layer counts move to the Appendix (DeepSeek's report on v0.1)
    rows = []; cur = None; body = []
    for ln in '\n\n'.join(parts).split('\n'):
        mm = re.match(r'### (\d+) · ', ln)
        if mm: cur = mm.group(1)
        mc = re.match(r'\*Layers, in words: witnessed (\d+) · read (\d+) · rule R (\d+) · rule E (\d+) · received (\d+) · filled (\d+)\.\*$', ln)
        if mc and cur: rows.append((cur,) + mc.groups()); continue
        body.append(ln)
    s = '\n'.join(body)
    s = re.sub(r'\n{3,}', '\n\n', s)
    tab = ['# Appendix. The layers by unit', '',
           '*The count of the Greek words of each unit by layer (Part 2, §0.1). The marks in Part 4 show the same layers word by word.*', '',
           '| Unit | witnessed | read | rule R | rule E | received | filled |', '|---|---|---|---|---|---|---|']
    tab += ['| ' + ' | '.join(r) + ' |' for r in rows]
    tot = [sum(int(r[i]) for r in rows) for i in range(1, 7)]
    tab += ['| all units | ' + ' | '.join(map(str, tot)) + ' |']
    s = s.replace('APPENDIX', '\n'.join(tab))
    s = s.rstrip() + '\n'
    s = s.replace('Letter of Philip', 'Epistle of Philip')
    s = s.replace('Each unit closes on a count of its Greek words by layer. The totals are in §4.', 'In this edition the count of each unit\'s Greek words by layer is in the Appendix; the totals are in §4.')
    assert len(rows) == 97, len(rows)
    OUT.write_text(s, encoding='utf-8')
    print(OUT.name, len(s), 'chars', s.count('\n'), 'lines')
if __name__ == '__main__':
    main()
