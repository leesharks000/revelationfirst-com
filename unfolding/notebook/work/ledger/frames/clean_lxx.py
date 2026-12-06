"""A cleaned working copy of the Swete Septuagint seat for the ledger's instruments. The seat itself is not changed.

The defect (found by LABOR, FIELD-TRANSFORM-01, at Isa 65:15 and 66:7; measured here): 2,293 of 29,277 verses carry
Swete's critical apparatus spliced into the text, and those verses hold 41% of the seat's characters.

Rule. Swete's text is printed accented; the apparatus is unaccented, with sigla (A, B, Q, ℵ as 'U+05D0'), brackets,
bars, verse numbers and Latin abbreviations. A run of tokens is removed when it begins at an apparatus marker and
continues over tokens that carry no Greek accent or breathing; it ends at the first accented Greek token. Stray single
sigla between text words are removed. Writes lxx-clean.json: seat name -> [[ref, text]], and a report."""
import glob, re, json, unicodedata, pathlib, collections
SEAT = pathlib.Path('/home/claude/repos/alexanarch/data/corpora/lxx-swete/text')
HERE = pathlib.Path(__file__).resolve().parent
LATIN = set('om pr sub vid improb postea revoc mox rurs extinx hab superscr adnot rescr inst non et salt vel sic repos iam mg postea restit cf ita'.split())
ACC = {'\u0301', '\u0300', '\u0342', '\u0313', '\u0314'}          # acute, grave, circumflex, smooth and rough breathing
def accented(t):
    """an accented Greek word, allowing Swete's in-text supplement brackets inside a word (πετόμεν[α])"""
    core = t.strip('[]')
    if re.search(r'[|()?*]|U\+', core) or re.search(r'\w\]|\[\w', core) and not re.search(r'[\u0370-\u03ff\u1f00-\u1fff]\[|\][\u0370-\u03ff\u1f00-\u1fff]', core): return False
    return any(c in ACC for c in unicodedata.normalize('NFD', t)) and bool(re.search(r'[\u0370-\u03ff\u1f00-\u1fff]', t))
def marker(t):
    if accented(t): return False
    return bool(re.search(r'U\+|[\]\|\*⁰¹²³ᵃᵇᶜᵐᵍ?]|\d|^[A-Za-z]+$', t)) or t.strip('.,;·()') in LATIN
def clean(text):
    toks = text.split(); out = []; i = 0; removed = 0
    while i < len(toks):
        t = toks[i]
        if marker(t) and not accented(t):
            j = i
            while j < len(toks) and not accented(toks[j]): j += 1
            removed += j - i; i = j; continue
        out.append(t); i += 1
    return ' '.join(out), removed
if __name__ == '__main__':
    OUT = {}; rep = collections.Counter(); touched = collections.Counter()
    for f in sorted(SEAT.glob('*.txt')):
        name = f.stem.split('-', 1)[1]; L = []
        for line in open(f, encoding='utf-8'):
            if '\t' not in line: continue
            ref, t = line.rstrip('\n').split('\t', 1)
            c, n = clean(t); c = re.sub(r'[\[\]]', '', c); L.append([ref.split(' ')[-1], c])
            rep['verses'] += 1; rep['tokens_removed'] += n
            if n: rep['verses_touched'] += 1; touched[name] += 1
            if re.search(r'U\+05D0|\bQmg\b|\||\b(om|pr|vid)\b|[ᵃᵇᵐᵍ⁰]', c): rep['residual_marker_verses'] += 1
        OUT[name] = L
    json.dump(OUT, open(HERE / 'lxx-clean.json', 'w'), ensure_ascii=False)
    print(dict(rep)); print(touched.most_common(6))
    for b, r in (('Ἠσαΐας', '66:7'), ('Ἠσαΐας', '65:15'), ('Ψαλμοί', '86:5'), ('Γένεσις', '1:1')):
        print(b, r, next(t for x, t in OUT[b] if x == r))
