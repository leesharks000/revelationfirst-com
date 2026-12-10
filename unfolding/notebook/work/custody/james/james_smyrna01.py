#!/usr/bin/env python3
"""JAMES-SMYRNA-01: witnessed reading dossier plus a limited surface-text audit.

This does NOT run LINKS, rank a mapping, infer direction, or supply semantic
annotations. The relations below are reader judgments, not outputs of the
surface-text predicates. Reproduce with the pinned inputs in the output manifest:

python james_smyrna01.py --corpus-dir /path/to/frame-corpus-inputs \
    --derivation /path/to/unfolding/james/derivation.json
"""
import argparse
import hashlib
import json
import re
import unicodedata
from pathlib import Path

HEAD = '20c28c08789d1e5a5791b21a27a7fbfd4da37fa1'
CORPUS_HEAD = 'bb9ae0e293d08e107b0f12eb0b51258dabebc863'
DERIVATION_SHA256 = 'f936fbcbe1efe3fb9ea927c66532f5c9de8d712392fc182bcceafd8e0b22fdb4'
ROWS = []


def edge(key, scope, title, james, revelation, kinds, kept, changed, limits,
         standing='existing reading, wording checked'):
    ROWS.append(dict(id=key, scope=scope, title=title, james=james,
                     revelation=revelation, evidence_kinds=kinds, kept=kept,
                     changed=changed, limits=limits, standing=standing))


edge('S01', 'Smyrna', 'Trial, fidelity and the life-crown', ['1:12'], ['2:10'],
     ['same phrase', 'trial/reward relation', 'promise speech-act transform'],
     'Trial endured, fidelity/approval, receipt of the crown of life.',
     'I will give you becomes he will receive what he promised; faithful unto death becomes enduring trial and becoming approved.',
     'The speech-act change fits the proposed unfolding. A future promise and retrospective promise do not alone establish historical direction.')
edge('S02', 'Smyrna', 'Testing expanded into endurance', ['1:2-4'], ['2:9-10'],
     ['same word family', 'trial/endurance relation'],
     'Affliction/testing borne by the addressed community.',
     'A predicted ordeal becomes instruction about testing faith, endurance and completion.',
     'Endurance is explicit elsewhere in Revelation, notably Ephesus and Philadelphia; it is not the printed word in Smyrna.')
edge('S03', 'Smyrna', 'The materially poor are rich', ['1:9-11', '2:5'], ['2:9'],
     ['same word family', 'economic inversion'],
     'Poverty and riches are joined in a reversal of material valuation.',
     'You are rich becomes God chose the poor to be rich in faith and heirs; the rich are also separately humbled.',
     'James adds election, faith and kingdom inheritance. The relation is richer than a shared poor/rich pair, but not exclusive to these texts.')
edge('S04', 'Smyrna', 'The contested assembly becomes your assembly', ['2:2'], ['2:9'],
     ['same word', 'assembly designation transform'],
     'The gathering is designated synagoge.',
     'A hostile assembly is contrasted with the readers own assembly, inside which status discrimination occurs.',
     'Ownership and evaluation change; this is not identification of the two assemblies. Philadelphia repeats Smyrna’s hostile-assembly formula.')
edge('S05', 'Smyrna', 'Crown promise joined to kingdom inheritance', ['1:12', '2:5'], ['2:10'],
     ['same phrase', 'internal repeated promise clause', 'distributed/fused relation'],
     'James repeats epēngeilato tois agapōsin auton after both the crown and the kingdom.',
     'The life-crown is articulated again as inheritance of the kingdom in the poor/rich passage.',
     'The repeated clause is internal James evidence. Kingdom and those who love him are additions to Smyrna; this row is dependent on S01, not a second independent crown witness.')
edge('S06', 'Smyrna', 'Custody and blasphemy reassigned to the rich', ['2:6-7'], ['2:9-10'],
     ['same word family', 'coercion relation', 'agent/setting transform'],
     'The addressed group suffers coercion and blasphemy of its religious identity.',
     'The devil casts into prison; rich oppressors drag the readers into courts. Blasphemy becomes a verb whose agents are those oppressors.',
     'Courts are not prison and the devil is not identified with the rich. The proposed relation preserves the persecutor/victim structure while changing its actors and setting.')
