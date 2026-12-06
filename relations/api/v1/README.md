# Static public backend v1

Start at /relations/api/v1/catalog.json; all links are ordinary HTTP GET resources, no database service, token or JavaScript execution required for the data. The ES module query.mjs is optional convenience for clients. Source inputs are immutable commit URLs. The corpus seats and original UBS XML/JSONL retain their own licensing. The catalog distinguishes source records, aggregate cells and external groups.

areas.json expands corpus → work IDs; works.json contains the original whole-map nodes, separate Hebrew Bible works for the UBS layer, coverage declarations and conservative alias crosswalk. aliases.json records raw labels that could be resolved without speculative identity. Unmapped labels remain discoverable through the raw inventory. A work ID is stable by label for this schema version; do not equate distinct textual editions or persons.

query.mjs offers getRecords(ctx,workId,{range,sources}), getUbs(ctx,workId,range), neighborhood(ctx,workId,layers). It parses simple chapter:verse spans; unresolved locators are separately returned. It uses frozen source records, not an independently calibrated passage alignment. UBS groups retain their original word masks and are not interpreted as pair-specific alignments. Whole-map layer counts are never merged into a generic weight. No historical direction is inferred.

Next: explicit edition-aware span IDs, passage adjacency and role/member indexes, source-specific calibrated instrument layers, precomputed passage shards, a comparison workspace and canonical relation identity. The first backend intentionally exposes original records and provisional labels rather than manufacture normalization.

## Materialized passage index (v0.2)

GET `/relations/api/v1/passage-index.json` directly. This is a static JSON resource, not a runtime query service. It is partitioned logically by work ID and evidence record ID; no JavaScript or API token is required. The initial release contains 8,275 records/groups (6,082 internal and received source rows, plus 2,193 UBS groups) and 139 indexed works. The separate whole-map aggregate is not duplicated here.

- `works[workId].addressed`: arrays [recordId, addressScheme, closedIntervals]. `chapter-verse` coordinates are chapter × 100000 + verse; `logion` coordinates are Thomas logion numbers (0–114). Select intervals that overlap a query, then dereference record IDs.
- `works[workId].unresolved`: record IDs with a known work but no safely parsed address. These are not negative evidence and may overlap addressed records.
- `records[recordId]`: [sourceId, sourcePointer, participants], each participant [workId or null, originalLocus, addressScheme or null, closedIntervals or null, rawLabel]. Participant order is not a chronological arrow. Unresolved work labels are counted separately.
- `sourceFiles[sourceId]`: original source path, blob, kind, and commit where applicable. Use the catalog's immutable source URLs. UBS remains CC BY-SA 4.0, and its n-ary groups are not collapsed into independent claims.
- Addresses are source-reported, not cross-edition verse alignment. Greek LXX labels distinguish reported witnesses; UBS OT coordinates are indexed under Hebrew Bible works and must not silently be equated with LXX versification. The crosswalk is conservative and incomplete.
- Browser explorer: with a range selected, the neighborhood is now derived from selected passage records; source filters apply. Without a range, the existing whole-map lenses remain in use. A node or count is not a historical direction judgment.

Rebuild from pinned sources: `node relations/api/v1/build-passage-index.mjs`. The builder checks original Git blob hashes and counts. The index is intentionally an initial compact single file; work/chapter shards, edition-specific validation and additional sources are next steps.
