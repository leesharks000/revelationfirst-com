# SEAL-FRAME-02: the relation extractor, repaired after FRAME-01's diagnosis

Sealed after FRAME-01 failed and was diagnosed, before FRAME-02 was run. 6 December 2026, about 03:40. Instrument: frames2.py. Not committed.

## 1. Why

FRAME-01 failed both acceptances: agent pairs precision 0.541 and recall 0.143; patient pairs 0.254 and 0.201. Thresholds were 0.60 and 0.40.

**Diagnosis** (MACULA, all finite verbs with frames, after the result):
- 46% of true agents stand in another verse: unexpressed subjects resolved from context.
- 27% of true patients are pronouns, resolved to their referent.
- 16% of patients are clauses.
- Wrong patients come largely from accusatives governed by a preposition.

## 2. The repairs (frames2.py; everything else as SEAL-FRAME-01)

R1. **Accusatives after a preposition are not patients.** A noun or pronoun is ineligible when a preposition, possibly with an article between, stands directly before it.

R2. **Pronoun resolution.** A third-person pronoun chosen as bearer or object is replaced by the nearest preceding noun of the same gender and number, within the current and two preceding verses. If there is none, it stays as itself.

R3. **Topic continuity.** A third-person finite verb with no bearer found in its clause takes, as bearer, the most recent bearer assigned within the current and two preceding verses.

Truth (SEAL-FRAME-01 §3), measure (§5) and acceptance (§6, F1 precision ≥ 0.60 and F2 recall ≥ 0.40 for both pair types) are unchanged.

## 3. Reported beside it

The ceiling of a within-verse extractor: the share of true pairs whose argument word stands overtly in the verse.