edge('S07', 'Smyrna', 'The agency of testing is argued over', ['1:13-15', '4:7'], ['2:10'],
     ['same word family', 'agency contrast'],
     'Testing, the devil and the danger of death belong to the field.',
     'James denies God tempts and gives desire an internal causal chain; elsewhere it commands resistance to the devil.',
     'Do not replace devil with desire as if James has eliminated the devil. Rev 2:10 and Jas 1:14 assign different immediate agents; neither passage states the other’s causal explanation.',
     'Existing trial reading reviewed; Jas 4:7 added as contextual check, not claimed as an old mapped emission')
edge('S08', 'Smyrna', 'Hearing becomes doing', ['1:19-25'], ['2:10-11'],
     ['same word family', 'reception/conduct relation'],
     'A hearing imperative is joined to required conduct.',
     'Hear what the Spirit says and become faithful are read against hear/do and become doers.',
     'Hearing closes all seven letters and become is common. The mirror, perfect law and liberty are not explained by this link.')
edge('S09', 'Smyrna', 'A claimed identity tested against conduct', ['1:26', '2:14'], ['2:9'],
     ['claim/contradiction relation'],
     'What someone says or seems to be is tested against what is actually the case.',
     'The false identity claim becomes claimed religion without a controlled tongue or claimed faith without works.',
     'No specifically Jewish claim transfers. Ephesus 2:2 and Philadelphia 3:9 also have claim/not-being formulas; weak discrimination on its own.')
edge('S10', 'Smyrna', 'Endurance receives exempla', ['5:7-11'], ['2:10'],
     ['endurance/reward relation', 'exemplification'],
     'An ordeal is to be borne to its term.',
     'Farmers, prophets and Job teach patience until the Lord’s coming.',
     'The ten days are absent. Job and agricultural patience have their own materials; this is a broad proposed expansion, not recovery of those particulars.')
edge('S11', 'Smyrna', 'The closing escape from death', ['1:15', '5:19-20'], ['2:11'],
     ['death/rescue relation'],
     'Death is the adverse outcome from which someone can be spared.',
     'Victory and immunity from second death become turning a sinner back and saving a soul from death.',
     'James never calls this second death. Sin, conversion and covering sins are not supplied by Rev 2:11.')

edge('W01', 'whole Revelation', 'The rich called wretched', ['5:1'], ['3:17'],
     ['same word families', 'wealth/judgment relation'],
     'Riches coexist with wretchedness.',
     'Laodicea’s self-deception becomes an address announcing misery to the rich.',
     'James supplies exploitation and social judgment. This is a nearer rich/wretched witness than Smyrna alone.')
edge('W02', 'whole Revelation', 'Gold and fire', ['5:2-3'], ['3:18'],
     ['same word families', 'wealth/fire relation', 'function contrast'],
     'Gold, clothing and fire occur in an evaluation of wealth.',
     'Gold refined by fire, offered as remedy, becomes corroded wealth whose corrosion consumes flesh like fire.',
     'Do not call both scenes purification: their functions differ. 1 Pet 1:7 is an explicit NT comparator; Matt 6:19-20 also matters for decaying treasure.')
edge('W03', 'whole Revelation', 'One mouth and the sweet/bitter contrast', ['3:9-12'], ['10:9-10'],
     ['same word families', 'paired opposites', 'container/function transform'],
     'Mouth, sweetness and bitterness are coordinated.',
     'An eaten book is sweet in the mouth and bitter in the belly; James prohibits blessing and cursing from one mouth and asks about opposed waters from one spring.',
     'One object, two bodily sites and sequence are changed into one outlet and incompatible outputs. The argument in James is not identical to the seer’s experience. Ezekiel’s book-eating scene is a required upstream comparator, not searched here.')
