"""Check every reader quote as a substring of the cited line (NFC), and report counts per row."""
import json, glob, unicodedata, collections, pathlib
A = pathlib.Path('/home/claude/repos/alexanarch'); NF = lambda s: unicodedata.normalize('NFC', s)
cache = {}; ok = []; bad = []; done = {}
for f in sorted(glob.glob('/home/claude/ledger/pass/R*.jsonl')):
    for ln in open(f, encoding='utf-8'):
        ln = ln.strip()
        if not ln: continue
        try: o = json.loads(ln)
        except Exception: bad.append((f, 'json', ln[:80])); continue
        if o.get('done'): done[f] = o; continue
        p = A / o['file'] if not o['file'].startswith('/') else pathlib.Path(o['file'])
        if p not in cache: cache[p] = p.read_text(encoding='utf-8').split('\n')
        L = cache[p]; i = int(o['line']) - 1
        hit = 0 <= i < len(L) and NF(o['quote']) in NF(L[i])
        if not hit:  # tolerate a quote that starts on the cited line and runs within the next two
            hit = 0 <= i < len(L) and NF(o['quote']) in NF(' '.join(L[i:i + 3]))
        (ok if hit else bad).append((f.split('/')[-1], o))
by = collections.defaultdict(lambda: collections.Counter())
for _, o in ok: by[o['row']][o['grade']] += 1
print('verified', len(ok), 'failed', len(bad), 'done', len(done))
for r in sorted(by): print(r, dict(by[r]))
json.dump([o for _, o in ok], open('/home/claude/ledger/pass/verified.json', 'w'), ensure_ascii=False, indent=0)
json.dump([str(b) for b in bad], open("/home/claude/ledger/pass/failed.json", "w"), ensure_ascii=False, indent=0)
