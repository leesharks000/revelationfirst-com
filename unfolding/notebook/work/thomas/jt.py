#!/usr/bin/env python3
"""John against Thomas: the reversal test, run on the design sealed in DESIGN-JT.sealed.md (sha256 30681721…). Rows and keys as sealed;
the check is that the words stand in both seats. Coptic = Coptic SCRIPTORIUM NHC II,2 as seated in alexanarch EA-CORPORA-01/15; Greek
fragments as seated (nh-greek-witnesses); John and Revelation = Nestle 1904 as seated. Output: jt.json.
    python3 jt.py"""
import re, json, hashlib, pathlib, unicodedata as U
H = pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((H / "DESIGN-JT.sealed.md").read_bytes()).hexdigest().startswith("30681721fb675d98")
C = '/home/claude/repos/alexanarch/data/corpora/'
G2C = dict(zip('αβγδεζηθικλμνξοπρστυφχψω', 'ⲁⲃⲅⲇⲉⲍⲏⲑⲓⲕⲗⲙⲛⲝⲟⲡⲣⲥⲧⲩⲫⲭⲯⲱ'))
def cn(s):
    s = U.normalize('NFD', s); return ''.join(c for c in s if not U.combining(c) and c not in '⳿·[]()<>{}.,:;')
def gn(t):
    t = U.normalize('NFD', t); return ' '.join(''.join(c for c in t if not U.combining(c)).lower().replace('ς', 'σ').replace('’', ' ').split())
TH = [cn(l.split('\t', 1)[1]) for l in open(C + 'coptic-gnostic/text/thomas-gospel-cop.txt', encoding='utf-8') if '\t' in l]
GK = gn(re.sub(r'[\[\]\(\){}]', '', ' '.join(l.split('\t', 1)[1] for l in open(C + 'nh-greek-witnesses/text/gospel-of-thomas-greek.txt', encoding='utf-8') if '\t' in l)))
GKf = re.sub(r'[^α-ω]', '', GK)
def verses(book):
    d = {}
    for l in open(C + f'gnt-nestle1904/text/{book}.txt', encoding='utf-8'):
        if '\t' in l: r, t = l.rstrip('\n').split('\t', 1); d[r.split(' ', 1)[1]] = re.sub(r'[^α-ω ]', '', gn(t))
    return d
JO, RE = verses('John'), verses('Rev')
def k2c(k):
    if k.startswith('g:'): return ''.join(G2C[c] for c in k[2:])
    return k.replace(' ', '')
def th_find(keys, w=4):
    ks = [[k2c(a) for a in k.split('|')] for k in keys]; out = []
    for i in range(len(TH)):
        flat = ''.join(TH[max(0, i - w):i + w + 1]).replace(' ', '')
        if all(any(v in flat for v in alt) for alt in ks): out.append(i + 1)
    return out
def jv(refs, keys, D=JO):
    t = ' '.join(D[r] for r in refs if r in D); missing = [r for r in refs if r not in D]
    return [k for k in keys if not re.search(k, t)], missing
def span(a, b):  # "6:53-56" -> refs
    c, v = a.split(':'); return [f"{c}:{x}" for x in range(int(v), int(b) + 1)]
