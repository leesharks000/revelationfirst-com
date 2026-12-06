# MAP-TS-01, -02, -03: Thomas and the scrolls against every text — results

Seals: SEAL-MAP-TS-01.md (9f1b8ce9…), SEAL-MAP-TS-02.md (ee9b0593…), each sealed before its run. Instruments: mapts01.py, mapts02.py. Outputs: mapts01-T.json, mapts01-S.json, mapts01-S1diag.json (diagnosis, after the result), mapts02.json; logs mapts01-S.log, mapts02.log. Not committed.

After MAP-TS-01 ran, mapts01.py was edited once, to add an optional diagnostic dump (environment variable DIAG). The sealed computation is unchanged. Hash now: efe543c1…

**Standing in one line (6 December, after MAP-TS-03 and THO-02): both now calibrate.** The scrolls enter through MAP-TS-03 (§4). Thomas enters through THO-02 (THO-01-RESULTS.md §4). The failures of MAP-TS-01/02 below are kept as the record of how each route was found.

## 1. Thomas (MAP-TS-01, part T)

| | Result |
|---|---|
| Coptic loans (T-C) | 116 units, but only 35 carry a rare root (2–200 units), 45 roots in all; Thomas links to one unit each of Luke, Matthew and Mark |
| Greek papyri, preserved (T-G) | 139 windows, 87 with rare roots; at most 3 links to any text (3 Kingdoms, Genesis) |
| T1, papyri find their own sayings | **failed: no link at all** between the papyri and the Coptic sayings |
| T2, Matthew and Luke in the top three NT books | holds on paper (Luke, Matthew, Mark), on one observation each: vacuous |

Checked after the result: the transliteration and the papyrus cleaning do what the seal says (sample units and root frequencies are in mapts01-T.json). The failure is the design meeting the text:
- **The loans that would carry relations are common.** μαθητής is in 285 units, κόσμος 926, πνεῦμα 890, ἑρμηνεία 233, so all of them fall above the rare limit. The rare loans left are one or two per saying.
- **The two witnesses share almost no Greek words.** The papyri's Greek (γεύσηται, παύσασθαι, βασιλεύσει) stands in the Coptic as native Coptic words, not loans. A loan-word reading cannot meet the papyri, so T1 fails for a structural reason.
- **The lemmatizer keys some papyrus forms as unseen** (~βασιλε for βασιλεύσει, ~παυσασ), its known weakness on new forms (CFG-02: 43% recall).

**Route.** Thomas can be read in whole only through a Coptic–Greek bridge, learned from a Sahidic New Testament aligned verse by verse with the Greek, the way dss/bridge.py learns Greek–Hebrew. No Sahidic NT is seated. The papyri (139 lines, about 20 sayings) can enter the Greek instruments directly. They are seated (nh-greek-witnesses), but what is preserved is too broken for a three-root configuration grain. They need the phrase grain or a calibrated two-root rule.

## 2. The scrolls

### 2.1 MAP-TS-01, part S: failed

S1 11/108 biblical scrolls placed with their own book; S2 Baruch first for 11Q19; S3 Proverbs first for 1QpHab.

**Diagnosis (after the result, mapts01-S1diag.json).**
- **The raw counts place the scrolls correctly.** Each of the twelve largest biblical scrolls has its own book as its top partner: 1QIsaᵃ–Isaiah, 4Q22–Exodus, 4Q27–Numbers, 11Q5–Psalms, 4Q72–Jeremiah, and the rest.
- **The statistic saturates.** It counted "units of X linked to any window of Y". A scroll carrying a book carries that book's vocabulary throughout, so windows rebuilt from random lines of the same scroll still link almost every unit somewhere: 1QIsaᵃ–Isaiah 605 observed against 568 expected.

### 2.2 MAP-TS-02: failed, less badly

Three statistics, chosen on the odd calibration scrolls and tested on the even ones.
- **Choice on the odd scrolls:** A (linked pairs) 8, **B (units linked at ≥ 4 lexemes) 11**, C (best window) 5. B was chosen.
- **S1′, the test on the even scrolls: B places 20 of 54 (37%) against 70% sealed. Failed.** For the record, A 8 and C 6 on the even scrolls.
- **S2′:** 11Q19's top three are Deuteronomy 30.2, Joshua 17.6, 2 Kingdoms 12.0, one of the four needed. Failed.
- **S3′:** 1QpHab's top Septuagint partner is Deuteronomy. Failed.
- **Layer marked uncalibrated**, as SEAL-MAP-TS-02 §4.4 requires. Its 46,796 pairs are in mapts02.json and do not enter the whole map as tested relations.

