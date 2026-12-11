#!/usr/bin/env python3
"""Measure the two fronts at the traces' grain (TM-10, custody §9.8).

Reads the Borrowings tables of EAST-TRACE (the eight eastern letters) and
PAUL-TRACE (the thirteen Pauline letters, Galatians read against Revelation
there from GALATIANS-GENERATION, CR 5.19fi). For each graded
row (verbatim, close, figure; rows graded *reading* are left out) it reads
the Revelation column and asks where the row goes in the book:

  SEVEN  the seven church letters, Rev 2:1-3:22
  CLOSE  the book's close, Rev 22:6-21
  REST   everything else

A row "touches" a region if any Revelation reference in it falls there.
Citations are also counted one by one (a range counts once).

Tests:
  - Fisher's exact test, east against Paul, on rows touching the seven.
  - A letter-level permutation test: the front labels are shuffled across
    the twenty letters (all C(20,8) splits), so that rows from one letter
    are not treated as independent.

Galatians is counted from its section in PAUL-TRACE, read against Revelation;
GALATIANS-TRACE (against all the writings) is not used.

Usage: python3 front_share.py [--with-hebrews | --without-hebrews]
"""
import re, sys, itertools, math
from pathlib import Path
from collections import Counter, defaultdict

HERE = Path(__file__).resolve().parent
EAST = HERE.parent / 'east' / 'EAST-TRACE.md'
PAUL = HERE / 'PAUL-TRACE.md'
EAST_LETTERS = ['Jude', '2 John', '3 John', 'James', '1 Peter', '2 Peter', '1 John', 'Hebrews']
PAUL_LETTERS = ['1 Corinthians', '2 Corinthians', 'Ephesians', 'Philippians', 'Colossians',
                'Galatians', '1 Thessalonians', '2 Thessalonians', 'Romans', 'Philemon', 'Titus',
                '1 Timothy', '2 Timothy']
GRADED = {'verbatim', 'close', 'figure'}

def sections(path, names):
    text = path.read_text()
    out = {}
    for n in names:
        m = re.search(r'^## ' + re.escape(n) + r'\n', text, re.M)
        if not m:
            raise SystemExit('missing section ' + n + ' in ' + path.name)
        rest = text[m.end():]
        nxt = re.search(r'^## ', rest, re.M)
        body = rest[:nxt.start()] if nxt else rest
        b = body.split('### Borrowings', 1)
        if len(b) < 2:
            raise SystemExit('no Borrowings in ' + n)
        out[n] = b[1].split('### What', 1)[0]
    return out

def strip_parens(s):
    out, depth = [], 0
    for ch in s:
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth = max(0, depth - 1)
        elif depth == 0:
            out.append(ch)
    return ''.join(out)

ITEM = re.compile(r'(\d+):(\d+)(?:–(\d+)(?::(\d+))?)?|(?<![:\d])(\d+)(?:–(\d+))?(?![:\d])')

def citations(col):
    """Return a list of citations, each a list of (chapter, verse) endpoints."""
    s = strip_parens(col)
    cites, chap = [], None
    for part in re.split(r';', s):
        chap_local = None
        for m in ITEM.finditer(part):
            if m.group(1):
                c, v = int(m.group(1)), int(m.group(2))
                chap_local = c
                if m.group(4):          # c:v–c2:v2
                    c2, v2 = int(m.group(3)), int(m.group(4))
                    cites.append([(c, v), (c2, v2)]); chap_local = c2
                elif m.group(3):        # c:v–v2
                    cites.append([(c, v), (c, int(m.group(3)))])
                else:
                    cites.append([(c, v)])
            elif chap_local is not None:  # bare verse after a chapter in the same item list
                v = int(m.group(5)); v2 = int(m.group(6)) if m.group(6) else v
                cites.append([(chap_local, v), (chap_local, v2)])
    return cites

def region(c, v):
    if c in (2, 3):
        return 'SEVEN'
    if c == 22 and v >= 6:
        return 'CLOSE'
    return 'REST'

def cite_regions(cite):
    (c1, v1) = cite[0]; (c2, v2) = cite[-1]
    regs = set()
    for c in range(c1, c2 + 1):
        lo = v1 if c == c1 else 1
        hi = v2 if c == c2 else 99
        if c == 22:
            if lo < 6: regs.add('REST')
            if hi >= 6: regs.add('CLOSE')
        else:
            regs.add(region(c, lo))
    return regs

def rows(table):
    for line in table.split('\n'):
        cells = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(cells) < 6 or cells[0] in ('Verse', '---') or set(cells[0]) <= set('-'):
            continue
        yield cells[0], cells[1], cells[3]

def letter_stats(table):
    st = Counter(); chaps = Counter(); unparsed = 0
    for verse, rev, grade in rows(table):
        g = grade.strip('*').strip()
        if g not in GRADED:
            continue
        cs = citations(rev)
        if not cs:
            unparsed += 1
            continue
        regs = set().union(*(cite_regions(c) for c in cs))
        st['rows'] += 1
        st['grade_' + g] += 1
        for r in ('SEVEN', 'CLOSE', 'REST'):
            if r in regs:
                st['touch_' + r] += 1
        if regs == {'SEVEN'}:
            st['only_SEVEN'] += 1
        for c in cs:
            st['cites'] += 1
            for r in cite_regions(c):
                st['cite_' + r] += 1
            for ch in range(c[0][0], c[-1][0] + 1):
                chaps[ch] += 1
    st['unparsed'] = unparsed
    return st, chaps

