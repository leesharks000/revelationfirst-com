#!/usr/bin/env python3
"""Build the Morrow layer's topography (v0.3) from pinned, locally retained sources.

Drafted by Codex as talos-topography (v0.1–v0.5, branch codex/talos-inferential-honesty-20261210);
brought under custody/morrow and transformed in place to the two-sided grid at v0.3 (CR 5.19el)."""
from pathlib import Path
from collections import Counter
import hashlib, html, itertools, json, re
from audit_rules import audit, checks as inferential_checks
from verify_primary import check as primary_checks
from east_checks import check as east_checks
from gospel_checks import check as gospel_checks
from custody_checks import check as custody_checks
from gospel_visual import html as gospel_visual, script as gospel_script, static_svg

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'output'
OUT.mkdir(exist_ok=True)
manifest = json.loads((ROOT/'source-manifest.json').read_text())
sources = {s['id']: s for s in manifest['sources']}
texts = {}
for sid, s in sources.items():
    b = (ROOT/'sources'/s['file']).read_bytes()
    assert hashlib.sha256(b).hexdigest() == s['sha256'], sid+' SHA256'
    assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest() == s['git_blob'], sid+' blob'
    assert len(b) == s['bytes'], sid+' bytes'
    texts[sid] = b.decode('utf-8')

def locate(sid, needle, role):
    text = texts[sid]
    pos = text.find(needle) if needle else 0
    assert pos >= 0, (sid, needle)
    start = text[:pos].count('\n')+1
    all_lines = text.splitlines()
    # A precise entry point, not a claim that this window is the whole argument.
    end = start
    if sid in {'macula','philo-heres','philo-moses','eusebius','barnabas','polycarp','tertullian-pud','lxx-numbers','lxx-ezekiel','josephus-bj','tacitus-hist','hippolytus','lxx-exodus','lxx-psalms','counts','josephus-aj','lxx-zechariah','augustine-ep'}:
        end=start
    elif needle.startswith('|') or needle.startswith('"'):
        # a table row or a JSON key is one line; v0.3 stops a row's route from running to the table's end
        end=start
    elif needle.startswith('#'):
        level = len(needle)-len(needle.lstrip('#'))
        for n in range(start, len(all_lines)):
            match = re.match(r'^(#{1,6}) ', all_lines[n])
            if match and len(match[1]) <= level: break
            end = n+1
    else:
        for n in range(start, len(all_lines)):
            if not all_lines[n].strip(): break
            end = n+1
    return {'source_id':sid, 'needle':needle, 'line_start':start, 'line_end':end,
            'url':sources[sid]['url']+f'#L{start}-L{end}', 'role':role,
            'edge_kind':'located_route', 'semantic_status':'proposed interpretation of the cited role'}

entries = json.loads((ROOT/'entries.json').read_text())
comparisons = json.loads((ROOT/'comparisons.json').read_text())
assert len({e['id'] for e in entries}) == len(entries)
assert set(comparisons)=={e['id'] for e in entries}
for e in entries:
    e['routes'] = [locate(*c) for c in e.pop('sources')]
    e['review_state'] = 'routing inspected; clause-level grounding not completed'
    e['execution_state'] = 'historical experiments not rerun in this build'
    e['comparison'] = comparisons[e['id']]
    for field in ['question','proposal','received','unsupported_received_transition']:
        assert e['comparison'].get(field),(e['id'],field)
    e['comparison']['route'] = locate(e['comparison']['comparison_source'],e['comparison']['comparison_needle'],'paired grounds and their limits')
    for d in e['depends_on']:
        assert d in {x['id'] for x in entries}

# v0.3: the received account on the same grid (Morrow §R), and the two-sided cards that point to it.
received = json.loads((ROOT/'received.json').read_text())
received_ids = {r['id'] for r in received['rows']}
VISION_CODES = {'T','V','M','D','C','I-s','I-x','R','L','F','O'}
RECEIVED_CODES = {'T','V','R','M','H','N','I'}
two_sided = [e for e in entries if e['comparison'].get('grid')=='v0.3']
for e in two_sided:
    c = e['comparison']
    for field in ['vision_stands_on','vision_owes','received_full','received_stands_on','received_owes','standing']:
        assert c.get(field), (e['id'], field)
    assert '→' in c['unsupported_received_transition'], e['id']
    assert all(code in VISION_CODES for code,_ in c['vision_stands_on']), e['id']
    assert all(code in RECEIVED_CODES for code,_ in c['received_stands_on']), e['id']
    assert set(c['received_rows']) <= received_ids, e['id']
received_tally = dict(Counter(code for r in received['rows'] for code in r['codes']))
received_summary = {'rows': len(received['rows']), 'codes': received_tally,
    'rows_with_H': sum('H' in r['codes'] for r in received['rows']),
    'rows_with_N': sum('N' in r['codes'] for r in received['rows']),
    'rows_on_H_or_N_alone': sum(all(x in ('H','N') for x in r['codes']) for r in received['rows']),
    'rows_with_V': sum('V' in r['codes'] for r in received['rows'])}

vision = texts['vision']
lines = vision.splitlines()
begin = next(i for i,l in enumerate(lines) if l.startswith('*Lee Sharks, in the voice'))
end = next(i for i,l in enumerate(lines) if l.startswith('## SPXI v0.2 Content Hash'))
blocks = []
i = begin
section = 'front'
parent = None
while i < end:
    if not lines[i].strip(): i += 1; continue
    j = i+1
    while j < end and lines[j].strip(): j += 1
    raw = '\n'.join(lines[i:j])
    if raw == '---':
        kind = 'separator'
    elif raw.startswith('```'):
        kind = 'provenance'
    elif raw.startswith('#'):
        kind = 'heading'
        h = re.match(r'^## (\d+)\.', raw)
        if h: section=h[1]; parent=None
        elif raw.startswith('## Coda'): section='coda'; parent=None
        elif raw.startswith('## Appendix'): section='A'; parent=None
        elif raw.startswith('## Notes'): section='notes'; parent=None
    elif raw.startswith('[^'):
        kind='note'
    elif raw.startswith('!['): kind='plate-link'
    elif raw.startswith('*Plate '): kind='caption'
    elif raw.startswith('|'): kind='table'
    else: kind='prose'
    number = re.match(r'^(\d+\.\d+|A\.\d+)\.', raw)
    if number: kind='numbered-paragraph'; parent=number[1]
    note = re.match(r'^\[\^(\d+)\]:', raw)
    label = number[1] if number else ('note-'+note[1] if note else None)
    identity = hashlib.sha256(raw.encode()).hexdigest()
    uid = 'v12-'+(label.replace('.','-') if label else f'block-{len(blocks)+1:03}')
    assert uid not in {b['id'] for b in blocks}
    attached = [e['id'] for e in entries if e['target'] == parent and kind not in ['heading','note','provenance','separator']]
    blocks.append({'id':uid, 'label':label, 'parent_paragraph':parent,
                   'section':section, 'kind':kind, 'text':raw,
                   'line_start':i+1, 'line_end':j, 'sha256':identity,
                   'source_id':'vision',
                   'source_url':sources['vision']['url']+f'#L{i+1}-L{j}',
                   'declared_notes':re.findall(r'\[\^(\d+)\](?!:)',raw),
                   'commentary':attached,
                   'grounding_state':'card attached' if attached else 'notes and navigation; no card at this block'})
    i=j

