import json
W=json.load(open('work/body/thomas_words.json'))
B={'ⲁⲡⲉ':'head','ϩⲟ':'face','ⲃⲁⲗ':'eye','ⲙⲁⲁϫⲉ':'ear','ⲧⲁⲡⲣⲟ':'mouth','ⲣⲟ':'mouth','ⲛⲁϩⲃ':'neck/yoke','ϩⲏⲧ':'heart','ⲉⲕⲓⲃⲉ':'breasts','ϩⲏ':'belly/womb','ϭⲓϫ':'hand','ⲟⲩⲛⲁⲙ':'right','ϩⲃⲟⲩⲣ':'left','ⲣⲁⲧ':'foot','ⲟⲩⲉⲣⲏⲧⲉ':'feet','ⲥⲱⲙⲁ':'body','ⲥⲁⲣⲝ':'flesh','ⲯⲩⲭⲏ':'soul','ⲡⲛⲉⲩⲙⲁ':'spirit','ϩⲓⲕⲱⲛ':'image','ⲡⲧⲱⲙⲁ':'corpse','ϩⲟⲟⲩⲧ':'male','ⲥϩⲓⲙⲉ':'female','ⲥⲛⲟϥ':'blood','ⲕⲁⲥ':'bone'}
rows=[]
for n,ws in W:
    hits=[]
    for i,(l,ty,f) in enumerate(ws):
        if l in B and ty in ('N',None,'NPROPER') or (l in B and ty=='N'):
            ctx=' '.join(x[2] for x in ws[max(0,i-3):i+3])
            hits.append((B[l],l,ctx))
    if hits: rows.append((n,hits))
for n,h in rows:
    print(n, '; '.join(f'{b}[{ctx}]' for b,l,ctx in h))
json.dump(rows,open('work/body/thomas_body_raw.json','w'),ensure_ascii=False)
