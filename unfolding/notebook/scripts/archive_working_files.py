"""Archive a work's associated working files at one commit, with a manifest.

The author, 6 December 2026, 10:22: "associated working files. so working files related to the relations kernel there, working
files related to the methods paper there." Each work names its files in an ARCHIVE-SPEC.json beside them: groups of paths to
attach, paths to reference (held with another work: listed by hash and pinned link, not copied), and paths never to include.

Reads the repository at the commit only (never the working tree). Writes <out>/<name>.zip and <out>/MANIFEST-<date>.json and .md.

usage: python3 archive_working_files.py --repo <revelationfirst-com> --commit <sha> --spec <path in repo> --out <dir>
                                        --name <zip stem> --date <YYYY-MM-DD> --url <public URL of out dir>
"""
import argparse, hashlib, io, json, pathlib, re, subprocess, zipfile, collections

LIVE = 'https://www.revelationfirst.com/'
REPO = 'https://github.com/leesharks000/revelationfirst-com'
ZIP_TIME = (2026, 1, 1, 0, 0, 0)   # fixed, so the archive's bytes depend only on the files


def rx(glob):
    out, i = '', 0
    while i < len(glob):
        if glob.startswith('**', i): out += '.*'; i += 2
        elif glob[i] == '*': out += '[^/]*'; i += 1
        elif glob[i] == '?': out += '[^/]'; i += 1
        else: out += re.escape(glob[i]); i += 1
    return re.compile(out + r'\Z')


def build(repo, commit, spec_path, out, name, date, url):
    sh = lambda *a: subprocess.run(['git', '-C', str(repo), *a], check=True, capture_output=True).stdout
    full = sh('rev-parse', commit).decode().strip()
    spec = json.loads(sh('show', f'{full}:{spec_path}'))
    tree = {}
    for line in sh('ls-tree', '-r', '-l', full).decode('utf-8').splitlines():
        meta, path = line.split('\t', 1); _, typ, obj, size = meta.split()
        if typ == 'blob': tree[path] = (obj, int(size))
    never = [rx(g) for g in spec.get('never', [])]
    def pick(globs, excl=()):
        inc = [rx(g) for g in globs]; exc = [rx(g) for g in excl]
        hits = {p for p in tree if any(r.match(p) for r in inc) and not any(r.match(p) for r in exc) and not any(r.match(p) for r in never)}
        for g in globs:   # an exact path that is missing is a defect of the spec, recorded rather than silently dropped
            if '*' not in g and g not in tree: missing.append(g)
        return hits
    missing, rows, seen = [], [], set()
    for grp in spec['groups']:
        for p in sorted(pick(grp['attach'], grp.get('exclude', ()))):
            if p in seen: continue
            seen.add(p); rows.append(dict(path=p, group=grp['name'], attached=True))
    for ref in spec.get('reference', []):
        for p in sorted(pick(ref['paths'])):
            if p in seen: continue
            seen.add(p); rows.append(dict(path=p, group=ref['name'], attached=False))
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    zname = f'{name}.zip'; buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for r in rows:
            b = sh('cat-file', 'blob', tree[r['path']][0])
            r.update(bytes=len(b), sha256=hashlib.sha256(b).hexdigest(), live=LIVE + r['path'], pinned=f"{REPO}/blob/{full}/{r['path']}")
            if r['attached']:
                zi = zipfile.ZipInfo(f'{name}/{r["path"]}', ZIP_TIME); zi.compress_type = zipfile.ZIP_DEFLATED; zi.external_attr = 0o644 << 16
                z.writestr(zi, b)
    zb = buf.getvalue(); (out / zname).write_bytes(zb)
    att = [r for r in rows if r['attached']]; ref = [r for r in rows if not r['attached']]
    man = dict(id=spec['id'], for_=spec['for'], ruling=spec.get('ruling'), date=date, source=REPO, commit=full, spec=spec_path,
               archive=dict(file=zname, bytes=len(zb), sha256=hashlib.sha256(zb).hexdigest(), url=f'{url}{zname}'),
               attached=dict(files=len(att), bytes=sum(r['bytes'] for r in att)), referenced=dict(files=len(ref)),
               groups=[dict(name=g['name'], what=g['what'], files=sum(1 for r in att if r['group'] == g['name'])) for g in spec['groups']]
                      + [dict(name=g['name'], what=g['what'], files=sum(1 for r in ref if r['group'] == g['name']), attached=False) for g in spec.get('reference', [])],
               never=spec.get('never', []), regenerated=spec.get('regenerated', []), seats=spec.get('seats'), spec_missing=missing,
               live_note='live links follow revelationfirst.com as it grows; the sha256 and the pinned link fix the copy this manifest names',
               rows=rows)
    mj = out / f'MANIFEST-{date}.json'; mj.write_text(json.dumps(man, ensure_ascii=False, indent=1).replace('"for_"', '"for"'), encoding='utf-8')
    md = [f'# {spec["id"]}: manifest, {date}', '',
          f'For {spec["for"]}. Files of revelationfirst-com at commit `{full}`, named by `{spec_path}`.', '',
          f'**Attached:** {len(att):,} files, {man["attached"]["bytes"]:,} bytes, in [{zname}]({man["archive"]["url"]}) ({len(zb):,} bytes, SHA-256 `{man["archive"]["sha256"]}`).',
          f'**Referenced, not attached:** {len(ref):,} files held with another work, listed by hash and pinned link.', '',
          'Each path links to its live copy on revelationfirst.com, which follows the site as the work goes on; the SHA-256 and the pinned link fix the copy named here.', '']
    if spec.get('seats'): md += [f'Seats: {spec["seats"]}.', '']
    for g in spec.get('regenerated', []): md += [f'Not in the tree, regenerated: `{g["path"]}`, by `{g["by"]}` from {g["from"]} ({g["why"]}).', '']
    if missing: md += ['**Named in the spec and not in the tree:** ' + ', '.join(f'`{m}`' for m in missing), '']
    for g in man['groups']:
        rs = [r for r in rows if r['group'] == g['name']]
        md += [f'## {g["name"]} ({len(rs)}{", referenced" if g.get("attached") is False else ""})', '', g['what'] + '.', '',
               '| file | bytes | SHA-256 | pinned |', '|---|---|---|---|']
        md += [f"| [{r['path'].replace('unfolding/notebook/', '', 1)}]({r['live']}) | {r['bytes']:,} | `{r['sha256']}` | [{full[:8]}]({r['pinned']}) |" for r in rs]
        md.append('')
    (out / f'MANIFEST-{date}.md').write_text('\n'.join(md), encoding='utf-8')
    return man


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    for k in ('repo', 'commit', 'spec', 'out', 'name', 'date', 'url'): ap.add_argument('--' + k, required=True)
    a = ap.parse_args()
    m = build(a.repo, a.commit, a.spec, a.out, a.name, a.date, a.url)
    print(json.dumps({k: m[k] for k in ('commit', 'archive', 'attached', 'referenced', 'groups', 'spec_missing')}, ensure_ascii=False, indent=1))
