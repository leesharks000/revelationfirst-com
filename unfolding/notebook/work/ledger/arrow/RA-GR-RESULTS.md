# RA-GR-01/02 — results: the recognition arrow on the whole Galatians–Revelation mapping
2026-12-06.
- RA-GR-01 was sealed (8072dc54), and its pools and packets were committed (6b2b4d2) before any reader ran.
- RA-GR-02 was sealed (f0c1ada0) after RA-GR-01's results, to repair a confound found there, and committed (845ec18) before its readers ran.
- Mapping: `unfolding/galatians/generation.json` (sha256 12a7077a…). Every edge is used: 389 edges, 139 Galatians verses, 169 Revelation verses. The text is Nestle 1904 as seated.
- Readers: one opus, one sonnet and one haiku on each block. Each arm had its own readers, run without tools on their packet only, with the same symmetric key of sixteen operations in both arms. RA-GR-01 used 33 readers; RA-GR-02 used 15 fresh readers, for arm A.

## 1. RA-GR-01, as sealed

| | A: Gal → Rev | B: Rev → Gal | Δ | 90% CI |
|---|---|---|---|---|
| agreement (sealed measure) | 0.773 | 0.699 | **+0.074** | 0.025 – 0.123 |
| Jaccard agreement | 0.567 | 0.519 | +0.048 | −0.001 – 0.097 |
| degree-standardized agreement | | | +0.068 | 0.022 – 0.114 |
| mapped counterpart first (hit@1) | 0.897 | 0.681 | +0.216 | 0.158 – 0.274 |
| any counterpart in the top 3 | 0.940 | 0.813 | +0.127 | 0.082 – 0.173 |
| abstention | 0.007 | 0.032 | −0.024 | |
| stated confidence | 0.47 | 0.40 | +0.07 | |

**The confound.** Almost all of Galatians is mapped, so 93% of arm B's decoys were themselves mapped verses. Most of Revelation is not mapped, so only 42% of arm A's decoys were. Within arm A, the queries with more mapped decoys had lower agreement (0.788 → 0.758) and lower hit@1 (0.932 → 0.862). Extrapolated to 93%, that slope is enough to explain the whole arm difference. So RA-GR-01 alone cannot separate direction from decoy relatedness.

## 2. RA-GR-02: arm A rerun with decoys drawn only from mapped Revelation verses

The new arm A has 100% mapped decoys. It is compared with RA-GR-01's arm B (93%).

| | A (matched) | B | Δ | 90% CI |
|---|---|---|---|---|
| agreement (sealed measure) | 0.753 | 0.699 | **+0.054** | 0.005 – 0.105 |
| Jaccard agreement | 0.570 | 0.519 | +0.051 | 0.001 – 0.101 |
| degree-standardized agreement | | | +0.048 | −0.003 – 0.100 |
| degree-standardized Jaccard | | | +0.053 | 0.002 – 0.105 |
| hit@1 | 0.859 | 0.681 | **+0.178** | 0.117 – 0.239 |
| top 3 | 0.931 | 0.813 | +0.118 | 0.073 – 0.163 |
| top-3 recall of counterparts | 0.822 | 0.684 | +0.138 | 0.088 – 0.186 |
| abstention | 0.000 | 0.032 | −0.032 | |

Top-3 hit rate by model:

| model | arm A | arm B |
|---|---|---|
| opus | 0.96 | 0.88 |
| sonnet | 0.96 | 0.86 |
| haiku | 0.86 | 0.70 |

The arm difference shows in every model.

## 3. Reading, by the sealed rules

- **The asymmetry survives matched decoys, reduced.** Matching took about a quarter off agreement (+0.074 → +0.054) and about a sixth off hit@1 (+0.216 → +0.178).
- **The agreement difference is still above the control's spread** in RA-CAL-01 (about 0.02). Its interval excludes 0 on the sealed measure and on Jaccard. With counterpart count held level it touches 0 on the sealed measure and excludes it on Jaccard.
- **Recovery is the stronger signal.** Readers starting from a Galatians verse find its mapped Revelation counterpart first 86% of the time. Starting from a Revelation verse, they find its mapped Galatians counterpart first 68% of the time.
- **By the calibration, this is direction-consistent with Revelation → Galatians.** In RA-CAL-01, queries from the derivative converged more than queries from the source.

## 4. What it does not settle

- **The calibration is thin.** RA-CAL-01 had 10 complexes per pair, saturated, and moved agreement only, not accuracy. Here accuracy carries most of the difference, a pattern the calibration did not show. The next calibration must be off the ceiling and must show whether accuracy, not only agreement, moves with known direction.
- **The arms query different books.** Galatians is short and argumentative; Revelation is long and visionary. A difference in how findable each book's verses are, whatever the direction, has not been separated out. The reciprocal Feist controls (told life → vision and vision → told life, both documented) are the test for a preference by genre.
- **Readers know both books, and Gal 1:12 is legible to them.** All readers are one model family.
- **The mapping is the author's reading.** "Hits" measure agreement with it.
- **The arms are unpaired.**
