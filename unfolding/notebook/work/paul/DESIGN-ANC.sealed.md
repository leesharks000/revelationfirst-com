# DESIGN-ANC — the ancestral-field test and the instrument grading of the generation (P21)

Sealed 2 December 2026, before any run. Script: anc.py. Output: anc.json. The instrument is P15's V3 (galsrc2.py, sealed 84a9fd08…): five-letter deprefixed families, GSTOP, weights log(N/df) + log(NV/(1+NTDF)), verse against unit, normalized by √|unit families|, at least two shared families. Each corpus has its own bar, the 95th percentile of the Epictetus control (20-word units) against that corpus.

## A. The ancestral-field test (P20.3, sealed)

**Fields.** A field is the anchor verse or verses of the Septuagint (Swete as seated), each with the ten verses before and after it in the same book, in seat order. Each field has its Galatians verse or verses, the ones whose generation entry names the anchor.

Calibration (the six read at P20.3; reported, not counted as the test):

| | Anchors | Galatians |
|---|---|---|
| C1 | Deut 12:32 | 1:8, 1:9 |
| C2 | Isa 26:17; Isa 54:1 | 4:27 |
| C3 | Zech 14:11 | 1:8, 1:9 |
| C4 | Isa 49:3 | 1:15, 1:16, 1:24 |
| C5 | Deut 27:26; 28:58; 29:20 | 3:10 |
| C6 | Joel 3:13; Prov 22:8 | 6:7 |

The test (the fifteen fields the generation names that P20.3 did not read):

| | Anchors | Galatians |
|---|---|---|
| N1 | 4 Macc 18:24 | 1:5 |
| N2 | Jer 1:5 | 1:15, 1:16 |
| N3 | Lev 19:15; Deut 10:17 | 2:6 |
| N4 | Gen 15:6 | 3:6 |
| N5 | Gen 12:3; 18:18 | 3:8, 3:9 |
| N6 | Hab 2:4 | 3:11 |
| N7 | Lev 18:5 | 3:12 |
| N8 | Deut 21:23 (the seat lacks 21:22–23; the window is taken around 21:21) | 3:13 |
| N9 | Gen 13:15; 17:8; 22:18 | 3:16 |
| N10 | Exod 12:40 | 3:17 |
| N11 | Deut 6:4 | 3:20 |
| N12 | Gen 16:15; 21:10 | 4:22, 4:30 |
| N13 | Lev 19:18 | 5:14 |
| N14 | Exod 34:6 | 5:22 |
| N15 | Ps 124:5; 127:6 | 6:16 |

**The steps, for an intermediary X** (Revelation; and as controls Hebrews, 1 Peter, Philo):

- **S0, shared.** X shares the field if some unit of X scores above the Septuagint bar against some verse of the field. The scoring uses the whole-Septuagint index weights, with the candidates restricted to the field. X's field places are the field verses so reached.
- **(a), kept.** Some Galatians verse of the field reaches X above X's own bar, and the families it shares with that unit of X include at least one family that occurs nowhere in the field.
- **(b), reopened.** Some Galatians verse of the field has a best field verse, scored as in S0 with at least two shared families, that is two or more verses from every one of X's field places.

**Readings.**
- **mediated:** S0, (a) and (b);
- **mediated, not reopened:** S0 and (a), without (b);
- **either:** S0 without (a);
- **Galatians alone:** no S0.

**Forecasts.**
- **A1.** On the six calibration fields, the mechanical reading for Revelation matches P20.3's at four or more. P20.3 read C1 and C2 as mediated and C3–C6 as either. "Mediated, not reopened" counts as a match with neither.
- **A2.** Revelation shares five or more of the fifteen test fields.
- **A3.** Of the test fields Revelation shares, at least a third read mediated.
- **A4.** Revelation's count of mediated test fields exceeds the count for each control: Hebrews, 1 Peter, Philo. A tie fails.

**Contamination noted before the run.** Under the paper's thesis, Hebrews and 1 Peter may themselves stand downstream of Revelation. As controls they are siblings, not neutral texts. Philo is outside the line.

## B. The grading of the generation by instrument (P20.4, sealed in part)

Every one of the 149 verses is parsed from GALATIANS-GENERATION.md v0.3 for its standing, its operation and the Revelation places in its Source line. A Revelation place is a bare chapter:verse (or range) in a segment opened by "R ", until the next segment marker (LXX, K, Philo, Josephus, Scrolls).

- **reach:** the verse's best Revelation unit scores above Revelation's bar.
- **agree** (sourced and candidate only): the instrument's best Revelation unit is within two verses of a named place.
- **lexical:** the verse shares two or more families with a named Revelation place (any verse of it). Each family is outside GSTOP and occurs in no more than 2% of NT verses.
- **configurational** (from the entry): the Source names two or more distinct Revelation verses.
- **operative** (from the entry): the Operation names something besides CITE, FRAME, RUN and WORDS.
- **motivated:** a reader's grade, owed. It is not computed.
- **discriminating** (instrument): the verse's best score against a named Revelation place, divided by Revelation's bar, exceeds its best score divided by the bar in every other corpus: Septuagint, catholic letters, Philo, Josephus.

**Forecasts.**
- **B1.** The reach rate is strictly ordered: sourced > candidate > residue.
- **B2.** Among sourced verses that reach Revelation, the instrument agrees with a named place in at least half.
- **B3.** Lexical holds in at least 40% of sourced verses.
- **B4.** Discriminating holds in at least 50% of sourced verses.
- **B5.** Of the three loci P20.4 read as discriminating (1:12, 1:8–9 taken as either verse, and 6:17), the instrument finds discriminating at two or more.
