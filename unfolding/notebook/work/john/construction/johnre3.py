import sys, json, collections, itertools
sys.argv=['x']; sys.path.insert(0,'.')
import rel02 as M, rel
R = lambda r: rel.ROOT.get(rel.norm(r['lemma']), rel.norm(r['lemma']))
_p = collections.Counter(R(r) for r in M.rows if r['type']=='proper'); _c = collections.Counter(R(r) for r in M.rows if r['type']!='proper')
PROPER = {k for k in _p if _p[k] > _c[k]}; COP = {'ειμι','γιν'}
I = M.index(M.FR['RE']); FJ = M.FR['JOH']; FR = M.FR['RE']
out = collections.defaultdict(list)
for t,i,j,w in M.matches(FJ, FR, I):
    ag,v,pt = FJ[i][1],FJ[i][2],FJ[i][3]
    k = [x for x in (ag,v,pt) if x is not None]
    if t=='EXCHANGE': k=[v, pt if w[-1]==FR[j][1] else ag]
    if t=='TURN': k=[w[1],w[3]]+([w[2]] if w[4]=='pt' else [w[0]] if w[4]=='ag' else [v])
    nm = not any(M.rare(x) and x not in PROPER for x in k)
    if nm and v in COP: continue
    sig=(t,)+tuple(str(x) for x in w if x not in ('pt','ag','v'))
    out[sig].append(('%d:%d'%FJ[i][0], '%d:%d'%FR[j][0]))
jv = {jv for L in out.values() for jv,_ in L}
json.dump({' '.join(k):v for k,v in out.items()}, open('/tmp/philofix/johnre.json','w'), ensure_ascii=False)
print(len(out), 'relations;', len(jv), 'John verses reached')
ch = collections.Counter(int(x.split(':')[0]) for x in jv); print(sorted(ch.items()))
