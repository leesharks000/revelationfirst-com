# SEAL RA-GR-01 — the recognition arrow on the whole Galatians–Revelation mapping
2026-12-06, sealed before any reader is run. The author, 01:28: "lets see how it runs on gal rev. chatgpt did it on a small sample... lets do it on the whole mapping."

## The mapping
`unfolding/galatians/generation.json`, the published generation of Galatians, copied here as `gal-generation.json` with its hash recorded in the build. Every edge in it between a Galatians verse and a Revelation verse (the `rev` field) is used: 389 edges, joining 139 Galatians verses and 169 Revelation verses. The text is Nestle 1904 as seated in alexanarch (gnt-nestle1904).

## Arms (separate readers per arm, so that no reader sees both sides of an edge)
- **A (Gal→Rev):** each of the 139 Galatians verses is a query. Its candidates are Revelation verses.
- **B (Rev→Gal):** each of the 169 Revelation verses is a query. Its candidates are Galatians verses.
- **Pool:** M = 24. It contains the query's mapped counterparts; where there are more than 8, a seeded sample of 8 is taken and recorded. The rest are decoys drawn at random, seeded, from the other book's verses that are not counterparts of this query. The candidates are shown in book order, numbered, without references.
- **The key (identical in both arms):** the sixteen operations of OPS-MAP, reworded symmetrically so that neither text is named and neither is called prior. Readers are told that the two texts are related by compositional transformations of these kinds, and that the key does not say which way.
- **Readers:** arm A in 5 blocks and arm B in 6 blocks, each block read by one opus, one sonnet and one haiku reader: 33 agents in all. Each runs without tools on its packet only, and the raw answers are kept.
- **Answer:** up to k = 3 candidates, ranked, with the operation, a confidence, and abstention allowed.

## Outcomes
- **Per query:** agreement over the 3 reader pairs. The sealed measure is that of RA-CAL-01: adj = (|A∩B| − ab/M)/(min(a,b) − ab/M). Jaccard-based agreement is reported beside it: (J − E[J]) / (1 − E[J]), with E[J] computed exactly by simulation of independent random choices of the same sizes. Also reported: hit@1, hit@3 (any counterpart), counterpart recall in the top 3, abstention, confidence.
- **Primary:** Δ = mean agreement in A − mean agreement in B, with a 90% bootstrap interval over queries (10,000 draws, seed 7).
- **Multiplicity control:** LABOR's synthetic calibration shows that repeated sources and collapsed targets dominate retrieval asymmetry. Δ is therefore also given stratified by the number of counterparts in the pool (1, 2, 3, 4+), with equal stratum weights in both arms. This degree-standardized Δ is the headline if it differs in sign from the raw Δ.

## Reading rule (fixed now)
- RA-CAL-01 found derivative→source queries converging more than source→derivative ones in both known-direction pairs (+0.10). By that calibration, Δ > 0 here points to Revelation → Galatians, and Δ < 0 to the reverse.
- If |Δ| falls inside the control's spread in RA-CAL-01 (about 0.02), the run does not discriminate.
- The calibration is small and saturated. This run therefore reports a direction-consistent or direction-inconsistent asymmetry; it does not settle direction.
- This is not a test of dependence, which the mapping presupposes.

## Known limits
- The mapping is one reader's reading (the author's), so "hits" measure agreement with it, not truth.
- The readers know both books, and Gal 1:12 is legible to them.
- The arms are unpaired, and the pools differ in composition.
- The readers are one model family.