edge('W04', 'whole Revelation', 'Horses and bridles', ['3:2-3'], ['14:20'],
     ['same words', 'object relation', 'function transform'],
     'Bridles are explicitly associated with horses.',
     'A height marking blood’s reach becomes the device used to direct a horse, then a model for controlling tongue and body.',
     'The bridle’s control function is not enacted in Rev 14:20. A rare object-pair is established; deriving James’s whole analogy needs more than that rarity.')
edge('W05', 'whole Revelation', 'Oath performed and oath prohibited', ['5:12'], ['10:6'],
     ['same word families', 'oath relation', 'polarity and actor change'],
     'Swearing is coordinated with heaven and earth.',
     'The angel swears by their living creator; the community is told not to swear by heaven or earth and to speak yes/yes and no/no.',
     'Actor and object of the oath differ. Matthew 5:33-37 is the closer extended verbal/instructional comparator. Putting all terms in one verse is an address artifact, not evidence of priority.')
edge('W06', 'whole Revelation', 'Rain withheld and a three-and-a-half-year term', ['5:17-18'], ['11:2-6'],
     ['same word families', 'prophetic drought relation', 'duration equivalence'],
     'Prophetic power/prayer withholds rain on earth; three and a half years corresponds numerically to forty-two months.',
     'Two unnamed witnesses have authority; James names Elijah, stresses shared humanity and prayer, then tells of rain returning.',
     'Rev 11:2’s forty-two months qualifies trampling; 11:3 gives the witnesses 1260 days. Do not silently attach 11:2’s number to 11:6. Luke 4:25 explicitly joins Elijah, shut heaven and three years/six months; 1 Kings 17-18 remains an upstream comparator.')
edge('W07', 'whole Revelation', 'Persons as firstfruits', ['1:18'], ['14:4'],
     ['same word', 'human/harvest metaphor', 'agency transform'],
     'People are designated firstfruits in relation to God.',
     'Redeemed followers of the Lamb become people born through the word of truth, firstfruits of God’s creatures.',
     'Human firstfruits also occur outside Revelation, for example Rom 16:5 and 1 Cor 16:15. Birth, word of truth and creatures need their own account.')
edge('W08', 'whole Revelation', 'The harvest cry becomes the harvesters’ grievance', ['5:4'], ['14:15'],
     ['same word families', 'cry/harvest relation', 'agent/receiver/function transform'],
     'A cry and reaping are joined.',
     'An angel cries to the reaper to harvest; withheld wages cry and the reapers’ cries enter the Lord’s ears.',
     'The commanded executor becomes the injured workers; commanding harvest becomes demanding redress. Torah’s wage/cry legislation is a required comparator, not searched here.')
edge('W09', 'whole Revelation', 'Trade, rich merchants and judgment', ['4:13-17', '5:1-3'], ['18:3', '18:11-19'],
     ['same word family', 'commerce/wealth/judgment relation'],
     'Trade, a city, profit/wealth and its collapse are related.',
     'Merchants lament a fallen city; James addresses prospective traders and condemns presumptuous plans, then addresses the rich.',
     'Do not silently fuse James’s traders and rich landowners as one explicit group. Vapor and if the Lord wills are not explained by the commerce parallel.')
edge('W10', 'whole Revelation', 'Lament made imperative', ['4:8-9', '5:1'], ['18:11', '18:15', '18:19'],
     ['same word families', 'lament relation', 'mood transform'],
     'Weeping and mourning are held together.',
     'Reported lament becomes an imperative to mourn/weep; merchants’ catastrophe is read against repentance and impending misery.',
     'The imperative begins in 4:8 in this Nestle file, standard modern 4:9. Luke 6:25 and Mark 16:10 are explicit NT comparators.')
edge('W11', 'whole Revelation', 'Faith and works', ['2:14-26'], ['2:19'],
     ['same words', 'faith/conduct relation'],
     'Faith and works are coordinated.',
     'A commendation is read against the argument that works complete faith.',
     'Low specificity. Abraham, Isaac and Rahab are not explained by this relation. Hebrews 11 and Romans 3-4 must be compared; the named exempla retain their scriptural sources.')

