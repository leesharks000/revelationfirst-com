# SEAL-GTH-02: the Greek Thomas, with Thomas's own correspondences learned by competitive linking

Sealed after GTH-01 was run and diagnosed, before GTH-02 was run. 6 December 2026, about 01:50. Instrument: gth02.py. Not committed.

## 1. Why

GTH-01 (SEAL-GTH-01) failed G1 narrowly: leave-one-out recall 75/252 = 0.298, against 0.30. It also failed G2: loan fidelity 0.50.

**Diagnosis, made after the result, by reading the learned pairs.** T2 voted for any Greek root in the span that the backoff licensed at Dice ≥ 0.05. Common roots (λέγω, εἰμί) are licensed for many Coptic lemmas at that level, and they appear in nearly every span, so they won the votes:
- ⲓⲏⲥⲟⲩⲥ → λέγω (105 uses in the text);
- ⲉⲃⲟⲗ → εἰμί;
- ⲣⲱⲙⲉ → εἰμί;
- ⲉⲓⲱⲧ → θεός, where πατήρ is licensed.

The correct pairs are present too: ϣⲓⲛⲉ → εὑρίσκω, ⲙⲛⲧⲣⲣⲟ → βασιλεία, ϩⲱⲡ → κρύπτω, ⲛⲟⲩϫⲉ → βάλλω, ⲟⲩⲱⲙ → ἐσθίω, ⲱⲛϩ → ζωή.

## 2. The one change: T2 by competitive linking

Within each aligned span, every licensed (Coptic lemma, Greek root) pair present is scored by its Dice. Loan identities score 1.0. A lemma's Dice is the larger of its OT and NT values. Pairs are taken in descending score. A pair is linked only if neither its Coptic token nor its Greek root has already been linked in that span. Each link is one vote, and across spans each lemma takes its most-voted root, with ties going to the higher Dice.

Everything else is SEAL-GTH-01 unchanged: texts, tiers and their order, the alignment, the backoff, the measures (6.1–6.4) and the thresholds G1 (recall ≥ 0.30), G2 (loan fidelity ≥ 0.60) and B1/B2. G2 and B1/B2 do not depend on T2, so they are reported again for completeness, and their GTH-01 results stand.

## 3. Standing

GTH-01's failure stands in the record. If GTH-02 passes G1, the Greek Thomas it writes is the one the instruments take.
