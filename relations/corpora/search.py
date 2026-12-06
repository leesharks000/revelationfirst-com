#!/usr/bin/env python3
"""Executable local corpus search; no dependencies beyond Python 3.10+.
Use a local Alexanarch checkout at the pinned commit, or fetch requested files
from the pinned public GitHub repository. Original bytes remain in local cache.
No automatic redistribution of the text or the search database.
"""
import argparse, hashlib, json, pathlib, re, sqlite3, subprocess, unicodedata, urllib.request, urllib.parse
HERE=pathlib.Path(__file__).resolve().parent
M=json.loads((HERE/"seats.json").read_text())
SEATS={x["id"]:x for x in M["seats"]}
PIN=M["sourceCommit"]
REPO=M["repository"]
def norm(s):
    return "".join(c for c in unicodedata.normalize("NFD",s.casefold()) if unicodedata.category(c)!="Mn")
def tokens(s):
    return re.findall(r"[^\W_]+",norm(s),re.UNICODE)
def get(p,root,cache):
    if root:
        return subprocess.check_output(["git","-C",str(root),"show",PIN+":"+p])
    target=cache/PIN/p
    if not target.exists():
        url="https://raw.githubusercontent.com/"+REPO+"/"+PIN+"/"+urllib.parse.quote(p,safe="/")
        with urllib.request.urlopen(url,timeout=90) as r: data=r.read()
        target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
    return target.read_bytes()
def manifest(seat,root,cache):
    base="data/corpora/"+seat+"/"
    data=get(base+"MANIFEST.sha256",root,cache).decode("utf-8")
    out={}
    for line in data.splitlines():
        m=re.match(r"^([0-9a-fA-F]{64})\s+\*?(.+)$",line)
        if m:
            p=m[2].removeprefix("./")
            if p.startswith(base): p=p[len(base):]
            if p.startswith("/") or ".." in pathlib.PurePosixPath(p).parts: raise ValueError(p)
            out[p]=m[1].lower()
    if not out:raise ValueError("empty manifest "+seat)
    return out
def verified(seat,file,root,cache,entries):
    data=get("data/corpora/"+seat+"/"+file,root,cache)
    if hashlib.sha256(data).hexdigest()!=entries[file]:raise ValueError("hash mismatch "+file)
    return data
def init(c):
    c.executescript("""CREATE TABLE IF NOT EXISTS passages(seat TEXT,file TEXT,line INTEGER,ref TEXT,original TEXT,normalized TEXT,PRIMARY KEY(seat,file,line)); CREATE TABLE IF NOT EXISTS files(seat TEXT,file TEXT,sha256 TEXT,records INTEGER,PRIMARY KEY(seat,file)); CREATE TABLE IF NOT EXISTS metadata(key TEXT PRIMARY KEY,value TEXT);""")
    old=c.execute("SELECT value FROM metadata WHERE key='sourceCommit'").fetchone()
    if old and old[0]!=PIN:raise ValueError("database belongs to a different release")
    c.execute("INSERT OR IGNORE INTO metadata VALUES('sourceCommit',?)",(PIN,))
def index(args):
    root=pathlib.Path(args.repo) if args.repo else None;cache=pathlib.Path(args.cache);c=sqlite3.connect(args.db);init(c)
    for seat in args.seat:
        s=SEATS[seat]
        if seat=="dss" and not args.noncommercial:raise ValueError("DSS CC BY-NC: supply --noncommercial only for noncommercial use")
        if s["format"]!="ref-tab-text":raise ValueError("separate adapter required: "+seat)
        entries=manifest(seat,root,cache)
        files=[p for p in entries if p.startswith("text/") and p.endswith(".txt") and (not args.file or any(x in p for x in args.file))]
        if not files:raise ValueError("no text files matched "+seat)
        for file in files:
            raw=verified(seat,file,root,cache,entries)
            rows=[]
            for n,line in enumerate(raw.decode("utf-8").splitlines(),1):
                if "\t" not in line:continue
                ref,text=line.split("\t",1)
                rows.append((seat,file,n,ref,text,norm(text)))
            if not rows:raise ValueError("no addressed rows: "+file)
            with c:
                c.execute("DELETE FROM passages WHERE seat=? AND file=?",(seat,file))
                c.executemany("INSERT INTO passages VALUES(?,?,?,?,?,?)",rows)
                c.execute("INSERT OR REPLACE INTO files VALUES(?,?,?,?)",(seat,file,entries[file],len(rows)))
            print(json.dumps({"seat":seat,"file":file,"records":len(rows),"sha256":entries[file]},ensure_ascii=False))
def query(a):
    c=sqlite3.connect(a.db);c.row_factory=sqlite3.Row;init(c)
    where=[];params=[]
    if a.seat:where.append("seat=?");params.append(a.seat)
    if a.ref:where.append("ref=?");params.append(a.ref)
    if a.q:where.append("instr(normalized,?)>0");params.append(norm(a.q))
    sql="SELECT seat,file,line,ref,original FROM passages"+(" WHERE "+" AND ".join(where) if where else "")+" ORDER BY seat,file,line LIMIT ?"
    for r in c.execute(sql,params+[a.limit]):print(json.dumps(dict(r),ensure_ascii=False))
def compare(a):
    c=sqlite3.connect(a.db);c.row_factory=sqlite3.Row;init(c);out=[]
    for s,ref in [(a.seat_a,a.ref_a),(a.seat_b,a.ref_b)]:
        r=c.execute("SELECT seat,file,line,ref,original FROM passages WHERE seat=? AND ref=?",(s,ref)).fetchall()
        if len(r)!=1:raise ValueError(f"expected one addressed passage, got {len(r)} for {s}:{ref}")
        out.append(dict(r[0]))
    x,y=[set(tokens(p["original"])) for p in out]
    print(json.dumps({"passages":out,"shared_surface_tokens":sorted(x&y),"jaccard":len(x&y)/max(1,len(x|y)),"standing":"surface token comparison only; not lemma, transform or directional evidence"},ensure_ascii=False,indent=2))
def main():
    p=argparse.ArgumentParser();p.add_argument("--db",default="relations-local.sqlite");sub=p.add_subparsers(required=True)
    i=sub.add_parser("index");i.add_argument("--seat",action="append",required=True,choices=list(SEATS));i.add_argument("--file",action="append");i.add_argument("--repo");i.add_argument("--cache",default=".relations-cache");i.add_argument("--noncommercial",action="store_true");i.set_defaults(fn=index)
    q=sub.add_parser("search");q.add_argument("--q");q.add_argument("--ref");q.add_argument("--seat",choices=list(SEATS));q.add_argument("--limit",type=int,default=100);q.set_defaults(fn=query)
    d=sub.add_parser("compare");d.add_argument("seat_a");d.add_argument("ref_a");d.add_argument("seat_b");d.add_argument("ref_b");d.set_defaults(fn=compare)
    a=p.parse_args();a.fn(a)
if __name__=="__main__":main()
