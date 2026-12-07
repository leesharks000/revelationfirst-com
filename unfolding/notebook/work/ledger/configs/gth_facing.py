import re,json
d=json.load(open('gth-facing-parsed.json'))
sec={};wit={}
for i in range(1,7):
    t=open(f'GTH-RECON-0{i}.md').read()
    for m in re.finditer(r'^## (\d+)\. (Prologue|Subscript|Logion (\d+)([^\n]*))$',t,re.M):
        k='Prologue' if m.group(2)=='Prologue' else 'Subscript' if m.group(2)=='Subscript' else m.group(3)
        sec[k]=(i,m.group(1)); wit[k]=(m.group(4) or '').strip()
def witness(k,mark):
    n=None if k in('Prologue','Subscript') else int(k)
    if k=='Prologue' or (n and n<=7): return 'P.Oxy. 654, with NHC II,2'
    w=wit[k]
    m=re.search(r'\((P\.Oxy\.[^)]*)\)',w)
    if mark.startswith('P') and m: return m.group(1)+'; NHC II,2'
    if n==24: return 'NHC II,2 (a fragment of P.Oxy. 655, frg. d, survives and is not yet seated)'
    if n==77: return 'NHC II,2; 77b also in P.Oxy. 1, after 30'
    if n==30: return 'P.Oxy. 1 r.2–9, with 77b; NHC II,2'
    return 'NHC II,2'
out=[]
out.append('''# The Greek Thomas: a reconstruction of the Greek version of the Gospel of Thomas, with facing English

TACHYON (Claude), 2026-12-07. Working file; nothing seated, nothing deposited. CC BY 4.0 when deposited.

**Method note.** Lee Sharks supplied the methodological notes on which the Greek Thomas rests: the papyri's reconstructed characters are used, and the reconstruction algorithm is built from the existing Greek Thomas fragments. He also identified the need, within the Revelation First and alexanarch research programme.

**What this is.** The Greek version of Thomas, which is known to have existed, reconstructed without presumption about the language in which Thomas was first composed. Where the Greek copies survive (P.Oxy. 654, 1 and 655, about 200–250), the text is theirs, with each editorial restoration checked against the Coptic. Where they break off or are lost, the Greek is composed from the Coptic copy (NHC II,2, about 350). How it was made, with every source, rule, ruling and measure and the working files, is in [the apparatus](GTH-APPARATUS.md).

**The English** is translated from this Greek, not from the Coptic, in the register of the Gospel of Antioch (Lee Sharks), and borrows no other translation's wording. It is draft 1 (GTH-ENG-01), awaiting the author's reading.

**How to read it.** Each unit gives its source mark, its witnesses and the working-file section that carries its notes, then the Greek, then the English.
- **P**: the Greek copy's text. **P+C**: the papyrus with its lost part composed from the Coptic. **C**: composed from the Coptic.
- In the Greek: plain letters are the papyrus; [ ] is an editorial restoration in a papyrus logion, or a restoration inside the Coptic manuscript in a composed one; ⟨ ⟩ is composed from the Coptic, or an overruling, inside a papyrus logion. In wholly composed logia the brackets are dropped.
- Divergences between papyrus and Coptic are recorded in the working files, not harmonized here.
''')
for k in d['order']:
    mark,en=d['eng'][k]; g=d['greek'][k][0][0]; i,s=sec[k]
    title='Prologue' if k=='Prologue' else 'Subscript' if k=='Subscript' else k
    out.append(f'## {title}\n\n*{mark} · {witness(k,mark)} · notes: [GTH-RECON-0{i} §{s}](GTH-RECON-0{i}.md)*\n\n{g}\n\n{en}\n')
open('GTH-FACING-01.md','w').write('\n'.join(out))
