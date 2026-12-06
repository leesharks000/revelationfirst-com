"""Constructive nonidentifiability of a strict fatigue signature.
No natural-language reader or human-performance measurement is claimed.
Every production trace is generated explicitly; output scoring sees only text,
fixed state dictionary and independently constructed style samples.
Python 3 standard library. Run: python run_fatigue.py
"""
import json, csv, hashlib
from pathlib import Path
from collections import Counter, defaultdict
P=Path(__file__).resolve().parent
# (name, compatible early clause, incompatible early clause, identical later clause)
SCENES=[
 ('gate','The courtyard had exactly one exit, a gate.','The courtyard had exactly one exit, a tunnel.','Mara locked the courtyard gate, its only exit.'),
 ('lamp','The sole source of light in the cell was an oil lamp.','The sole source of light in the cell was a candle.','The keeper extinguished the oil lamp, the sole source of light.'),
 ('vessel','The parcel contained only a glass bottle.','The parcel contained only a wooden box.','The courier shattered the glass bottle, the only item in the parcel.'),
 ('number','Exactly three delegates entered the sealed room, and no others entered.','Exactly two delegates entered the sealed room, and no others entered.','The three delegates who had entered the sealed room signed the register.'),
 ('location','The hearing took place entirely on the island.','The hearing took place entirely on the mainland.','The judge concluded the island hearing without changing its location.'),
 ('key','Iona carried the only key to the vault throughout the journey.','Iona carried no key to the vault at any point in the journey.','Iona unlocked the vault with the key she had carried throughout the journey.'),
 ('animal','The travelers had exactly one animal, a mule, for the entire trip.','The travelers had exactly one animal, a horse, for the entire trip.','They fed the mule, the only animal they had brought.'),
 ('letter','The sealed letter bore only the signature of Neri.','The sealed letter bore only the signature of Sela.','The witness opened the letter and read its only signature, Neri.'),
 ('bridge','The sole crossing of the river was a stone bridge.','The sole crossing of the river was a wooden ferry.','They took the stone bridge, the sole crossing of the river.'),
 ('day','The entire assembly took place on Monday.','The entire assembly took place on Tuesday.','The secretary closed the Monday assembly, all of which had taken place that day.'),
 ('garment','Throughout the ceremony the herald wore only a red cloak.','Throughout the ceremony the herald wore only a blue cloak.','The herald removed the red cloak he had worn throughout the ceremony.'),
 ('payment','The agreed payment was exclusively ten silver coins.','The agreed payment was exclusively five silver coins.','They handed over the agreed payment of ten silver coins, with no changes to the agreement.'),
]
MARKERS=['Now mark this: ','Consider the matter: ','Take note: ','Hear the account: ']
# Style samples do not use the target passages. These are designed controls,
# not estimates from real independent authors.
background=[ 'The river rose after the rain.', 'The bell sounded at noon.', 'The scribe folded the sheet.', 'The children crossed the field.', 'The baker closed the shop.', 'The moon disappeared behind clouds.', 'The garden was planted in spring.', 'The messenger returned at dusk.']
profiles={'A':background,'B':[MARKERS[i%4]+s for i,s in enumerate(background)]}

def fp(s): return any(s.startswith(m) for m in MARKERS)
assert sum(map(fp,profiles['A']))==0 and sum(map(fp,profiles['B']))==8

def text(early,late,marker=''): return [marker+early,late]
def edit_early(src,new,marker=''): return [marker+new,src[1]]
def shared(seed,which,marker=''): return text(seed[which],seed['late'],marker)

def fatigue(source,target,source_profile,target_profile,scene):
    _,ok,bad,late=scene
    # Observable, strong special case: early difference; exact later agreement;
    # incompatibility in target and coherence in source; characteristic
    # early phrase in target, absent from later clause and source profile.
    early, end = target
    characteristic = (fp(early) and not fp(end) and
        sum(map(fp,target_profile))>=len(target_profile)/2 and
        sum(map(fp,source_profile))==0)
    return (source[0]!=early and source[1]==end==late and
        source[0]==ok and any(early==m+bad for m in MARKERS) and characteristic)

def infer(obs,scene):
    ab=fatigue(obs['A'],obs['B'],obs['style']['A'],obs['style']['B'],scene)
    ba=fatigue(obs['B'],obs['A'],obs['style']['B'],obs['style']['A'],scene)
    return 'A_to_B' if ab and not ba else 'B_to_A' if ba and not ab else 'abstain'

def digest(obs):return hashlib.sha256(json.dumps(obs,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
rows=[]; cases=[]
for i,scene in enumerate(SCENES):
    name,ok,bad,late=scene; marker=MARKERS[i%4]
    # Four actually executed edit histories. Same observable pair for first three.
    a=text(ok,late); b=edit_early(a,bad,marker)
    r0=(a,b,'A_to_B','partial_local_edit', [{'create':'A','text':a},{'derive':'B','from':'A','operation':'replace early clause only','text':b}])
    b=text(bad,late,marker); a=edit_early(b,ok)
    r1=(a,b,'B_to_A','repair', [{'create':'B','text':b},{'derive':'A','from':'B','operation':'repair early clause and normalize register','text':a}])
    seed={'ok':ok,'bad':bad,'late':late}; a=shared(seed,'ok'); b=shared(seed,'bad',marker)
    r2=(a,b,'siblings','common_plan', [{'create':'shared_plan','content':seed},{'derive':'A','from':'shared_plan','text':a},{'derive':'B','from':'shared_plan','text':b}])
    a=text(ok,late); b=edit_early(a,ok,marker)
    r3=(a,b,'A_to_B','coherent_restyle', [{'create':'A','text':a},{'derive':'B','from':'A','operation':'restyle without inconsistency','text':b}])
    hashes=[]
    for a,b,truth,mechanism,trace in [r0,r1,r2,r3]:
        obs={'A':a,'B':b,'style':profiles}; prediction=infer(obs,scene)
        outcome='abstain' if prediction=='abstain' else 'correct' if prediction==truth else 'spurious' if truth=='siblings' else 'reversed'
        row={'scene':name,'mechanism':mechanism,'truth':truth,'prediction':prediction,'outcome':outcome,'observable_sha256':digest(obs)}
        rows.append(row);cases.append({**row,'observable':obs,'production_trace':trace});hashes.append(digest(obs))
    assert len(set(hashes[:3]))==1 and hashes[3]!=hashes[0]
# Ensure output is not dependent on display orientation: swapping labels must swap arrow.
for c in cases:
    s=next(s for s in SCENES if s[0]==c['scene']); o=c['observable']; swapped={'A':o['B'],'B':o['A'],'style':{'A':o['style']['B'],'B':o['style']['A']}}
    pred=infer(swapped,s); expect={'A_to_B':'B_to_A','B_to_A':'A_to_B','abstain':'abstain'}[c['prediction']]
    assert pred==expect
summary={'scenes':len(SCENES),'histories':len(rows),'observable_collision_groups':len(SCENES),'outcomes':dict(Counter(r['outcome'] for r in rows)),'by_mechanism':{m:dict(Counter(r['outcome'] for r in rows if r['mechanism']==m)) for m in sorted(set(r['mechanism'] for r in rows))},'standing':'constructed witnesses, not empirical rates; same texts and style profiles under opposite known edit orders and sibling construction'}
(P/'cases.json').write_text(json.dumps(cases,ensure_ascii=False,indent=2)+'\n')
(P/'results.json').write_text(json.dumps(summary,indent=2)+'\n')
with (P/'results.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print(json.dumps(summary,indent=2))