**What the failures show.** Subtracting a null that keeps the scroll's own vocabulary takes away the very signal that places a biblical scroll, its vocabulary. What is left, local co-occurrence through a bridge that gives each Greek stem up to four Hebrew lexemes, is too noisy to place a scroll at book level: 1QIsaᵃ lands on Numbers, and 11Q5 on 2 Paralipomena. A null of this kind asks the right question of a non-biblical scroll ("does a passage here meet a passage there?"), but this bridge cannot yet answer it.

### 2.3 What the uncalibrated map shows, as places to read only

Statistic B, scrolls with at least 20 windows.

| NT book | its scroll partners by excess (obs against exp) |
|---|---|
| Revelation | 4Q159 Ordinances (11 against 0.6); 4Q405 Songs of the Sabbath Sacrifice (10 against 1.2); 1QHa (22 against 15.6); 11Q17 Songs of the Sabbath Sacrifice (9 against 3.0); 1QpHab; 4Q209 Enoch, Astronomical Book |
| Matthew | 4Q223–224 Jubilees (35 against 17.2); 4Q159; 4Q365 Reworked Pentateuch; 1QpHab; 1QSa |
| John | 4Q223–224 (28 against 9.0); 4Q159; 1QSa; 1QS |
| Luke | 4Q159 (14 against 1.6); 4Q223–224; 1QSa; 4Q252 |
| Galatians | 4Q266 Damascus Document (12 against 0.0); 4Q367 Reworked Pentateuch |

The Sabbath Songs beside Revelation match the received comparison, the heavenly liturgy. Nothing here is a tested relation.

## 3. Next, for the author's ruling and in order

1. **The scrolls, MAP-TS-03.**
   - **The expectation.** Use the contingency expectation (row total × column total ÷ grand total on raw counts), which compares a pair with each text's general rate instead of subtracting its vocabulary. The raw counts already place the large biblical scrolls.
   - **A fresh calibration.** The 108 biblical scrolls have now been seen under three statistics, so the calibration moves to targets not yet looked at: the pesharim on their books. 4Q169 → Nahum, 4Q171 → Psalms, 4Q161–165 → Isaiah, 4Q166–167 → Hosea, 1QpMic and 4Q168 → Micah; 1QpHab is already seen.
   - **A sharper bridge.** Take each Greek stem's first lexeme only, or weight lexemes by the bridge's Dice score. Sealed before it is looked at.
2. **Thomas, by bridge.** Seat a Sahidic NT (Coptic SCRIPTORIUM, CC-BY) and learn a Coptic–Greek bridge. That would be a new seating in the originals library, which is the author's to rule. Until then Thomas is mapped only by the programme's own rows.
3. **The papyri at phrase grain**, through PHR-02's instrument, sealed with the papyri's own sayings against the Coptic as calibration once the bridge exists.

## 4. MAP-TS-03: calibrates

Seal: SEAL-MAP-TS-03.md (7b120048…), sealed before the run. Instrument: mapts03.py (MAP-TS-02 with three changes); output mapts03.json; log mapts03.log. Runtime 6 s. The Septuagint is the repaired seat.

The three changes, together:
1. **Bridge:** each Greek feature reaches only its top Hebrew lexeme, at Dice ≥ 0.20.
2. **Expectation:** the contingency expectation on raw counts, scored by Pearson residual.
3. **Calibration:** on targets never examined, the ten continuous pesharim.

| test | result |
|---|---|
| **P1, pesharim to their own book (primary, A)** | **8 of 10, sealed threshold 7: holds.** Chance about 2% each. |
| P1 on B / C / raw counts | 8 / 7 / 6 |
| 1QpHab → Habakkuk (seen, not counted) | first, z 60.1 |
| P2, biblical scrolls to their own book (seen, reported) | **88 of 108**, against 11 (MAP-TS-01) and 20 of 54 (MAP-TS-02) |

**The pesharim:**
- **Placed:** 4Q169 → Nahum (z 41.9), 4Q171 → Psalms, 4Q161, 4Q162 and 4Q163 → Isaiah, 4Q166 and 4Q167 → Hosea, 1Q14 → Micah.
- **Missed:** 4Q165 (Ruth first, Isaiah second) and 1Q16 (Jeremiah first).