edge('N01', 'new candidate', 'The mouth as a small destructive power', ['3:1-10'], ['9:17-19', '11:5', '13:5-6'],
     ['mouth/fire relation', 'boasting speech', 'scale/agent transform'],
     'A mouth is an organ of power and destruction; great speech is associated with danger.',
     'Horses’ mouths emit deadly fire, witnesses’ mouths consume enemies, and a beast’s mouth speaks great things/blasphemy; James makes the tongue boast greatly and set the body/life ablaze.',
     'This gathers several distinct scenes and moral valuations; it does not recover one specific scene or the ship/rudder analogy. Rom 3:13-14 supplies a nearer tongue/poison/mouth-curse comparator. Keep residue open.',
     'new exploratory comparison; not a sealed prediction or accepted residue closure')
edge('N02', 'new candidate', 'Standing at the door', ['5:9'], ['3:20'],
     ['same word families', 'threshold/arrival relation', 'role transform'],
     'Behold, standing and door(s) form an arrival image.',
     'The visitor offering a shared meal is read against the judge standing before the doors.',
     'Matt 24:33 and Mark 13:29 also have imminent arrival at doors. Singular/plural, posture and the role of the approaching figure differ.',
     'new exploratory comparison; no source exclusivity or priority assigned')

# A continuous inventory ensures that five historical residue topics are never
# mistaken for all the verses that a total James account still has to explain.
INVENTORY = [
 ('1:1', 'frame', 'Prescript; no distinctive recovery of Smyrna’s first/last or dead/alive titles.'),
 ('1:2-4', 'core', 'Trial and endurance; S02.'),
 ('1:5-8', 'open', 'Asking wisdom, doubting, sea-wave and double-mindedness.'),
 ('1:9-12', 'core', 'Poverty inversion and life-crown; S01/S03. Flower/grass imagery still needs an account.'),
 ('1:13-15', 'qualified', 'Agency of temptation; S07. The desire/sin/death birth sequence is additional material.'),
 ('1:16-18', 'partial', 'Firstfruits W07; Father of lights and invariability remain open.'),
 ('1:19-25', 'qualified', 'Hearing/doing S08; mirror, perfect law and liberty remain open.'),
 ('1:26-27', 'partial', 'Claim/conduct S09 and bridling; orphans/widows and unspotted religion need an account.'),
 ('2:1-7', 'core', 'Dense local cluster S03-S06; not every detail of dress/seating is thereby derived.'),
 ('2:8-13', 'open', 'Royal law, love command, commandments and mercy/judgment.'),
 ('2:14-26', 'partial', 'Claim/conduct and faith/works; needy bodies, demons and named exempla remain to explain.'),
 ('3:1-12', 'partial', 'Bridle and sweet/bitter W03/W04; destructive mouth N01 is only a candidate; ships/rudder remain open.'),
 ('3:13-18', 'open', 'Wisdom from above/below and its qualities; do not manufacture a sevenfold match.'),
 ('4:1-6', 'open', 'Desire, internal war, adulteresses, world friendship, scripture and grace.'),
 ('4:7-10', 'partial', 'Devil S07 and lament W10; purification, double-mindedness and humiliation/exaltation need further reading.'),
 ('4:11-12', 'open', 'Slandering/judging, one lawgiver and judge.'),
 ('4:13-17', 'partial', 'Commerce W09; vapor, Lord willing, boasting and culpable omission remain open.'),
 ('5:1-6', 'partial', 'Wealth/judgment and harvest cry W01/W02/W08/W09; not a derivation of every accusation.'),
 ('5:7-11', 'qualified', 'Endurance S10; door N02 remains a candidate; farmer, prophets and Job need their own accounts.'),
 ('5:12', 'whole-book relation', 'Oath W05; Matthew comparator retained.'),
 ('5:13-16', 'open', 'Prayer, praise, elders, anointing, healing and confession.'),
 ('5:17-18', 'whole-book relation', 'Drought W06; Luke and scripture comparators retained.'),
 ('5:19-20', 'qualified', 'Rescue from death S11, without the second-death specification.'),
]


