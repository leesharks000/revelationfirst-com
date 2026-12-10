#!/usr/bin/env python3
"""JAMES-PAIR-02: reproduce a retrospective, reader-coded paired-source audit.

The semantic assessments below are disclosed reader judgments. This script
attaches checked source text, verifies narrow wording/structure claims, and
reports their distinctions. It does not discover or independently validate the
readings, run LINKS, or turn hand coding into a statistical mapping test.
"""
import argparse
import hashlib
import json
import re
import unicodedata
from pathlib import Path

SOURCE_HEAD = '1c2731731e6d26fb44166fab8b87bc17ebd6de4e'
CORPUS_HEAD = 'bb9ae0e293d08e107b0f12eb0b51258dabebc863'

# Same-field comparisons and cross-field local composition are evaluated
# separately: a composition may fuse different fields at the same passage.
CASES = [
 dict(id='C01', field='Crown', source_scope='shared', refs=['Rev 2:10','Rev 3:11','Jas 1:12'],
      smyrna='Future gift of the life-crown.', philadelphia='Retain the crown against loss.',
      james='Future receipt of the promised life-crown after enduring trial.',
      assessment='Smyrna wording/promise preserved; no Philadelphia negation established.',
      scene='positive reward in all three', norm='preserved', agency='giver/recipient and retention/receipt differ',
      supports_uniform_differential=False, limitation='One source need not be used at all here: the exact phrase singles out Smyrna, not a negation of Philadelphia.'),
 dict(id='C02', field='Trial and endurance', source_scope='shared', refs=['Rev 2:10','Rev 3:10','Jas 1:2-4','Jas 1:12-14'],
      smyrna='The readers are to undergo testing and remain faithful.', philadelphia='Having kept endurance, they receive a promise of keeping from the hour of testing.',
      james='Trials are undergone and endurance is produced; God is denied as an agent of temptation.',
      assessment='Smyrna exposure/endurance preserved; Philadelphia comparison remains ambiguous.',
      scene='exposure versus protection is a candidate contrast, not an established negation', norm='endurance and divine goodness preserved', agency='devil/desire/testing and divine protection must remain distinct',
      supports_uniform_differential=None, limitation='Keep from the hour does not settle avoidance of all suffering. Philadelphia does not say God tempts; Jas 1:13 does not negate its statement.'),
 dict(id='C03', field='Low status and divine favor', source_scope='shared, different status types', refs=['Rev 2:9','Rev 3:8-9','Jas 2:5'],
      smyrna='Materially poor, actually rich.', philadelphia='Little strength, yet fidelity and promised vindication.',
      james='The poor are chosen to be rich in faith and heirs.',
      assessment='Smyrna inversion retained; Philadelphia valuation of the weak is compatible, not reversed.',
      scene='low social power can coexist with divine favor', norm='preserved', agency='God chooses; Christ vindicates',
      supports_uniform_differential=False, limitation='Material poverty and little strength are related but not identical predicates.'),
 dict(id='C04', field='False identity and the assembly', source_scope='shared', refs=['Rev 2:9','Rev 3:9','Jas 1:26','Jas 2:2-7','Jas 2:14'],
      smyrna='Hostile assembly and false claimants.', philadelphia='Same hostile-assembly designation and false claimants.',
      james='Readers own assembly is examined; claimed religion and faith are tested against conduct.',
      assessment='Shared material with inward reapplication; source discrimination and opposite treatments are unresolved.',
      scene='opponents become the addressed community as the locus of examination', norm='falsehood condemned throughout', agency='accusation is reapplied, not simply negated',
      supports_uniform_differential=None, limitation='The same formula is present in both sources, and a related claim formula occurs at Ephesus.'),
 dict(id='C05', field='Feet and social honor', source_scope='Philadelphia-specific feet relation; Smyrna poverty retained in the same James unit', refs=['Rev 2:9','Rev 3:8-9','Jas 2:2-7'],
      smyrna='Poor yet rich; a positive reassessment of the lowly.', philadelphia='Opponents will bow before weak but faithful readers feet.',
      james='Rich visitor honored; poor person put below a footstool; that partiality condemned; poor affirmed as rich in faith.',
      assessment='Local differential-treatment candidate: Smyrna valuation retained while an inverse honor arrangement is depicted and condemned.',
      scene='possible rank reversal under divine-favor alignment', norm='favoring the lowly remains positive', agency='James adds a presiding speaker: the footstool is MY footstool, not explicitly the rich visitor’s',
      supports_uniform_differential='local candidate only', limitation='This is a social-rank projection, not a complete actor-for-actor inverse. Bowing and seating differ; the rich visitor and the false claimants are not named as the same people. Lev 19:15 already addresses partiality toward poor/powerful, and Jas 2:8 quotes the neighbor-love command of Lev 19:18. Competing Revelation feet scenes remain relevant.'),
 dict(id='C06', field='Keeping, word and world', source_scope='Philadelphia-specific configuration, broader NT comparators', refs=['Rev 3:8','Rev 3:10','Jas 1:21-22','Jas 1:27','John 17:6','John 17:11-15','1Tim 5:22','Jude 1:21'],
      smyrna='Exposure/endurance supplies adjacent trial material, but no matching keeping/world clause.', philadelphia='You kept my word; I will keep you from the hour coming on the inhabited world.',
      james='Do the word; keep oneself unstained from the world.',
      assessment='Agency and threat changed; no second clear reversal of a depicted relation established.',
      scene='cosmic ordeal becomes ethical defilement', norm='protection and fidelity remain good', agency='divine action becomes reflexive human obligation',
      supports_uniform_differential=None, limitation='John 17 clusters word/name/keeping/world; 1 Tim 5:22 and Jude 21 already have reflexive keeping. James does not deny divine protection or the Philadelphia promise.'),
 dict(id='C07', field='Name fidelity and blasphemy', source_scope='Philadelphia has explicit name; Smyrna has blasphemy', refs=['Rev 2:9','Rev 3:8','Rev 3:12','Jas 2:7'],
      smyrna='Blasphemy from opponents.', philadelphia='Readers do not deny the name and receive names written upon them.',
      james='Rich oppressors blaspheme the good name invoked over the readers.',
      assessment='Opposed actions belong to opposed groups; not a reversal of the faithful readers position.',
      scene='faithful community versus hostile opponents retained', norm='preserved', agency='the readers do not become the blasphemers',
      supports_uniform_differential=False, limitation='Smyrna has no explicit onoma here; Philadelphia’s inscription details are absent from James.'),
 dict(id='C08', field='Love', source_scope='Philadelphia-specific explicit love', refs=['Rev 3:9','Jas 1:12','Jas 2:5','Jas 2:8'],
      smyrna='No explicit love clause in the letter.', philadelphia='Opponents will know the speaker loved the readers.',
      james='Promise to those who love God; command to love neighbor.',
      assessment='Reciprocal or extended love; no contrary valuation.',
      scene='orientation of love changes', norm='preserved', agency='speaker loving readers versus readers loving God/neighbor',
      supports_uniform_differential=False, limitation='No symmetric Smyrna counterpart. Speaker and God must not be silently conflated in the actor coding.'),
 dict(id='C09', field='Hearing', source_scope='all seven letters', refs=['Rev 2:11','Rev 3:13','Jas 1:19-25','Jas 2:5'],
      smyrna='Hear the Spirit.', philadelphia='Hear the Spirit.', james='Hear and do; hear the address to the poor.',
      assessment='Shared reception frame; cannot discriminate Smyrna and Philadelphia.',
      scene='hearing expanded into conduct', norm='preserved', agency='reader/hearer',
      supports_uniform_differential=None, limitation='Identical hearing closure in every letter; do not count two independent source confirmations.'),
 dict(id='C10', field='Victory and promised outcome', source_scope='all seven letters, different rewards', refs=['Rev 2:11','Rev 3:12','Jas 1:12','Jas 5:19-20'],
      smyrna='Victor spared second death.', philadelphia='Victor becomes permanent pillar and receives names.', james='Approved person receives life-crown; a converted sinner’s soul is saved from death.',
      assessment='General successful-outcome relation; literal source particulars remain open.',
      scene='favorable outcome retained', norm='preserved', agency='different conditions and recipients',
      supports_uniform_differential=None, limitation='James does not say second death, pillar, temple, New Jerusalem or writing three names. All seven have victory promises.'),
]

