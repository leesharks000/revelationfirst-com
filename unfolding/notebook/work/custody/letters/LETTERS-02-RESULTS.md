# LETTERS-02 — results

Custody notebook §5.19by (design) and §5.19bz (results). Instrument `letters2.py`, sealed at 6bcdc58, sha256 `3ef442e3ae24aa6a…`, run once unchanged. Breaches: none. Data: `letters2-results.json`.

## 1. The conventional reading, first

Aune's "prophetic edicts" predicts what this instrument asks: that Revelation's seven sit with the Septuagint's royal and prophetic τάδε λέγει documents, not with its Greek letters. A positive result would agree with the conventional account. A negative one would say only that these slots cannot show it.

## 2. Calibration: weak

| Measure | Value |
|---|---|
| Leave-one-out accuracy over the 40 Septuagint documents | 0.70 |
| p against permuted labels | 0.0013 |
| Rate of always guessing "Greek letter" | 0.725 |

The instrument passes the sealed rule, but it does not beat the majority guess.

**What the three centroids are:**
- The **Greek letter** centroid is χαίρειν with "copy" (ἀντίγραφον).
- The **edict** centroid is the τάδε λέγει opening and its title, with promise and hearing.
- The **prophetic** centroid is close to empty. Only one of the five prophetic documents (Elijah's) opens τάδε λέγει in its first words; the others open in narrative or with the Epistle of Jeremiah's own heading, and all five carry few of these slots. So "nearest prophetic" in this run means "carries few of the slots". It does not mean prophetic. Every document with no slots at all lands there (3 John; the four narrative dispatches).

## 3. The test: not significant

Are Revelation's seven nearer the τάδε λέγει kinds than the Greek letter, beyond permuted labels?

- Statistic 0.476, p 0.28.
- All seven are nearest the edict centroid, with Thyatira strongest (cosine 0.54).
- But nearly every New Testament letter also sits far from the Greek-letter centroid. Its features are the Maccabean chancery's, and the New Testament has almost none of them. Only James opens with χαίρειν.

## 4. Where everything falls (descriptive, not tested)

| Nearest the edict (carries hearing, threat, promise, deceiving, conquering at rate) | Nearest "few slots" |
|---|---|
| Revelation's seven; James, 1–2 Peter, 1–2 John, Jude; Hebrews; Ephesians, 2 Thessalonians, 2 Timothy, Titus | Romans, 1–2 Corinthians, Galatians, Philippians, Colossians, 1 Thessalonians, 1 Timothy, Philemon; 3 John; Revelation's frame |

This division runs close to the east–west split of §5.19bm–5.19bn, with the catholic letters on Revelation's side. The instrument's calibration is too weak for that to count as more than a pattern.

## 5. Defects, recorded as data

1. **The opening window (60 words) is too short for the two prescripts that matter.** It misses Romans' greeting (1:7) and Revelation's own (1:4), which come after long titles. Every other Pauline greeting was caught.
2. **The Pauline greeting has no instance among the 44 Septuagint documents.** χάρις with εἰρήνη is zero in all of them, so the grace slots cannot pull toward any centroid. Daniel's εἰρήνη … πληθυνθείη (§5.19bx) is the nearest Septuagint form, with peace and no grace.
3. **The prophetic class is too small and too narrative** (5 documents) to form a real centroid.
4. **Surface regexes, not lemmas.** Declared in the design.

## 6. Standing

1. This instrument does not show that the seven sit with the edicts beyond chance.
2. It does show the Septuagint's Greek letter to be a form the New Testament barely uses.
3. It shows the Pauline χάρις–εἰρήνη greeting to be absent from the Septuagint's documents.

The pattern in §4 is worth a better instrument (queue 54):
- prescript-bounded windows in place of word counts;
- the slot set taken from the seven's own structure;
- the oracles against the nations added as a prophetic class (Isa 13–23, Jer 46–51, Ezek 25–32, Amos 1–2);
- calibration judged against the majority rate.