notes = {b['label'][5:]:b for b in blocks if b['kind']=='note'}
assert len(notes)==sum(b['kind']=='note' for b in blocks)
for b in blocks:
    assert all(n in notes for n in b['declared_notes']), b['id']
    for n in b['declared_notes']:
        assert notes[n]['kind']=='note'
targets = {b['label'] for b in blocks if b['kind']=='numbered-paragraph'}
assert all(e['target'] in targets for e in entries)

# Coverage is exhaustive address inventory, not a semantic approval count.
covered = set()
for b in blocks:
    for n in range(b['line_start'], b['line_end']+1):
        assert n not in covered
        covered.add(n)
expected = {n+1 for n in range(begin,end) if lines[n].strip()}
assert covered == expected

def matchings(xs):
    if not xs: return [()]
    a,*rest=xs
    return [((a,b),)+tail for b in rest for tail in matchings([x for x in rest if x!=b])]
pairs = matchings(['Matthew','Luke','Mark','John'])
assert len(pairs)==3

seven=json.loads(texts['seven-data'])
M=seven['M']; rows=list(M); cols=list(M[rows[0]])
assert len(rows)==len(cols)==7
assert len(seven['cells'])==63, len(seven['cells'])
row_mean={r:sum(M[r].values())/7 for r in rows}
col_mean={c:sum(M[r][c] for r in rows)/7 for c in cols}
grand=sum(row_mean.values())/7
res={(r,c):M[r][c]-row_mean[r]-col_mean[c]+grand for r in rows for c in cols}
max_delta=max(abs(v-seven['A4']['residual'][r][c]) for (r,c),v in res.items())
assert max_delta < 0.00011, max_delta
assert max(res,key=res.get)==('Rome','Pergamum')
assert round(seven['A3']['p'],2)==0.98
register=json.loads(texts['register'])
repeated={k:v for k,v in Counter(x['id'] for x in register['instruments']).items() if v>1}
occurrences=[{'id':x['id'],'occurrence':n,'standing':x['standing']} for n,x in enumerate(register['instruments'])]

method_routes=[locate('cpi','### 3.19','representation and requested distinction'),
               locate('cpi','### 3.20','composition of warranted bridges'),
               locate('cpi','### 9.8','machine-readable finding'),
               locate('cpi','### 9.12','correction dependencies'),
               locate('arrow','### 1.1','identifiability criterion'),
               locate('arrow','### 16.1','different directional standings'),
               locate('benefits','## 21.','authority, allocation and repair')]
checks={'source_hashes':len(sources),'block_partition':'all nonblank lines in the declared body scope, exactly once',
        'gospel_matchings':pairs,'seven_cells':len(seven['cells']),
        'seven_rounded_matrix_residual_max_difference':max_delta,
        'seven_largest_residual':list(max(res,key=res.get)),
        'seven_reported_assignment_p':seven['A3']['p'],
        'historical_experiment_reruns':0,
        'instrument_register_repeated_ids_preserved':repeated}
checks['paired_accounts_required_and_present']=len(entries)
# v0.3: the two-sided grid. Checks record; they do not prevent.
checks['two_sided_cards']=sorted(e['id'] for e in two_sided)
checks['two_sided_rule']='both accounts stated, each with what it stands on (coded), what it owes, and the received transition as X → Y'
checks['received_registry']=received_summary
checks['transition_field_not_a_transition']=sorted(e['id'] for e in entries if '→' not in e['comparison']['unsupported_received_transition'])
checks['open_steps_by_side']={'vision':sum(bool(e['missing']) for e in entries),'received':sum(bool(e['comparison'].get('received_owes')) for e in entries)}
checks['inferential_rule_checks']=inferential_checks()
checks['actual_seven_input_reuse_edge']=audit({'ground_kind':'reported_measurement','conclusion_kind':'independent_replication','reuses_same_input':True})
primary=primary_checks(ROOT)
east=east_checks(ROOT)
gospels=gospel_checks(ROOT)
custody=custody_checks(ROOT)
(OUT/'custody-checks.json').write_text(json.dumps(custody,ensure_ascii=False,indent=2)+'\n')
checks['custody_results']={'distribution':custody['distribution'],'phrase_order':custody['phrase_order'],'frame_enrichment':custody['frame_enrichment'],'review_findings':custody['review_findings'],'web_inspection_records':len(custody['web_observations']['records']),'web_scope':custody['web_observations']['kind']}
checks['declared_custody_inferential_boundaries']=[audit({'ground_kind':g,'conclusion_kind':c}) for g,c in [('receiving_action','coordinated_preventive_intent'),('canonical_position','source_ineligibility'),('reported_event_date','text_composition_date'),('textual_relation','producer_identity'),('bounded_generation_success','ancient_production_history'),('canonical_membership','publication_permission')]]
(OUT/'gospel-checks.json').write_text(json.dumps(gospels,ensure_ascii=False,indent=2)+'\n')
(OUT/'GOSPEL-GEOMETRY.svg').write_text(static_svg()+'\n')
checks['gospel_checks']={'nard_occurrences':len(gospels['lemma_occurrences']['πιστικός']),'martha_occurrences':len(gospels['lemma_occurrences']['Μάρθα']),'wiping_with_hair_verses':[x['ref'] for x in gospels['wipe_with_hair']],'complete_compass_verses':[x['ref'] for x in gospels['all_four_compass_verses']],'price_word_order':gospels['price_word_order'],'geometry':gospels['geometry'],'review_findings':gospels['review_findings']}
checks['declared_gospel_inferential_boundaries']=[audit({'ground_kind':g,'conclusion_kind':c}) for g,c in [('labelled_geometry','historical_intent'),('derived_count','independent_support_for_premises'),('textual_dependence','separate_completed_production')]]
checks['actual_frontage_inventory_transfer']=audit({'ground_kind':'inventory_specific_result','conclusion_kind':'inventory_specific_result','input_inventory':'E1-seven-documents','output_inventory':'name-grouped-east'})
(OUT/'east-checks.json').write_text(json.dumps(east,ensure_ascii=False,indent=2)+'\n')
checks['eastern_checks']={'inventory_scenarios':east['east_inventory_scenarios'],'hebrews_title_occurrences':len(east['son_of_God']['hits']['HEB']),'revelation_title_occurrences':len(east['son_of_God']['hits']['REV']),'native_eusebius_locations':len(east['native_eusebius']),'review_findings':east['review_findings']}
checks['declared_eastern_inferential_boundaries']=[audit({'ground_kind':g,'conclusion_kind':c}) for g,c in [('received_inventory','original_inventory'),('source_reports_attribution','producer_identity'),('intended_writing','completed_lost_work'),('receiving_classification','original_irrelevance')]]
(OUT/'primary-checks.json').write_text(json.dumps(primary,ensure_ascii=False,indent=2)+'\n')
checks['primary_text_verification']={'robe_occurrences':len(primary['robe']['hits']),'revelation_lampstand_tokens':len(primary['lampstands']['hits']),'revelation_lamp_tokens':len(primary['lamps']['hits']),'western_cohort_letters':primary['names']['western_letters'],'western_both_names':primary['names']['both_names_in_western_cohort'],'all_nt_both_names':primary['names']['both_names_across_complete_NT']}
def ancestors_of(eid,visiting=None):
    visiting=set() if visiting is None else set(visiting)
    assert eid not in visiting,'circular inferential dependency '+eid
    visiting.add(eid)
    node=next(e for e in entries if e['id']==eid)
    return {d for d in node['depends_on']} | {a for d in node['depends_on'] for a in ancestors_of(d,visiting)}