def addresses(spec):
    c, a, b = re.fullmatch(r'(\d+):(\d+)(?:[-–](\d+))?', spec).groups()
    return [f'{c}:{i}' for i in range(int(a), int(b or a) + 1)]


def normalize(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower())
                if not unicodedata.combining(c))
    return ' '.join(re.findall(r'[α-ω]+', s))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--corpus-dir', type=Path, required=True)
    ap.add_argument('--derivation', type=Path, required=True)
    ap.add_argument('--output', type=Path, default=Path(__file__).with_name('JAMES-SMYRNA-01.json'))
    args = ap.parse_args()
    manifest = json.loads((args.corpus_dir / 'inputs.json').read_text())
    nt = [r for r in manifest if r['seat'] == 'gnt-nestle1904']
    if len(nt) != 27:
        raise ValueError('The literal audit requires all 27 manifest NT books')
    corpus, files, text = [], [], {}
    for r in sorted(nt, key=lambda r: r['cacheName']):
        p = args.corpus_dir / r['cacheName']
        raw = p.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if digest != r['sha256']:
            raise ValueError(f'Input checksum mismatch: {p}')
        files.append(dict(file=p.name, sha256=digest, bytes=len(raw), url=r['url']))
        for line in raw.decode().splitlines():
            ref, greek = line.split('\t', 1)
            corpus.append((ref, greek, normalize(greek)))
            book, cv = ref.split(' ')
            text[(book, cv)] = greek
    d_raw = args.derivation.read_bytes()
    if hashlib.sha256(d_raw).hexdigest() != DERIVATION_SHA256:
        raise ValueError('Use the derivation at the pinned revelationfirst commit; this file has changed')
    derivation = json.loads(d_raw)
    rows = []
    for row in ROWS:
        r = dict(row)
        for book, field in [('Jas', 'james'), ('Rev', 'revelation')]:
            r[field + '_witnesses'] = [dict(ref=f'{book} {cv}', greek=text[(book, cv)])
                                      for spec in r[field] for cv in addresses(spec)]
        rows.append(r)
    predicates = {
        'crown_of_life': ('Literal normalized phrase: ton stephanon tēs zōēs', lambda s: 'τον στεφανον της ζωης' in s),
        'sweet_surface_stem': ('Surface substring γλυκ', lambda s: 'γλυκ' in s),
        'horse_bridle_surface_stems': ('Surface substrings χαλιν AND ιππ in the same verse', lambda s: 'χαλιν' in s and 'ιππ' in s),
        'oath_heaven_earth_surface_forms': ('Surface substrings ομν/ωμοσ/ομοσ AND ουραν AND token γην in the same verse', lambda s: any(x in s for x in ('ομν', 'ωμοσ', 'ομοσ')) and 'ουραν' in s and 'γην' in s.split()),
        'weep_mourn_surface_stems': ('Surface substrings κλα AND πενθ in the same verse', lambda s: 'κλα' in s and 'πενθ' in s),
        'rich_wretched_surface_stems': ('Surface substrings πλουσι AND ταλαιπωρ in the same verse', lambda s: 'πλουσι' in s and 'ταλαιπωρ' in s),
        'gold_fire_surface_stems': ('Surface substrings χρυσ AND πυρ in the same verse', lambda s: 'χρυσ' in s and 'πυρ' in s),
        'reap_cry_surface_stems': ('Surface substrings θερι AND κρα in the same verse', lambda s: 'θερι' in s and 'κρα' in s),
    }
    checks = {key: dict(predicate=label, hits=[ref for ref, _, s in corpus if fn(s)])
              for key, (label, fn) in predicates.items()}
    expected_crown = {'Jas 1:12', 'Rev 2:10'}
    if set(checks['crown_of_life']['hits']) != expected_crown:
        raise ValueError('The two-location literal crown claim did not reproduce')
    inventory = [dict(ref=ref, standing=status, note=note, addresses=addresses(ref))
                 for ref, status, note in INVENTORY]
    all_james = {cv for book, cv in text if book == 'Jas'}
    listed = [cv for item in inventory for cv in item['addresses']]
    if set(listed) != all_james or len(listed) != len(set(listed)):
        raise ValueError('The continuous inventory must account for each James address once')
    old_list = {cv for spec in derivation['coverage']['derived_pericopes'] for cv in addresses(spec)}
    old_matches = {cv for emission in derivation['emissions'] for match in emission['matches']
                   for spec in re.split(r'[;,]\s*', match['ref'].replace('Jas ', ''))
                   for cv in addresses(spec)}
    result = dict(
        id='JAMES-SMYRNA-01', version='0.1', date='2026-12-09',
        genre='exploratory witnessed reading and reproducible surface-text audit',
        origin='Existing James derivation reviewed by ChatGPT at Lee Sharks’s request; N01/N02 are new candidate readings.',
        standing='Not sealed; not an independent replication; no LINKS run, statistical mapping rank or chronological direction result.',
        evidence_contract=dict(
            reading=['lexical', 'paired concepts', 'agency', 'polarity', 'function', 'speech act', 'distribution across spans'],
            automatic_audit=['literal phrase', 'explicit surface-form substring predicates'],
            separation='Automatic literal hits verify wording only. They neither discover nor validate the reader’s relational/transform judgments.',
            span='Variable spans including discontinuous James addresses; pericope inventory is bookkeeping, not an admissibility boundary.',
            selection='Retrospective inspection of existing supplied matches plus two new proposals; no controlled discovery estimate.'),
        provenance=dict(revelationfirst_commit=HEAD, corpus_commit=CORPUS_HEAD,
                        derivation=dict(path='unfolding/james/derivation.json', sha256=hashlib.sha256(d_raw).hexdigest()),
                        corpus_files=files,
                        historical_note='UNFOLDING-MAP-current.md, second section numbered 4.20 (James, 29 November); not the earlier Matthew 4.20.'),
        counts=dict(reading_rows=len(rows), smyrna_rows=sum(r['scope']=='Smyrna' for r in rows),
                    wider_rows=sum(r['scope']=='whole Revelation' for r in rows), new_candidates=2,
                    james_verse_addresses=len(all_james), inventory_sections=len(inventory)),
        readings=rows, continuous_james_inventory=inventory, literal_audit=checks,
        address_warning='Nestle1904 puts be afflicted / mourn / weep at the end of Jas 4:8; the standard modern reference is Jas 4:9. Witnesses keep seated addresses.',
        manifest_bookkeeping=dict(
            source_pericope_entries=len(derivation['coverage']['derived_pericopes']),
            distinct_addresses_listed=len(old_list),
            match_addresses_missing_from_coverage_list=sorted(old_matches-old_list,key=lambda x:tuple(map(int,x.split(':')))),
            note='Neither count is semantic coverage. Entries overlap; Jas 2:22 appears in emissions but not the pericope coverage list. Five residue topics are not a complete continuous inventory.'),
        untransferred_smyrna_particulars=['Smyrna place-name', 'first/last and dead/alive superscription as such', 'ten days', 'second death as such'],
        required_letter_comparator=dict(ref='Rev 3:7-13', name='Philadelphia',
             shared=['contested assembly', 'false identity claim', 'trial', 'endurance', 'crown'],
             distinction='Smyrna alone in the seven letters joins the exact crown-of-life phrase to the explicit poor/rich reversal.'),
        next_test='Freeze relation judgments and alternate-source witnesses before a fresh reader/instrument evaluation; compare equal-budget spans across all Revelation with the crown retained and masked. Report Smyrna versus Philadelphia separately from recovery of wider relations.'
    )
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps(dict(output=str(args.output), counts=result['counts'],
                          literal_audit={k:v['hits'] for k,v in checks.items()},
                          manifest_bookkeeping=result['manifest_bookkeeping']), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
