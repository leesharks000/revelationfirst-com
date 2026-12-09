#!/usr/bin/env python3
"""Score complete independent returns under the sealed contract; no defaults for missing data."""
import argparse,hashlib,itertools,json,math,random,re,unicodedata
from collections import defaultdict
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
PACK=ROOT/'relations/architecture-tests/v0.2'


def sign(x):return 1 if x>0 else -1 if x<0 else 0
def partitions(ds):
    ranked=[]
    for pair in itertools.combinations(range(4),2):
        score=sum((1 if i in pair else -1)*ds[i] for i in range(4))/4
        ranked.append({'westIndices':list(pair),'score':score})
    return sorted(ranked,key=lambda x:(-x['score'],x['westIndices']))
def contrast(matrix,groups,gospels,omit=None):
    out=[];den=[]
    for gospel in gospels:
        sides={side:[matrix[(g['id'],gospel['id'])] for g in groups if g['side']==side and g['id']!=omit] for side in ['east','west']}
        e=sum(sides['east'])/len(sides['east']);w=sum(sides['west'])/len(sides['west']);den.append(w+e)
        out.append((w-e)/(w+e) if w+e else 0.0)
    return out,den
def quantile(xs,q):
    xs=sorted(xs);pos=(len(xs)-1)*q;a=int(pos);b=min(a+1,len(xs)-1)
    return xs[a]+(xs[b]-xs[a])*(pos-a)


def lexical_baseline(base=PACK):
    key=json.loads((base/'admin-key.json').read_text());shared=json.loads((base/'reader-texts.json').read_text())
    texts={t['id']:t for t in shared['texts']}
    def bag(ids):
        text=' '.join(u['text'] for tid in ids for u in texts[tid]['units'])
        text=''.join(c for c in unicodedata.normalize('NFD',text.lower()) if unicodedata.category(c)!='Mn').replace('ς','σ')
        return set(re.findall(r'[\u0370-\u03ff\u1f00-\u1fff]+',text))
    cells=[];matrix={}
    for group in key['groups']:
        a=bag(group['texts'])
        for gospel in key['gospels']:
            b=bag(gospel['texts']);score=len(a&b)/len(a|b) if a|b else 0.
            exposure=sum(texts[t]['exposureTokens'] for t in group['texts'])*sum(texts[t]['exposureTokens'] for t in gospel['texts'])
            density=score*1000000/exposure
            cells.append({'id':group['id']+'-'+gospel['id'],'bagJaccard':score,'sharedTypes':len(a&b),'unionTypes':len(a|b),'exposureTokenPairs':exposure,'density':density})
            matrix[(group['id'],gospel['id'])]=density
    ds,den=contrast(matrix,key['groups'],key['gospels'])
    return {'schema':'RF-FRAME-LEXICAL-BASELINE/2','sealSha256':hashlib.sha256((base/'seal.json').read_bytes()).hexdigest(),'standing':'Predeclared full-row bag baseline only; no reader, role/sequence, source-conditioned or historical direction result. Exposure normalization remains an instrument choice requiring calibration.','cells':cells,'contrasts':ds,'noEvidence':[not x for x in den],'balancedPartitions':partitions(ds),'unrestrictedSigns':[sign(x) for x in ds]}


