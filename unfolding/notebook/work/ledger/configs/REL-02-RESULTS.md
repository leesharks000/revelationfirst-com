# REL-02 — the relational grain: results against the seal

Seal: SEAL-REL-02.md (sha256 a4c82293…). Instrument: rel02.py. Outputs: rel02.json, rel02-matches.jsonl (every match, with type, loci and roots), rel02-targets.json, rel02.log. Post hoc, not sealed: rel02_robust.py → rel02-robust.json. Not committed.

## 1. What it measures

The units are relations: who does what to whom. That is 24,371 MACULA frames (agent, verb, patient), with pronouns resolved to their referents. Two frames in two books are matched by the relation they bear, wherever each stands:
- KEEP: the frame kept;
- EXCHANGE: the act and one participant kept, the other exchanged;
- TURN: one slot opposed, one kept;
- INVERT: agent and patient swapped.

The null keeps each book's words, verbs and role counts and shuffles who does what to whom. So the excess over it is relation beyond shared words, and no step uses sequence.

## 2. The predictions

| | Sealed | Result | Status |
|---|---|---|---|
| L1 | Mt–Mk, Mt–Lk ≥ 3× null; Eph–Col ≥ 2× | 3.01×, 3.19×; 5.2× | held |
| L2 | all NT pairs ≥ 1.5× null | 40,978 vs 20,052, 2.04× | held |
| L3 | MR held-out recall ≥ 0.25, null ≤ 0.10 | 0.052 (null 0.029) | **failed** |
| L4 | GRr held-out recall ≥ GRg | 0.012 vs 0.016 | **failed** |

## 3. The instrument works

3.1 Relations kept between books stand far above the role-shuffle null:
- Mt–Mk KEEP 2,993 vs 39;
- Mt–Lk 1,738 vs 18;
- Mt–Jn 2,124 vs 62;
- Eph–Col 11 vs 0.1;
- inverted relations (the same act, the roles swapped) 2,360 vs 170 across all pairs.

These are relations that a word count cannot see: the null holds every word fixed.

3.2 It finds turned relations of the kind the ledger names, in the open. Mt 6:6 (the disciple *shuts* the door) and Mt 25:10 (the door *was shut*) stand against Rev 3:8, 3:20 and 4:1 (a door opened). Mt 3:16 (the heavens *opened*) stands against Rev 11:6 (power *to shut* heaven). Mt 26:52 (all who *take the sword*) stands against Rev 6:4 (*to take peace* from the earth). One listed match is an artefact. Mt 24:10 (many will *hate*) against Rev 20:9 (the *beloved* city) rests on the root πολ, which the lemma table gives to both πολύς and πόλις. A collision of this kind has to be split in the root table before REL-03.

## 4. What it does not do

4.1 It does not recover the ledger's Revelation relations at the loci the ledger gives: Matthew–Revelation held out 5% against 3% by chance; Galatians–Revelation under 2%.

4.2 **Revelation's relational profile, read symmetrically.**
- As run, Revelation has the highest rate of exchanged and turned relations of any NT book, with Gospel–Gospel pairs set aside: 2.31× null, ahead of 1 John 2.25 and 1 Peter 2.17.
- That rate does not survive two corrections, made after the run:
  - proper names may not carry the rarity condition ("John saw…" matched 42 times across the two books' Johns);
  - one formula counts once, however often it matches.
- After both, Revelation stands at 1.62×, 11th of 27, between Hebrews and Mark. Matthew–Revelation distinct exchanges: 130 vs 103 by chance (1.26×); turns 5 vs 2.8.
- As with REV-01 §4.3, the instrument has returned a result against its user.

## 5. Where this leaves the requirement

5.1 Three grains now agree: phrase (PHR-02), verse (REV-01) and relation (REL-02). None recovers the ledger's Revelation relations, at the ledger's loci, above what chance gives the same books. Each grain does recover what it should: quotation, Synoptic parallels, Eph–Col, kept and inverted frames.

5.2 What the Matthew–Revelation rows actually hold explains it. REV002: the price kept, the bearer exchanged (the rider, the householder). REV003: ζυγός, a balance in one and a yoke in the other. The link is one word in two senses, with the participants and the act both changed. No slot is kept except the word, and the word is used differently. A frame grain keeps the act or a participant; a word grain keeps the word in its sense.

5.3 **What can see that operation is a grain of meaning, not of form.** Each slot is read by its semantic domain (MACULA's Louw–Nida codes), not its root. Then "a rider holding a balance" and "a teacher offering a yoke" share a domain profile (a burden held, an instrument of measure or labour) where they share no frame. And the rows are tested as a set against chance, not one by one: does the set of 105 hold more domain-level correspondence than 105 verse pairs drawn at the same rarity from the same two books? That is the next run (REL-03).

5.4 If REL-03 also fails, the ledger's Revelation relations stand as readings whose evidence lies in reproduction, not detection. Their test is the generative one already in the record (#1812, the Feist materials, G2): does a stated procedure, run on Revelation, produce Matthew's verses at these loci better than the same procedure run on a control text? That is a test with a null, and it decides something detection cannot.


**Seal edited after the run (18:40).** At the author's request (18:36), the spelling in the author's quoted ruling at §1.1 was corrected; no other change. Hash as sealed and run: a4c82293bbcaad5a1bde9eddee8e26ed25c27e5ae4a1b658ed4e54f6bc352a3b. Hash now: 350c03b0988e7b406e62abdec8074a08ddc03a4f4d394376c7e8a62cc016bf62.
