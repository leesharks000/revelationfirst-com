import json,re,os,glob,sys
A='/home/claude/repos/alexanarch'; RF='/home/claude/repos/revelationfirst-com'
R=[d for d in json.load(open(A+'/data/registry.json'))['deposits']]
DT={}
for d in R:
    f=f"{A}/data/texts/AXN-{d['hex']}-text.md"
    if os.path.exists(f):
        t=open(f,encoding='utf-8').read()
        if re.search(r'Revelation|Apocalypse|Paul',t[:30000]): DT[int(d['deposit_number'])]=t
WF={}
for f in glob.glob(RF+'/**/*.md',recursive=True):
    if '/node_modules/' in f or re.search(r'-v0\.\d+-2026|UNFOLDING-MAP-v',f): continue
    WF[f[len(RF)+1:]]=open(f,encoding='utf-8',errors='ignore').read()
ROWS=json.load(open(sys.argv[1]))
out={}
for k,p in ROWS.items():
    rx=re.compile(p)
    dh=sorted(((n,len(rx.findall(t))) for n,t in DT.items() if rx.search(t)),key=lambda x:-x[1])
    wh=sorted(((f,len(rx.findall(t))) for f,t in WF.items() if rx.search(t)),key=lambda x:-x[1])
    out[k]={'dep':dh[:8],'wf':len(wh),'wf_top':[w[0] for w in wh[:3]]}
    print(f"{k:34s} dep={dh[:6]} wf={len(wh)} {[w[0].split('/')[-1] for w in wh[:2]]}")
json.dump(out,open('/home/claude/ledger/coverage.json','w'),indent=1)
