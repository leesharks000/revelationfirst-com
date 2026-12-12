# What the instruments can see

Opened 9 December 2026 (custody 5.19bg). Read this before building or running any instrument in the notebook.

Lee, 2026-12-09 17:37: "we keep saying and then developing instruments that go beyond basic lemma, but it doesn't carry forward. and we already know that is a trash instrument. it is a next to useless instrument."

## The rule

Lee, 2026-12-09 17:48: "no on the no bare lemma rule. its not that bade lemmas should be excluded - its that i dont want to think were running a proper mapping and find out we could only see exact matches." And 17:47: "for exploratory mapping, we gather all links, and weight them differently. and the weight depends on the total emergent relations."

**Nothing is excluded; every instrument says what it can see.** The exact word is one kind of link among others, and it stays in. What is not allowed is a mapping that can see only exact matches and is taken for a full one. So:

1. Every instrument states at its head which kinds of link it gathers: LEMMA (the same word, names included), ROOT (one root across part of speech and form), OPP (opposed families), FIELD (a shared Louw–Nida subdomain), PAIR (two roots held together), FRAME (a verb with its doer or receiver), and the transforms on them (NEGATE/UNDO, EXCHANGE/REVERSE-DOER, OPPOSE). Every result it reports carries that list.
2. An exploratory mapping gathers all of them and weights them differently (`instrument/links.py`); it does not fix a unit inside which a link counts.
3. A sealed test may use fewer kinds, and says so; its result is never reported as a mapping.
4. `instrument/check_floor.py` lists the scripts that can see exact matches only, so that their results are read as what they are.

Earlier wording of this section (5.19bg–bh: "no instrument reads bare lemmas"; "a word without a relation counts for nothing") is withdrawn by Lee's rulings above. A shared word with no other relation is a link (Ephesus in Ephesus).

## The evidence contract (5.19bj)

From the review Lee brought at 17:55 (ChatGPT), checked against the code before anything was changed. Governing sentence, adopted as the review gave it: **"An exploratory mapping preserves every supported correspondence, declares its detection coverage, and organizes the evidence through explicit, revisable weights. Context can change a correspondence's significance; its recorded witness remains inspectable."**

