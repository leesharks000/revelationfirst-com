# FRAME-01 and FRAME-02: a relation extractor — results

Seals: SEAL-FRAME-01.md (c7dd6a7b…), SEAL-FRAME-02.md (c70c90a3…), each sealed before its run. Scripts: frames.py, frames2.py. Outputs: frame01.json, frame02.json. Not committed.

## 1. Results (held-out NT books, against MACULA's frames)

| | agent pairs: precision / recall | patient pairs: precision / recall | F1 (≥ 0.60) | F2 (≥ 0.40) |
|---|---|---|---|---|
| FRAME-01, surface rules | 0.541 / 0.143 | 0.254 / 0.201 | failed | failed |
| FRAME-02, + prepositions, pronouns, topic continuity | 0.286 / 0.170 | 0.281 / 0.188 | failed | failed |

The form table covers 90.4% of tokens on held-out NT books and 82.7% on the cleaned Septuagint.

## 2. Why (diagnosis, after FRAME-01)

- **46% of true agents stand in another verse.** These are unexpressed subjects, which MACULA resolves from context.
- **27% of true patients are pronouns** that MACULA resolves to their referents; **16% are clauses.**
- **A clause-bound surface rule cannot reach most of the truth.** When it guesses beyond the clause (FRAME-02's topic continuity), it guesses wrong more often than right.

## 3. Standing and next

**Under both seals, the extractor is not used on any corpus.**

**The NT does not need it.** MACULA gives every NT relation directly, as REL-02 already used. The extractor is needed for the Septuagint, Philo, Josephus and the Greek Thomas.

**The route is a learned tagger, not hand rules.**
- Train on MACULA's own roles (subject, object, indirect object, predicate) and its argument resolution, with features from forms, case, number, voice, prepositions and position.
- Measure it on held-out books under the same truth and the same thresholds.
- If a learned tagger cannot reach the bar either, the Septuagint's relations have to come from another source: an annotated Septuagint, if a commons one exists, or relations read through the Hebrew.

## 4. The Septuagint seat (found through LABOR's FIELD-TRANSFORM-01 report; measured here)

- **The defect.** In 2,293 of 29,277 verses, Swete's critical apparatus is spliced into the text, and those verses hold 41% of the seat's characters. A second, accented form of apparatus with Greek-capital sigla stands in a further 545 verses, concentrated in Exodus to Kingdoms.
- **The cleaned copy.** `frames/clean_lxx.py` writes a cleaned working copy (frames/lxx-clean.json): apparatus runs removed (3,351 verses touched), Swete's in-text supplements kept as text, and the 545 accented-apparatus verses flagged. **The seat itself is unchanged**; its repair is the author's to rule.
- **Earlier runs were affected.** Every instrument run on the seat read apparatus as text: CFG-02, PHR-02, MAP-TS-01/02, the COMP salience counts, and the OT lexicon of GTH-01/02.
