# RA-CAL-01 — results
2026-12-06. Sealed by SEAL-RA-CAL-01.md (408a971f…). Complexes and packets were committed (1793ce4) before any reader ran. Readers: 18 agents (opus, sonnet and haiku in each triad), each run without tools on its packet only. Raw answers are in `answers/`. The analysis is `racal01_analyze.py` → `racal01.json`.

## 1. The numbers

Arm A queries the derivative against source candidates (D→S). Arm B queries the source against derivative candidates (S→D).

| pair | agree A | agree B | Δ_agree | 90% CI | hit@1 A / B | hit@3 A / B |
|---|---|---|---|---|---|---|
| P1 Paralipomena ← Kingdoms | 1.000 | 0.903 | **+0.097** | 0.020 – 0.188 | 0.93 / 0.97 | 1 / 1 |
| P2 Josephus AJ 6–10 ← Kingdoms | 1.000 | 0.896 | **+0.104** | 0.035 – 0.184 | 0.97 / 1.00 | 1 / 1 |
| C Daniel OG / Theodotion (control) | 0.970 | 0.963 | +0.007 | 0.000 – 0.022 | 1.00 / 0.97 | 1 / 1 |

There were no abstentions. Confidence is level across arms (Δ within ±0.011). Every model found the gold unit within its three choices in every item.

## 2. Reading, by the sealed rule

- **Both known pairs recover their direction in sign.** Δ_agree is positive in both, and the 90% intervals exclude 0. The control sits at about 0, below the spread of P1 and P2, so the statistic is not simply reacting to two texts being related.
- **P1 and P2 agree in sign and size**, the near-copy and the paraphrase alike. At this grain the statistic does not depend on the transform class.
- **This is development, not confirmation:** 10 complexes per pair.

## 3. What the effect is made of

The task saturated: the gold unit was located 100% of the time in both arms. The whole difference is in the readers' secondary choices.

- With the derivative as query, readers agree on exactly which source units it draws on: agreement is 1.0 on every P1 and P2 complex.
- With the source as query, they agree on the main counterpart but diverge on which neighbouring derivative units also carry it.

| complex | A: D→S choices | B: S→D choices |
|---|---|---|
| P1-02 (water of Bethlehem) | 5,4 · 5,4 · 5,4 | 11,12,7 · 11,7 · 11,10,12 |
| P1-09 (Amaziah → Azariah) | 8,11,12 · 8 · 8,11,12 | 11,10 · 11,12 · 11,10 |
| P2-04 (Tamar's tunic) | 12 · 12,11,9 · 12,11 | 11,10 · 11,10 · 11,12 |

The effect is carried by 3 of 10 complexes in P1, 4 of 10 in P2, and 1 in C.

So the measured asymmetry is this: a realization points back to a determinate set of antecedent units, while an antecedent's realization is spread across the derivative in a way readers resolve differently. That is the localization asymmetry RECOGNITION-ARROW-01 predicts. Here it appears in the extent of the counterpart, not in finding it.

## 4. Limits

- **Ceiling.** The complexes were chosen as the most lexically anchored in each segment, so the readers found them trivially. The direction signal survives only in the margins.
- **The statistic as sealed counts a subset as full agreement:** the formula's denominator is min(a,b). A reader who picks {5} and one who picks {5,4} score 1.0. This favours whichever arm draws narrower choices. Choice counts are close (A 2.0–2.3, B 1.9–2.2 per reader), but the formula should be paired with Jaccard in the next run.
- **Grain.** In P2 the Josephus units are sentence splits of long sections. In arm B the candidates are therefore finer cuts of a paraphrase. Part of the spread may be the cut, not the transformation.
- **Readers.** All the readers are one model family and know these books. Prior recognition is possible in both arms.
- **Seat defect noticed in passing:** "³Οχοζεία" at Paralipomena B 22:10 carries a stray superscript 3. It is to be checked against the TEI.

## 5. The next run (RA-CAL-02, to be sealed)

The run should come off the ceiling, keeping everything else fixed:
- complexes taken at median alignment score rather than the top;
- M = 24;
- proper names masked in both arms (with a marked unmasked arm alongside);
- the same unit grain in both arms (Josephus sections cut by the same 35-word rule as verses, never by punctuation alone);
- Jaccard reported beside the sealed agreement measure;
- 20 complexes per pair.

The paraphrase class (P2) is the closer analogue for Galatians/Revelation and should carry the larger share.
