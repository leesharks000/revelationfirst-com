"""The four layers of the Greek (PHILIP-GREEK v0.2, §0.1): witnessed (bold),
read (plain), chosen by rule R (marked ᴿ), joined by rule E (marked ᴱ in the source,
v0.3), authored ([ ] received, ⟦ ⟧ filled).

witnessed: a Greek word whose letters the unit's Coptic carries, read as Greek
letters (a loanword, or a particle the Coptic uses as Greek). Words of five
letters or fewer must stand whole inside a Coptic word; short particles must be
a whole Coptic word. EXCLUDE lists the words set aside after checking by eye.
rule R: a word of one of the choices in HEAD §3.1, marked only where the unit's
Coptic carries the Coptic word it renders (RULE_R: Greek pattern, Coptic stem).
"""
import re, unicodedata

C2G = dict(zip("ⲁⲃⲅⲇⲉⲍⲏⲑⲓⲕⲗⲙⲛⲝⲟⲡⲣⲥⲧⲩⲫⲭⲯⲱ", "αβγδεζηθικλμνξοπρστυφχψω"))
PART = {"δε", "γαρ", "αλλα", "μεν", "ουδε", "μητι", "μηποτε", "μη", "καν", "πωσ", "η", "ετι",
        "γε", "τοτε", "ωστε", "ομωσ", "ουτε", "οταν", "κατα", "παρα", "χωρισ", "επειδη", "εαν", "ειτε"}
# set aside: native Coptic words that only look Greek, and Greek words chosen for a native
# Coptic word that share letters with a loan in the same unit (checked by eye, v0.2)
EXCLUDE = {"τουσ", "ταυτα", "αυτα", "υδωρ", "ειπεν", "ουσα", "νοει", "προσ", "ποτε", "ονομα", "αυτω",
           "ειμι", "ειναι", "εισι", "εστι", "ημιν", "τοισ", "τουτο", "τουτω", "υιοσ", "υιον", "υιου", "αναστηναι"}
# v0.3.1: κρατ- sets aside only the noun κράτος (κράτος, κράτους); κρατοῦσιν is the verb (found by PHIL-REL-01)
RULE_R = [
    (r"(ηγορασ|αγορασ|αγοραζ)\w*", "ⲧⲟⲟⲩ"), (r"ιματι\w*", "ϩⲃⲥⲱ"), (r"αμν(οσ|ου|ω|ον|οι|ων|ουσ)", "ϩⲓⲉⲓⲃ"),
    (r"ε?λατρευ\w*", "ϣⲙϣⲉ"), (r"μοσχ\w*", "ⲙⲁⲥⲉ"), (r"ε?ποιμα[ιν]\w*", "ⲙⲟⲟⲛ"),
    (r"οφ(ισ|εωσ|ει|ιν|εισ|εων)", "ϩⲟϥ"), (r"πρωτ\w*", "ϣⲟⲣⲡ"), (r"εσχατ\w*", "ϩⲁⲉ"), (r"μεσω", "ⲙⲏⲧⲉ"),
    (r"ε?μετρ(ε|η|ει|ου|ω)\w*", "ϣⲓ"), (r"ε?σαλευ\w*", "ⲕⲓⲙ"), (r"(ε?σφαξ|σφαζ|εσφαγ|σφαγ)\w*", "ϣⲱⲱⲧ|ϣⲁⲁⲧ"),
    (r"(συντριβ|συντριψ|συνετριβ|συντετριμ)\w*", "ⲟⲩⲱϭⲡ|ⲟⲩⲟϭⲡ"), (r"κεραμικ\w*", "ⲃⲗϫⲉ"), (r"υαλιν\w*", "ⲃⲁϭⲏⲉⲓⲛ"),
    (r"(κεκοπια|εκοπια|κοπια)\w*|κοπ(οσ|ου|ω|ον|οι|ων|ουσ)", "ϩⲓⲥⲉ"),
    (r"(μενει|μενουσι|μενουσιν|μενω|μενε|μενειν|μεινατε|μεινη|εμεινε|εμειναν|εμεινεν|μενων|μενοντ\w*|μεινασ|μενουσα|μενον)", "ϭⲱ"),
    (r"υπομον\w*", "ⲙⲟⲩⲛ"), (r"ε?κρατ(?!ιστ|οσ$|ουσ$)\w*", "ⲙⲁϩⲧ"), (r"(αναγενν|ανεγενν|αναγεγενν)\w*", "ⲕⲉⲥⲟⲡ"),
    (r"ε?κλει(σ|ω|ε|ει|ομ|ετ)\w*|κεκλεισ\w*", "ϣⲧⲁⲙ|ϣⲧⲙ"), (r"θυρ(α|αν|ασ|αι|ων|αισ)", "ⲣⲟ"),
    (r"απωλει\w*", "ⲧⲁⲕⲟ|ⲧⲁⲕⲉ"), (r"εσοπτρ\w*", "ⲉⲓⲁⲗ"),
    (r"(ανοιγ|ανεω|ηνεω|ηνοιγ|ανοιξ|ηνοιξ|ηνοιχ|ανεωχ)\w*", "ⲟⲩⲏⲛ|ⲟⲩⲱⲛ|ⲟⲩⲟⲛ"), (r"(ανορθ|ανωρθ)\w*", "ⲉⲣⲁⲧ"),
    (r"ανηρ|ανδρ(οσ|ι|α|εσ|ων|ασι|ασιν|ασ)", "ϩⲁⲓ|ϩⲁⲉⲓ"), (r"(αποκαλυπτ|αποκαλυφ|απεκαλυφ|αποκαλυψ)\w*", "ϭⲱⲗⲡ|ϭⲟⲗⲡ|ϭⲗⲡ|ϭⲁⲗⲡ"),
    (r"σκανδαλ\w*", "ⲥⲗⲟⲟⲧⲉ|ⲥⲗⲁⲁⲧⲉ|ⲥⲗⲟⲧⲉ"), (r"ξυλ\w*", "ϣⲏⲛ"), (r"προσκυν\w*", "ⲟⲩⲱϣⲧ|ⲟⲩⲟϣⲧ"),
    (r"ε?πληρ(?!ωμα|ησ|εισ)\w*|πεπληρ\w*", "ϫⲱⲕ|ϫⲏⲕ|ϫⲉⲕ"), (r"πτωμα\w*", "ⲕⲱⲱⲥ"), (r"αφθαρ\w*", "ⲧⲁⲕⲟ"),
    (r"γεμ(ει|ον|ουσ|ων|ουσα|οντ|ειν)\w*", "ⲙⲟⲩϩ|ⲙⲉϩ"), (r"(εκχε|εξεχ|εκχυ|εξεχυ|εκχυνν)\w*", "ⲡⲱϩⲧ|ⲡⲁϩⲧ|ⲡⲉϩⲧ"),
    (r"(τικτ|ετεκ|τεκουσ|τεκειν|τεκη|τεξ)\w*", "ⲙⲓⲥⲉ|ⲙⲁⲥ"), (r"(ακμαζ|ηκμασ)\w*", "ⲡⲱϩ"),
]


