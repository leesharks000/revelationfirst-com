# SEAL RA-GR-02 — arm A rerun with matched decoys
2026-12-06, sealed after RA-GR-01's results and before any reader of this run.

## Why
In RA-GR-01 the arms differed in their decoys:
- Arm B's decoys were Galatians verses, 93% of which are mapped elsewhere. Almost every verse of Galatians is in the mapping.
- Arm A's decoys were Revelation verses, only 42% of them mapped. Most of Revelation is not in it.

Within arm A, queries with more mapped decoys had lower agreement and lower hit@1. Extrapolated linearly to 93%, that slope would account for the whole arm difference. RA-GR-01 therefore cannot separate direction from decoy relatedness.

## Change (the only one)
Arm A is rebuilt. For each of the 139 Galatians queries, the decoys are drawn (seeded, 20261207) only from Revelation verses that are in the mapping but are not this query's counterparts. The counterparts and their cap of 8, M = 24, the key, the head, the block sizes and the three models are all as in RA-GR-01. Fresh readers are used (15 agents).

Arm B is not rerun: its answers from RA-GR-01 stand as they were collected.

## Outcomes and reading
These are as in SEAL-RA-GR-01: the primary Δ_agree, Jaccard alongside, the degree-standardized Δ, and hit and recall, comparing the new arm A with RA-GR-01's arm B. The mean fraction of mapped decoys in the new arm A should be about 1.0, against B's 0.93.
- If Δ stays above about 0.02 with its interval excluding 0, the asymmetry survives matched decoys.
- If it falls inside, RA-GR-01's asymmetry was decoy composition.
