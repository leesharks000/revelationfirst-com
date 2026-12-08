# Curation of the automatic Thomas hits, each exclusion read in context (see BODY-MAP §2).
import json, collections
rows = json.load(open('work/body/thomas_body_raw.json'))
EXCL = {('3','heart'):'ⲥⲱⲕ ϩⲏⲧ "lead (you)", prepositional', ('34','heart'):'ⲥⲱⲕ ϩⲏⲧϥ "leads", prepositional',
        ('49','heart'):'ⲛ̄ϩⲏⲧⲥ "from it", prepositional', ('77','heart'):'ⲛ̄ϩⲏⲧ "from (me)", prepositional',
        ('65','heart'):'ϣⲓⲡⲉ ϩⲏⲧϥ "respect him", prepositional', ('19','belly/womb'):'ϩⲁ ⲧⲉϩⲏ "before"',
        ('21','belly/womb'):'ϩⲁ ⲧⲉϩⲏ "before"', ('75','mouth'):'ⲡⲣⲟ "the door"', ('97','ear'):'ⲡⲙⲁⲁϫⲉ ⲙⲡϭⲗⲙⲉⲉⲓ "the handle of the jar"'}
out = collections.OrderedDict(); dropped = []
for n, hits in rows:
    for b, l, ctx in hits:
        if (n, b) in EXCL:
            dropped.append((n, b, EXCL[(n, b)])); continue
        out.setdefault(n, []).append(b)
out.setdefault('63', []).append('ear')
for n in ('16','23'): out.setdefault(n, []).append('foot')   # ⲱϩⲉ ⲉⲣⲁⲧ= "stand (on the feet)", lemma ⲣⲁⲧ not tagged N here   # the refrain spelled ⲙⲁϫⲉ, lemmatized apart (Marcion l. 455 confirms)
out = dict(sorted(out.items(), key=lambda x: int(x[0]) if x[0].isdigit() else 999))
json.dump({'thomas': out, 'dropped': dropped}, open('work/body/thomas_body.json', 'w'), ensure_ascii=False, indent=1)
for n, bs in out.items(): print(n, ', '.join(bs))
