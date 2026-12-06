# SEAL-REV-01 — an instrument calibrated to recover the Revelation relations

Sealed before the run. Instrument: rev01.py. Not committed.

## 1. The author's requirement

1.1 16:44: "whatever the instruments are, they need to be instruments that can recover the revelation relations, since that is our working model of the source for the transformative practice."

1.2 The calibration target is therefore the ledger's Revelation relations, not the Septuagint citations. PHR-02 recovered none of the 105 located Matthew–Revelation relations and none of the 289 Galatians–Revelation relations (PHR-02-RESULTS §4).

## 2. What the targets look like (measured before sealing)

2.1 Matthew–Revelation, 105 located: median one verse on each side; median two shared roots at df ≤ 200; 95 share at least one such root, 54 at least two, 28 at least three; 86 have a listed member in both loci; 17 hold an opposed pair.

2.2 Galatians–Revelation, 289 located: 139 *generated* rows (paul/ord.json, each Galatians verse with the Revelation loci it is generated from) and 150 *read* rows (paul/ops_map.json, operations such as SPEAKER and FRAME+RUN). 148 share at least one rare root; 33 at least two.

2.3 So the relation the instrument must see is verse to verse, carried by one to three rare words, sometimes turned. A phrase of three slots within eight words is the wrong shape.

## 3. Instrument

3.1 Units: NT verses, MACULA roots (cfg.py). Nouns, verbs, adjectives, adverbs.

3.2 Score of a verse pair (x, y) in books X ≠ Y: Σ log(N/df) over roots with df ≤ D standing in both x±w and y±w (SAME), plus Σ log(N/df) over curated opposed pairs (OPP: a in x±w and b in y±w, with a absent from y±w and b absent from x±w). Opposition table: opp-curated.tsv (35 pairs, published, replaceable). A pair is a link when it has at least k members and score ≥ T.

3.3 Null: each book's roots relabelled within df bins (cfg.py's relabel), 10 draws, seed 20261205. The same scoring.

## 4. Calibration, held out

4.1 Targets: MR (Matthew–Revelation, all buckets), GRg (Galatians–Revelation generated), GRr (Galatians–Revelation read).

4.2 Split: a relation is in the tuning half when int(sha1(id), 16) is even; otherwise it is held out.

4.3 Grid: w ∈ {0, 1}; D ∈ {60, 120, 200}; k ∈ {1, 2}; OPP on or off; T from 4 to 30 in steps of 1.

4.4 A target is recovered when some link joins its two books with x within two verses of a locus on one side and y within two verses of a locus on the other. **Null recall** is the same count with the links of the null draws (mean over draws).

4.5 Selection, fixed now: on the tuning half (MR and GRg pooled), the setting with the highest recall subject to (a) global FDR ≤ 0.10, where FDR = mean null links / observed links over every NT book pair, and (b) null recall ≤ 0.15. Ties go to the higher T.

## 5. Predictions, on the held-out half at the selected setting

V1. MR recall ≥ 0.60, with null recall ≤ 0.15.

V2. GRg recall ≥ 0.30, with null recall ≤ 0.15. (GRg is the less circular set: its loci were assigned by generation, not found by a word search.)

V3. GRr recall < GRg recall. (The read rows are operations of frame and speaker; a lexical grain should see them less.)

V4. Among MR relations holding an opposed pair, recall with OPP on exceeds recall with OPP off, all else at the selected setting.

## 6. Reported without prediction

6.1 Every NT book pair's excess links per 1,000 verse pairs (observed − null), with Revelation's pairs ranked among all. The instrument runs every book against every other. Nothing in it knows which book is Revelation, and it can return Revelation's relations as no denser than any other book's.

6.2 Circularity, stated: the Matthew–Revelation rows were mostly found by rare-word reading, so their recovery by a rare-word grain is calibration, a necessary condition, not evidence. The held-out split, the null recall and the FDR are what make the recovery a measurement. The relations the instrument finds that the ledger does not hold, at the stated FDR, are the evidence it adds.