CHURCHES = [
 ('Ephesus','2:1-7',True,'2:4-5'), ('Smyrna','2:8-11',False,None),
 ('Pergamum','2:12-17',True,'2:14-16'), ('Thyatira','2:18-29',True,'2:20-23'),
 ('Sardis','3:1-6',True,'3:1-3'), ('Philadelphia','3:7-13',False,None),
 ('Laodicea','3:14-22',True,'3:15-19'),
]


def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
    return ' '.join(re.findall('[α-ω]+',s))


def expand(ref):
    book, span = ref.split(' ')
    c,a,b = re.fullmatch(r'(\d+):(\d+)(?:-(\d+))?',span).groups()
    return [f'{book} {c}:{v}' for v in range(int(a),int(b or a)+1)]


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--corpus-dir',type=Path,required=True)
    ap.add_argument('--output',type=Path,default=Path(__file__).with_name('JAMES-PAIR-02.json'))
    args=ap.parse_args()
    m=json.loads((args.corpus_dir/'inputs.json').read_text())
    nt=[x for x in m if x['seat']=='gnt-nestle1904']
    if len(nt)!=27:raise ValueError('Expected the 27 manifest NT books')
    text={};files=[]
    for x in nt:
        p=args.corpus_dir/x['cacheName'];raw=p.read_bytes();sha=hashlib.sha256(raw).hexdigest()
        if sha!=x['sha256']:raise ValueError(f'Changed source {p}')
        files.append(dict(file=p.name,sha256=sha,url=x['url']))
        for line in raw.decode().splitlines():
            ref,greek=line.split('\t',1);text[ref]=greek
    def witnesses(refs):
        return [dict(ref=v,greek=text[v]) for ref in refs for v in expand(ref)]
    coded=[]
    for row in CASES:
        r=dict(row);r['witnesses']=witnesses(r['refs']);coded.append(r)
    churches=[dict(position=i+1,name=n,span=span,explicit_rebuke=rebuke,
                   rebuke_ref=ref,witnesses=witnesses(['Rev '+span]),
                   coding='Reader-coded from complete letter, not inferred by automated absence of a word')
              for i,(n,span,rebuke,ref) in enumerate(CHURCHES)]
    order=norm(text['Rev 1:11'])
    stems=['εφεσ','σμυρν','περγαμ','θυατειρ','σαρδ','φιλαδελφ','λαοδικ']
    loc=[order.find(x) for x in stems]
    if min(loc)<0 or loc!=sorted(loc):raise ValueError('Church-order source check failed')
    crown=[ref for ref,g in text.items() if 'τον στεφανον της ζωης' in norm(g)]
    synagogue=[ref for ref,g in text.items() if ref.startswith('Rev ') and 'συναγωγ' in norm(g) and 'σατανα' in norm(g)]
    if set(crown)!={'Jas 1:12','Rev 2:10'}:raise ValueError('Crown wording check changed')
    if set(synagogue)!={'Rev 2:9','Rev 3:9'}:raise ValueError('Hostile assembly check changed')
    if 'υποποδιον μου' not in norm(text['Jas 2:3']):raise ValueError('Footstool possessor check failed')
    pairs=[dict(positions=[i,8-i],names=[churches[i-1]['name'],churches[7-i]['name']],
                both_without_explicit_rebuke=not churches[i-1]['explicit_rebuke'] and not churches[7-i]['explicit_rebuke'])
           for i in range(1,4)]
    result=dict(
      id='JAMES-PAIR-02',version='0.1',date='2026-12-10',
      genre='Executed retrospective textual and reader-coded semantic audit',
      standing='Not sealed, blinded, statistically independent, an instrument discovery run, or a source-direction result.',
      hypothesis='James preserves Smyrna material while treating Philadelphia material with opposite polarity; the pair may represent the two witnesses.',
      design=dict(
        scope='All seven church letters, James, Revelation 1:20 and 11:3-12; named controls elsewhere in Revelation and the NT.',
        retrospective='The reader already knew the candidate passages and hypothesis before this audit. No confirmatory probability is assigned.',
        semantic_levels=['depicted configuration','endorsed moral valuation','agent and recipient','speech act','source specificity'],
        rule='A condemned inverse scene can preserve the source’s moral valuation. Shared values do not rule out compositional scene reversal.',
        source_rule='Keep same-field comparison separate from cross-field local fusion; record missing source counterparts and additional actors.',
        automatic_coverage='Input hashes and explicit surface wording/order checks only; semantic operations are disclosed reader codings.'),
      provenance=dict(revelationfirst_commit=SOURCE_HEAD,corpus_commit=CORPUS_HEAD,files=files),
      cases=coded,
      local_composite=dict(
        refs=['Rev 2:9','Rev 3:8-9','Jas 2:2-7'],
        result='A local candidate survives: Smyrna poor/rich preserved while a possible inverse of Philadelphia’s honor arrangement is depicted and condemned in the same James unit.',
        favored_group_alignment='Philadelphia’s weak faithful readers are compared with James’s God-chosen poor: favored low-power group honored in one scene and dishonored in the other.',
        addressee_alignment='If the addressees themselves are aligned, the high foot-position is retained while its use and the other party’s identity change.',
        no_literal_two_actor_swap='Jas 2:3 says my footstool. Its speaker is a member of the assembly, not explicitly the rich visitor. This third actor prevents claiming a complete rich/poor exchange.',
        inference='Scene and evaluation can reverse together without reversing the norm that God’s lowly deserve honor. The specific source and generative operation are not independently established.'),
      literal_checks=dict(crown_of_life_hits=crown,hostile_assembly_hits=synagogue,
                          jas_2_3_footstool_possessor='my; source wording verified',
                          church_order_positions_verified=True),
      seven_church_review=churches,symmetric_pairs=pairs,
      witness_review=dict(
        lampstands_churches=witnesses(['Rev 1:20','Rev 2:5','Rev 11:3-4']),
        common_fate=witnesses(['Rev 11:5','Rev 11:7','Rev 11:11-12']),
        assessment='The church/lampstand link makes a church-pair reading coherent, and Smyrna–Philadelphia is the sole symmetric pair with neither explicitly rebuked. Rev 11 does not name the churches or give the witnesses opposed individual fates: both have protective power, both are killed after completing testimony, both are raised and ascend. Different stages may combine protection and exposure; they do not assign one witness to each outcome.',
        upstream='Zech 4 has one lampstand with seven lamps and two olive trees, explained as two anointed ones. Read in KJV English; no new LXX alignment. Revelation changes the lampstand count to two.',
        upstream_url='https://www.biblegateway.com/passage/?search=Zechariah%204&version=KJV',
        limit='Symmetry, lack of rebuke and the hostile-assembly formula were selected after seeing this pair. No random-pair p-value is justified. Two lamps do not by themselves identify those two churches or establish opposite treatments in James.'),
      rival_controls=[
        dict(refs=['Rev 19:10','Rev 22:8-9'],witnesses=witnesses(['Rev 19:10','Rev 22:8-9']),role='Feet/prostration scenes are already negatively evaluated elsewhere in Revelation; Philadelphia cannot be the exclusive source from feet plus negative treatment alone.'),
        dict(refs=['Rev 2:26-27','Rev 3:21'],witnesses=witnesses(['Rev 2:26-27','Rev 3:21']),role='Authority and exalted seating are also promised at Thyatira and Laodicea; generic hierarchy does not isolate Philadelphia.'),
        dict(refs=['John 17:6','John 17:11-15','1Tim 5:22','Jude 1:21'],witnesses=witnesses(['John 17:6','John 17:11-15','1Tim 5:22','Jude 1:21']),role='Word/keeping/world and reflexive protection have other direct NT witnesses.'),
        dict(refs=['Rev 11:6','Jas 5:17-18'],witnesses=witnesses(['Rev 11:6','Jas 5:17-18']),role='James and the witness scene share prophetic drought material; this does not name Smyrna or Philadelphia as those witnesses.')],
      external_scripture_controls=[dict(ref='Lev 19:15-18',
        url='https://www.biblegateway.com/passage/?search=Leviticus%2019%3A15-18&version=KJV',
        consultation='KJV English consulted; Jas 2:8 Greek read; no new LXX alignment',
        relevance='Poor/powerful impartial judgment and neighbor-love occur together upstream. This can coexist with a proposed Philadelphia spatial contribution; it prevents treating the whole social scene as exclusively explained by Philadelphia.')],
      outcome=dict(
        local_differential_scene='plausible candidate in Jas 2:2-7, with actor-alignment limits',
        uniform_letter_polarity='not established; crown, lowly favor, name and love do not supply a repeated opposite treatment',
        two_witness_identification='coherent church-pair hypothesis, underdetermined by the checked text',
        historical_direction='not tested',
        next_discriminating_work='Find and independently evaluate another source-specific Philadelphia scene reversal beside retained Smyrna material; compare alternative Revelation scenes under the same semantic description.'),
      counts_note='Ten disclosed audit cases, not ten independent observations or ten accepted mappings. No registry totals are incremented.'
    )
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(dict(cases=len(coded),source_files_verified=len(files),literal_checks=result['literal_checks'],
                         symmetric_pairs=pairs,outcome=result['outcome']),ensure_ascii=False,indent=2))


if __name__=='__main__':main()
