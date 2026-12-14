"""Break points in a polytonic Greek word, by the syllable rules of printed Greek.

- Two vowels that are not a diphthong divide between them; a diphthong (αι ει οι υι αυ ευ ηυ ου ωυ)
  does not, unless its second vowel carries diaeresis.
- One consonant between vowels goes with the following vowel.
- A cluster of consonants goes with the following vowel if it can begin a Greek word; otherwise the
  division falls after its first consonant (double consonants divide: λ-λ, σ-σ).
- No break leaves fewer than two letters on the line or fewer than three on the next; words of fewer
  than six letters, and tokens holding brackets, digits or Latin letters, are not divided.
Returns character offsets in the token at which it may be divided.
"""
import unicodedata as U

VOW = set('αεηιουω')
DIPH = {('α', 'ι'), ('ε', 'ι'), ('ο', 'ι'), ('υ', 'ι'), ('α', 'υ'), ('ε', 'υ'), ('η', 'υ'), ('ο', 'υ'), ('ω', 'υ')}
ONSETS = set("""βδ βλ βρ γδ γλ γμ γν γρ δμ δν δρ θλ θμ θν θρ κλ κμ κν κρ κτ μν πλ πν πρ πτ σβ σγ σθ σκ σμ σπ στ σφ σχ
τλ τμ τν τρ φθ φλ φν φρ χθ χλ χμ χν χρ σκλ σκρ σμν σπλ σπρ στρ σφρ σχν πτρ φθρ χθρ""".split())

def base(ch):
    d = U.normalize('NFD', ch.lower())
    b = d[0]
    if b == 'ς': b = 'σ'
    return b, ('̈' in d)

def points(tok):
    if any(c in tok for c in '[]⟦⟧⟨⟩()<>0123456789') or any('a' <= c.lower() <= 'z' for c in tok):
        return []
    # the alphabetic core, with trailing punctuation and leading marks left out
    i = 0
    while i < len(tok) and not U.category(tok[i]).startswith('L'): i += 1
    j = len(tok)
    while j > i and not U.category(tok[j - 1]).startswith('L'): j -= 1
    core = tok[i:j]
    letters = []                      # (offset in tok, base letter, diaeresis)
    for k, ch in enumerate(core):
        if U.category(ch).startswith('L'):
            b, dia = base(ch)
            letters.append((i + k, b, dia))
        elif U.category(ch) == 'Mn' and letters:
            if ch == '̈': letters[-1] = (letters[-1][0], letters[-1][1], True)
        else:
            return []                 # an apostrophe or other mark inside: leave whole
    n = len(letters)
    if n < 6: return []
    isv = [l[1] in VOW for l in letters]
    out = []
    p = 0
    while p < n:
        if not isv[p]: p += 1; continue
        # p is a vowel; find the next vowel
        q = p + 1
        if q < n and isv[q] and (letters[p][1], letters[q][1]) in DIPH and not letters[q][2]:
            p = q; continue           # inside a diphthong
        if q < n and isv[q]:
            cut = q                   # vowel-vowel hiatus
        else:
            r = q
            while r < n and not isv[r]: r += 1
            if r >= n: break          # no vowel follows: end of word
            cl = ''.join(l[1] for l in letters[q:r])
            if len(cl) == 1 or cl in ONSETS: cut = q
            else: cut = q + 1
        if 2 <= cut <= n - 3:
            out.append(letters[cut][0])
        p = cut if cut > p else p + 1
    return sorted(set(out))

if __name__ == '__main__':
    for w in ['Ἀποκάλυψις', 'ἐκκλησίαις', 'ἐμαρτύρησεν', 'Χριστοῦ', 'προφητείας', 'ἀναγινώσκων', 'Ἰωάνῃ,', 'ἀστέρας', 'πρωτότοκος', 'Ἀβραάμ', 'ἐγέννησεν', 'κατοικοῦντας']:
        pts = points(w)
        s = w;
        for k in reversed(pts): s = s[:k] + '-' + s[k:]
        print(w, '->', s)
