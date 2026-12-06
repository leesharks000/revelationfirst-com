# PHR-02 — results against the seal

Seal: SEAL-PHR-02.md (sha256 7dd2db98…). Instrument: phr2.py. Scorer: score_phr02.py. Outputs: phr02.json, phr02-links.jsonl, phr02-score.json, phr02-recovered.jsonl, phr02.log. Same scorer run on the two configuration grains for comparison: cfg03-score.json (NT internal, SAME and OPP), cfg04-score.json (all corpora, SAME only). Not committed.

## 1. Totals

1.1 Links 2,758 (null 36.5). Strict OPP 196 (null 13.2). Plain 2,562 (null 23.3).

1.2 Ledger relations located in the instrument: 612 of 1,135. Unlocated: Thomas 225; the scrolls 109 across 26 manuscripts; "Catholic letters" 25; Testaments and Sibyllines 8; no locus (Josephus given only as "AJ"/"BJ", and similar) 78; more than two texts 83.

## 2. The six predictions

| | Sealed | Result | Status |
|---|---|---|---|
| Q1 | strict OPP ≤ ½ of 225, and ≥ 3× null | 196; 14.8× null | **failed** on the first clause |
| Q2 | OPP share of recovered relations higher for TURN than KEEP | TURN: 0 of 62 recovered, share undefined | **failed** |
| Q3 | recall KEEP > RESTRUCTURE | 8.8% (5/57) vs 1.7% (3/178) | held |
| Q4 | recall `failed` < `tested` | 0/3 vs 5/108 | held, uninformative (n = 3) |
| Q5 | by Revelation verses covered: Ezekiel, Daniel, Isaiah in top 5; Joshua out | Daniel-OG 13, Ezekiel 8, Exodus 6, 1 Chron 6, Psalms 6, Daniel-Th 6, Isaiah 6 (7th by excess); Joshua gone | **failed** (Isaiah 7th) |
| Q6 | Mic 5:1 and Zech 11:13 not recovered | neither recovered | held |

Matthew's twelve formula citations: 6, as in PHR-01.

## 3. Second defect: the opposition table

