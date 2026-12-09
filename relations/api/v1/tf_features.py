"""Read the pinned TF node and valueless-edge subset, with explicit implicit-node semantics.

Format reference: https://annotation.github.io/text-fabric/tf/about/fileformats.html
Checked against upstream tf/core/data.py blob 4449aa4516a6e3324a1ac31862708e355c64b462.
This is a small independent parser, not a replacement for the complete Text-Fabric API.
"""
import re,sys
def specs(value):
    result=set()
    for part in value.split(','):
        if re.fullmatch(r'\d+',part):result.add(int(part))
        else:
            m=re.fullmatch(r'(\d+)-(\d+)',part)
            if not m:raise ValueError('Unsupported TF node specification: '+part)
            a,b=sorted(map(int,m.groups()));result.update(range(a,b+1))
    return result
def unescape(value):
    return re.sub(r'\\([\\tn])',lambda m:{'\\':'\\','t':'\t','n':'\n'}[m[1]],value)
def records(path):
    with path.open() as stream:
        metadata={};mode=None
        for line in stream:
            line=line.rstrip('\n')
            if not line:break
            if not line.startswith('@'):raise ValueError('Invalid TF header')
            k,_,v=line[1:].partition('=')
            if k in {'node','edge','config'}:mode=k
            metadata[k]=v
        if mode not in {'node','edge'} or 'edgeValues' in metadata:raise ValueError('Only node/valueless-edge features supported')
        implicit=1
        for line in stream:
            fields=line.rstrip('\n').split('\t')
            if len(fields)==2:nodes=specs(fields[0]);value=fields[1]
            elif len(fields)==1:nodes={implicit};value=fields[0]
            else:raise ValueError('Unsupported TF field count')
            implicit=max(nodes)+1
            if mode=='edge':
                if not value:raise ValueError('Empty edge target specification')
                value=specs(value)
            elif metadata.get('valueType')=='int':value=int(value) if value else None
            else:value=sys.intern(unescape(value))
            yield nodes,value,metadata
def read_nodes(path):
    values={};metadata=None
    for nodes,value,metadata in records(path):
        if value is not None:
            for n in nodes:values[n]=value
    return values,metadata
def read_edges(path,keep=lambda n:True):
    values={}
    for nodes,targets,metadata in records(path):
        assert 'edge' in metadata
        for n in nodes:
            if keep(n):values.setdefault(n,set()).update(targets)
    return {n:sorted(targets) for n,targets in values.items()}
