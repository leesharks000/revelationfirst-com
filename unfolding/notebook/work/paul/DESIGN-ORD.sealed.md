# DESIGN-ORD — the order test on the generation's own places (P27, test 2)

Sealed 2 December 2026, 11:46 EST ("lets proceed"), before any extraction or run. Script ord.py; output ord.json. Owed at P22.3: "a test of order on the generation's own places (the 139 named), against reassignment and against the Septuagint places the generation names… the test of whether the reading's order is in Revelation, or is the reader's."

## What this test can and cannot show

A permutation null asks whether the reading's places carry an order that the same places, reassigned at random to the same verses, do not. A held forecast shows that the order is in the reading. It does not by itself show that the order is Revelation's rather than the reader's. Two controls bear on that:
- **the same reader's Septuagint places,** named by the same procedure in the same passes;
- **the machine's places** (P22, seq.json): the instrument's best Revelation unit for each verse, which no reader chose.

If the reader imposes order, the reader's Septuagint places should show it too. If the order is the reader's and not the text's, the machine places should not show it. Neither control is decisive. Both are reported.

## Extraction

**Source.** GALATIANS-GENERATION.md, the "Source:" line of each of the 149 entries, as it stands at commit df76347.

**Revelation places.** In the R segment of a Source line, a place is a chapter:verse reference preceded by "R ", ", ", "; ", " and ", " or " or "(". A range a:b–c is expanded to every verse in it; a range across chapters likewise, in seat order. References preceded by any other word (e.g. "until 2:20", "Gal 2:20", "see 1:16") are not places.

**Septuagint places.** In the LXX segment, a book abbreviation followed by chapter:verse, with ranges expanded, indexed in Swete's seat order.

**Audit.** The extraction must reproduce the generation's own counts, 139 verses with Revelation named and 28 with the Septuagint named. Any discrepancy is resolved by reading the entry, and each resolution is reported. The audit is done before any statistic is computed.

**Index.** A Revelation place's index is its ordinal among the 405 verses of Revelation in Nestle 1904 as seated. A verse's representative place is the median index of its places (lower median when even).

## Statistics (seed 1; 10,000 permutations)

- **T-global.** Kendall's tau between the Galatians verse ordinal and the representative place, over the verses with Revelation named. Null: the representative places permuted among those verses. Report tau and the one-sided p (the share of permutations with tau at least the observed).
- **T-interior.** The same, excluding 1:1–5 and 6:11–18 (the frame, which is test 3).
- **T-local.** Pairs of placed verses one to three apart. O counts the pairs in which some place of one lies within three verses of some place of the other. Null: whole place sets permuted among the placed verses. Report O, E, O/E and z.
- **T-order.** Among the local pairs (one to three apart) whose nearest places differ and lie within twenty verses, the share in which the later Galatians verse has the later place. Null: the same share's mean over the permutations.

All four are run:
- on the reader's Revelation places;
- on the reader's Septuagint places (T-local and T-order; T-global is reported without forecast, since the Septuagint's book order is a canon's, not a text's);
- on the machine's Revelation places from seq.json (P22).

## Forecasts

- **O1.** T-global on the reader's Revelation places: tau > 0, p < 0.01.
- **O2.** T-interior on the reader's Revelation places: tau > 0, p < 0.05.
- **O3.** T-local on the reader's Revelation places: O/E ≥ 2 and z ≥ 3.
- **O4.** T-order on the reader's Revelation places: the share exceeds its null mean by 0.10 or more.
- **O5.** The reader's Revelation T-local O/E exceeds the reader's Septuagint T-local O/E. If the Septuagint gives fewer than five local pairs, O5 is reported as not testable and counts neither way.
- **O6.** The machine's Revelation T-global tau is below the reader's, and its p is 0.05 or above.
