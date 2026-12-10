"""STRATUM-01: the reading- and writing-mediated stratum of the 21 letters (MACULA Nestle 1904).
A verse is in the stratum if it carries a writing/reading lemma or an apokalyp- lemma.
Count verses and words per letter; Paul (13) vs catholic+Hebrews. Descriptive, no test."""
import csv,json,collections,sys
T='/home/claude/repos/alexanarch/data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv'
PAUL=['ROM','1CO','2CO','GAL','EPH','PHP','COL','1TH','2TH','1TI','2TI','TIT','PHM']
OTH=['HEB','JAS','1PE','2PE','1JN','2JN','3JN','JUD']
WRITE={'γράφω','γραφή','γράμμα','ἐπιστολή','ἐπιστέλλω','ἀναγινώσκω','ἀνάγνωσις','βιβλίον','βίβλος','μεμβράνα','χάρτης','μέλαν','χειρόγραφον','ἐγγράφω','προγράφω','ἐπιγράφω','ὑπογραμμός','ἐγγράφω'}
REV={'ἀποκαλύπτω','ἀποκάλυψις'}
csv.field_size_limit(10**9)
words=collections.Counter(); verses=collections.defaultdict(set); hit=collections.defaultdict(dict)
for r in csv.DictReader(open(T),delimiter='\t'):
    ref=r['ref']; b=ref.split()[0]
    if b not in PAUL+OTH: continue
    v=ref.split('!')[0]; words[b]+=1; verses[b].add(v)
    L=r['lemma']
    if L in WRITE or L in REV: hit[b].setdefault(v,set()).add(L)
rows=[];out={}
for b in PAUL+OTH:
    sv=hit[b]; out[b]={'verses':len(verses[b]),'stratum_verses':len(sv),'loci':{v:sorted(s) for v,s in sorted(sv.items())}}
def agg(bs):
    V=sum(len(verses[b]) for b in bs); S=sum(len(hit[b]) for b in bs); return V,S
lem=collections.Counter(); 
for b in PAUL:
    for v,s in hit[b].items():
        for l in s: lem[l]+=1
json.dump({'by_letter':out,'paul':agg(PAUL),'others':agg(OTH),'paul_lemma_verse_counts':lem.most_common()},open('stratum.json','w'),ensure_ascii=False,indent=1)
for b in PAUL+OTH: print(b,len(verses[b]),len(hit[b]),round(len(hit[b])/len(verses[b]),3))
print('PAUL',agg(PAUL),'OTH',agg(OTH)); print(lem.most_common())
