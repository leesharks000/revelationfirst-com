# COMP-01 — results: the sealed run did not reach its test

Seal: SEAL-COMP-01.md (sha256 7b0e4dbc…). Script: comp01.py. Calibration scripts (not sealed): /tmp/cal_comp.py, /tmp/cal_comp2.py, rerunnable from comp01.py's loader. Not committed.

## 1. What fell

1.1 The sealed attachment rule (two shared roots, each in ≤ 100 units of the whole corpus) gives Revelation 78 Septuagint fields and Galatians 5. They share **none**. C1–C3 cannot be scored.

1.2 The cause is the instrument. Galatians' Septuagint is carried in common words: law, faith, curse, blessing, live, righteous. None of these is rare in a corpus of 57,000 units that holds the Septuagint, Philo and Josephus.

1.3 Calibration after the fact, on Galatians' named citations only (Gen 12:3, 13:15, 15:6, 17:8, 18:18, 21:10, 22:18; Lev 18:5, 19:18; Deut 21:23, 27:26; Hab 2:4; Isa 54:1). These were chosen because Galatians marks them itself, not by the hypothesis. Measured by chapter recovered:

| Rule | Galatians' 13 citations found | Galatians fields | Revelation fields | shared |
|---|---|---|---|---|
| 2 roots, df ≤ 200 | 1 | 26 | 237 | 9 |
| 2 roots, df ≤ 800 | 9 | 305 | 988 | 289 |
| 2 roots, df ≤ 1600 | 12 | 870 | 1,091 | 867 |
| best match per verse, summed idf ≥ 10 | 4 | 104 | 234 | 33 |
| best three per verse, summed idf ≥ 8 | 6 | 275 | 483 | 168 |

To find Galatians' own citations, a word rule has to admit so much common vocabulary that nearly every chapter both texts touch becomes "shared". At chapter grain that makes partition untestable. No word-attachment rule we have separates the two.

## 2. What the test needs

2.1 An index of each text's Septuagint places that neither we nor the hypothesis made, built the same way for both texts. **Westcott and Hort's list of Old Testament quotations (1881)** is such an index:
- it covers every NT book, Galatians and Revelation alike;
- in their text the passages are set in small uncials;
- Swete (1906, seated: swete-apocalypse-1906, OCR line 8263 ff.) counts from that list 278 of Revelation's 404 verses with references to the Jewish Scriptures, and builds his own table of Revelation's uses on it.

2.2 COMP-02: fields and the verses each text takes, from Westcott–Hort's list. Salience is taken as sealed (Philo, Josephus and other Septuagint books, by word attachment, which is symmetric even though noisy). The predictions C1–C3 are unchanged.
