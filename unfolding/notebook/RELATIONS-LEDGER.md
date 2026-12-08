# The Relations Ledger: working file v0.5

Opened 5 December 2026 from the relations hologram (#1813 v1.1). This is a working file. It is not a deposit and is not to be deposited without the author's word.

The author's words are quoted with spelling corrected at the author's request (18:36); the wording is unchanged.

**v0.5 (8 December, about 03:15).** Adds §6, incipit citations: places where a book may be named by its opening words, entered as relations of reference with no direction verdict. The author, 03:11: "for now lets record it in the relations ledger".

**v0.4 (6 December, about 04:40).** Layer W is at WHOLE-MAP v0.3: Thomas and the scrolls enter through the two instruments that calibrate (MAP-TS-03 as TS3, THO-03 as THO3), and the map grows from 145 texts to 439. Layer D now holds its first instrument, the recognition arrow, as **a marked instrument, not calibrated**: it fails its controls (RA-CTL-01). §1 and §5 are rewritten accordingly. The ledger is the working hub of #1813 v2.0, which is drafted from it. The author, 03:51: "it is more of a total nt + extended lit relations, and it needs to include all its files as attachments, that will be our working hub".

**v0.3 (23:15)** adds layer W, the whole map (`work/ledger/WHOLE-MAP.md`): every pair of 145 texts with every layer that relates them, the received maps and the three symmetric instruments folded in beside R1. §5 is rewritten accordingly. The author, 22:38: "weve gotten sidetracked here - we were attempting to establish relations across the whole, so that dependencies could be examined from the total relation map".

v0.1 (14:40) drew directed edges with "settled" and "leans" verdicts. **v0.2 (15:20) withdraws every verdict.** It rebuilds the ledger as relations only, from the structured row files and from a full reading of the Thomas, Matthew and Paul working notebooks. Direction has its own working file beside this one, `work/ledger/DIRECTION-METHODS.md`.

## 0. The author's rulings governing this file

**14:50**
> "we presume no direction but revelation first - and even that is up for grabs under enough pressure - and we begin merely by mapping relations. i want the order to emerge as necessity among the relations without presuming a single hypothetical text."

**14:52**
> "i mean obviously if there are directional indicators we want to preserve that... my point is that we have not asserted what methods do and don't determine direction. and those would have to be discovered and argued for - the existing methods are insufficient, direction imposed on relation as bad inference..what we most need is methods that could in fact definitively determine direction. as far as i know those don't exist, and the ones they say do so, don't do so"

**15:01**
> "this needs to operate on multiple levels. philologically, instance to instance, it's difficult to show direction. statistically tho - if ten different texts generally presumed separate show borrowings from one text, that suggests source priority…"

**15:03**
> "revelation is a better book. revelation is *inherently* a more generative artifact than the gospels or the epistles."

**Standing rules carried over**
- No received date weighs anything (27 November, 14:07).
- No hypothetical source is supposed; residue is held open (27 November, 16:41).
- Josephus is not a control (27 November, 14:16).
- A standing licenses only what it names.

## 1. Layers

| Layer | What | File |
|---|---|---|
| **R1**, relations from rows | one object per sealed, counted, generated or read row in the programme's structured files; texts, loci, members, operation, standing, record; **no direction field** | `work/ledger/relations.jsonl` (1,135 relations; sha256 d6baafe5e165…), built by `build_relations.py` |
| **R2**, relations from the notebooks' prose | every relation, count, order test and failure the notebooks state, each with its line and a verbatim quote | `work/ledger/relations-prose.jsonl` (1,362 statements) |
| **T**, transforms | the operators each programme states (T_Μ, the letter rules, Thomas's five, Galatians' sixteen, John's signs) | carried in R1's `operation` and R2's `operation`; not yet one scheme |
| **D**, warrants | **none yet calibrated.** Candidates, tests and the calibration design are in DIRECTION-METHODS.md. The first instrument run is the recognition arrow (readers given one side reconstruct the other; agreement compared across arms). On pairs of known direction (RA-CAL-01) the Feist genre term dominates; on the Galatians–Revelation mapping (RA-GR-01/02) agreement and recovery differ by arm; on controls and randoms (RA-CTL-01) Josephus off the ceiling goes the wrong way, the Feist reciprocal pair shows the queried side dominating, and a random map reproduces the agreement gap. The Galatians–Revelation recovery gap (+0.18 at hit@1) is unexplained; the candidate is the side from which an interpretive mapping was read. Held as a marked instrument for testing on a further range of texts (the author, 6 December). | `work/ledger/arrow/` |
| **H**, histories | not yet run | — |
| **W**, the whole map | every pair of 439 texts; per cell, R1 rows, received Septuagint–NT maps (WH, Swete 1900, Swete 1906, Charles, Burton/Lightfoot), our reading, and the CFG-02, PHR-02, REL-02, MAP-TS-03 and THO-03 instruments with their expectations; unseen cells marked unseen | `work/ledger/whole/` (11,485 cells), built by `build_whole.py`; read in `WHOLE-MAP.md` (v0.3) |
| **K**, known-provenance controls | the Gospel of Antioch against Thomas (114 × 114, LABOR's RECOGNITION-ARROW-02 run with twelve blind readers), and the Feist pair; artifacts whose provenance is known, used to calibrate instruments | `work/ledger/arrow/antioch/`, `work/feist/` |

R1 and R2 are never added together. R2 restates many R1 rows, and it also carries what rows cannot: aggregates, order tests, failures and withdrawals.

**Provenance of R2.** The four readers read their ranges whole: Unfolding Map lines 1–1403, 1404–3330 and 3331–4908, and the Paul notebook with OPS-MAP and OUTLINE-PAUL. Every one of the 1,362 quotes was checked by script and stands verbatim in its file.
- 1,300 stand on the line cited.
- 62 (46 Paul, 16 Unfolding Map) stand elsewhere in the same file, at a line the reader numbered differently. These are found by search.
- Loci the readers supplied without notebook support are marked in the summaries (UB038, UB115).

The Thomas notebook (THOMAS-WORKING) was read whole in session and enters through `thomas/composition.json` and `thomas/jt.json` in R1.

## 2. R1: what the rows connect

32 texts, 138 pairs. The table shows the pairs with the most rows. "Generated" means the Galatians generation (#1823 §6), one row per verse. It is neither a test nor a reading.

| Pair | Rows | Tested | Generated | Read | Failed |
|---|---|---|---|---|---|
| Galatians – Revelation | 296 | 1 | 139 | 156 | 0 |
| Matthew – Revelation | 183 | 106 | 0 | 64 | 13 |
| Matthew – Septuagint | 85 | 0 | 0 | 85 | 0 |
| Galatians – Septuagint | 75 | 0 | 39 | 36 | 0 |
| Matthew – Scrolls | 68 | 58 | 0 | 0 | 10 |
| Matthew – Thomas | 43 | 40 | 0 | 0 | 3 |
| Revelation – Thomas | 40 | 40 | 0 | 0 | 0 |
| Josephus – Matthew | 38 | 38 | 0 | 0 | 0 |
| John – Thomas | 37 | 37 | 0 | 0 | 0 |
| Mark – Matthew | 36 | 24 | 0 | 7 | 5 |
| Mark – Revelation | 36 | 22 | 0 | 9 | 5 |
| Luke – Revelation | 33 | 22 | 0 | 7 | 4 |
| Luke – Matthew | 32 | 23 | 0 | 5 | 4 |
| Septuagint – Thomas | 29 | 23 | 0 | 0 | 6 |
| Revelation – Scrolls | 28 | 24 | 0 | 0 | 4 |
| Luke – Thomas | 27 | 27 | 0 | 0 | 0 |
| Catholic letters – Galatians | 26 | 0 | 0 | 26 | 0 |
| Mark – Thomas | 23 | 23 | 0 | 0 | 0 |
| Matthew – Philo | 22 | 17 | 0 | 4 | 1 |
| Philo – Thomas | 16 | 16 | 0 | 0 | 0 |
| Matthew – Romans | 12 | 12 | 0 | 0 | 0 |
| James – Matthew | 11 | 11 | 0 | 0 | 0 |
| John – Revelation | 10 | 5 | 0 | 3 | 2 |
| Philo – Revelation | 10 | 6 | 0 | 4 | 0 |
| Luke – Mark | 9 | 5 | 0 | 1 | 3 |
| John – Matthew | 8 | 5 | 0 | 1 | 2 |

**What this table measures, and what it does not.** It measures where the programme looked. The rows were made by searching outward from Revelation, Matthew, Galatians and Thomas. So the degrees (Revelation 25 other texts, Matthew 23, Galatians 22, Thomas 17) are partly the design. The thinness of the John and Luke rows is a fact about the search, not about the texts. A symmetric search, every text against every text on one instrument, is the precondition of the statistical argument (DIRECTION-METHODS §3.2).

**Where "tested" means less than it says.** The letters' and Josephus's rows count as tested because their lists held as wholes (49 of 52; 32 of 38). Their per-row status was not recomputed: the scripts `bh.py` and `bj.py` would not run outside their original working tree.

## 3. R2: what the notebooks say about the relations, in summary

From the readers' summaries, which are kept beside the file as `UA-`, `UB-`, `UC-` and `P-summary.md`.

**Relations that recur at the highest standing**
- Rev 22:12–13 and Matt 20:1–16, the labourers: blind packs 13 of 13 on six runs; the Sir 51:30 control 2 of 13; each half of the seed alone gives no parable. The notebook says this "does not show the direction of dependence".
- Rev 1:7 with Matt 24:30 and John 19:37: ἐξεκέντησαν stands only at Rev 1:7 and John 19:37, and not in the Septuagint.
- Rev 11:1–13 and the passion: each is the other's nearest neighbour from both ends; the residue is large on both sides (34 of 55; 73 of 81).
- Rev 6:6, divided by complete lists: the coin to Matt 20:2, oil and wine to Luke 10:34, barley to John 6:9.
- Buying and selling: all four of Revelation's bearers have a telling in Matthew.
- Rev 3:19–21: three constructions exclusive in the New Testament, each at one Synoptic place with the sign or seat turned. Acts 12 holds more of the door than any Gospel.
- Rev 12:1–6 through Matt 2: **the only forward walk in Matthew**. Rev 12:4 with Matt 2:9 was predicted before it was looked up and held.
- *War* 6.300–309 through Matt 21–27: **the only source whose own order runs with Matthew's across more than a chapter.**
- Gal 1:12 with Rev 1:1: the three words, in order, with διά's case. The Galatians frame test held 5 of 5. The prescript Rev 1:4–6 with Gal 1:3–5 is the only New Testament opening with the greeting, the deed for sins and the doxology together. The doxology's wording is 4 Macc 18:24, and Revelation's κράτος is 1 Peter's.
- Thomas and Revelation: 34 of 36 sealed pairs, 22 non-Synoptic. Thomas and Matthew go to the same verses of Revelation beyond what region predicts.
- John's signs: barley with the denarius, and the anointed eye, are exact. The signs keep no order.
- The scrolls: Revelation's city, war and liturgy at one shelf; Matthew's statute at another.

**Order, everywhere it was tested.** No whole-book order between Revelation and any Gospel (−0.092 for Matthew, leaning backward, not significant). None in John piecewise (p 0.49). None of Galatians through Revelation, globally or within (tau 0.078; −0.002), though local clustering is strong (z 10.7). Matthew does not walk Septuagint books in order either. The two kept orders are Rev 12:1–6 in Matt 2 and *War* 6 in Matt 21–27.

**Instruments that failed, kept as failed**
- the four laws, one per Gospel;
- operators assigned by reading, which do not survive being computed;
- the whole-relations build (5 of 5);
- three of the four seat mappings (S2, the person tests P1–P4, the W lines);
- rotation at chapter 12;
- the miracles as opposed plagues in Matthew (S1);
- five finder instruments;
- the ancestral-field test in Galatians (3 of 4, blind at its decisive step);
- Galatians' grading B3–B5;
- the one-to-one spine in Paul.

**Direction statements in R2.** 161 of the 1,362 carry a direction asserted or tested by the notebook. Their kinds: order-kept 37, explanation or economy 24, citation 22, institution 19, correction 18, restoration or route 16, crossing or circuit 14, genre-step 7, residual vocabulary 2. Under v0.2 every one is data in `asserted`, and none is a warrant. The notebooks' own verdicts on direction counts are collected in DIRECTION-METHODS §6. Every count meant to decide direction between Revelation and a Gospel came out undecided. One, on complementary inheritance at five paired seeds, came out cheaper for the reverse (2D.5).

## 4. Corrections to v0.1

- **v0.1's "settled" and "leans" verdicts are withdrawn.** These include Revelation → Galatians by citation; scrolls and Philo → Revelation; Revelation → Thomas; Philo → Thomas; and Revelation → John. Each is now a relation with its asserted direction kept as data.
- **Thomas's sealed residue is six** (46, 48, 70, 74, 97, 102), and four after a hand count. 46 failed only on Nestle's spelling Ἰωάνου (THOMAS-WORKING T7.5).
- **The author's ruling of 1 December, 13:04, already held what v0.1 half-restated.** "the synoptics preceding Thomas is an inference that hasnt been sufficiently justified". Frames stripped and frames added are one observation (T11).
- **#1823's 139 against 140.** `paul/ord.json` reproduces 139 verses with a Revelation place named. The 140 at #1823 0.4 is the outlier.

## 5. Next

**At v0.4,** the order is WHOLE-MAP v0.3 §4: CFG-02 and PHR-02 rerun on the repaired Septuagint seat; a null of each cell's own size; the Testaments and Sibyllines; the strongest TS3 and THO3 pairs read as places. Beside it, the arrow tested on a further range of texts of known direction, and NOVEL-LOGIA's off-number convergences (Antioch 97 ← Thomas 57/96; 57 ← 109; 76 ← 97) read as places. What follows is as written at v0.3; items 1 and 2 are done.

The order is now WHOLE-MAP §4. Item 1 of v0.2 (a symmetric search) is three-quarters done: CFG-02, PHR-02 and REL-02 read the NT, the Septuagint, Philo and Josephus every pair against every pair. What remains is the gap: Thomas and the scrolls.
1. The scrolls into CFG and PHR through dss/bridge.py, calibrated on the biblical scrolls first (WHOLE-MAP §4.1).
2. Thomas into CFG and PHR: by its Greek loanwords now, and by a Coptic–Greek bridge if a Sahidic NT is seated (§4.2).
3. A null of each cell's own size in every layer (§4.4).
4. Carried from v0.2: one scheme of operators across T; and R2 joined to R1 by locus.

## 6. Incipit citations (opened 8 December 2026)

These are places where a phrase may name a book by its opening words. The convention, naming a work by its first words, is collated in #1823 §3.7. The relation entered is reference by title. Under §0 no direction is entered; the order a reference would imply is a consequence, recorded as such. Greek is from the seated Nestle 1904 (`data/corpora/gnt-nestle1904`). Patristic lines are from the seated corpora named. "Archive" says whether a deposit already reads the place as a citation, checked by text search of the deposited texts and this repository; the commentary record at each place has not yet been read.

The occasion: Gal 1:12 (#1823), clarified by #1837 as citation by first line. The author, 01:26: "that is a citation by first line. citing a book. according to the same convention by which everyone else cites books". Asked at 02:50: "are there other examples of citing books like this in scripture that have gone unnoticed?"

| # | Place | Words | Title it would name | Received reading | Archive |
|---|---|---|---|---|---|
| I1 | Gal 1:12 | δι' ἀποκαλύψεως Ἰησοῦ Χριστοῦ | Ἀποκάλυψις Ἰησοῦ Χριστοῦ (Rev 1:1) | an event of revelation | read as citation: #1823; #1837 |
| I2 | 1 Pet 1:7 | εὑρεθῇ εἰς ἔπαινον καὶ δόξαν καὶ τιμὴν ἐν ἀποκαλύψει Ἰησοῦ Χριστοῦ | the same, anarthrous, dative after ἐν | the parousia | #1823 registers it only as a place of the exact phrase on a commentator's page |
| I3 | 1 Pet 1:13 | τελείως ἐλπίσατε ἐπὶ τὴν φερομένην ὑμῖν χάριν ἐν ἀποκαλύψει Ἰησοῦ Χριστοῦ | the same | the parousia | not read as citation; #1823 notes only its absence from the commentator's page |
| I4 | Phil 4:15 | ὅτι ἐν ἀρχῇ τοῦ εὐαγγελίου, ὅτε ἐξῆλθον ἀπὸ Μακεδονίας | Ἀρχὴ τοῦ εὐαγγελίου Ἰησοῦ Χριστοῦ (Mark 1:1) | "at the beginning of the gospel", a time | none |
| I5 | 1 Clem 47:1–2 | Ἀναλάβετε τὴν ἐπιστολὴν τοῦ μακαρίου Παύλου τοῦ ἀποστόλου. τί πρῶτον ὑμῖν ἐν ἀρχῇ τοῦ εὐαγγελίου ἔγραψεν; | the same | a time in Paul's mission | none (seated: `clement-of-rome-greek/text/1-clement.txt` l. 661) |
| I6 | Rom 2:16; Rom 16:25; 2 Tim 2:8 | κατὰ τὸ εὐαγγέλιόν μου | a gospel book, in the form of the gospel titles (Εὐαγγέλιον κατὰ …) | Paul's preaching | none |
| I7 | Eusebius, HE III.4.7 | φασὶν δ' ὡς ἄρα τοῦ κατ' αὐτὸν εὐαγγελίου μνημονεύειν ὁ Παῦλος εἴωθεν, ὁπηνίκα ὡς περὶ ἰδίου τινὸς εὐαγγελίου γράφων ἔλεγεν κατὰ τὸ εὐαγγέλιόν μου | Luke's gospel, read as named by I6 | an ancient witness reporting I6 read as a book citation | none (seated: `eusebius-historia-ecclesiastica-lake`, book 3, ch. 4, §7) |

Notes, as observations:
- **I2, I3.** The phrase is Rev 1:1's title in the case ἐν requires, as Gal 1:12 has it in the case διά requires. At I3, φερομένην ὑμῖν is present: the grace "being carried to you". 1 Peter's addressees are Pontus, Galatia, Cappadocia, Asia and Bithynia (1:1). The other places of the phrase family are articular or carry κυρίου (1 Cor 1:7; 2 Thess 1:7; 1 Pet 4:13); they are not entered.
- **I4, I5.** Mark's incipit is Ἀρχὴ τοῦ εὐαγγελίου Ἰησοῦ Χριστοῦ. At I5 the phrase stands in a sentence about taking up a letter and what was written in it.
- **I6, I7.** An ancient reading in which Paul names a book is attested and reported by Eusebius ("they say"). It does not survive into the received reading of the verses.
- **Controls, recognized.** Matt 1:1 Βίβλος γενέσεως Ἰησοῦ Χριστοῦ is read as taking Genesis's formula (Gen 2:4; 5:1), and John 1:1 Ἐν ἀρχῇ as taking Genesis's incipit. Matthew, Mark and Revelation each open in the form *X Ἰησοῦ Χριστοῦ*. Where the book named would be Genesis, the reading by title is received; at I1–I6 it is not. That difference is what #1838 is built to measure.

Owed: the seated commentaries read at I2–I6, under #1838's coordinates (P/X/A/J); the commentary record at I7; and the reading of each place as a place.

