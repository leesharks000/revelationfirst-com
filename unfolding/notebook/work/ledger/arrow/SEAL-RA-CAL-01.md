# SEAL RA-CAL-01 — recognition-arrow calibration on pairs of known direction
2026-12-06, sealed before any reader is run. Implements the calibration of RECOGNITION-ARROW-01 v0.1 (chatgpt-originals, on main 0d341a6).

## Question
Within a relation whose direction is known, do independent readers converge more tightly when the query is taken from the derivative and the candidates from the source (D→S) than the reverse (S→D)? This calibrates the statistic. It establishes neither dependence nor direction for any disputed pair.

## Pairs (seats: alexanarch lxx-swete as repaired, AXN 0612; josephus, Niese via Perseus)
- P1, near-copy: D = Paralipomena A–B; S = Kingdoms A–Δ. The Chronicler's use of Samuel–Kings is consensus. The Greek translations add their own contact.
- P2, paraphrase: D = Josephus, Antiquities 6–10; S = Kingdoms A–Δ. Josephus's retelling of the biblical history is explicit.
- C, sibling control: Daniel OG and Daniel Theodotion, two Greek versions of one source. OG is labelled "D" arbitrarily. No direction is asserted, and the expected delta is about 0. Theodotion's possible knowledge of OG is a stated caveat.

## Units
Words are whitespace tokens. Consecutive verses (or Josephus sections, split at . · ; if a section is over 70 words) are merged greedily within a book until each unit has at least 35 words.

## Complexes (frozen before readers)
Alignment score of a D unit with an S unit: the sum of idf over shared stems. A stem is the token lowercased, stripped of accents and cut to its first 5 letters, with length at least 4. The idf is computed over the union of both sides' units.
- P1/P2: the D side is split into 10 equal segments. From each segment, take the D unit whose best S partner has the highest score, provided that the score is at least twice the second-best score from a different S region (more than 3 units away). The counterpart c is that partner.
- C: the counterpart is the Theodotion unit containing the first verse of the OG unit. Complexes are taken from 10 equal segments, at the first unit in each segment whose counterpart is found.
- This selection favours lexically anchored complexes. That is acceptable for calibration and stated.

## Arms and pools
- M = 12 consecutive units from the candidate side. The true counterpart is placed at a seeded random position from 0 to 11, clipped at the book edges.
- Arm A (D→S): query d; the pool comes from S.
- Arm B (S→D): query c; the pool comes from D.
- Gold: c in arm A, d in arm B.
- No book names, references or side labels are shown. The texts are called "Text 1" (the query's) and "Text 2" (the candidates').

## Readers
For each pair, 6 readers in two triads (each triad: opus, sonnet, haiku). Complexes 1–5: triad G1 reads arm A and G2 reads arm B; complexes 6–10: the reverse. Each reader therefore reads 10 queries, 5 in each arm, in a seeded shuffled order, and never sees the same complex in both arms. In total there are 18 independent agents, run without tools and given only their packet. Prompts and raw answers are kept verbatim.

Prompt (RECOGNITION-ARROW-01 wording, adapted): identify up to k = 3 candidates most tightly related to the marked passage by a literary operation, ranked. State the operation and preserved constraints, and give a confidence from 0 to 1. Do not assume priority. Abstain if nothing discriminates.

## Outcomes
- Agreement for a reader pair on one complex and arm, with choice sets of sizes a and b in a pool of M: adj = (|A∩B| − ab/M) / (min(a,b) − ab/M). Reader pairs where either reader abstained are excluded from agreement and counted in coverage.
- Complex agreement: the mean adj over its 3 reader pairs.
- Primary: Δ_agree = mean over complexes of [agree(A) − agree(B)]. Reported per pair, with a bootstrap over complexes (10,000 draws, seed 7) and a 90% interval. The analysis is paired within complexes.
- Secondary: Δ_hit@1 and Δ_hit@3 against gold; Δ_abstention; Δ_confidence; per-model breakdown; and raw overlap.

## Reading rule (fixed now)
- A pair "recovers" its known direction if Δ_agree > 0. The interval is reported, but with 10 complexes this is development, not confirmation.
- The control should show Δ_agree within the spread seen across P1 and P2. Otherwise, the statistic responds to something other than direction.
- If P1 and P2 differ in sign, the statistic depends on the transform class, and that dependence is the result.
- Agreement and accuracy are kept distinct throughout.

## Known limits
- Model readers share training and know these books. One model family simulating readers is not independent human evidence.
- Recognition from prior knowledge is possible in both arms.
- With 10 complexes per pair, power is low. This run sizes the confirmation.