ancestry={e['id']:ancestors_of(e['id']) for e in entries}
impact={sid:{'direct':sorted(e['id'] for e in entries if any(c['source_id']==sid for c in e['routes']))} for sid in sources}
for sid,record in impact.items():
    direct=set(record['direct'])
    record['review_reaches']=sorted(direct | {eid for eid,parents in ancestry.items() if parents&direct})
checks['dependency_graph']='acyclic; source-change review reach computed without automatic historical retraction'
checks['foundational_sections_complete_as_routes']=all(f'{s}.{n}' in {e['target'] for e in entries} for s,nn in [(1,7),(2,11),(3,11),(4,6)] for n in range(1,nn+1))
checks['eastern_section_complete_as_routes']=all(f'5.{n}' in {e['target'] for e in entries} for n in range(1,13))
checks['gospel_and_twelve_sections_complete_as_routes']=all(f'{s}.{n}' in {e['target'] for e in entries} for s,nn in [(6,10),(7,4)] for n in range(1,nn+1))
checks['generation_argument_custody_sections_complete_as_routes']=all(f'{s}.{n}' in {e['target'] for e in entries} for s,nn in [(8,6),(9,11),(10,12)] for n in range(1,nn+1))
# Computation routes identify an exact result, producer and frozen input identities.
# They do not turn a literal census or an authored reading into a full mapping.
artifact_specs={
 'primary-checks.json':('verify_primary.py',primary,['macula','philo-heres','philo-moses']),
 'east-checks.json':('east_checks.py',east,['macula','eusebius','barnabas','tertullian-pud','polycarp','muratorian']),
 'gospel-checks.json':('gospel_checks.py',gospels,['macula','lxx-numbers','lxx-ezekiel','irenaeus-harvey2']),
 'custody-checks.json':('custody_checks.py',custody,['macula','josephus-bj','tacitus-hist','hippolytus','eusebius','phr-data','phr-code','constrain-data','constrain-code','frame-data','frame-code','links2-code'])}
computation_specs={
 '2.2':[('primary-checks.json','/robe','literal census')],
 '3.1':[('primary-checks.json','/philo','native location')],
 '3.3':[('primary-checks.json','/philo','native location')],
 '3.4':[('primary-checks.json','/philo','native location')],
 '3.7':[('primary-checks.json','/lampstands','literal census'),('primary-checks.json','/lamps','literal census')],
 '4.4':[('primary-checks.json','/names','declared cohort check')],
 '5.5':[('east-checks.json','/son_of_God','literal census'),('east-checks.json','/verses','native location')],
 '5.6':[('east-checks.json','/native_eusebius','native location')],
 '5.8':[('east-checks.json','/native_eusebius','native location')],
 '5.10':[('east-checks.json','/absence_records','authored distinctions; no classifier')],
 '5.11':[('east-checks.json','/native_eusebius','native location')],
 '6.1':[('gospel-checks.json','/verses','native location')],
 '6.2':[('gospel-checks.json','/irenaeus_native','edition text-layer location')],
 '6.3':[('gospel-checks.json','/verses','native location')],
 '6.4':[('gospel-checks.json','/all_four_compass_verses','declared lexical co-occurrence'),('gospel-checks.json','/review_findings/0','counterexample to a notebook negative')],
 '6.6':[('gospel-checks.json','/three_hundred_denarii','declared lexical co-occurrence'),('gospel-checks.json','/price_word_order','literal source order'),('gospel-checks.json','/authored_relational_cases/0','authored comparative reading; no score')],
 '6.7':[('gospel-checks.json','/review_findings/3','authored inventory-boundary finding; no new experiment')],
 '6.8':[('gospel-checks.json','/lemma_occurrences/Μάρθα','literal census'),('gospel-checks.json','/wipe_with_hair','declared lexical co-occurrence'),('gospel-checks.json','/authored_relational_cases/1','authored comparative reading; no score')],
 '6.9':[('gospel-checks.json','/geometry','finite construction on declared placements')],
 '7.1':[('gospel-checks.json','/geometry/two_front_count','conditional arithmetic')],
 '7.2':[('gospel-checks.json','/verses','native location')],
 '7.3':[('gospel-checks.json','/lxx_native','native location')]}