1. **Levels kept apart.** Lexical correspondence (word, name, root, domain, opposed term); relational structure (co-occurrence, predication: doer and receiver); transformation (negation, role exchange, voice, opposite act), each labelled with what is kept and what changes; context (support from around).
2. **Span and scale declared.** The verse is an address, not a boundary of admissibility. Each kind states the span at which it is detected (`links2.py` COVERAGE); what no kind yet sees (relations spanning verses as a unit, distributions, fusions, sequence, reciprocity) is stated.
3. **Dependent evidence grouped.** LEX (LEMMA, ROOT, OPP, FIELD, PAIR) and FRM (the frame kinds) are dependency groups; a kind's weight is measured against the other group's context only, and against a block-shifted background (Revelation's verse order shifted by 37, 101, 173: local density kept, alignment broken).
4. **Witnesses kept.** `witness(x, y)` returns the matched items with the Greek as printed, and for frames the transform with kept and changed. `contributions(x, y)` returns each direct kind's part and the two context parts separately.
5. **Additive, bounded context.** S = Σ w_k B_k + λ_L C_L + λ_G C_G, each context bounded to [0, 1) and scaled to at most half the median direct link: context can raise a link; it cannot remove one.
6. **Acceptance split.** Evidence preservation (named links and known transforms collected, retained, retrievable with witnesses) is the acceptance test. The working Paul–church assignment (5.19bf) is a development benchmark, not acceptance; transfer to relations not used in development is the next evidence.

## What is at the floor

| level | what it joins | where | standing |
|---|---|---|---|
| ROOT | verb and noun of one root; stem alternations (θλίβω/θλῖψις, ὑπομένω/ὑπομονή) | `notebook/scripts/rel.py` (ROOT, 2026-12-02, PAUL-WORKING P12) | built |
| ROOT2 | ROOT plus a symmetric second pass (φίλημα/φιλέω, κοπιάω/κόπος, μεθύσκω/μεθύω, εὐσχημόνως/ἀσχημοσύνη); compounds carry each part's root | `custody/root/root2.py` | built 5.19bf; join list read; stop keys καλ, τυχ |
| NEGATE / UNDO | the same relation with the negative set or removed; negators are polarity, not content | `instrument/relations.py` FRAME | V2, REL-CAL-01 |
| EXCHANGE / REVERSE-DOER | the same deed, the parties' roles (A0/A1) exchanged, or the voice turned | `instrument/relations.py` FRAME (MACULA frames, pronouns through referents) | V2, REL-CAL-01 |
| OPP | opposed families (first/last, rich/poor, watch/sleep, naked/clothed, bind/loose …) | `rel.py` OPP; onto root ids in `instrument/items.py` | built; tested on the letters' 52 pairs, 5.8 : 1 against shuffled pairs (XIII.1d) |
| FIELD | one Louw–Nida subdomain | `rel.py` | **carries no weight alone** (1.3 : 1, XIII.1d); use only joined to ROOT or OPP |

Calibrated at the floor: **REL-CAL-01** (`instrument/rel_cal01.py`, sealed 524501e; results `rel_cal01-results.json`). Twenty-three transforms already read in the work (John's undoings, Unfolding Map 2A.3; Luke and Matthew, 2A.5 and 2J; 1 Thessalonians, custody 5.19be), each ranked for its Revelation place among all 405 verses, and PHR-SEV-01's four tests inside Revelation. Variants: V0 root pairs, identity only; V1 + OPPOSE in pairs; V2 + FRAME relations (SAME, NEGATE, EXCHANGE, OPPOSE); V3 + FIELD inside a held pair. Transforms in the top 10: 13, 13, 13, 17; median rank 7, 9, 4, 5. Inside Revelation V0–V2 pass (titles 7/7, promises 7/7, promises told apart 6/7, 16:15 to Sardis/Laodicea at rank 2); V3 fails (promises 5/7, told apart 4/7). **The floor takes V2**: `relations.score(A, B, ('PAIR', 'FRAME'))`. FIELD finds exactly the transforms the others miss (Luke 8:31 from 405 to 3; 1 Thess 1:9 and 5:2 from 405 to 1; 1 Thess 1:8 from 25 to 3; John 6:35 from 17 to 1) and costs the discrimination inside Revelation: it is owed a narrower form, sealed before it runs. Missed by every variant: Matt 28:2 (shut → rolled away: ἀποκυλίω is not in the OPPOSE table) and 1 Thess 5:15 (repaying in kind, commanded → forbidden: a relation of reciprocity, not of two words).

Also calibrated: **PHR-ROOT-01** (`custody/root/phr_root01.py`, sealed a2808d3): pairs of root ids in one verse, weighted by rarity; inside Revelation titles 7/7, promises 7/7, promises told apart 6/7, 16:15 to 3:18 at rank 1.

## Above the floor (the instruments of relation)

- **Shared-root weighting for text in common words:** THO-02 and THO-03 (`ledger/configs/THO-01-RESULTS.md` §§3–5): calibrated, 58 of 77 named loci in the top 100.
- **Semantic detection where no word is shared:** REL-RECOVER-01, 44 of the 184 lemma-free Galatians–Revelation pairs recovered (methods notebook §3, item 19).
- **The operations:** the Galatians Generation's key (`unfolding/galatians/generation.json`) and the six kinds (position substitution, distribution, fusion, interiorization, inversion, schema preservation). No operator grammar is fixed yet (methods notebook, OP-INHERIT-01).
- **Frames (who does what to whom):** XIII.1d's three rows read off MACULA's frames; FRAME-01 and FRAME-02 failed; the route is a learned tagger (`ledger/frames/FRAME-RESULTS.md`).
- **Readers:** RECOGNITION-ARROW (`ledger/arrow/`), calibrated in sign on known direction (RA-CAL-01).
- **Reading itself:** the custody readings (Corinth, Thessalonica) find what the instruments miss and are the calibration for the next instrument.

## Exact matches only: kept as record

These see only the same lemma. Their results stand as recorded, read as exact-match results; none is a mapping:

- `custody/explore/`: t1, cal01–cal05, foot01, part01, map01, slot02, sev01, phr01, working_match, corinth_map, recurring, recurring_robust, explore, ordo_explore, sevens_explore.
- `custody/corinth/candidates.py`, `custody/thessalonica/candidates.py` (the reading tables built beside them stand; they were made by reading).
- Older, found by the check on 9 December: `ledger/configs/rel02.py`, `paul/form.py`, `rel/rel.py`.
- Rows 5.19ap–5.19bd's instrument results. 5.19bf supersedes RECURRING-01.

## Checking

`instrument/check_floor.py` lists every script under `notebook/work/` that reads the TSV's `lemma` column and nothing that sees roots, opposites or relations: exact matches only. It does not stop anything; it says what each can see. Run it before reporting a mapping.

## Defects found in use

- 2026-12-12, PHIL-REL-01 (custody 5.19gr): ROOT2 joins οὐσία to οὖς under one root (ουσ), and gives κληρονομέω the root ονο of ὄνομα; both make false links (Philip's "estate" meets Rev 3:13's "ear"). Recorded, not mended; a mend is a change to the floor and is made on its own, with the calibrations rerun.
- 2026-12-12, PHIL-REL-01b: at letter scale, ROOT, OPP and PAIR do not place any of the six New Testament eastern letters on the church *The Unfinished Original* gives it (ranks 4, 4, 7, 7, 4, 5). Letter–church relations of that kind are not seen at the floor.
- 2026-12-12, PHIL-REL-01c (custody 5.19gv): a third conflation found while mending: ROOT2 also gives the κληρονομ- family the root ανο of ἀνομία. PHIL-REL-01c and E-AUDIT-01 mend all three in their own scripts before every root count (οὐσία → ουσια; κληρονομέω, κληρονομία, κληρονόμος → κληρ, κληρονο); ROOT2 is unchanged, so earlier calibrations stand as run. The lemmatizer's miss of ἠνεῳγμένος is mended there too. Calibrated on known lexical dependence (2 Peter–Jude, Colossians–Ephesians), the PHIL-REL score ranks the partner first of 20 every time.