def fisher_two_sided(a, b, c, d):
    """2x2 table [[a,b],[c,d]]; two-sided p by summing tables no more probable."""
    n = a + b + c + d; r1 = a + b; c1 = a + c
    def p(x):
        return math.comb(r1, x) * math.comb(n - r1, c1 - x) / math.comb(n, c1)
    p0 = p(a)
    lo, hi = max(0, c1 - (n - r1)), min(r1, c1)
    return sum(p(x) for x in range(lo, hi + 1) if p(x) <= p0 * (1 + 1e-9))

def main():
    drop_heb = '--without-hebrews' in sys.argv
    east_names = [n for n in EAST_LETTERS if not (drop_heb and n == 'Hebrews')]
    E = sections(EAST, east_names); P = sections(PAUL, PAUL_LETTERS)
    per = {}
    chap_front = {'east': Counter(), 'paul': Counter()}
    for front, secs in (('east', E), ('paul', P)):
        for n, t in secs.items():
            st, ch = letter_stats(t)
            per[n] = (front, st)
            chap_front[front].update(ch)
    print('letter\tfront\trows\ttouch_SEVEN\tshare\ttouch_CLOSE\tonly_SEVEN\tcites\tcite_SEVEN\tunparsed')
    tot = {'east': Counter(), 'paul': Counter()}
    for n, (f, st) in per.items():
        tot[f].update(st)
        sh = st['touch_SEVEN'] / st['rows'] if st['rows'] else float('nan')
        print(f"{n}\t{f}\t{st['rows']}\t{st['touch_SEVEN']}\t{sh:.3f}\t{st['touch_CLOSE']}\t{st['only_SEVEN']}\t{st['cites']}\t{st['cite_SEVEN']}\t{st['unparsed']}")
    print()
    for f in ('east', 'paul'):
        t = tot[f]
        print(f"{f}: rows {t['rows']} (verbatim {t['grade_verbatim']}, close {t['grade_close']}, figure {t['grade_figure']}); "
              f"touch the seven {t['touch_SEVEN']} = {t['touch_SEVEN']/t['rows']:.3f}; "
              f"seven only {t['only_SEVEN']} = {t['only_SEVEN']/t['rows']:.3f}; "
              f"touch the close {t['touch_CLOSE']} = {t['touch_CLOSE']/t['rows']:.3f}; "
              f"citations {t['cites']}, to the seven {t['cite_SEVEN']} = {t['cite_SEVEN']/t['cites']:.3f}; "
              f"unparsed graded rows {t['unparsed']}")
    a, b = tot['east']['touch_SEVEN'], tot['east']['rows'] - tot['east']['touch_SEVEN']
    c, d = tot['paul']['touch_SEVEN'], tot['paul']['rows'] - tot['paul']['touch_SEVEN']
    print(f"Fisher, rows touching the seven, east vs Paul: p = {fisher_two_sided(a, b, c, d):.4f}")
    a2, b2 = tot['east']['only_SEVEN'], tot['east']['rows'] - tot['east']['only_SEVEN']
    c2, d2 = tot['paul']['only_SEVEN'], tot['paul']['rows'] - tot['paul']['only_SEVEN']
    print(f"Fisher, rows to the seven only, east vs Paul: p = {fisher_two_sided(a2, b2, c2, d2):.4f}")
    # letter-level permutation: pooled share difference, all splits of the letters
    names = list(per); k = sum(1 for n in names if per[n][0] == 'east')
    rows_ = {n: per[n][1]['rows'] for n in names}; sev = {n: per[n][1]['touch_SEVEN'] for n in names}
    def diff(east_set):
        er = sum(rows_[n] for n in east_set); es = sum(sev[n] for n in east_set)
        pr = sum(rows_[n] for n in names if n not in east_set); ps = sum(sev[n] for n in names if n not in east_set)
        return es / er - ps / pr
    obs = diff({n for n in names if per[n][0] == 'east'})
    ge = tot_ = 0
    for comb in itertools.combinations(names, k):
        d_ = diff(set(comb)); tot_ += 1
        if abs(d_) >= abs(obs) - 1e-12: ge += 1
    print(f"Letter-level permutation ({tot_} splits of {len(names)} letters, {k} east): observed east-minus-Paul share {obs:+.3f}, two-sided p = {ge/tot_:.4f}")
    # spread over the book
    rev = Path('/home/claude/repos/alexanarch/data/corpora/gnt-nestle1904/text/Rev.txt')
    if rev.exists():
        vc = Counter(int(l.split('\t')[0].split()[1].split(':')[0]) for l in rev.read_text().splitlines() if l.startswith('Rev '))
        V = sum(vc.values())
        print(f"Revelation's own share in chapters 2-3: {(vc[2]+vc[3])}/{V} = {(vc[2]+vc[3])/V:.3f}")
        for f in ('east', 'paul'):
            cf = chap_front[f]; T = sum(cf.values())
            # index of dispersion against Revelation's verse distribution
            chi = sum((cf[ch] - T * vc[ch] / V) ** 2 / (T * vc[ch] / V) for ch in vc)
            print(f"{f}: chapter citations {T}; chapters reached {sum(1 for ch in vc if cf[ch])}/22; "
                  f"chi-square against Revelation's own verse distribution {chi:.1f} on 21 df; "
                  f"chapters 2-3 {cf[2]+cf[3]} ({(cf[2]+cf[3])/T:.3f})")

if __name__ == '__main__':
    main()
