#!/usr/bin/env python3
"""Retrieve exact public sources; no credentials or environment variables used."""
from pathlib import Path
import hashlib,json,urllib.request
r=Path(__file__).resolve().parent
(r/'sources').mkdir(exist_ok=True)
for s in json.loads((r/'source-manifest.json').read_text())['sources']:
    url=f'https://raw.githubusercontent.com/{s["repository"]}/{s["commit"]}/{s["path"]}'
    with urllib.request.urlopen(url,timeout=60) as response: b=response.read()
    assert hashlib.sha256(b).hexdigest()==s['sha256'],s['id']
    assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==s['git_blob'],s['id']
    (r/'sources'/s['file']).write_bytes(b)
    print(s['id'],len(b),'verified')
