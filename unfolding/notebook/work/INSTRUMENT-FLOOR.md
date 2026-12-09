# The instrument floor

Opened 9 December 2026 (custody 5.19bg). Read this before building or running any instrument in the notebook.

Lee, 2026-12-09 17:37: "we keep saying and then developing instruments that go beyond basic lemma, but it doesn't carry forward. and we already know that is a trash instrument. it is a next to useless instrument."

## The rule

**No instrument reads bare lemmas.** A lemma match is blind to change of part of speech and form: δουλεύω and δοῦλος, εὐσχημόνως and ἀσχημοσύνη, ὠδίν and ὠδίνω, φίλημα and φιλέω are each two items to it, and the relations the work turns on are exactly those changes. Lee's ruling, 2026-12 (How to Write Matthew XIII.1d): "we need lemmas that can handle transformations - merciful --> giving mercy, even mercy --> cruelty. its the relations that will hold, not the specific lexical form." And 2026-12-06 00:08 (methods notebook): "our instruments are still checking words rather than transforms and relations."

**The floor is the root, with opposition.** Every new instrument reads MACULA through `instrument/items.py`, which gives each verse its set of root ids (ROOT2) and an `opposed(a, b)` test. Nothing below that is built, sealed or run. An instrument that needs something the module lacks adds it to the module, so the next instrument has it too.

**The floor is not the ceiling.** Above it stand the instruments of relation and transformation. They are the direction of the work, and the floor exists so that nothing falls back below them by default.

## What is at the floor

| level | what it joins | where | standing |
|---|---|---|---|
| ROOT | verb and noun of one root; stem alternations (θλίβω/θλῖψις, ὑπομένω/ὑπομονή) | `notebook/scripts/rel.py` (ROOT, 2026-12-02, PAUL-WORKING P12) | built |
| ROOT2 | ROOT plus a symmetric second pass (φίλημα/φιλέω, κοπιάω/κόπος, μεθύσκω/μεθύω, εὐσχημόνως/ἀσχημοσύνη); compounds carry each part's root | `custody/root/root2.py` | built 5.19bf; join list read; stop keys καλ, τυχ |
| OPP | opposed families (first/last, rich/poor, watch/sleep, naked/clothed, bind/loose …) | `rel.py` OPP; onto root ids in `instrument/items.py` | built; tested on the letters' 52 pairs, 5.8 : 1 against shuffled pairs (XIII.1d) |
| FIELD | one Louw–Nida subdomain | `rel.py` | **carries no weight alone** (1.3 : 1, XIII.1d); use only joined to ROOT or OPP |

Calibrated at the floor: **PHR-ROOT-01** (`custody/root/phr_root01.py`, sealed a2808d3): pairs of root ids in one verse, weighted by rarity; inside Revelation titles 7/7, promises 7/7, promises told apart 6/7, 16:15 to 3:18 at rank 1.

## Above the floor (the instruments of relation)

- **Shared-root weighting for text in common words:** THO-02 and THO-03 (`ledger/configs/THO-01-RESULTS.md` §§3–5): calibrated, 58 of 77 named loci in the top 100.
- **Semantic detection where no word is shared:** REL-RECOVER-01, 44 of the 184 lemma-free Galatians–Revelation pairs recovered (methods notebook §3, item 19).
- **The operations:** the Galatians Generation's key (`unfolding/galatians/generation.json`) and the six kinds (position substitution, distribution, fusion, interiorization, inversion, schema preservation). No operator grammar is fixed yet (methods notebook, OP-INHERIT-01).
- **Frames (who does what to whom):** XIII.1d's three rows read off MACULA's frames; FRAME-01 and FRAME-02 failed; the route is a learned tagger (`ledger/frames/FRAME-RESULTS.md`).
- **Readers:** RECOGNITION-ARROW (`ledger/arrow/`), calibrated in sign on known direction (RA-CAL-01).
- **Reading itself:** the custody readings (Corinth, Thessalonica) find what the instruments miss and are the calibration for the next instrument.

## Below the floor: superseded, kept as record

These read bare lemmas. Their results stand as recorded, with this standing, and nothing new is built on them:

- `custody/explore/`: t1, cal01–cal05, foot01, part01, map01, slot02, sev01, phr01, working_match, corinth_map, recurring, recurring_robust, explore, ordo_explore, sevens_explore.
- `custody/corinth/candidates.py`, `custody/thessalonica/candidates.py` (the reading tables built beside them stand; they were made by reading).
- Older, found by the check on 9 December: `ledger/configs/rel02.py`, `paul/form.py`, `rel/rel.py`.
- Rows 5.19ap–5.19bd's instrument results. 5.19bf supersedes RECURRING-01.

## Checking

`instrument/check_floor.py` lists every script under `notebook/work/` written after this file that reads the TSV's `lemma` column directly, without `instrument/items.py`. Run it before a seal.
