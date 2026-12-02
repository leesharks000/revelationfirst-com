# DESIGN-SEQ — does Revelation supply an order and a relation of Galatians' verses that the Septuagint does not? With the reruns owed at P21.4 (P22)

Sealed 2 December 2026, before any run. Script: seq.py. Output: seq.json.

The question, from the author at 09:34: "what we need to know is if revelation supplies an organization sequence and relationality of verses not supplied by the septuagint".

## S. Order and relation

**Instrument.** The same for every source, so that Revelation and the Septuagint are measured alike: P15's V3 families (five-letter, deprefixed, GSTOP). A source is indexed by itself, with weights log(N/df) + log(NV/(1+NTDF)), and each unit's score is normalized by √|unit families|. At least two families must be shared, one of them in no more than 5% of the source's units.

Each of Galatians' 149 verses gets a **place** in source X: the index of its best-scoring unit, with no bar. A verse with no unit meeting the minimum has no place.

**Statistics, for a source X:**
- **S-local (relation along the letter).** Take the pairs of placed Galatians verses two to ten verses apart, in the letter's order. O is the number whose places lie within three units of each other. E is the mean of O over 2,000 random reassignments of the same places to the same verses (seed 1). Report O/E and z = (O − E)/sd.
- **S-order (sequence).** Take the local pairs whose places lie within twenty units and differ. Report the share in which the later Galatians verse has the later place. The null is that share over the same 2,000 reassignments.
- **S-join (relation across the letter).** Take all pairs of placed verses two or more apart whose places lie within three units in X. These are the joins X supplies.

**Sources.**
- Revelation (405 verses).
- The Septuagint whole (Swete as seated, 29,277 verses).
- **Size-matched controls,** every consecutive non-overlapping block of 405 units:
  - the Septuagint in seat order (72 blocks);
  - Philo's sections;
  - Josephus' sections;
  - Epictetus in 20-word units.
- Hebrews, 1 Peter and Matthew, whole, reported without forecast.

**Forecasts.**
- **S1.** Revelation's S-local O/E exceeds that of every Septuagint block and of the Septuagint whole.
- **S2.** Revelation's S-local O/E exceeds that of every block of Philo, Josephus and Epictetus.
- **S3.** Revelation's S-local z is 3 or more.
- **S4.** Revelation's S-order share exceeds its null mean by 0.10 or more.
- **S5.** Of the joins Revelation supplies (S-join), fewer than a third are also joins in the Septuagint whole. There, two places are within three verses in the same book.

## B'. The grading again, on ROOT (P21.4, item 1)

**Families.** ROOT families (rel.py: lemma, then ROOT id), for the lemmas of class noun, verb, adjective and adverb. The weight is log(NV/df), with df counted over NT verses. The score is Σ weights shared / √|place families|, with at least two shared.

**Bar.** The 95th percentile of the best score against Revelation of every verse in the NT outside Revelation and Galatians.

Reach, agree and lexical are as at P21 (DESIGN-ANC), on these families. For lexical, each family must occur in no more than 2% of NT verses. Discriminating is not rerun: the Septuagint has no lemmas in the seat, so it cannot be scored on ROOT.

**Forecasts.**
- **B1'.** Reach is strictly ordered: sourced > candidate > residue.
- **B2'.** Among sourced verses reached, agreement with a named place is at least half.
- **B3'.** Lexical holds in at least 40% of sourced verses.
- **B5'.** Lexical holds at 6:17.

## A'. The ancestral-field test again (P21.4, items 2 and 3)

The fields, intermediaries and readings are as at DESIGN-ANC. Three changes:

- **Field bar.** The bar for S0 is the 95th percentile of the Epictetus 20-word units' best score against the field's verses alone. The weights are whole-Septuagint, as before.
- **(a)', kept, over the runs.** Some Galatians verse within three verses of a field verse of Galatians shares two or more families with some unit of the intermediary within ten units of one of its field places. At least one of those shared families occurs nowhere in the field.
  - For Revelation, Hebrews and 1 Peter the families are ROOT families. A ROOT family counts as absent from the field when none of its member lemmas, under the five-letter key, occurs among the field's families.
  - For Philo the families are the five-letter families.
- **(b)** is as before, against the intermediary's field places under the field bar.

**Forecasts.**
- **A2'.** Revelation shares five or more of the fifteen test fields.
- **A3'.** Of those, at least a third read mediated.
- **A4'.** Revelation's mediated count exceeds that of Hebrews, of 1 Peter and of Philo. A tie fails.
- **A1'.** On the calibration, C1 and C2 read mediated for Revelation.
