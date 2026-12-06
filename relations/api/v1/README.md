# Static public backend v1

Start at /relations/api/v1/catalog.json; all links are ordinary HTTP GET resources, no database service, token or JavaScript execution required for the data. The ES module query.mjs is optional convenience for clients. Source inputs are immutable commit URLs. The corpus seats and original UBS XML/JSONL retain their own licensing. The catalog distinguishes source records, aggregate cells and external groups.

areas.json expands corpus → work IDs; works.json contains the original whole-map nodes, separate Hebrew Bible works for the UBS layer, coverage declarations and conservative alias crosswalk. aliases.json records raw labels that could be resolved without speculative identity. Unmapped labels remain discoverable through the raw inventory. A work ID is stable by label for this schema version; do not equate distinct textual editions or persons.

query.mjs offers getRecords(ctx,workId,{range,sources}), getUbs(ctx,workId,range), neighborhood(ctx,workId,layers). It parses simple chapter:verse spans; unresolved locators are separately returned. It uses frozen source records, not an independently calibrated passage alignment. UBS groups retain their original word masks and are not interpreted as pair-specific alignments. Whole-map layer counts are never merged into a generic weight. No historical direction is inferred.

Next: explicit edition-aware span IDs, passage adjacency and role/member indexes, source-specific calibrated instrument layers, precomputed passage shards, a comparison workspace and canonical relation identity. The first backend intentionally exposes original records and provisional labels rather than manufacture normalization.
