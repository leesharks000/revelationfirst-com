# Relations instrument — status review

9 December 2026 · review v0.2 · data release v0.12.20  
Reviewed repository snapshot: `a3a4711ecc8f6921cbabff938131e7fe0504ed59`.

Calibration-scope correction and CAL03/CAL04 saved-result inspection: `7f9c36f97b2165b7eccccc3fbcf9bfbd1a8b00cb`. The original inventory/count checkpoint above is retained.

[Introduction](https://www.revelationfirst.com/relations/introduction/) · [Instrument](https://www.revelationfirst.com/relations/explorer/) · [Full workplan](RESEARCH-PLAN-v0.8.md) · [Machine review](api/v1/instrument-review.json)

## Where the instrument stands

The main infrastructure is operational. Its present priority is reconciling the growing research record with the published projections, completing acceptance checks, and strengthening calibrated relation measurement. This is an expanding instrument; an overall percentage would not measure completion.

| Area | Established | Remaining work |
| --- | --- | --- |
| Inventory and provenance | 1,593 candidate files in the baseline inventory; pinned inputs, source distinctions and reproducible projections | Refresh intake as new sources enter; track superseded editions and unprojected research |
| Passage relations | 11,348 unique source records across 198 indexed work nodes; source filters and underlying records | Coverage/residue review; keep aggregate cells and granular observations distinct |
| Work discovery | 1,176 catalogued work nodes; a 65-work resource index joining custody, methods and architectural resources | Extend work indexing through historical collections outside the combined methods loader |
| Scholarship | 517 source entries and 2,280 record-level tags | Exact classical-source and edition loci; consultation standing and unresolved identities |
| Native corpora | 31 Philo texts / 7,901 rows audited; four Josephus files audited; 52,878 Scrolls rows joined to original nodes and annotation channels | 425 ambiguous Philo participant loci; independent edition/image collation; native-reader remote/mobile acceptance |
| Methods | 5,084 unique combined records / 37 dataset projections; historical registers, corrections, controls and failures preserved | New E6/unit-calibration intake; missing raw exposures/null pairs; independent historical reruns and readers |
| Public interface | Graph-first page, home feature, Relations tab, work search, zoom/pan, node details, candidate lines, text comparison, methods and native browsers; standalone introduction added in this review | Versioned model-view synchronization; mobile and all-route acceptance; further structural browsing and exports |

Passage and methods counts were recomputed from the pinned base/extensions and base/shards respectively. Scholarship counts were checked against source and record-tag keys. Native audit totals above are prior engineering results carried by the checkpoint, not newly rerun corpus audits. No literary or methods observations were added during this review.

## The research source has advanced beyond its projection

The custody browser still projects a source with **112 numbered relation rows and 122 browse records**. The reviewed current notebook has **149 numbered relation rows**. Its newer material includes E6, voice as the branch rule, poles and overlays, the twelve, and further tests. These source rows have not been silently counted as new granular passage evidence.

The public graph still displays revision 2 of the earlier model: four received eastern name groups, three empty positions, three candidate works, and Gospel quadrants. The newer [working formulation v0.2](../unfolding/notebook/work/custody/UNFINISHED-ORIGINAL-v0.2.md) treats the branch rule through voice and explores E6, anonymous Hebrews, Gospel poles and movement. It is a distinct research configuration. Updating the display requires preserving that distinction rather than presenting the new configuration as an established result.

The data checkpoint is v0.12.20; later interface and formulation work should not be confused with additional data intake. The workplan generator now retains the recorded interface milestone and this review rather than dropping them on regeneration.

## New tests and calibration need typed intake

**E6-CH-01:** the saved result ranks the predicted five-branch assignment **1,514 of 2,520 under S1** and **1,317 under S2**, both outside the specified top-five-percent gate. Both `PASS` flags are false. The source reports a pre-run code seal; this review inspected the code and result but did not rerun the experiment or independently re-establish its seal chronology. The failure is retained. Limits of the measurement and support for a different model are separate questions.

**UNIT-CAL-01:** the saved result has `CALIBRATED: false`. Recounting its family rows gives:

| Family | Windows | Primary A hits | Diagnostic S1 hits | Primary family gate |
| --- | --- | --- | --- | --- |
| F1: 2 Peter → Jude | 3 | 3 | 3 | Pass |
| F2: Jude → 2 Peter | 2 | 1 | 2 | Fail |
| F3: Colossians → Ephesians | 3 | 2 | 3 | Fail |
| F4: Ephesians → Colossians | 3 | 2 | 2 | Fail |
| F5: Mark → Matthew or Luke | 10 | 8 | 8 | Pass; scale check |
| Total | **21** | **16** | **18** | Calibration fails because F1–F4 must all pass |

The notebook summary reports 22 of 31 primary hits and describes the diagnostic as 18 of 21 epistolary windows plus the Mark check. Those totals do not match the saved file at this review snapshot. The JSON contains **11 epistolary windows**, with **8 primary and 10 diagnostic hits**, plus ten Mark windows. This is a reporting discrepancy, not a changed pass rule. The family failures and overall non-calibration remain unchanged.

Preserve both source versions and their standing. Resolve the mismatch before typed ingestion; do not overwrite either the saved result or the author's notebook in this review. The field named `sha256_of_this_file` in the results is not treated here as an independently verified result-file digest.

Sources: custody §5.19an, ap; [E6 result](https://github.com/leesharks000/revelationfirst-com/blob/a3a4711ecc8f6921cbabff938131e7fe0504ed59/unfolding/notebook/work/custody/explore/t1-results.json); [calibration result](https://github.com/leesharks000/revelationfirst-com/blob/a3a4711ecc8f6921cbabff938131e7fe0504ed59/unfolding/notebook/work/custody/explore/cal01-results.json); corresponding `t1.py` and `cal01.py` at the reviewed commit.

**Update included at this review cutoff: UNIT-CAL-02 and E6-CH-02.** The newer run uses a floored residual, `(obs − exp) / sqrt(exp + 1)`, new declared calibration families, and a different prespecified gate: pooled recovery at least 70%, with at least three of four families reaching 60%. It is not a retrospective pass for UNIT-CAL-01. The saved rows yield:

| New calibration family | Hits / windows | Family gate |
| --- | --- | --- |
| G1: 2 Thessalonians → 1 Thessalonians | 2 / 4 | Fail |
| G2: Titus → other Pastorals | 5 / 5 | Pass |
| G3: 1 Timothy → Titus or 2 Timothy | 8 / 12 | Pass |
| G4: selected Luke double tradition → Matthew | 9 / 9 | Pass |
| Pooled | **24 / 30** | Calibration passes its own rule |

Part 2 applies the unchanged A2 statistic to the E6 assignment after that calibration gate. **E6-CH-02 fails: rank 1,670 of 2,520.** This score and its failed numerical gate remain unchanged. **Correction:** this review previously gave the calibration broader relevance than its controls established. Pastorals and selected Synoptic affinities are a different relation class. UNIT-CAL-03 subsequently fails to recover the known Galatians–Revelation mapping, and both church tests restrict Revelation to a boundary the composition does not keep. Following custody §5.19ar, E6-CH-01 and E6-CH-02 stand as vocabulary measurements and are set aside as tests of the frame. Their rank-one alternative inherits those limitations and is not adopted as a preferred architecture.

These four design/result identities remain outside the 5,084 combined methods records, as do the two calibration identities added below. Their code, matrices, calibration populations, distinct gates, failed outcomes and correction history are the immediate intake task. These are saved-result inspections and arithmetic checks; no corpus experiment was rerun for this review.

Sources: custody §5.19aq; [combined calibration/E6 result](https://github.com/leesharks000/revelationfirst-com/blob/a3a4711ecc8f6921cbabff938131e7fe0504ed59/unfolding/notebook/work/custody/explore/cal02-results.json); `cal02.py` at the reviewed commit.

## Target calibration — correction at §5.19ar

**UNIT-CAL-03:** A2 fails the relevant positive control. Fourteen Galatians windows rank Revelation a median 20th of 26, with zero top-three results. Twenty-five windows of mapped Revelation material rank Galatians a median 20th, also with zero top-three results. The 1 Thessalonians comparison ranks Revelation a median 18th; its lack of a supplied mapping is not a finding of literary independence.

**UNIT-CAL-04:** each of 109 sourced Galatians verses is compared against all 405 Revelation verses. A hit is a supplied mapped partner within the top twenty, with ties ranked against the mapping. All three scores pass their declared gate: recall@20 at least 0.30 and above the 95th percentile of 200 mapping derangements.

| Score | Recall@20 | Null mean | Null 95th percentile |
| --- | --- | --- | --- |
| Shared lemmas (LEM) | 0.550 | 0.108 | 0.156 |
| Louw–Nida subdomains (SUB) | 0.505 | 0.124 | 0.174 |
| Louw–Nida entries (SENSE) | 0.532 | 0.087 | 0.128 |

The saved ranks reproduce these rounded recalls: 60, 55 and 58 hits respectively out of 109. This is recovery of supplied mappings, not yet detection accuracy on unseen branches. It supports verse-grain detection and shows failure of this pooled measure; it does not show that larger compositional structures are absent. Semantic categories alone do not identify a transformation operation or historical direction.

Code-only seal commits `93e26425f95636af507591b18f4c788b88237a7b` and `58a114c1010b6347ace382bc37b92744aa8d78cd` precede the inspected results in Git history. Script hashes and saved rank arithmetic were checked here; execution timing and corpus computation were not independently observed or rerun. The result field `sha256_of_this_file` identifies script bytes.

The [calibration development brief](CALIBRATION-TARGET.md) retains the Muratorian organizational correspondence as an explicit anchor, brackets direction, and develops queue 28 without duplicating Claude's runs. Its next steps are aggregation of local detections, an explicit hit/null definition for unmapped texts, a frozen second-relation transfer check, and a survey of the western addresses against the whole of Revelation. The distribution among Revelation's regions is an outcome to report, not a boundary to impose on candidate retrieval. *(Corrected 2026-12-10, custody §5.19dt: the bracketing is of the instrument's measurements; the Muratorian witness itself states a direction, Paul following John's order.)*

Sources: [CAL03 result](https://github.com/leesharks000/revelationfirst-com/blob/7f9c36f97b2165b7eccccc3fbcf9bfbd1a8b00cb/unfolding/notebook/work/custody/explore/cal03-results.json), [CAL04 result](https://github.com/leesharks000/revelationfirst-com/blob/7f9c36f97b2165b7eccccc3fbcf9bfbd1a8b00cb/unfolding/notebook/work/custody/explore/cal04-results.json), corresponding scripts and custody §5.19ar at that snapshot.

## The next bounded instrument tranche

1. Reconcile the new source summaries and ingest all six E6/calibration identities, including CAL03/CAL04 and the corrected scope of the church tests. Refresh the custody projection with source-version correspondence and no duplicated old evidence.
2. Extend work/resource discovery into the separately held historical collections and resolve exact classical-source links.
3. Complete native-reader remote source and mobile acceptance; then continue the structural browsing and export gaps.
4. Follow queue 28: retain verse-level detections in unit aggregation, define discovery hits and nulls, transfer a frozen measure to a second known relation, then survey all western addresses against the whole of Revelation. Keep organizational, compositional, branch/voice/movement and direction outcomes explicit.
5. Continue ambiguous Philo-locus adjudication, independent collation, source-exposure recovery and missing historical rerun inputs.

This is the instrument's development queue. The working formulation's narrower research sequence—branch normalization, relation comparison and the three Gospel pairings—remains separately stated. A graph rearrangement is not a test result, and a calibration repair is not a retroactive pass.

## Verification standing

Prior live desktop checks are recorded for the graph, home/nav entrance, selection/search, zoom, dragging/reset, relation layers, dashed candidate links and fullscreen fallback. They do not close the native-reader, remote CORS, mobile or all-route acceptance items. The earlier code-check records and frozen architecture packets remain in place. This review adds repository-pinned count/identity checks and saved-result arithmetic; it adds zero independent readers or historical experimental reruns.

The new introduction was also checked live on desktop after publication: headings, prose and table rendered, its graph entry opened the explorer, and the explorer guide link returned to the introduction. This closes the introductory-page desktop check only; mobile/native/all-route items remain open.