def score(returns,family_map,base=PACK,family_sha256=None,allow_synthetic=False,baseline=None):
    key=json.loads((base/'admin-key.json').read_text());texts=json.loads((base/'reader-texts.json').read_text())['texts']
    contract=json.loads((base/'frame-contract.json').read_text());seal=json.loads((base/'seal.json').read_text())
    for name,digest in seal['files'].items():
        assert hashlib.sha256((base/name).read_bytes()).hexdigest()==digest,('sealed file changed',name)
    for name,digest in seal['machinery'].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,('sealed machinery changed',name)
    synthetic=any(r.get('synthetic') for r in returns) or family_map.get('synthetic',False)
    assert not synthetic or allow_synthetic,'synthetic inputs cannot be treated as reader returns'
    assert baseline and baseline['schema']=='RF-FRAME-LEXICAL-BASELINE/2','registered lexical baseline must be supplied beside reader scoring'
    assert baseline['sealSha256']==hashlib.sha256((base/'seal.json').read_bytes()).hexdigest(),'baseline must cite this packet seal'
    if not synthetic:assert baseline==lexical_baseline(base),'baseline differs from registered computation'
    assert len(returns)==2,'two independent reader returns required'
    family_bytes=json.dumps(family_map,ensure_ascii=False,separators=(',',':')).encode()
    family_hash=family_sha256 or hashlib.sha256(family_bytes).hexdigest()
    assert family_map.get('schema')=='RF-FRAME-FAMILY-MAP/2'
    assert family_map.get('sealedBeforeScoring') is True,'family-map seal required before scoring'
    assert len(set(family_map.get('independentCoderIds',[])))==2,'two independent family coders required'
    assert set(family_map.get('evidence',{})),'family map must enumerate eligible evidence'
    groups=key['groups'];gospels=key['gospels'];cells={x['id']:x for x in key['primaryMatrix']}
    unit_text={u['id']:t['id'] for t in texts for u in t['units']}
    exposure={t['id']:t['exposureTokens'] for t in texts}
    gr={g['id']:g for g in groups};go={g['id']:g for g in gospels}
    used_units={};eligible=family_map['evidence']
    for eid,item in eligible.items():
        cell=cells[item['cellId']];cluster=item['clusterId'];assert cluster and item.get('familyEvidence'),'source-family evidence required'
        for side,texts_allowed in [('sourceUnits',gr[cell['groupId']]['texts']),('targetUnits',go[cell['gospelId']]['texts'])]:
            units=item[side];assert units and len(set(units))==len(units)
            assert all(unit_text[u] in texts_allowed for u in units)
            assert len({unit_text[u] for u in units})==1,'each evidence range belongs to one text'
            ns=sorted(int(u.rsplit('u',1)[1]) for u in units);assert ns==list(range(ns[0],ns[-1]+1)),'evidence range must be contiguous'
            for u in units:
                assert u not in used_units or used_units[u]==cluster,'overlapping rows must be one family cluster'
                used_units[u]=cluster
    reader_ids=[];matrices=[];per_family=[];all_conditioned=True
    for ret in returns:
        reader_ids.append(ret['reader']);assert ret['schema']=='RF-FRAME-RETURN/2'
        assert ret['declaration']['independent'] is True and ret['declaration']['didNotViewAdminOrOtherReturns'] is True
        assert ret['declaration']['priorExposure'] is not None,'exposure declaration required'
        assert ret['familyMapSealSha256']==family_hash,'reader return must cite exact family-map seal'
        assert len(ret['cells'])==56 and {x['id'] for x in ret['cells']}==set(cells)
        raw={};conditioned={};family=defaultdict(lambda:defaultdict(float))
        for row in ret['cells']:
            assert row['searchedComplete'] is True,'incomplete cells are missing, never zero'
            assert len(row['evidence'])<=3
            c=cells[row['id']];pair=(c['groupId'],c['gospelId']);seen=set();rv=0.;cv=0.
            tokens=sum(exposure[t] for t in gr[pair[0]]['texts'])*sum(exposure[t] for t in go[pair[1]]['texts']);assert tokens>0
            factor=1000000/(3*tokens)
            for ev in row['evidence']:
                e=eligible[ev['id']];assert e['cellId']==row['id']
                for u in e['sourceUnits']+e['targetUnits']:assert u not in seen,'nonoverlapping evidence within cell required';seen.add(u)
                assert type(ev['verbal']) is int and ev['verbal'] in [0,1,2]
                assert type(ev['roleSequence']) is int and ev['roleSequence'] in [0,1,2]
                common=ev['commonSource'];assert common is None or type(common) is int and common in [0,1,2]
                assert isinstance(ev['residue'],str),'residue channel required'
                v=(ev['verbal']+ev['roleSequence'])/4;rv+=v
                if common is None:all_conditioned=False
                else:
                    v*=1-common/2;cv+=v;family[e['clusterId']][pair]+=v*factor
            if not row['evidence']:assert row.get('nullOrAmbiguousNote'),'full-review zero needs an explicit null/ambiguity note'
            raw[pair]=rv*factor;conditioned[pair]=cv*factor
        matrices.append((raw,conditioned));per_family.append(family)
    assert set(reader_ids)=={'A','B'},'returns must correspond to the two reader packets'
    def average(which):return {p:sum(m[which][p] for m in matrices)/2 for p in matrices[0][which]}
    raw_matrix=average(0);raw,raw_den=contrast(raw_matrix,groups,gospels)
    result={'schema':'RF-FRAME-SCORE/2','standing':'Synthetic engineering check; not reader evidence' if synthetic else 'Affinity description only; no historical direction inference','synthetic':bool(synthetic),'readerIds':reader_ids,'familyMapSealSha256':family_hash,'rawContrasts':raw,'rawNoEvidence':[not x for x in raw_den],'rawBalancedPartitions':partitions(raw),'rawUnrestrictedSigns':[sign(x) for x in raw],'conditionedStatus':'ineligible-common-source-unknown' if not all_conditioned else 'pending-cluster-gate','decision':'incomplete-or-unestimable'}
    if not all_conditioned:return result
    cm=average(1);ds,den=contrast(cm,groups,gospels);best=partitions(ds)
    family_ids=sorted(set().union(*(set(f) for f in per_family)))
    vectors=[]
    for fid in family_ids:
        fm={p:sum(f.get(fid,{}).get(p,0) for f in per_family)/2 for p in cm}
        vector=[]
        for j,gospel in enumerate(gospels):
            w=sum(fm[(g['id'],gospel['id'])] for g in groups if g['side']=='west')/7
            e=sum(fm[(g['id'],gospel['id'])] for g in groups if g['side']=='east')/7
            vector.append((w-e)/den[j] if den[j] else 0.)
        vectors.append(vector)
    assert all(abs(sum(v[j] for v in vectors)-ds[j])<1e-10 for j in range(4))
    result.update(conditionedContrasts=ds,conditionedBalancedPartitions=best,conditionedUnrestrictedSigns=[sign(x) for x in ds],eligibleFamilyClusters=len(vectors))
    if len(vectors)<8 or any(not x for x in den):result['conditionedStatus']='insufficient-independent-clusters-or-no-evidence';return result
    total=len(vectors);rng=random.Random(20261209)
    flips=itertools.product([-1,1],repeat=total) if total<=16 else ([rng.choice([-1,1]) for _ in range(total)] for _ in range(10000))
    observed=best[0]['score'];n=0;b=0
    for signs in flips:
        d=[sum(signs[i]*vectors[i][j] for i in range(total)) for j in range(4)];n+=1;b+=partitions(d)[0]['score']>=observed-1e-12
    p=(b+1)/(n+1);rng=random.Random(20261209);samples=[]
    for _ in range(2000):
        ids=[rng.randrange(total) for __ in range(total)];samples.append([sum(vectors[i][j] for i in ids) for j in range(4)])
    intervals=[[quantile([d[j] for d in samples],q) for q in [.025,.975]] for j in range(4)]
    win=best[0]['westIndices'];sg=[sign(x) for x in ds]
    def stable(d):
        ranked=partitions(d)
        return ranked[0]['score']-ranked[1]['score']>1e-12 and ranked[0]['westIndices']==win and [sign(x) for x in d]==sg
    family_stability=sum(stable([ds[j]-v[j] for j in range(4)]) for v in vectors)/total
    group_stability=sum(stable(contrast(cm,groups,gospels,g['id'])[0]) for g in groups)/14
    balanced=sg.count(1)==2 and sg.count(-1)==2
    checks={'unrestrictedIsTwoPlusTwo':balanced,'minimumContrasts':all(abs(x)>=.10 for x in ds),'allIntervalsExcludeZero':all(lo>0 or hi<0 for lo,hi in intervals),'globalClusterPermutation':p<=.05,'familyStability':family_stability>=.8,'groupStability':group_stability>=.8,'uniqueBalancedWinner':best[0]['score']-best[1]['score']>1e-12}
    result.update(conditionedStatus='estimated',clusterPermutation={'p':p,'n':n,'statistic':observed},intervals=intervals,familyStability=family_stability,groupStability=group_stability,decisionChecks=checks,decision='meets-sealed-exploratory-affinity-criteria' if all(checks.values()) else 'does-not-meet-sealed-balance-criteria')
    return result


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--lexical-baseline',action='store_true');ap.add_argument('--returns',nargs=2,type=Path);ap.add_argument('--family-map',type=Path);ap.add_argument('--baseline-file',type=Path);args=ap.parse_args()
    if args.lexical_baseline:
        print(json.dumps(lexical_baseline(),ensure_ascii=False,indent=2));raise SystemExit(0)
    assert args.returns and args.family_map and args.baseline_file,'two returns, family map and baseline file required'
    family_bytes=args.family_map.read_bytes()
    print(json.dumps(score([json.loads(p.read_text()) for p in args.returns],json.loads(family_bytes),family_sha256=hashlib.sha256(family_bytes).hexdigest(),baseline=json.loads(args.baseline_file.read_text())),ensure_ascii=False,indent=2))