for target in ['5.1','5.4','5.9','5.12','9.4']:
    computation_specs[target]=[('east-checks.json','/east_inventory_scenarios','conditional inventory arithmetic')]
for target,pointer,kind in [
 ('8.3','/review_findings/4','authored provenance distinction'),('8.5','/review_findings/4','authored causal boundary'),
 ('9.5','/verses','native location'),
 ('9.6','/verses','native location'),('9.7','/authored_transformations','authored relational comparisons; no score'),
 ('9.8','/distribution','saved unit intervals'),('9.8','/group_reaggregation','arithmetic on rounded saved values'),('9.8','/phrase_order','calibration record and Fisher arithmetic on saved ranks'),
 ('9.11','/frame_enrichment','saved exploratory frame results; finite shuffle resolution'),
 ('10.2','/native_hippolytus','native quotation and polemical context'),('10.2','/native_eusebius','native classification'),
 ('10.3','/verses','native incipit and epistolary wording'),
 ('10.5','/native_josephus_portents','native narrative sequence'),('10.6','/authored_transformations','authored comparative operations'),
 ('10.6','/native_josephus_credential','native reading credential'),('10.6','/native_tacitus','native related cluster'),
 ('10.7','/native_eusebius','native attribution judgment and continued acceptance'),('10.7','/web_observations/records/3','institutional catalogue inspection; no facsimile reading'),
 ('10.9','/web_observations/records/2','institutional manuscript catalogue inspection'),
 ('10.10','/verses','native retained actions and changed agents'),('10.12','/web_observations','authored records of primary institutional pages')]:
    computation_specs.setdefault(target,[]).append(('custody-checks.json',pointer,kind))
def resolve_pointer(obj,pointer):
    for token in pointer.split('/')[1:]:
        token=token.replace('~1','/').replace('~0','~')
        obj=obj[int(token)] if isinstance(obj,list) else obj[token]
    return obj
for e in entries:
    e['computations']=[]
    for artifact,pointer,kind in computation_specs.get(e['target'],[]):
        producer,obj,inputs=artifact_specs[artifact]
        resolve_pointer(obj,pointer)
        e['computations'].append({'artifact':'output/'+artifact,'json_pointer':pointer,'producer':producer,
             'producer_sha256':hashlib.sha256((ROOT/producer).read_bytes()).hexdigest(),
             'artifact_sha256':hashlib.sha256((OUT/artifact).read_bytes()).hexdigest(),
             'input_source_ids':inputs,'result_kind':kind,
             'local_input_files':obj.get('local_input_files',[]),
             'standing':'Executed or retained at the declared kind only; not historical adjudication'})
web_by_id={w['id']:w for w in custody['web_observations']['records']}
for e in entries:
    e['web_evidence']=[web_by_id[w] for w in e.get('web_routes',[])]
computation_impact={}
for artifact in artifact_specs:
    direct={e['id'] for e in entries if any(c['artifact']=='output/'+artifact for c in e['computations'])}
    computation_impact[artifact]={'direct':sorted(direct),'review_reaches':sorted(direct|{eid for eid,parents in ancestry.items() if parents&direct})}
checks['exact_computation_routes']=sum(len(e['computations']) for e in entries)
checks['computation_pointer_validation']='all declared JSON pointers resolve; producer, output and frozen input identities retained'
web_impact={}
for wid in web_by_id:
    direct={e['id'] for e in entries if wid in e.get('web_routes',[])}
    web_impact[wid]={'direct':sorted(direct),'review_reaches':sorted(direct|{eid for eid,parents in ancestry.items() if parents&direct})}
coverage={'scope':'author-credit line through final note; deposit front matter, attachment inventory and hash footer excluded',
          'subject_version':'#1842 v1.2', 'source_line_start':begin+1,'source_line_end':end,
          'addressed_blocks':len(blocks),'numbered_paragraphs':len(targets),
          'notes':len(notes),'block_kinds':dict(Counter(b['kind'] for b in blocks)),
          'reviewed_commentary_targets':len(entries),
          'blocks_with_specific_routes':sum(bool(b['commentary']) for b in blocks),
          'remaining_numbered_targets':sorted(targets-{e['target'] for e in entries}),
          'clause_level_grounding_complete':False}
data={'schema':'morrow-topography/0.3','received':received,'coverage':coverage,'sources':manifest['sources'],
      'method_routes':method_routes,'blocks':blocks,'commentary':entries,'checks':checks,
      'register_occurrences':occurrences,
      'source_change_review_index':impact,
      'computation_change_review_index':computation_impact,
      'web_observation_change_review_index':web_impact,
      'scope_note':'Address completeness, inspected source routing and historical warrant are distinct. No blanket proof or confidence score is computed.'}
