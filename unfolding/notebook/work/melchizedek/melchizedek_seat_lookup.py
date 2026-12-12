#!/usr/bin/env python3
"""SEAT-01 (custody 5.19hb): a lookup, not a test. Every Greek word the Coptic of NHC IX,1 carries as its own (the words printed bold
in MELCHIZEDEK-GREEK §3, the runs) is lemmatized through MACULA's forms (FIX gives the forms MACULA lacks), and each lemma is looked up
in the seven church letters of Rev 2–3: EXACT, the lemma itself; ROOT, a lemma of the same ROOT2 root (INSTRUMENT-FLOOR.md, with its
two known false links). Every lemma is listed; nothing is chosen or weighted. Particles are left out (γάρ, δέ, μέν, εἰ, μήτι, ὡς,
εἴτε), with the ending -σύνη and ἐπατάξατε, which stage 1 printed bold in error (πατάσσω is chosen by rule R for native ⲣⲱϩⲧ).
Words chosen by rule R are not in the list: the rule put Laodicea and Thyatira first, so their counts would be circular.
Results to SEAT-01-results.json."""
import re,sys,collections,json,pathlib
H=pathlib.Path(__file__).resolve().parent
for d in ('.', '../philip', '../instrument', '../custody/root'): sys.path.insert(0, str((H/d).resolve()))
from melchizedek_runs import RUNS
import philip_relations_test as T, items as I
FIX={'οὐσία':'οὐσία','ἀρχιστράτηγοι':'ἀρχιστράτηγος','ἀρχιστρατηγὸς':'ἀρχιστράτηγος','ἀρχιστράτηγος':'ἀρχιστράτηγος','φωστήρων':'φωστήρ','αἰών':'αἰών','κόσμων':'κόσμος',
 'ἀντικείμενα':'ἀντίκειμαι','ἀντικείμεναι':'ἀντίκειμαι','κατεπάτησαν':'καταπατέω','χερουβὶμ':'Χερούβ','σεραφὶμ':'σεραφίμ','κοσμικὰ':'κοσμικός','ἀποτάξονται':'ἀποτάσσω',
 'εὐσεβῶν':'εὐσεβής','φύσεις':'φύσις','κολασθήσονται':'κολάζω','ἠρξάμην':'ἄρχω','καρπο':'καρπός','πλανώσας':'πλανάω','πλανᾶν':'πλανάω','δαίμοσι':'δαίμων',
 'τελείους':'τέλειος','ταραχαί':'ταραχή','συμβουλίαις':'συμβούλιον','προσαββάτου':'προσάββατον','ἠσπάσαντό':'ἀσπάζομαι','ὑπέμεινας':'ὑπομένω','κατέλυσας':'καταλύω','σάρκους':'ἄσαρκος'}
SKIP={'γάρ','δέ','μέν','εἰ','μήτι','ὡς','εἴτε','σύνη','ἐπατάξατέ'}
lem=collections.Counter()
for r in RUNS:
    for b in re.findall(r'\*\*(.*?)\*\*', r['g']):
        for w in re.findall(r"[Ͱ-Ͽἀ-῿]+", re.sub(r'[\[\]⟦⟧ᴿ’]','',b)):
            if w in SKIP: continue
            l=FIX.get(w) or T.lemma_of(w) or ('?'+w)
            if l in SKIP: continue
            lem[l]+=1
SP={'Ephesus':(2,1,7),'Smyrna':(2,8,11),'Pergamum':(2,12,17),'Thyatira':(2,18,29),'Sardis':(3,1,6),'Philadelphia':(3,7,13),'Laodicea':(3,14,22)}
L=collections.defaultdict(set); R=collections.defaultdict(set)
for row in I._read():
    bk,cv=row['ref'].split('!')[0].split()
    if bk!='REV': continue
    c,v=map(int,cv.split(':'))
    for ch,(cc,a,b) in SP.items():
        if c==cc and a<=v<=b:
            L[ch].add(row['lemma']); R[ch]|=set(I.rids(row['lemma']))
out=[]
for l,n in lem.most_common():
    ex=[ch for ch in SP if l in L[ch]]; rr=set(I.rids(l)); ro=[ch for ch in SP if rr & R[ch] and ch not in ex]
    out.append((l,n,ex,ro))
tally=collections.Counter(); tallyR=collections.Counter(); uniq=collections.defaultdict(list)
for l,n,ex,ro in out:
    for ch in ex: tally[ch]+=1
    for ch in ex+ro: tallyR[ch]+=1
    if len(ex)==1: uniq[ex[0]].append(l)
json.dump({'lemmas':out,'exact':tally,'with_root':tallyR,'unique':uniq},open(pathlib.Path(__file__).resolve().parent/'SEAT-01-results.json','w'),ensure_ascii=False,indent=1)
for l,n,ex,ro in out: print(l,n,'|',','.join(ex),'|',','.join(ro))
print('EXACT',dict(tally)); print('ROOT',dict(tallyR)); print('UNIQUE',dict(uniq)); print(len(out),'lemmas')
