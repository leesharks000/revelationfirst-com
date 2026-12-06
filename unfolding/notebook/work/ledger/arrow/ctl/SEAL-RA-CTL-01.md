# SEAL RA-CTL-01 — known controls and randoms for the recognition arrow
2026-12-06, sealed before any reader is run. The author, 01:49: "this needs to be tested on known controls & randoms."

## What is being tested
RA-GR-01/02 found Galatians → Revelation queries recovering and converging more than Revelation → Galatians ones, about as the calibration predicts for Revelation → Galatians. Antioch ↔ Thomas, whose direction is known, showed the same sign but weakly. Three things could produce such an asymmetry besides direction:
- the genre of each side;
- the structure of each book: size, homogeneity, how findable its units are;
- the protocol itself.

This suite has three parts:
- **K2** separates direction from genre with a reciprocal known pair.
- **K1** tests the protocol on a known paraphrase, off the ceiling.
- **R1** shows what the protocol yields when the mapping is random.

## K2 — the Feist reciprocal pair (direction against genre)
LABOR's v0.1 controls (chatgpt-originals/RECOGNITION-ARROW-02-v0.1, ordered packets, parsed by block):
- **M1:** a told life (37 blocks) → a vision (12 blocks). The life is the source.
- **M2:** the same vision (12 blocks, identical text) → a newly composed told life (32 blocks). The vision is the source.

Arms (all full-book: every query against every block of the other side; IDs shuffled per arm, seed 20261206; no names or labels beyond "Text 1" and "Text 2"):
- M1-L: life queries, vision candidates.
- M1-V: vision queries, life candidates.
- M2-L: life' queries, vision candidates.
- M2-V: vision queries, life' candidates.

Readers: 6 per arm (2 opus, 2 sonnet, 2 haiku), 24 in all. Each reads exactly one packet. No reader reads two packets, so none sees both M1 and M2.

Answers: TSV rows (query, up to 3 candidates, confidence, reason).

Agreement: for each query, the mean over reader pairs of |top-k ∩ top-k| / k, for k = 1 and 3. It is adjusted against a marginal-preserving null: each reader's answers are shuffled across queries, 1,000 permutations, seed 7. This is LABOR's scorer, reimplemented.

Statistics, at k = 3 as primary and k = 1 as secondary:
- **Derivative advantage** D = ½[(M1-V − M1-L) + (M2-L − M2-V)]. The derivative is the vision in M1 and the life′ in M2. Prediction under direction: D > 0.
- **Genre term** G = ½[(M1-L − M1-V) + (M2-L − M2-V)]: the life-query advantage, whatever the direction.
- A 90% bootstrap interval for each, resampling queries within arms, 10,000 draws.

Reading: direction is supported if D > 0 and its interval excludes 0. If G dominates and D does not, the arrow measured genre.

## K1 — Josephus Antiquities 6–10 ← Kingdoms under the whole-map protocol (known paraphrase, off the ceiling)
- Mapping: RA-CAL-01's alignment (units, stems, idf). Each Josephus unit with best-to-second ratio ≥ 1.5 is linked to its best Kingdoms unit.
- Queries: 60 Josephus units sampled at random (seed 11) from the middle third of alignment scores, and their 60 Kingdoms counterparts.
- Pools: M = 24, holding the counterpart(s) plus decoys drawn only from units that are themselves aligned (matching RA-GR-02).
- Key: as in RA-GR-01, verbatim.
- Readers: arm-pure, 2 blocks of 30 per arm × 3 models, 12 in all.
- Statistics: as in RA-GR-01 (sealed agreement measure, Jaccard, hit@1, hit@3, 90% bootstrap).
- Prediction under direction: A (Josephus query) > B.

## R1 — Galatians–Revelation with a random mapping (randoms)
- Mapping: the published edges with the same degree on every verse, rewired by 20 × E successful random double-edge swaps (seed 13), with no edge kept.
- Queries: 60 per arm, sampled from the mapped verses (seed 13).
- Pools: as in RA-GR-02. Arm A's decoys are mapped Revelation verses only; arm B's are mapped Galatians verses.
- Key and readers: as in K1, 12 in all.
- Expectation: hit rates fall to chance in both arms. Whatever Δ_agree remains is the books' own asymmetry under this protocol and is subtracted from RA-GR-02's Δ_agree. Hit@1 under a random mapping is chance by construction, so R1 bounds agreement, not recovery.

## Known limits
- One model family.
- In K2, each vision query faces 37 or 32 candidates while each life query faces 12. The adjustment corrects for chance, not difficulty. The difference-in-differences design absorbs that only because M1 and M2 have similar block counts.
- M1 and M2 share the vision and are related histories, not independent draws.