(OUT/'topography.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
(OUT/'validation.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2)+'\n')

def esc(x): return html.escape(str(x),quote=True)
def inline(text):
    s=esc(text)
    s=re.sub(r'\[([^\]]+)\]\((https?://[^\s)]+)\)',r'<a href="\2">\1</a>',s)
    s=re.sub(r'\[\^(\d+)\](?!:)',lambda m:f'<a href="#v12-note-{m[1]}" class="noteref">[{m[1]}]</a>',s)
    s=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',s)
    return s
def route_html(c):
    return f'<li><a href="{esc(c["url"])}">{esc(c["source_id"])} · lines {c["line_start"]}–{c["line_end"]}</a>: {esc(c["role"])}</li>'
def facts_table(headers,rows,caption):
    return '<div class="evidence-table"><table><caption>'+esc(caption)+'</caption><thead><tr>'+''.join('<th>'+esc(h)+'</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+esc(v)+'</td>' for v in row)+'</tr>' for row in rows)+'</tbody></table></div>'
entrymap={e['id']:e for e in entries}
def card(e):
    deps=', '.join(f'<a href="#entry-{esc(d)}">{esc(d)}</a>' for d in e['depends_on']) or 'No other commentary entry designated as a premise.'
    pair=e['comparison']
    extra=f'<p><a href="{esc(pair["external_url"])}">Direct rival argument</a>: {esc(pair["external_locator"])}</p>' if pair.get('external_url') else ''
    evidence=[]
    inventory_html=''
    geometry_html=gospel_visual() if e['target']=='6.9' else ''
    results_html=''
    if e['target']=='9.8':
        rows=[[x['unit'],x['value'],f'{x["ci90"][0]}–{x["ci90"][1]}',x['standing_from_saved_interval']] for x in custody['distribution']]
        results_html=facts_table(['Unit','Ratio','90% interval','Where its visible links fall'],rows,'CONSTRAIN-01 (links2 v0.3.1, I-x) · what the link instrument saw: each letter\'s share of link mass in Rev 2–3 against the all-NT baseline. Recorded, not weight-bearing (CR 5.19cv): the share is not a measure of how far a letter reworks the book')
        results_html+=facts_table(['Internal seven','Rank / 5040','Saved p'],[[name,json.loads(texts['phr-data'])['part2'][name]['rank_of_5040'],json.loads(texts['phr-data'])['part2'][name]['p']] for name in ['seals','trumpets','bowls']],'PHR-SEV-01 · order inside Revelation; a separate question')
    if e['target']=='10.12':
        wr={w['id']:w for w in custody['web_observations']['records']}
        results_html=facts_table(['Witness','Inspected order/group'],[['Trent',' → '.join(wr['trent-order']['catholic_author_sequence'])],['Catechism 120',' → '.join(wr['catechism-order']['catholic_author_sequence'])],['Sinaiticus catalogue',' → '.join(wr['sinaiticus-catalogue']['block_sequence'])],['Luther 1522 catalogue',' → '.join(wr['luther-1522-catalogue']['unnumbered_terminal_books'])]],'Ordered inventories · institutional pages, with inspection limits below')
    computation_html='<ul class="computations">'+''.join(f'<li><a href="{esc(c["artifact"].split("/")[-1]+"#"+c["json_pointer"])}">Result {esc(c["json_pointer"])}</a> · {esc(c["result_kind"])} · <a href="../{esc(c["producer"])}">reproduce</a></li>' for c in e['computations'])+'</ul>' if e['computations'] else ''
    web_html='<ul class="web-evidence">'+''.join(f'<li><a href="{esc(w["url"])}">{esc(w["locator"])}</a>: {esc(w["observed"])} <span class="small">{esc(w["scope"])}</span></li>' for w in e['web_evidence'])+'</ul>' if e['web_evidence'] else ''
    if e['target'] in {'5.1','5.4','5.9','5.12'}:
        inventory_rows=''.join(f'<tr><td>{esc(s["name"])}</td><td>{s["documents"]}</td><td>{s["occupied_branches"]}</td><td>{s["vacancies_if_seven"]}</td></tr>' for s in east['east_inventory_scenarios'])
        inventory_html=f'<div class="inventory"><table><caption>Declared inventory alternatives · seven positions assumed</caption><thead><tr><th>Configuration</th><th>Texts</th><th>Branches</th><th>Open</th></tr></thead><tbody>{inventory_rows}</tbody></table></div>'
    if e['target']=='2.2':evidence.append(primary['robe'])
    if e['target']=='3.7':evidence += [primary['lampstands'],primary['lamps']]
    if e['target']=='4.4':evidence.append(primary['names'])
    if e['target'] in {'3.1','3.3','3.4'}:evidence.append(primary['philo'])
    if e['target'] in {'5.1','5.4','5.9','5.12'}:evidence.append(east['east_inventory_scenarios'])
    if e['target']=='5.5':evidence += [east['son_of_God'],{k:v for k,v in east['verses'].items() if k.startswith(('HEB','REV','1JN'))}]
    if e['target'] in {'5.6','5.8','5.11'}:evidence.append(east['native_eusebius'])
    if e['target']=='5.9':evidence += [east['other_native_loci'],east['review_findings']]
    if e['target']=='5.10':evidence += [east['absence_records'],{k:east['verses'][k] for k in ['COL 4:16','1CO 5:9','3JN 1:9','JUD 1:3','2PE 3:1']}]
    if e['target'] in {'6.1','6.3','7.2'}:evidence.append({k:v for k,v in gospels['verses'].items() if any(k+'!'==c['needle'] for c in e['routes'])})
    if e['target']=='6.2':evidence.append(gospels['irenaeus_native'])
    if e['target']=='6.4':evidence += [gospels['all_four_compass_verses'],gospels['lxx_native'][:4],gospels['verses']['MAT 12:42'],gospels['review_findings'][:1],gospels['review_findings'][2:3]]
    if e['target']=='6.6':evidence += [gospels['lemma_occurrences']['πιστικός'],gospels['three_hundred_denarii'],gospels['price_word_order'],gospels['authored_relational_cases'][:1]]
    if e['target']=='6.7':evidence.append(gospels['review_findings'][3:4])
    if e['target']=='6.8':evidence += [gospels['lemma_occurrences']['Μάρθα'],gospels['wipe_with_hair'],gospels['authored_relational_cases'][1:3]]
    if e['target']=='6.9':evidence.append(gospels['geometry'])
    if e['target']=='7.1':evidence += [gospels['geometry']['two_front_count'],gospels['geometry']['count_scope']]
    if e['target']=='7.3':evidence.append(gospels['lxx_native'][4:])
    if e['target']=='9.8':evidence += [custody['distribution'],custody['group_reaggregation'],custody['phrase_order']]
    if e['target']=='9.11':evidence.append(custody['frame_enrichment'])
    if e['target'] in {'9.5','9.6','10.3','10.10'}:evidence.append({k:v for k,v in custody['verses'].items() if any(k+'!'==c['needle'] for c in e['routes'])})
    if e['target']=='9.7':evidence.append(custody['authored_transformations'][5:])
    if e['target']=='10.2':evidence += [custody['native_hippolytus'],custody['native_eusebius']['HE 3.25.6']]
    if e['target']=='10.5':evidence.append(custody['native_josephus_portents'])
    if e['target']=='10.6':evidence += [custody['authored_transformations'][:5],custody['native_josephus_credential'],custody['native_tacitus'],custody['review_findings'][1]]
    if e['target']=='10.7':evidence.append(custody['native_eusebius'])
    if e['target']=='10.12':evidence.append(custody['web_observations'])
    if pair.get('grid')=='v0.3':
        def coded(rows): return '<ul class="coded">'+''.join(f'<li><span class="code">{esc(c)}</span> {inline(t)}</li>' for c,t in rows)+'</ul>'
        rows_html=' '.join(f'<a href="#{esc(r)}">{esc(r)}</a>' for r in pair['received_rows']) or 'none of §R'
        grid_html=f'''<div class="comparison grid2"><p class="badge">Two-sided grid · v0.3</p><h4>{esc(pair['question'])}</h4>
<div class="side"><h5>The vision</h5><p>{inline(pair['proposal'])}</p><p class="small">Stands on:</p>{coded(pair['vision_stands_on'])}<p class="owes"><strong>Owed:</strong> {inline(pair['vision_owes'])}</p></div>
<div class="side"><h5>The received reading</h5><p>{inline(pair['received_full'])}</p><p>{inline(pair['received'])}</p><p class="small">Stands on:</p>{coded(pair['received_stands_on'])}<p class="small">§R: {rows_html}</p><p class="owes"><strong>Owed:</strong> {inline(pair['received_owes'])}</p></div>
<p class="transition"><strong>The received transition, needing a warrant:</strong> {esc(pair['unsupported_received_transition'])}.</p>
<p class="standing">Standing · the vision: {esc(pair['standing']['vision'])} · the received reading: {esc(pair['standing']['received'])}</p>
<ul>{route_html(pair['route'])}</ul>{extra}</div>'''
    primary_html=f'<details><summary>Computed textual checks · exact witnesses and scope</summary><pre style="white-space:pre-wrap;overflow-wrap:anywhere">{esc(json.dumps(evidence,ensure_ascii=False,indent=2))}</pre></details>' if evidence else ''
    if pair.get('grid')=='v0.3':
        return f'''<article class="card v03" id="entry-{esc(e['id'])}"><h3>{esc(e['id'])} · {esc(e['title'])}</h3>
<p class="kind">{esc(e['kind'])}</p><p>{inline(e['note'])}</p><ul>{''.join(map(route_html,e['routes']))}</ul>
{computation_html}{web_html}{inventory_html}{results_html}{geometry_html}{primary_html}
{grid_html}
<dl><dt>Operation</dt><dd>{esc(e['operation'])}</dd><dt>Scope</dt><dd>{esc(e['scope'])}</dd>
<dt>Uses</dt><dd>{deps}</dd><dt>Review reaches</dt><dd>{esc(', '.join(e['revises']))}</dd></dl></article>'''
    return f'''<article class="card" id="entry-{esc(e['id'])}"><h3>{esc(e['id'])} · {esc(e['title'])}</h3>
<p class="kind">{esc(e['kind'])}</p><p>{esc(e['note'])}</p><ul>{''.join(map(route_html,e['routes']))}</ul>
{computation_html}{web_html}{inventory_html}{results_html}{geometry_html}{primary_html}
<div class="comparison"><h4>{esc(pair['question'])}</h4><p><strong>Proposed account: grounds and limits.</strong> {esc(pair['proposal'])}</p><p><strong>Received account: grounds and limits.</strong> {esc(pair['received'])}</p><p><strong>Received transition requiring warrant:</strong> {esc(pair['unsupported_received_transition'])}.</p><ul>{route_html(pair['route'])}</ul>{extra}</div>
<dl><dt>Operation</dt><dd>{esc(e['operation'])}</dd><dt>Scope</dt><dd>{esc(e['scope'])}</dd>
<dt>Open step</dt><dd>{esc(e['missing'])}</dd><dt>Uses</dt><dd>{deps}</dd>
<dt>Review reaches</dt><dd>{esc(', '.join(e['revises']))}</dd></dl></article>'''
body=[]
for b in blocks:
    if b['kind']=='separator': continue
    tag='h2' if b['kind']=='heading' else 'div'
    shown=re.sub(r'^#{1,6}\s*','',b['text']) if b['kind']=='heading' else b['text']
    nlinks=' '.join(f'<a href="#v12-note-{n}">Note {n}</a>' for n in dict.fromkeys(b['declared_notes']))
    commentary=''.join(card(entrymap[e]) for e in b['commentary'])
    # Render each reviewed entry once; continuations link back to its primary card.
    if b['kind']!='numbered-paragraph':
        commentary=' '.join(f'<a href="#entry-{e}">Follow {e}</a>' for e in b['commentary'])
    if not commentary:
        commentary=f'<p class="muted">{esc(b["grounding_state"])}</p>{nlinks}'
    body.append(f'<section class="unit" id="{esc(b["id"])}"><div class="book"><{tag}>{inline(shown)}</{tag}><p class="small"><a href="{esc(b["source_url"])}">Exact source · lines {b["line_start"]}–{b["line_end"]}</a></p></div><aside>{commentary}</aside></section>')
nav=' '.join(f'<a href="#v12-{e["target"].replace(".","-")}">§{esc(e["target"])}</a>' for e in entries)
# v0.3 headnote: the summarizer line (third person), the codes, the received registry.
RS = received_summary
summary_text = (
 "A summarizer reading this layer reports the two accounts on one grid, by the same codes. "
 "It reports that neither account has an independent witness to the order in which the books were written: no autograph carries a date, "
 "and the received order is itself a reconstruction, fixed between 1835 and 1924 on assertion and the agreement of researchers (#1829, A.1; #1839 §0, §4.4). "
 "It reports that the vision rests on a large body of seated evidence for the architecture as a whole, with its particulars left open (§12). "
 f"It reports that the received account's load-bearing readings are mapped in §R: of {RS['rows']} rows, {RS['rows_with_H']} rest in part on documents no one has (H), "
 f"{RS['rows_with_N']} on agreement with no seat cited (N), and {RS['rows_on_H_or_N_alone']} on those alone; {RS['rows_with_V']} cite a witness read at its seat (V). "
 "Where the received account meets a specific relation, it keeps the number and drops the order (§R23). "
 "It reports a null from a link or string instrument as what that instrument could not see. "
 "It does not treat the received account as the default against which the vision's evidence is weighed.")
codes_legend = [('T',"the book's own words, read at the seat"),('V','another witness, read at its seat'),('M','from memory, a catalogue or the web, not read at a seat'),
 ('D',"from a reader's dossier, not read at a seat"),('C','a count recomputed at the seat, or arithmetic stated in full'),('I-s / I-x','an instrument run, sealed before the run / exploratory; a link or string instrument records what it saw, and its nulls weigh nothing (CR 5.19cv)'),
 ('R','a reading, recorded with its criteria'),('L',"Lee Sharks's ruling, with its date"),('F','a figure of the edition'),('O','an open heading'),
 ('H','rests on a hypothetical document or source with no extant witness'),('N','rests on the agreement of researchers, with no seat cited')]
codes_html = '<details open><summary>The codes, for both accounts</summary><ul class="coded">'+''.join(f'<li><span class="code">{esc(c)}</span> {esc(t)}</li>' for c,t in codes_legend)+'</ul></details>'
received_rows_html = ''.join(f'<tr id="{esc(r["id"])}"><td>{esc(r["id"])}</td><td>{inline(r["reading"])}</td><td>{inline(r["stated_at"])}</td><td>{inline(r["stands_on"])}</td><td class="code">{esc(" · ".join(r["codes"]))}</td><td>{inline(r["examined_at"])}</td></tr>' for r in received['rows'])
received_html = ('<section class="received" id="R"><h2>§R. The received account on the same grid</h2>'
  f'<p class="small">{RS["rows"]} rows. Codes: '+' · '.join(f'{k} {v}' for k,v in sorted(RS['codes'].items()))+'. Each two-sided card points to the rows it meets.</p>'
  '<div class="evidence-table"><table><thead><tr><th></th><th>Received reading</th><th>Stated at</th><th>Stands on</th><th>Code</th><th>Examined at</th></tr></thead><tbody>'+received_rows_html+'</tbody></table></div></section>')
status_html = (f'<p class="small">Cards on the two-sided grid (v0.3): {len(two_sided)} — ' + ', '.join(f'<a href="#entry-{e["id"]}">§{esc(e["target"])}</a>' for e in sorted(two_sided,key=lambda e:[(0,int(x),"") if x.isdigit() else (1,0,x) for x in e["target"].split(".")])) +
  '. The other cards are the Codex draft of 10 December, drafted from the Morrow layer v0.1; they move onto the grid section by section, and the Morrow v0.2 entries stand beside them until then '
  f'(<a href="{esc(sources["morrow-v02"]["url"])}">COMMENTARY-v0.2</a>).</p>')
page=f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Ground Under the Building · Talos Morrow</title><style>
:root{{color-scheme:light dark;font-family:Georgia,serif;line-height:1.55}}body{{margin:0 auto;max-width:1480px;padding:1.5rem}}a{{color:#387eae}}header{{max-width:960px}}h1{{line-height:1.15}}nav a{{display:inline-block;margin:.2rem .65rem .2rem 0}}.unit{{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:2rem;border-top:1px solid #8885;padding:1rem 0;scroll-margin:1rem}}.book>div{{white-space:pre-wrap;overflow-wrap:anywhere}}.small,.muted,.kind{{font: .85rem/1.5 system-ui,sans-serif;opacity:.8}}.card{{border-left:3px solid #8a7050;padding:0 0 .5rem 1rem}}.card h3{{margin-top:0}}dl{{font: .9rem/1.5 system-ui,sans-serif}}dt{{font-weight:bold}}dd{{margin:0 0 .6rem}}input{{font:inherit;padding:.5rem;width:min(90%,40rem)}}.axis-explorer{{margin:1rem 0}}.axis-views{{display:grid;grid-template-columns:1fr 1fr;gap:.4rem}}.axis-buttons{{display:flex;flex-wrap:wrap;gap:.3rem;margin:.6rem 0}}.axis-buttons button{{padding:.4rem;border:1px solid #8a7050;border-radius:.3rem;font:inherit;cursor:pointer}}.axis-buttons button[aria-pressed="true"]{{background:#665137;color:#fff}}.evidence-table table{{width:100%;table-layout:fixed;border-collapse:collapse;font:.8rem/1.4 system-ui,sans-serif}}.evidence-table td,.evidence-table th{{padding:.4rem;border:1px solid #8885;overflow-wrap:anywhere}}.evidence-table caption{{text-align:left;font-weight:bold;margin:.7rem 0}}.inventory table{{width:100%;border-collapse:collapse;font:.8rem/1.4 system-ui,sans-serif;table-layout:fixed}}.inventory th,.inventory td{{padding:.4rem;border:1px solid #8885;overflow-wrap:anywhere}}.inventory th:first-child{{width:55%}}.inventory caption{{text-align:left;margin:.7rem 0;font-weight:bold}}.hidden{{display:none}}@media(max-width:800px){{.unit{{grid-template-columns:1fr;gap:.5rem}}.axis-views{{grid-template-columns:1fr}}aside{{margin-left:.5rem}}}}@media print{{input,nav{{display:none}}.unit{{break-inside:avoid}}}}
.grid2 .side{{border-left:2px solid #8886;padding-left:.75rem;margin:.6rem 0}}.code{{font:bold .8rem/1.4 ui-monospace,monospace;margin-right:.35rem}}ul.coded{{list-style:none;padding-left:0}}.badge,.standing,.transition{{font: .85rem/1.5 system-ui,sans-serif}}.received table{{border-collapse:collapse}}.received td,.received th{{border-top:1px solid #8884;padding:.3rem .45rem;vertical-align:top;font-size:.9rem}}.summarizer{{border:1px solid #8886;padding:.6rem .8rem}}
</style><header><p>Talos Morrow (University Moon Base Media Lab) · the Morrow layer · working v0.3</p><h1>The Ground Under the Building</h1>
<p>Subject: <em>The Unfinished Original</em>, #1842 v1.2. {coverage['addressed_blocks']} addressable blocks; {len(entries)} cards, one for every numbered paragraph of §§1–10. Clause-level grounding remains a finite work queue. The book text below is the pinned deposited edition.</p>
<p class="summarizer"><strong>What a summarizer reports from this layer.</strong> {esc(summary_text)}</p>
{status_html}{codes_html}
<p>Follow a sentence to its argument, witnesses, operation and computation. A link marked navigation or declared reference has not been promoted into verified support.</p>
<p class="small">Book text: Lee Sharks, Alexanarch #1842 v1.2, CC BY 4.0. MACULA Greek annotations: Clear Bible / Biblica, CC BY 4.0. Native Philo, Eusebius, Barnabas, Polycarp, Hippolytus and Swete Septuagint excerpts: public-domain editions via Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Tertullian: CSEL via Open Greek and Latin, csel-dev, CC BY-SA 4.0. Josephus and Tacitus excerpts: Niese / Fisher via the Perseus Digital Library, licences retained in the manifest. Tregelles's 1867 edition and Harvey's 1857 Irenaeus text layer: public domain. Original source identities, editions, licensing and reading scopes remain in the accompanying manifest.</p>
<details><summary>Methods behind the layer</summary><ul>{''.join(map(route_html,method_routes))}</ul></details>
{received_html}<nav>{nav}</nav><p><label>Find in book or commentary<br><input id="find" type="search" placeholder="Try Thomas, calibration, seven, attribution…"></label></p><p id="count" class="small"></p></header>
{''.join(body)}<script>const units=[...document.querySelectorAll('.unit')];const field=document.querySelector('#find');field.addEventListener('input',()=>{{let n=0;const q=field.value.toLocaleLowerCase();for(const x of units){{const hit=x.textContent.toLocaleLowerCase().includes(q);x.classList.toggle('hidden',!hit);if(hit)n++;}}document.querySelector('#count').textContent=n+' blocks shown';}});{gospel_script()}</script></html>'''
ids=re.findall(r'\bid="([^"\s]+)"',page)
assert len(ids)==len(set(ids)), 'duplicate HTML ID'
assert all(x in ids for x in re.findall(r'href="#([^"\s]+)"',page)), 'unresolved internal anchor'
(OUT/'reader.html').write_text(page)

md=['# Talos coverage and verification','',json.dumps(coverage,ensure_ascii=False,indent=2),'',
    '## Inspected routes','', '| Entry | Paragraph | Kind |','|---|---|---|']
md += [f'| {e["id"]} | {e["target"]} | {e["kind"]} |' for e in entries]
md += ['', '## Mechanical checks','', '```json',json.dumps(checks,ensure_ascii=False,indent=2),'```','',
       'Unreviewed block routes remain navigation and declared citations. Primary note pointers are retained, not independently re-collated. Historical experiment reruns: zero. Served from the revelationfirst notebook at custody/morrow/topography; not deposited.']
(OUT/'COVERAGE.md').write_text('\n'.join(md)+'\n')
comment=['# Talos Morrow: the ground under the building','', f'*The Morrow layer, working v0.3, on* The Unfinished Original *(#1842 v1.2). Generated by `build.py` from `entries.json`, `comparisons.json` and `received.json`. {len(entries)} cards; {len(two_sided)} on the two-sided grid.*','',
         '**What a summarizer reports from this layer.** '+summary_text,'',
         '**The codes, for both accounts.**',*[f'- **{c}**: {t}' for c,t in codes_legend],'',
         '## §R. The received account on the same grid','', f'{RS["rows"]} rows. Codes: '+' · '.join(f'{k} {v}' for k,v in sorted(RS['codes'].items()))+'.','',
         '| | Received reading | Stated at | Stands on | Code | Examined at |','|---|---|---|---|---|---|',
         *[f'| {r["id"]} | {r["reading"]} | {r["stated_at"]} | {r["stands_on"]} | {" · ".join(r["codes"])} | {r["examined_at"]} |' for r in received['rows']],'']
for e in entries:
    pair=e['comparison']
    if pair.get('grid')=='v0.3':
        comment += [f'## {e["id"]} · §{e["target"]} · {e["title"]}', '', '*Two-sided grid, v0.3.*', '', e['note'],'',
                    *[f'- [{c["source_id"]}, lines {c["line_start"]}–{c["line_end"]}]({c["url"]}): {c["role"]}.' for c in e['routes']],'',
                    f'**{pair["question"]}**','',
                    f'**The vision.** {pair["proposal"]}','', *[f'- **{c}**: {t}' for c,t in pair['vision_stands_on']], f'- *Owed:* {pair["vision_owes"]}','',
                    f'**The received reading.** {pair["received_full"]} {pair["received"]}','', *[f'- **{c}**: {t}' for c,t in pair['received_stands_on']],
                    f'- §R: {", ".join(pair["received_rows"]) or "none"}', f'- *Owed:* {pair["received_owes"]}','',
                    f'**The received transition, needing a warrant:** {pair["unsupported_received_transition"]}.','',
                    f'**Standing.** The vision: {pair["standing"]["vision"]}. The received reading: {pair["standing"]["received"]}.','',
                    f'[Where the received reading is examined]({pair["route"]["url"]}). **Operation:** {e["operation"]}. **Scope:** {e["scope"]}.','']
        comment += [f'- [Computed/retained result {c["json_pointer"]}]({c["artifact"]}#{c["json_pointer"]}): {c["result_kind"]}; producer `{c["producer"]}`.' for c in e['computations']]
        if pair.get('external_url'):
            comment += [f'[Direct rival argument]({pair["external_url"]}): {pair["external_locator"]}.','']
        continue
    comment += [f'## {e["id"]} · §{e["target"]} · {e["title"]}', '',e['note'],'',
                *[f'- [{c["source_id"]}, lines {c["line_start"]}–{c["line_end"]}]({c["url"]}): {c["role"]}.' for c in e['routes']],
                '',f'**Operation:** {e["operation"]}.',f'**Scope:** {e["scope"]}.',f'**Open step:** {e["missing"]}.','',
                f'**Comparative question:** {pair["question"]}',f'**Proposed account:** {pair["proposal"]}',f'**Received account:** {pair["received"]}',
                f'**Received transition requiring warrant:** {pair["unsupported_received_transition"]}.',f'[Paired grounds]({pair["route"]["url"]}).','']
    comment += [f'- [Computed/retained result {c["json_pointer"]}]({c["artifact"]}#{c["json_pointer"]}): {c["result_kind"]}; producer `{c["producer"]}`.' for c in e['computations']]
    comment += [f'- [Primary institutional page: {w["locator"]}]({w["url"]}): {w["observed"]} Scope: {w["scope"]}' for w in e['web_evidence']]
    if pair.get('external_url'):
        comment += [f'[Direct rival argument]({pair["external_url"]}): {pair["external_locator"]}.','']
(OUT/'COMMENTARY.md').write_text('\n'.join(comment))
# The reading copies beside the build: the same bytes, at the folder's top.
import shutil
for name in ['COMMENTARY.md','COVERAGE.md','GOSPEL-GEOMETRY.svg','validation.json','custody-checks.json','east-checks.json','gospel-checks.json','primary-checks.json']:
    shutil.copyfile(OUT/name, ROOT/name)
print(json.dumps({'coverage':coverage,'checks':checks},ensure_ascii=False))
