import csv,collections,json
csv.field_size_limit(10**9)
T='/home/claude/repos/alexanarch/data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv'
LET=['ROM','1CO','2CO','GAL','EPH','PHP','COL','1TH','2TH','1TI','2TI','TIT','PHM','HEB','JAS','1PE','2PE','1JN','2JN','3JN','JUD']
STOP={'ὁ','καί','αὐτός','δέ','ἐν','εἰμί','εἰς','οὗτος','ὅς','οὐ','γάρ','σύ','ἐγώ','ἐκ','ἐπί','πρός','διά','ἵνα','ὅτι','μή','ἀπό','κατά','μετά','περί','ὑπό','τις','τίς','πᾶς','ἀλλά','ὡς','οὖν','ἤ','ἐάν','εἰ','καθώς','ὑμεῖς','ἡμεῖς','ἑαυτοῦ','οὐδέ','ὅστις','παρά','ὑπέρ','γίνομαι','λέγω','ἔχω'}
vers=collections.OrderedDict()
for r in csv.DictReader(open(T),delimiter='\t'):
    b=r['ref'].split()[0]; v=r['ref'].split('!')[0]
    vers.setdefault(v,(b,[]))[1].append((r['lemma'],r['text']))
books=collections.defaultdict(set); where=collections.defaultdict(list)
for v,(b,ws) in vers.items():
    L=[l for l,_ in ws if l not in STOP]
    keys=set(L)|{(L[i],L[i+1]) for i in range(len(L)-1)}
    for k in keys:
        books[k].add(b); where[k].append(v)
out=[]
for k,bs in books.items():
    if 'REV' in bs and len(bs)==2:
        o=(bs-{'REV'}).pop()
        if o in LET:
            out.append({'item':k if isinstance(k,str) else ' '.join(k),'pair':isinstance(k,tuple),'letter':o,'loci':where[k]})
json.dump(out,open('hub.json','w'),ensure_ascii=False,indent=0)
print(len(out)); c=collections.Counter(x['letter'] for x in out); print(c.most_common())
