"""English hyphenation points for the typesetter (pyphen, en_US patterns), on a
word's alphabetic core: no break within two letters of its start or three of
its end, none in a word that already carries a hyphen or a dash."""
import re, pyphen
_D = pyphen.Pyphen(lang='en_US', left=2, right=3)
def points(word):
    if any(c in word for c in '-–—/') or any(c.isdigit() for c in word): return []
    m = re.search(r"[A-Za-z’']+", word)
    if not m or len(m.group(0)) < 6: return []
    a = m.start()
    return [a + p for p in _D.positions(m.group(0))]