ROWS = [
 ("J1", "R", ['ⲉⲑⲏⲡ', 'g:διδυμ'], None, ['18:20', '20:24'], ['κρυπτ', 'διδυμ']),
 ("J2", "K", ['g:ερμηνει', 'ϫⲓϯⲡⲉ'], None, ['8:51', '8:52'], ['γευσ', 'θανατ', 'λογον']),
 ("J3", "R", ['g:διδυμ', 'ϫⲓϯⲡⲉ|ⲙⲟⲩ'], None, ['11:16'], ['διδυμ', 'αποθαν']),
 ("J4", "R", ['ⲡⲉⲕϩⲟ', 'ⲟⲩⲱⲛϩ|ϭⲟⲗⲡ'], ['οψεωσ', 'φανερ'], ['20:29'], ['εωρακ', 'μακαριοι', 'ιδοντ']),
 ("J5", "R", ['ⲧⲁⲧⲁⲡⲣⲟ', 'ⲥⲁϩ'], None, ['20:28'], ['κυριοσ μου', 'θεοσ μου']),
 ("J6", "R", ['ϭⲓϫ', 'ϭⲙϭⲱⲙ'], None, ['20:25', '20:27'], ['χειρ', 'πλευρ']),
 ("J7", "R", ['g:τοπ', 'ϣⲓⲛⲉ'], None, ['14:2', '14:3', '14:4', '14:5'], ['τοπον', 'θωμασ', 'οδον']),
 ("J8", "K", None, ['εστην', 'μεσω', 'σαρκι', 'ωφθην'], ['20:19', '20:26', '1:14'], ['εστη εισ το μεσον', 'σαρξ εγενετο']),
 ("J9", "R", ['g:σαρξ', 'g:πνευμ', 'ⲙⲛⲧⲣⲙⲙⲁⲟ', 'ⲙⲛⲧϩⲏⲕⲉ'], None, ['1:14'], ['σαρξ', 'εσκηνωσεν', 'δοξ']),
 ("J10", "R", ['g:σαρξ', 'g:ψυχ', 'ⲟⲩⲟⲓ'], None, span('6:53', 56), ['σαρκα', 'φαγ']),
 ("J11", "K", ['ϣⲓⲛⲉ', 'ϩⲉⲉⲣⲟⲉⲓ|ϭⲛⲧ'], None, ['7:34', '13:33'], ['ζητησετε', 'ευρησετε']),
 ("J12", "K", ['ⲁⲛⲟⲕⲡⲉⲡⲟⲩⲟⲉⲓⲛ'], None, ['8:12'], ['εγω ειμι το φωσ']),
 ("J13", "K", ['g:πηγ', 'ⲥⲱ'], None, ['4:14', '7:37'], ['πηγη', 'πινετω']),
 ("J14", "K", ['ⲛⲧⲕⲛⲓⲙ'], None, ['8:25'], ['συ τισ ει']),
 ("J15", "K", ['ⲡⲉⲧⲟⲛϩ', 'ⲛⲁⲩ'], None, ['14:19'], ['θεωρει', 'ζω']),
 ("J16", "R", ['g:προφητ', 'ⲙⲟⲟⲩⲧ'], None, ['8:52', '8:53'], ['προφηται', 'απεθαν']),
 ("J17", "R", ['ⲙⲁⲉⲓⲛ', 'g:αναπαυσ', 'ⲕⲓⲙ'], None, ['20:30', '20:31'], ['σημεια', 'πιστευ']),
 ("J18", "R", ['ϩⲓⲉⲓⲃ', 'g:σαμαρ'], None, ['1:29', '1:36', '4:9'], ['αμνοσ του θεου', 'σαμαριτ']),
 ("J19", "R", ['ϣⲟⲣϣⲣ', 'ⲏⲉⲓ', 'ⲕⲟⲧϥ|ⲕⲱⲧ'], None, ['2:19', '2:20', '2:21'], ['λυσατε', 'ναον', 'εγερ', 'σωματοσ']),
]
CTRL = [
 ("C1 Nicodemus 3:4 ~ Th 4", ['ϩⲗⲗⲟ', 'ⲥⲁϣϥ'], ['3:4'], ['γερων', 'γεννηθηναι']),
 ("C2 Nicodemus 3:9 ~ none", None, None, None),
 ("C3 Samaritan 4:11 ~ Th 74", ['ϣⲱⲧⲉ', 'ϩⲁϩ'], ['4:11'], ['φρεαρ', 'βαθυ']),
 ("C4 Martha 11:24 ~ Th 51", ['g:αναπαυσ', 'ⲙⲟⲟⲩⲧ', 'ⲃⲣⲣⲉ'], ['11:24'], ['αναστασ', 'εσχατη']),
 ("C5 Philip 14:8 ~ Th 15", ['ⲧⲥϩⲓⲙⲉ', 'ⲡⲉⲧⲛⲉⲓⲱⲧ'], ['14:8'], ['δειξον', 'πατερα']),
 ("C6 Peter 13:8 ~ none", None, None, None),
 ("C7 Peter 13:37 ~ none", None, None, None),
]
out = {"design_sha256": hashlib.sha256((H / "DESIGN-JT.sealed.md").read_bytes()).hexdigest(), "rows": [], "controls": []}
for rid, ty, ck, gk, refs, jk in ROWS:
    loci = th_find(ck) if ck else []
    g_ok = all(k in GKf for k in gk) if gk else None
    th_ok = bool(loci) or bool(g_ok)
    jmiss, rmiss = jv(refs, jk)
    out["rows"].append({"row": rid, "type": ty, "thomas_lines": loci[:6], "greek": g_ok, "thomas_holds": th_ok, "john_missing_keys": jmiss, "john_refs_missing": rmiss, "holds": th_ok and not jmiss and not rmiss})
