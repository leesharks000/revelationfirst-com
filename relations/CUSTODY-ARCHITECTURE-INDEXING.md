# Custody, architecture scope and work indexing

9 December 2026 · v0.12.20

[Current custody ledger](custody/) · [Find work resources](work-index/) · [Methods](methods/) · [Workplan progress](WORKPLAN-PROGRESS.md) · [Controls](api/v1/custody-scope-indexing-controls.json)

## Custody source and revision coverage

The current notebook is pinned to Git blob `d5bbc659d0a617fd3eec414b4592e25a49e75f05`. Its exact text and the earlier notebook are mirrored under `relations/sources/custody/`, with original source commits recorded in `context.json`. The collaboratively maintained notebook is unchanged by this tranche.

The [current ledger JSON](api/v1/custody-ledger.json) indexes all 112 relation-table rows and seven stem-count summaries. Fifty-four prose blocks are retained with line positions, and every nonempty source line is accounted for. Table coverage does not imply that every atomic claim embedded in the prose has been separately extracted or adjudicated.

All 82 relation-row bodies in the older notebook remain verbatim in the current notebook; 30 additional bodies appear in the revision. The 69 rows previously projected into passage evidence map to exact current bodies. Their old projection remains available and is not ingested again. Work tags on the new ledger locate discussion; they do not add passage relations.

Row IDs are hashes of the table body excluding its printed label. An exact move therefore keeps its content identity. Source pointers, raw cells, V/M/T codes, mixed statuses, readings and rulings are retained. Source-reported V is not promoted to an independent verification by this projection. The current source still prints five `6.1`-series rows inside section 5, conflicting with its top concordance; the separate section 6 also has a `6.1` series. Section-qualified keys and content IDs keep those rows distinct. The suggested concordance is reported without silently rewriting the source.

The [dated Titus continuation](sources/custody/SESSION-2026-12-09.md) preserves three statements from the LABOR conversation: the pseudonymous-identity branches, the imperial addressee question, and the public-address/delegate-instruction reading. Conditional historical identities and the limits of the cited passages remain explicit. These three interpretive records bring the browsing collection to **122 records**. They are not experiments or additions to passage-evidence totals.

## Architecture scope

The [scope revision](api/v1/architecture-scope.json) and [versioned architecture](api/v1/corpus-architecture.json) distinguish:

| Entity | Received/proposed population |
|---|---|
| Eastern author names | James, Peter, John and Jude: four received name groups |
| Eastern letters | Seven surviving works associated with those names |
| Proposed eastern positions | Seven name positions; three unrecovered occupants remain missing |
| Western addresses | Seven church/address groups containing nine letters |
| Candidate occupants | Philip and Barnabas remain unassigned candidates with their source limitations |
| Center and corners | Revelation/Thomas central roles are provisional; individual corners/creatures and north/south placement remain open |

Works, received author names, addresses, proposed positions and named persons/personae have distinct identifiers and types. Josephus/Paul and imperial/epistolary Titus are recorded as proposed identification links, not merged historical facts. Hermas is retained as a custody/recomposition comparandum rather than silently filling an epistle position.

Literary affinity, named affiliation, mission orientation, corner/creature placement and collection closure/removal are different outcomes. Matthew's use of western letters and Mark's connections to both fronts remain visible. A four-received-name/seven-address comparison would have 44 Gospel cells and be explicitly partial. The older seven-letter/seven-address population has 56 cells and a different weighting. Neither supplies recovered texts for missing positions.

The original unpaired two-and-two forecast, DeepSeek's later suggestion, and the developed exposed reading are separately recorded. Agreement with an exposed reading is not an independent prediction. The original v0.2 packet, scorer, templates and lexical baseline remain unchanged; its reader execution remains held for scope revision. This tranche completes entity/outcome clarification, not a revised measurement or execution seal. Calibration, source-family coding, independent inputs and genuinely held-out directional targets remain outstanding.

## Work indexing

The previous shard merge cleared participant fields and retained the base work index. It now preserves explicit record and experiment participants and rebuilds work links. The [work-index sidecar](api/v1/methods-work-index.json) covers the actual combined population of **5,084 typed methods records across 37 dataset projections** and validates source fingerprints and population counts before application.

| Link class | Coverage | Meaning |
|---|---:|---|
| Explicit participants | 1,072 records | Participants already supplied by a source record |
| Reported historical locus | 29 records | Exact named work tokens in the source's locus field; no edition alignment inferred |
| Parent-experiment scope | 1,498 records | Declared Revelation/Galatians comparison population of ranking views; no row-level literary relationship asserted |
| No known work link under these rules | 2,485 records | Left unlinked; no inference of irrelevance |

The methods reader can exclude experiment-scope links from its work filter. Details show each discovery link's basis. Arbitrary answer prose, query slugs and personal names are not fuzzy-matched into biblical work identities. Custom methods URLs retain their prior base-only behavior.

The additional [work resource index](api/v1/work-resource-index.json) connects **65 works** to current custody discussion (51 work IDs), methods (16), and provisional architecture roles (27), with overlap. These resource counts are not summed as literary relations. Existing passage evidence remains **11,348 records across 198 indexed nodes**; the work registry remains unchanged. Named external sources that lack registered work IDs remain an explicit queue.

## Checks and remaining acceptance

Deterministic builders reproduce the source/table census, revision correspondence, architecture objects, methods index and resource index. Actual-data controls check all raw statuses/body hashes, every work filter/count, encoded links, preservation of explicit participants, exclusion of experiment scope, source/population mismatch rejection, missing positions, legacy models and the original architecture seal/machinery hashes. A tiny synthetic merge fixture tests software preservation only.

The new browsing pages and methods controls are implemented and syntax/element-ID checks pass. Browser, mobile and deployed behavior remain unverified; the prior executable limitation is recorded separately. Primary-source reinspection of new notebook claims, full historical-collection indexing, independent edition/manuscript-image collation, revised architecture measurement/calibration and independent reader execution remain open. No new passage record, methods observation, reader result or historical direction verdict is claimed.

Reproduce:

```sh
python relations/api/v1/build-custody-ledger.py --check
python relations/api/v1/build-architecture-scope.py --check
python relations/api/v1/build-methods-work-index.py --check
python relations/api/v1/build-work-resource-index.py --check
node relations/api/v1/check-custody-scope-indexing.mjs --check
node relations/api/v1/check-methods-access-loader.mjs
python relations/api/v1/build-workplan-progress.py --check
```
