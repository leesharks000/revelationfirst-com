# RA-CTL-01 — results: known controls and randoms
2026-12-06.
- Sealed (e648f71d), with a build-time addendum made before any reader ran: K1 has 50 queries, not 60.
- Built and committed (dd7d3915) before any reader ran.
- 48 fresh readers, each given only its packet: K2 24, K1 12, R1 12.
- Raw answers are in `k2-answers/`, `k1-answers/` and `r1-answers/`; scores in `k2-results.json`, `k1-results.json` and `r1-results.json`.
- Incidents: one haiku reader created and deleted a stray reminder. Several readers wrote their file twice to add the recognition note. No answers were lost.

## K2 — the Feist reciprocal pair: direction against genre
The same vision is derivative in M1 (told life → vision) and source in M2 (vision → new told life). Each arm was read full-book by 6 readers. Agreement is adjusted against a marginal-preserving null.

| arm | queries × candidates | adj. agreement, k=1 | adj. agreement, k=3 |
|---|---|---|---|
| M1-L (life queries) | 37 × 12 | 0.712 | 0.304 |
| M1-V (vision queries) | 12 × 37 | 0.532 | 0.554 |
| M2-L (life′ queries) | 32 × 12 | 0.761 | 0.337 |
| M2-V (vision queries) | 12 × 32 | 0.762 | 0.532 |

| | k = 3 (primary) | 90% CI | k = 1 | 90% CI |
|---|---|---|---|---|
| derivative advantage D | +0.027 | −0.044 – 0.099 | −0.090 | −0.219 – 0.041 |
| query-type term G (life − vision) | **−0.223** | −0.294 – −0.149 | +0.090 | −0.039 – 0.216 |

**No direction signal.**
- At k = 3, vision queries converge more than life queries in both pairs: +0.25 in M1 and +0.20 in M2. That holds whichever text was the source.
- The arrow here measured which side was queried (the genre and block structure), not which side was prior.
- The structure differs by side: the vision's 12 blocks are each realized across many life blocks, and each life block answers to few vision blocks.

## K1 — Josephus Antiquities 6–10 ← Kingdoms, under the exact whole-map protocol
- 50 Josephus queries against 47 Kingdoms queries.
- Middling alignments were used, and decoys were drawn only from aligned units.
- The known direction is Kingdoms → Josephus, so the prediction was A > B.

| | A: Josephus → Kingdoms | B: Kingdoms → Josephus | Δ | 90% CI |
|---|---|---|---|---|
| agreement (sealed) | 0.948 | 0.996 | **−0.048** | −0.096 – −0.008 |
| Jaccard agreement | 0.786 | 0.837 | −0.052 | −0.127 – 0.022 |
| hit@1 | 0.887 | 0.887 | 0.000 | −0.099 – 0.098 |
| top 3 | 0.920 | 0.894 | +0.026 | −0.062 – 0.116 |

**Known direction is not recovered.**
- Recovery is equal in both arms.
- Agreement goes the wrong way: queries from the source converge more.

## R1 — Galatians–Revelation with a random mapping
Every verse keeps its degree; all 389 edges are rewired by 7,780 double swaps, with none of the original edges kept.

| | A: Gal → Rev | B: Rev → Gal | Δ | 90% CI |
|---|---|---|---|---|
| agreement (sealed) | 0.659 | 0.612 | **+0.046** | −0.050 – 0.142 |
| Jaccard agreement | 0.423 | 0.364 | +0.059 | −0.011 – 0.130 |
| hit@1 (chance) | 0.072 | 0.078 | −0.006 | |
| top 3 (chance) | 0.206 | 0.194 | +0.011 | |

The books alone, with a mapping that means nothing, produce an agreement asymmetry of the same size and sign as the real map. The real map gave +0.054 on the sealed measure and +0.051 on Jaccard; the random map gives +0.046 and +0.059. **The Galatians–Revelation agreement asymmetry is accounted for by the two books, not by the relation.**

## Reading across all runs

| case | known direction | agreement Δ (derivative-query arm − source-query arm) | recovery Δ |
|---|---|---|---|
| RA-CAL-01 Paralipomena ← Kingdoms (saturated) | yes | +0.10 | 0 (ceiling) |
| RA-CAL-01 Josephus ← Kingdoms (saturated) | yes | +0.10 | 0 (ceiling) |
| Antioch ← Thomas, 114 × 114 | yes | +0.03 (k=3) | +0.03 |
| K1 Josephus ← Kingdoms, whole protocol | yes | **−0.05** | 0.00 |
| K2 Feist, both directions | yes | none: query side dominates | — |
| R1 random Gal/Rev map | no relation | +0.05 | chance |
| Gal → Rev (RA-GR-02) | under test | +0.05 | **+0.18** |

1. **As a direction instrument, the arrow is not calibrated.**
   - Across known-direction cases its sign is inconsistent: positive at saturation, slightly positive for Antioch, negative for Josephus off the ceiling.
   - It is dominated by which side is queried (K2).
   - A random mapping reproduces the Galatians–Revelation agreement asymmetry (R1).
2. **The Galatians–Revelation agreement result does not count as directional evidence.**
3. **The recovery asymmetry (+0.18 hit@1) is still unexplained.** No known-direction case produced one: 0.00, +0.03, or the ceiling. So it is not what direction looks like under this protocol either.
   - **First candidate: how the mapping was built.** The generation assigns Revelation sources verse by verse from the Galatians side, and the Revelation-side "counterparts" are only its inversion.
   - **Against that:** K1's mapping was also built from one side (each Josephus unit to its best Kingdoms unit), and it showed no recovery gap. But K1's mapping is lexical, visible from either side. The generation is an interpretive reading made from the Galatians side.
   - **The refined candidate:** an interpretive mapping is recoverable from the side it was read from, and less so from its inverse.
4. **What would test point 3:**
   - a mapping of the same pair drawn independently from the Revelation side, by a reader blind to the generation, and then run both ways;
   - or an interpretive (non-lexical) mapping of a known pair, built from the source side, to see whether the gap follows the side the mapping was read from or the side that is derivative.