for name, ck, refs, jk in CTRL:
    if ck is None: out["controls"].append({"speech": name, "pairs": False, "note": "no counterpart named"}); continue
    loci = th_find(ck); jmiss, _ = jv(refs, jk)
    out["controls"].append({"speech": name, "thomas_lines": loci[:6], "john_missing_keys": jmiss, "pairs": bool(loci) and not jmiss})
# D3: the composite at John 20:19-29
J20 = ' '.join(JO[f"20:{v}"] for v in range(19, 30)); REV = ' '.join(RE.values())
d3 = {"john_20_19_29_has": {k: bool(re.search(k, J20)) for k in ['εστη εισ το μεσον', 'ο κυριοσ μου και ο θεοσ μου', 'μη γινου απιστοσ αλλα πιστοσ']},
      "rev_has": {"5:6 εν μεσω ... εστηκ": bool(re.search('εν μεσω', RE['5:6']) and re.search('εστηκ', RE['5:6'])),
                  "4:11 ο κυριοσ και ο θεοσ ημων": 'ο κυριοσ και ο θεοσ ημων' in RE['4:11'], "2:10 γινου πιστοσ": 'γινου πιστοσ' in RE['2:10']},
      "rev_lacks": {"διδυμ": 'διδυμ' not in REV, "χειρ with πλευρ": 'πλευρ' not in REV, "μη ιδοντεσ": 'μη ιδοντεσ' not in REV}}
out["D3"] = d3
n = sum(r["holds"] for r in out["rows"]); c = sum(x["pairs"] for x in out["controls"])
thomas_speech = {r["row"]: r["holds"] for r in out["rows"] if r["row"] in ("J3", "J7", "J5", "J6")}
out["summary"] = {"D1_rows_holding": n, "D1_sealed": ">=14 of 19", "D1": n >= 14,
                  "D3": all(d3["john_20_19_29_has"].values()) and all(d3["rev_has"].values()) and all(d3["rev_lacks"].values()),
                  "D4_thomas_speeches": {"11:16 (J3)": thomas_speech["J3"], "14:5 (J7)": thomas_speech["J7"], "20:25/28 (J5 or J6)": thomas_speech["J5"] or thomas_speech["J6"]},
                  "D4_controls_pairing": c, "D4_sealed": "<=2 of 7", "D4_control": c <= 2}
(H / "jt.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for r in out["rows"]: print(r["row"], r["type"], "HOLD" if r["holds"] else "miss", r["thomas_lines"][:3], r["greek"], r["john_missing_keys"], r["john_refs_missing"])
for x in out["controls"]: print(x["speech"], x["pairs"], x.get("thomas_lines"), x.get("john_missing_keys"))
print(json.dumps(d3, ensure_ascii=False)); print(json.dumps(out["summary"], ensure_ascii=False))
