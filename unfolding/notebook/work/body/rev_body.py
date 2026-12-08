import re, unicodedata, json, collections
L = [l.rstrip('\n').split('\t') for l in open('/home/claude/repos/alexanarch/data/corpora/gnt-nestle1904/text/Rev.txt') if '\t' in l]
def strip(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c)).replace('ς', 'σ')
P = [('head', r'^κεφαλ'), ('hair', r'^(θριξ|τριχ)'), ('eye', r'^οφθαλμ'), ('ear', r'^(ωτα|ωτι)$'),
     ('mouth', r'^στομα'), ('tongue', r'^γλωσσ'), ('teeth', r'^οδοντ'), ('face', r'^(προσωπ|οψισ|οψει|οψιν)'),
     ('forehead', r'^μετωπ'), ('breast', r'^(μαστ|στηθ)'), ('heart', r'^καρδ'), ('kidneys', r'^νεφρ'),
     ('belly/womb', r'^(κοιλι|γαστρ)'), ('thigh', r'^μηρ'), ('hand', r'^(χειρ|χερσ)'), ('right', r'^δεξι'),
     ('foot', r'^(ποδ(?!ηρ)|πουσ)'), ('robe-to-foot', r'^ποδηρ'), ('body', r'^σωμα'), ('flesh', r'^σαρ[κξ]'),
     ('soul', r'^ψυχ(η|ησ|ην|αι|ων|ασ|αισ)$'), ('image', r'^εικον'), ('blood', r'^αιμα'), ('corpse', r'^πτωμα'),
     ('male', r'^αρσεν'), ('female', r'^θηλ')]
rows = []
for ref, t in L:
    ref = ref.replace('Rev ', '')
    for raw in re.findall(r'\w+', t):
        w = strip(raw)
        if raw in ('οὖς', 'Οὖς'):
            rows.append((ref, 'ear', w))
            continue
        for b, pat in P:
            if re.search(pat, w):
                rows.append((ref, b, w))
json.dump(rows, open('work/body/rev_body.json', 'w'), ensure_ascii=False)
c = collections.Counter(b for _, b, _ in rows)
print(c.most_common())
byb = collections.defaultdict(list)
for ref, b, w in rows:
    byb[b].append(ref)
for b, refs in byb.items():
    print(b, ' '.join(refs))