def bare(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower()
    return s.replace("ς", "σ")


def coptic_plain(running):
    t = re.sub(r"\[\d|\]\d", "", running)
    t = re.sub(r"[\\/\[\]<>.\d+=@%C]", "", t)
    return "".join(c for c in unicodedata.normalize("NFD", t) if not unicodedata.combining(c))


def norm(b):
    """Fold the spellings Coptic uses for Greek vowels (ει/η/οι/υι as ι, ω as ο, αι as ε)."""
    for a, z in (("ει", "ι"), ("οι", "ι"), ("υι", "ι"), ("η", "ι"), ("ω", "ο"), ("αι", "ε")):
        b = b.replace(a, z)
    return b


SACRA = (("πνα", "πνευμα"), ("χρσ", "χριστοσ"), ("ιησ", "ιησουσ"))


def coptic_tokens(cop):
    toks = set()
    for tok in cop.split():
        g = "".join(C2G.get(c, "#") for c in tok)
        toks.add(g)
        for ab, full in SACRA:
            if ab in g:
                toks.add(full)
    return toks


def witnessed(word, ctoks):
    b = bare(word)
    if b in EXCLUDE or len(b) < 1:
        return False
    if b in PART:
        return b in ctoks
    if len(b) <= 5:
        return len(b) >= 4 and any(b in t for t in ctoks)
    n, nt = norm(b), {norm(t) for t in ctoks}
    stem = n[: min(7, max(5, len(n) - 3))]
    return any(stem in t for t in nt)


def rule_r(word, cop):
    b = bare(word)
    for pat, stems in RULE_R:
        if re.fullmatch(pat, b):
            return bool(re.search(stems, cop))
    return False


WORD = re.compile(r"[^\W\d_]+(?:’)?")


def mark(g, running):
    """Return (marked Greek, counts by layer)."""
    cop = coptic_plain(running)
    ctoks = coptic_tokens(cop)
    counts = {"witnessed": 0, "read": 0, "R": 0, "E": 0, "received": 0, "filled": 0}
    out, depth_fill, depth_rec, i = [], 0, 0, 0
    parts = re.split(r"(⟦|⟧|\[|\])", g)
    for p in parts:
        if p == "⟦": depth_fill += 1; out.append(p); continue
        if p == "⟧": depth_fill -= 1; out.append(p); continue
        if p == "[": depth_rec += 1; out.append(p); continue
        if p == "]": depth_rec -= 1; out.append(p); continue
        if depth_fill:
            counts["filled"] += len(WORD.findall(p)); out.append(p); continue

        def sub(m):
            w = m.group(0)
            core = w.rstrip("’")
            if core.endswith("ᴱ"):
                counts["received" if depth_rec else "E"] += 1
                return w
            if rule_r(core, cop):
                lay, txt = "R", f"{w}ᴿ"
            elif witnessed(core, ctoks):
                lay, txt = "witnessed", f"**{w}**"
            else:
                lay, txt = "read", w
            counts["received" if depth_rec else lay] += 1
            return txt
        out.append(WORD.sub(sub, p))
    return "".join(out), counts
