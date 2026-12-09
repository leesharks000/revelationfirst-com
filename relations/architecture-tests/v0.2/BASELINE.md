# FRAME-PAIR-01: registered lexical baseline

Executed on 2026-12-09 after input/contract seal commit `0c451fb8aa1131affb9f663d892efb82039b71f8` was published and its 25 file blobs verified. This is a bag-of-words baseline over complete native-row texts, not an independent reader return or a role/sequence result.

| Gospel | West/east contrast |
|---|---:|
| Matthew | -0.352376 |
| Mark | -0.379377 |
| Luke | -0.344692 |
| John | -0.416976 |

Positive means west; negative means east. All four unrestricted signs are negative. The registered lexical baseline therefore does **not** produce a two-and-two split. Among the six forced balanced comparisons, Matthew/Luke has the highest score (0.024822), followed by Mark/Luke (0.011321). This ranking cannot override the all-eastern unrestricted outcome or be reported as a recovered balanced architecture.

The computation uses token-set Jaccard, with Greek lowercase, diacritic removal and final-sigma folding, then divides by source-group/Gospel token exposure as specified before execution. It uses no lemmatization or stop-word deletion. The evidence cap and exposure normalization have not been calibrated as measures of literary dependence; bounded lexical similarity divided by text length can favor shorter groups. This result describes that registered instrument. It supplies neither a historical arrow nor the result of the still-pending human role/sequence test. No cluster test, confidence interval or independent-reader p-value is applicable here.

[Exact output](lexical-baseline.json) · [Execution audit](lexical-baseline-audit.json) · [Input and scoring seal](seal.json) · [Protocol](../../AD-PRED-01-FRAME-PAIR-01-PROTOCOL-v0.2.md)

All 56 cells, six balanced comparisons and unrestricted signs are retained. Empty return templates remain empty. The independent source-family map, two complete FRAME reader returns and prospective held-out/calibrated AD design remain outstanding. The original packet seal is unchanged; this result is a later artifact citing its hash.

Reproduce from the sealed package:

```sh
python relations/api/v1/score-frame-pair.py --lexical-baseline
```