3.1 The strict rule did what it was built to do: no top OPP link now holds both members of a pair. But most surviving OPP slots are not opposites. The table (rel.py's list lifted to roots, plus the privative rule) pairs words with their own compounds and derivatives: εἰσέρχομαι/ἔρχομαι 39, διαλέγομαι/λόγος 31, χειροποίητος/ποιέω 33, ἐκλέγομαι/λόγος 16, ἀντιλέγω/λόγος 18, ψευδο-/μαρτυρ- 8. Mt 26:41 / Mk 14:38 is flagged because one reads εἰσέλθητε and the other ἔλθητε.

3.2 Read post hoc (not sealed): with pairs dropped where one root contains the other, 74 OPP links remain. Of the pairs left, some are opposites (σκότος/φῶς 19, γρηγορέω/καθεύδω 8, φανερός/κρυπτός 7, κλείω/ἀνοίγω 8, ἀγαπάω/μισέω 5, σοφός/μωρός 6, ἀρνέομαι/ὁμολογέω 2, σκορπίζω/συνάγω 1) and some are produced by the lemmatizer (καρδία/ἔλεος, ψυχή/πολύς, μάχαιρα/ποιέω).

3.3 Turns at phrase grain worth reading in place, from that residue:
- Lk 13:25 / Rev 3:20: the door shut against the knocker; the door opened to the one who knocks.
- Mt 26:31 / Isa 40:11: the shepherd struck and the sheep scattered; the shepherd gathering.
- Mt 6:6 / Tob 8:13: the door shut for prayer; the door opened.
- Jn 12:35 / Rev 21:23: walking in darkness; the city with no need of sun.
- Mk 13:24, Mt 24:29, Rev 8:12 against one Philo locus, De specialibus legibus 142 (the book is not yet fixed: four units carry that number; the one on the moon's monthly course is the likeliest), and against Somn. 1.53. Sun, moon and darkness in all of them.

3.4 Repair, for PHR-03: the opposition table rebuilt as a curated list of contraries, with no pair whose roots share a stem, published as a file and sealed before the run. The table is a parameter a reader can replace and rerun.

## 4. The main result: each grain sees a different mode of use

Same scorer, same ledger, same mode classes.

| Grain | located | recovered | KEEP | TURN | RESTRUCTURE | OPP share of recovered |
|---|---|---|---|---|---|---|
| Phrase (PHR-02, all corpora) | 612 | 35 | 8.8% | 0% | 1.7% | 0 |
| Configuration, NT internal (CFG-01 v0.3, SAME + OPP) | 612 | 26 | 1.8% | 8.1% | 5.1% | 2 of 9 RESTRUCTURE |
| Configuration, all corpora (CFG-02, SAME only) | 612 | 6 | 0% | 0% | 0% | — |

4.1 The phrase grain recovers quotation: the Septuagint citations in Matthew and Galatians and the NT–NT quotations (Rom 13:8–10 / Mt 19:18–19; 1 Pet 2:6–8 / Mt 21:42; 1 Cor 11:23–25 / Mt 26:26–28). It recovers none of the 105 located Matthew–Revelation relations and none of the 289 Galatians–Revelation relations.

4.2 The NT configuration grain, which has a window of three verses and admits opposed roots, recovers turned and restructured relations at four to five times the rate it recovers kept ones. The profile is the reverse of the phrase grain's.

4.3 The all-corpora configuration grain, as sealed for CFG-02 (SAME only, df ≤ 80), recovers almost nothing in the ledger.

4.4 So the author's point holds in the numbers: a grain calibrated on quotation of the Septuagint sees quotation, and ranks partners by how much they are quoted. The relations the ledger records between Revelation and Matthew or Galatians are of another kind, and neither the phrase grain nor the all-corpora configuration grain sees them. Each grain has to be reported with its recall by mode, and no grain is the measure of relation.

4.5 What this does not show: that the ledger's Revelation relations are weak. The ledger was built by reading operations; recall measures only whether an automatic grain reproduces the record. The Matthew–Revelation relations average 4.2 listed members and the Galatians–Revelation relations average 41 (they are generation rows from the T packs, whole word-sets), so neither has the shape of a phrase.

## 5. Next

5.1 PHR-03: the curated opposition table (§3.4); the configuration grain extended to all corpora with OPP admitted and df raised to the NT-internal setting; both scored by mode on this ledger. A grain for the ledger's own mode, the frame grain (who does what to whom, MACULA A0/A1/A2), follows, scored the same way.

5.2 The scrolls through the Greek–Hebrew bridge, scored by mode against the 109 scroll relations the ledger holds.

5.3 Every p-value, when any is given, is computed over configurations, not links (see DIRECTION-METHODS §9).


## 6. Rerun on the repaired seats, 6 December 2026

The first run (5 December, 16:34) stood on the Swete seat and the Philo seat before either repair. Both had read their critical apparatus into the text: Swete was repaired at 00:36, Philo at about 12:00 (alexanarch errata in each seat's `source.json`). PHR-02 was rerun unchanged and rescored by `score_phr02.py`. `phr02.json` and `phr02-score.json` are replaced; the first run stays in git history (revelationfirst 2dbfab5). This rerun does not separate the two repairs' effects.
- **Q1:** strict 196 observed against 13.2 → **243 against 25.2**; plain 2,562 against 23.3 → 2,774 against 31.7.
- **Recall of the ledger by mode of use:**
  - all rows 35 → 42;
  - read 27 → 32 (0.084 → 0.099);
  - generated 3 → 5 (0.017 → 0.028);
  - TURN 0 → 0.016.
- **Matthew's twelve:** 6 → 7.
- **The main result stands:** a grain calibrated on quotation sees quotation, and its recall of the ledger's generated and restructured relations stays under 3%.
