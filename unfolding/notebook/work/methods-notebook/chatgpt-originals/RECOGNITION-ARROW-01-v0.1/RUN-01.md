# RECOGNITION-ARROW-01 — first run and reader handoff
2026-12-06. Conditional direction test, not dependence test.

## Executed computational proxy
Input COMPOSITION-GRAPH-01 results blob 70ce5dbf0f5b46b816b7bdc4ff82d47621cb2502. Three existing graph engines (bag/injective/coalescence) treated as correlated scoring policies, NOT independent readers. 36 paired complexes per direction, 36 candidates, all scores reused; ties seeded random, top-k overlap among policies adjusted for uniform selection (not marginal-preserving). A=Gal -> Rev query; B=Rev -> Gal. Expected arrow Rev -> Gal if A > B conditional on calibration.

| k | adjusted agreement A | B | A-B | ledger hit A | B |
|---|---:|---:|---:|---:|---:|
|1|.96190|.94286|+.01905|.81481|.81481|
|3|.89226|.88552|+.00673|.99074|.97222|
|5|.76129|.70753|+.05376|1|1|

Small positive agreement deltas, no top-1 accuracy delta. Because graph coding was paired and policy outputs strongly correlated, not independent direction evidence; no significance claim. Different k gives different magnitude. No actual independent reader was available in this chat.

## Executed synthetic calibration
240 worlds per class, 24 source/target units each, feature universe 96, 8 correlated random-feature-weight policies, cosine score. Known construction direction imposed by generator. Not literary controls; tests identifiability of retrieval asymmetry, not of human competence.

| class | mean A-B agreement | positive/negative/tie worlds |
|---|---:|---|
| retain + add | 0 | 0/0/240 |
| delete | +.00044 | 9/0/231 |
| balanced rewrite | -.00100 | 83/102/55 |
| identity | 0 | 0/0/240 |
| repeated source | -.32896 | 0/240/0 |
| repeated target | +.60748 | 240/0/0 |

Repeated-source construction duplicates source units before generating separate realizations. Repeated-target construction copies one target onto a second source's target slot; this intentionally models a non-injective/collapsed target and the second slot is NOT an independently derived one-to-one target. Its diagonal accuracy is not a valid historical gold standard. Both classes diagnose multiplicity and tie effects. The simulation does not establish a universal arrow: repetition/asymmetrical identifiability dominates. Need real documented literary controls (Feist logs etc.), which were not retrieved/executed here.

## Actual reader packets
22 complexes greedily selected from the 36 in original ledger order, with no overlap of verse addresses in either book; motifs can still overlap. Matching query and candidate units, independently shuffled in each arm using seeded PRNG. Both packet files contain equal Greek text (same two books' selected units) and have 22 candidates each. Query grouping and candidate preselection come from the existing mapping and thus leak segmentation, not counterpart IDs. This is a constrained recognition pilot; full-book free localization must follow. Edition SBLGNT MorphGNT, not the Nestle1904 reading seat, apparatus symbols stripped; no English translation. Reader-A/B files do not reveal expected answers or priority; readers must not inspect directory or other arm. ADMIN-KEY.json maps randomized IDs to development pairs. Do not send it to readers. Inputs pinned therein. Provide each reader only one packet, not the design or this report, in fresh independent sessions; use at least 5 per arm for exploratory pilot, more after power calibration. Same model repetitions not independent human evidence, shared training can induce convergence. No trials actually collected yet.

score-readers.cjs expects response arrays in {A:[...],B:[...]}; computes top1/top3 overlap divided by fixed k (abstentions penalized), expected overlap under independent within-reader query shuffling preserving candidate marginals, adjusted agreement and gold hits. Returns per-complex differences. Does not independently adjudicate newly proposed pairs or semantic operations, and no p-values. Scorer not yet run on real readers. Full protocol and caveats in DESIGN.md.

Reproduce proxy: node run-proxy.cjs ../COMPOSITION-GRAPH-01-v0.1/results.json. All output recorded in proxy-results.json. No independent local Node rerun.