**What made the difference.** The redeal null of MAP-TS-01/02 subtracted the very vocabulary that places a scroll. The contingency expectation compares each pair with both texts' general rates instead. With one lexeme per Greek feature, the bridge stops spraying links.

**Sanity on the unexamined, from the map** (obs ≥ 5):
- 11Q19, the Temple Scroll → Numbers, Leviticus, Ezekiel, Deuteronomy;
- 4Q174, the Florilegium → 3 and 2 Kingdoms (the Nathan oracle);
- 1QM, the War Scroll → Josephus's War, Antiquities, 1 Maccabees, Judith;
- 4Q225, Pseudo-Jubilees → Romans (z 32.8), Galatians (z 23.9), Genesis. 4Q225 retells Gen 15:6, Abraham believed and it was reckoned;
- the Songs of the Sabbath Sacrifice: 11Q17 → Ezekiel, then Revelation (z 15.5); 4Q405 → Ezekiel, then Revelation (z 9.5).

**P3, the map.**
- 7,806 pairs with obs > 0; 2,155 at z > 3.
- The seal fixed the statistic but not an entry threshold. Pearson residuals are unstable where E is tiny: Galatians–4Q521 has 5 observed against an expected 0.012.
- So the reading list taken is obs ≥ 5 and z ≥ 3: 1,329 pairs, 80 of them with an NT book. This threshold was set after the result and is stated as such.
- The pairs go to the whole map as tested relations, with obs, exp and z carried in every cell, so a later stricter rule can re-cut them.

**NT partners at obs ≥ 5, by z:**

| NT book | scroll partners |
|---|---|
| Revelation | 11Q17 (15.5), 4Q365 (10.4), 4Q405 (9.5), 4Q432 (7.4), 4Q525 (6.9) |
| Matthew | 4Q389 (13.2), 4Q388a (9.5), 4Q379 (6.4), 4Q223–224 (6.2) |
| Luke | 4Q389, 4Q388a, 4Q204 Enoch (8.4), 4Q379, 4Q176 |
| John | 11Q14 (14.8), 4Q285 (10.6), 4Q223–224, 4Q252 |
| Acts | 4Q223–224 (10.4), 4Q389, 4Q522 |
| Romans | 4Q225 (32.8), 4Q166 (14.1), 1QS (10.1), 4Q223–224 |
| Galatians | 4Q521 (46.2), 4Q225 (23.9) |
| Hebrews | 4Q512, 4Q225, 4Q223–224, 4Q258 |
| James | 4Q393 (14.0), 4Q504 (10.2), 1QHa |
| 1 Corinthians | 4Q408 (20.0), 1QM, 1QS |
| Ephesians | 4Q220, 4Q219, 11Q20, CD, 11Q19 |
| 2 Peter | 1QS (5.5) |

## 5. Next
- **Integration.** Put MAP-TS-03's pairs and THO-02's rows into `whole/` (build_whole stage 1) as tested layers, carrying obs, exp, z/excess and the seal.
- **Read the strongest NT–scroll pairs as places,** using the verse–line links behind them: 4Q225 with Romans 4 and Galatians 3; 4Q521 with Galatians; 11Q17 and 4Q405 with Revelation; 11Q14 and 4Q285 with John.


## 6. Rerun on the repaired seats, 6 December 2026

The Philo seat had read the Cohn–Wendland apparatus into 1,874 of 7,901 sections (39% of its characters). It was repaired on 6 December (alexanarch, `data/corpora/philo/source.json`, errata). MAP-TS-03 was rerun unchanged on the repaired seat. Its first run (`mapts03.json` at revelationfirst 2dbfab5) already stood on the repaired Swete seat. The rerun replaces `mapts03.json`; the first run stays in git history.
- **Calibration unchanged:** P1 8 of 10 (B 8, C 7), and P2 as before. The instrument still calibrates.
- **Tested cells (obs ≥ 5, z ≥ 3): 1,329 → 1,192.** Philo cells go from 567 to 411. The others shift as well, because the contingency expectation takes its margins from every text.
- **Revelation's partners hold and strengthen:** 11Q17 z 16.2 (was 15.5), 4Q405 11.2 (9.5), 4Q365, 4Q525, 4Q432.
- **John's partners hold:** 11Q14, 4Q285, 4Q223–224, 4Q252, 4Q163, 4Q321. 4Q270 and CD now enter.
