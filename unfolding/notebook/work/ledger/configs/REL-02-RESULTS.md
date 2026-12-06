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

## 4.3 Note added 6 December 2026, 11:00: the name correction is not neutral

The correction in 4.2 bars proper names from carrying the rarity condition. It was justified as removing an artefact ("John saw…" matched across "the two books' Johns"). The author, 11:00: "the strongest relation: that both texts transmit under one name, which is a named character in both and undertakes parallel actions and roles... has been ruled out because of an imposed distinction between the revelator and the baptist that cuts against the texts themselves."

That is correct. The correction does not remove noise. It applies a historical determination, that the John of Revelation and the John of the Gospel are two persons, as a data-cleaning rule. Neither text says so.
- **Of the 514 raw John–Revelation matches, 190 carry the name Ἰωάνης.** That is more than any other pair in the NT (Matthew–Revelation 131, Acts–Revelation 56).
- In both books John is sent from God (John 1:6; Rev 1:1), bears witness (John 1:7, 1:15, 1:32, 1:34; Rev 1:2), sees and hears (κἀγὼ ἑώρακα, John 1:34; κἀγὼ Ἰωάνης ὁ ἀκούων καὶ βλέπων, Rev 22:8), and sees the descending from heaven (John 1:32–33; Rev 10:1, 18:1, 20:1, 21:2).

The corrected count (4.2, layer RELr of the whole map) is kept: it is what remains when names cannot carry a relation. It is not the "layer to read". **REL and RELr are read together, and the name is read as a relation in its own right** (JOHN-WORKING J2.0).

## 4.4 Layer RELn, 6 December 2026: the name in its roles

`rel02_named.py` → `rel02-named.json`. Post hoc, not sealed. Same frames, same match rules, same null (within-book shuffle of agents and patients), same seed. It answers the author's ruling at 11:01: "we still dont have to include the bare name... as long as were not thereby excluding structured relations between the name."

**The rule.**
- Distinct relations, as in 4.2: one formula counts once.
- A proper name may carry the rarity condition when it fills the agent or patient slot of a matched frame whose act is a predicate.
- A name carried only by the copula (ειμι, γιν) is the bare name. It does not count.
- A name relation counts once per (rare name, slot, act) in the pair, however many counterpart frames it meets. Without this, John 1:33 "John saw the Spirit descending" meets 38 of Revelation's visions and counts 38 times.

**A second defect in RELr.** Its name list took every root that is ever a name. 56 roots collide with common words. Thirty of them are rare enough to carry a relation, and RELr denied them the rarity condition: among them αρνι (ἀρνίον, the Lamb: 30 common uses, 1 as a name), νυμφ (bride), στεφαν (crown), καιν (new), καρπ (fruit), ιουδα (Jews). RELn treats a root as a name only where its name uses outnumber its common uses. Correcting this changes little in the counts: John–Revelation goes from 197 to 200 non-name relations.

**The seer's "I" is John in the frames.** The frame data resolve Revelation's first-person verbs to Ἰωάνης. 57 of Revelation's ορα frames have John as agent. The data already make the identification RELr's rule undid.

**Results against Revelation** (observed against expected; non-name relations, then name relations, then total):

| Pair | Non-name | Name (role-acts) | Total |
|---|---|---|---|
| John–Revelation | 200 / 114.3 | 3 / 6.7 | 203 / 121.0 (1.68×) |
| Matthew–Revelation | 145 / 106.5 | 5 / 3.9 | 150 / 110.4 |
| Luke–Revelation | 131 / 103.0 | 1 / 3.6 | 132 / 106.6 |
| Mark–Revelation | 92 / 60.3 | 1 / 3.7 | 93 / 64.0 |
| Acts–Revelation | 134 / 59.8 | 2 / 2.0 | 136 / 61.8 |

John–Revelation's three name role-acts: John says (John 1:22, 10:41 against Rev 10:9); John sees (John 1:33 against 38 visions); John is spoken to (the priests and Levites, the disciples, the one who sent him, against the elder, the angel, the voice and the one seated: John 1:22, 1:25, 1:33, 3:26 against Rev 5:5, 7:13–14, 10:11, 17:7, 17:15, 19:9, 21:6, 22:6, 22:9; 52 verse pairs).

**What the measure can and cannot see.** At the grain of role-act, John's name relations with Revelation come in under their expectation (3 against 6.7). That is because the null keeps each book's own names. The Fourth Gospel uses Ἰωάνης often, so the shuffle puts the name into saying, seeing and being spoken to anyway. A within-book shuffle conditions on the name being present in both books. It can test whether the name's roles line up beyond its frequency. **It cannot test the relation the author named: that both texts carry one name, held by a character who is sent, bears witness, sees and hears.** The null holds that relation constant. The measure is silent on it. It does not count against it. That relation is read at the seat (JOHN-WORKING J2.0).

**What to read.** RELn replaces RELr as the corrected frame layer of the whole map. RELr is kept, with its two defects stated: it is the record of a received determination applied as a cleaning rule (4.3), and the methods paper cites it as such.
