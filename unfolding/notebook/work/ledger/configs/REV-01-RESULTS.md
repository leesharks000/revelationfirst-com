# REV-01 — results against the seal

Seal: SEAL-REV-01.md (sha256 a7fed9ec…). Instrument: rev01.py. Opposition table: opp-curated.tsv (sha256 e73e0c9c…). Outputs: rev01.json, rev01-grid.json, rev01-targets.json, rev01.log. Post hoc, not sealed: rev01_collective.py → rev01-collective.json; pairlack.py → pairlack-nt.json. Not committed.

## 1. Targets

Matthew–Revelation 105 (47 tuning, 58 held out). Galatians–Revelation generated 139 (76 / 63). Galatians–Revelation read 150 (66 / 84).

## 2. The predictions

Selected by the sealed rule: w = 1, D = 200, OPP off, k = 1, T = 22. FDR 0.06 (7,260 links, 447 by chance).

| | Sealed | Held-out result | Status |
|---|---|---|---|
| V1 | MR recall ≥ 0.60, null ≤ 0.15 | 0.052 (null 0.003) | **failed** |
| V2 | GRg recall ≥ 0.30, null ≤ 0.15 | 0.032 (null 0) | **failed** |
| V3 | GRr < GRg | 0.036 vs 0.032 | **failed** |
| V4 | among MR relations holding an opposed pair, OPP on adds recall | measured on all 105 MR, not the sealed subset of 17: OPP on 0.095 vs off 0.067 | **not scored as sealed** (the subset was not drawn); direction as predicted |

## 3. What the failure is

3.1 **The instrument does recover the Revelation relations.** With one shared rare word and a window of one verse, it recovers Matthew–Revelation at 0.92 and Galatians–Revelation generated at 0.78 (T = 5). At T = 9 the figures are 0.77 and 0.53.

3.2 **At those settings the null finds as many links as the texts do.** The FDR is 1.1–1.2: more verse pairs share a rare root after relabelling than before. FDR falls under 0.10 only above T ≈ 20, where recall is near zero. That is what the selection rule found.

3.3 **Why the null does this.** The relabel null permutes each book's rare roots within frequency bins. That keeps each book's internal recurrence and breaks its vocabulary: a root concentrated in Revelation is scattered as though any book might use it. Real books keep their rare words to themselves. So the null overstates chance sharing, and at the verse grain it is the wrong null.

3.4 **The right null makes single-word relations untestable one at a time.** A null that keeps each book's vocabulary and breaks only the alignment (verses permuted within each book) leaves the count of verse pairs sharing a given root unchanged. That count is the product of the root's occurrences in the two books. A relation of one rare word at one verse pair carries no more than "these two books share this word, here and here". This is arithmetic, not a defect of an instrument, and no instrument at this grain will turn one such relation into a test.

3.5 **So the Revelation relations carry evidence collectively or not at all**, through:
- co-localization: two or more in one window (testable under the verse-permutation null);
- regional clustering (§3.5 hotspots);
- order;
- exclusivity;
- the mode-specific grains (turn, frame).

That is the author's statistical arrow (15:01) put as a requirement on the instrument.

## 4. Two collective readings, post hoc

4.1 **Order.** The 105 Matthew–Revelation relations show no rank correlation of position: Spearman ρ = −0.06 (permutation p = 0.52, 10,000 draws). The relations do not run in parallel order. This bears only on sequential use; a transformation that redistributes is not tested by it.

4.2 **Exclusivity inside the ledger.**
- 64% of the ledger's MR relations rest on a root standing in nine or fewer NT books, against 17% of all 18,944 MT–RE verse pairs that share a rare root.
- 3.9% rest on a root found only in Matthew and Revelation, against 0.1% of all such pairs.
- This measures how the ledger was made (by rare-word reading). It is not evidence.

4.3 **Exclusivity across every book pair (symmetric; the aconite condition).** This counts roots standing in exactly two NT books, against an expectation set by each book's count of such roots.
- Known close pairs: Mt–Mk 43 vs 6.9 (5.9×); Eph–Col 4 vs 0.3; 1–2 Tim 6 vs 0.8; Mt–Lk 66 vs 17.6; 2 Pet–Jude 2 vs 0.1.
- **Mt–Re: 8 vs 7.0 (1.1×), rank 80 of 351.** Revelation's highest pairs are 1 John (1 vs 0.1), 2 Peter (3 vs 1.4) and Jude (1 vs 0.4).

At this grain Revelation's exclusive vocabulary with Matthew is at chance. The instrument has returned a result against its user, as it must be able to.

4.4 **What 4.3 does not measure.**
- **Turning and re-staging.** A relation that changes the words leaves no exclusive root.
- **Shared Synoptic vocabulary.** A word Revelation shares with Matthew and also with Mark or Luke is not counted as exclusive. If Revelation's vocabulary passed into the Synoptic family as a family, it would stand as Revelation + two or three Gospels, not as a pair. The count that bears on that is "Revelation + any subset of the Synoptics, no other book", against the same count for every other book. It is the next run.

## 5. Next, in order

5.1 **REV-02.** Same instrument with the verse-permutation null:
- co-localization (k ≥ 2 in one window) tested against chance;
- regional clustering of links per book pair;
- family exclusivity (§4.4).

Sealed, with the same held-out split.

5.2 **The frame grain.** Who does what to whom, from MACULA's roles. It is scored on GRr (speaker and frame operations) and on the MR relations marked "bearer exchanged".


**Seal edited after the run (18:40).** At the author's request (18:36), the spelling in the author's quoted ruling at §1.1 was corrected; no other change. Hash as sealed and run: a7fed9ec2fa870d4f7a0ff7b7facd09ffa1133cce82311eef31f956dbf661983. Hash now: 7dbb83962dfa4c03dad19bba1ce25a5501e61fcf8221792471c8095c4fbdb1f9.
