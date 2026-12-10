# SEVEN-01 — results

Custody notebook §5.19bv (design) and §5.19bw (results). Scorer `seven_score.py`, sealed at c14d320, sha256 `cc260f9470958461…`, run once unchanged. Breaches: none. Data: `seven-results.json`. Every step of every transformation: `SEVEN-01-COMPOSITIONS.md`.

One writer (Sonnet) transformed each of Paul's seven units into each of the seven church letters, one operation per step. Two Ignatian epistles (Ephesians, Romans) went through the same card as the control against every church. That is 63 jobs, of which 54 are new; Pergamum's nine are PERG-01's Sonnet jobs. Each cell is the share of the church's clauses whose claimed Pauline derivation passes the audit (PERG-01's audit, unchanged).

## 1. The conventional reading, first

- The writer knows both texts and is given the target. A claimed path is a modern construction, not a recovered one.
- Paul and Revelation share the churches' idiom, so Paul over Ignatius is expected whichever came first.
- There is one writer, so no test of agreement between writers.
- **Pergamum's column is not independent of PERG-01.** It is the same Sonnet data.

## 2. The matrix

Share of each church's clauses passing the audit, per Pauline unit:

| Unit (verses) | Ephesus | Smyrna | Pergamum | Thyatira | Sardis | Philadelphia | Laodicea | Mean |
|---|---|---|---|---|---|---|---|---|
| Corinth (693) | 0.591 | 0.857 | 0.773 | 0.862 | 0.833 | 0.808 | 0.783 | 0.787 |
| Ephesus (155) | 0.318 | 0.429 | 0.545 | 0.517 | 0.611 | 0.385 | 0.522 | 0.475 |
| Philippi (104) | 0.182 | 0.214 | 0.273 | 0.241 | 0.167 | 0.115 | 0.348 | 0.220 |
| Colossae (95) | 0.364 | 0.429 | 0.409 | 0.448 | 0.278 | 0.346 | 0.435 | 0.387 |
| Galatia (149) | 0.364 | 0.357 | 0.318 | 0.414 | 0.333 | 0.385 | 0.478 | 0.378 |
| Thessalonica (136) | 0.318 | 0.357 | 0.545 | 0.448 | 0.556 | 0.308 | 0.348 | 0.411 |
| Rome (432) | 0.545 | 0.500 | **0.864** | 0.621 | 0.611 | 0.731 | 0.652 | 0.646 |
| **Ignatius (control)** | 0.091 | 0.000 | 0.091 | 0.138 | 0.056 | 0.038 | 0.130 | 0.078 |

## 3. Findings

1. **Paul over Ignatius at every church.** Mean 0.472 against 0.078, p 0.0001.
2. **Size governs the rows.** How far a unit reaches any church tracks its length: Spearman 0.82, p 0.023.
   - Corinthians leads six of the seven churches.
   - The one church Corinthians does not lead is Pergamum, where Romans (0.864) stands above it (0.773).
3. **No organization beyond size.** The best one-to-one assignment does no better than rows shuffled independently (p 0.98). There is no seven-to-seven mapping here, in agreement with §5.19bd–5.19bu.
4. **Rome–Pergamum survives the removal of size.** The residual takes each unit's overall reach and each church's overall reachability out of every cell.
   - Rome–Pergamum is the largest residual of all 49 cells (+0.157).
   - It is a mutual best pair: Rome is Pergamum's best unit, and Pergamum is Rome's best church.
   - It is the most stable pair when each cell's clauses are resampled: it appears in the best assignment in 0.50 of 1,000 resamples, the highest of any pair.

   This answers the size question PERG-01 left open: Romans' lead at Pergamum is not Romans' breadth. It is not an independent replication, since the Pergamum column is PERG-01's Sonnet data. What SEVEN-01 adds is the other six columns, which show that Romans does not lead elsewhere.
5. **Other mutual best pairs.** Because the organization test failed, these are descriptive only:

   | Pair | Residual | Stability | Agrees with |
   |---|---|---|---|
   | Thessalonica–Sardis | +0.132 | 0.42 | Victorinus (fifth place) |
   | Corinth–Smyrna | +0.094 | 0.36 | the working assignment (§5.19bf); Victorinus (second place) |
   | Philippi–Laodicea | +0.091 | 0.43 | — |
   | Galatia–Ephesus | +0.074 | 0.30 | BLIND-01's compression modal |

   Of the five mutual pairs, two are pairs of the working assignment: Rome–Pergamum and Corinth–Smyrna. About 0.7 would be expected by chance.

## 4. Descriptive data (not sealed tests)

**How close the derivation comes before the last step.** Nearly every chain ends with an import step that supplies what the derivation lacked. The share of the target's words reached before that step varies by church, Paul's units only:

| Church | Share reached |
|---|---|
| Pergamum | 0.18–0.53 |
| Laodicea | 0.60–0.87 |
| Thyatira | 0.72–0.94 |
| Sardis | 0.80–0.94 |
| Ephesus | 0.83–0.94 |
| Philadelphia | 0.84–0.99 |

Smyrna's chains reach the target outright and end with *divide*; one Philadelphia chain ends with *reorder*. Pergamum's chains come from the PERG-01 run, under the card's original wording, and leave far more to the last import than the six new columns do. That matters if the measure is ever compared across columns; it does not touch the audit. The audit judges each clause's claim against its cited verses, so a final import cannot pass anything.

**Clause cuts.** Pergamum keeps its hand cut of 22 clauses. The other six letters are cut by one rule: Smyrna 14, Ephesus 22, Laodicea 23, Philadelphia 26, Thyatira 29, Sardis 18. Smyrna's short cut makes its cells the noisiest.

## 5. Standing

1. There is no organization of Paul's seven onto the seven churches beyond the size of the units.
2. One pair stands out of the size effect: Romans–Pergamum. It is the largest residual, mutual, and the most stable under resampling, and it appears in your working assignment. It rests on one writer's Pergamum column, which PERG-01 also used.
3. An independent test would take one of these:
   - a second Sonnet run on the Pergamum column with a new seed;
   - Haiku or Opus run on another column, to see whether Rome's lead stays at Pergamum alone.

   A second Sonnet run of the Pergamum column alone is 9 jobs.
4. Direction is not concluded.
