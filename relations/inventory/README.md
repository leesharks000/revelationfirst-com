# Total Relations Inventory v0.1.0

First tranche, not a complete census. The source pin is 4f57b9b2f53619563759235db009862ed271a8b9. Original data stay where they are; every source has a blob SHA and every record has a source-local key plus line or JSON pointer. No relation is excluded because its original reading proposes Revelation First. No historical orientation is inferred by ingestion. Counts distinguish derivations, R1, R2, received citations, our readings, hologram and aggregate cells. Overlap is deliberately retained. Work labels are provisional; a label is not a person-identity assertion.

## Traverse
Read manifest.json and work-index.json. For a work label, the index provides source IDs and row keys. Retrieve the exact original source using https://raw.githubusercontent.com/leesharks000/revelationfirst-com/4f57b9b2f53619563759235db009862ed271a8b9/<path>. Import core.mjs and run parse(source,raw), then project(source,row). It returns the original record with provisional participants and pointer. The John adapter reads all 83 rows of the v0.5 construction table; additional source references in its 'other' field are retained but not yet normalized. The candidate-files.json inventory enumerates all files in unfolding/ and relations/ at the pin, including unreviewed files; inclusion does not certify that a file contains a relation.

## Verify
From repo root: node relations/inventory/verify.mjs. Checks source blobs, row counts, unique local IDs and index reconstruction. The original whole-map cells are retained exactly, not conflated with observations. This is not yet a whole-map regeneration from granular observations.

## Next
Add locus-level PHR/CFG/REL matches, scroll checks, James and other derivations, full source inventory and exact work/edition/locus crosswalk. Bind executable text seats from Alexanarch, preserve variants and repairs, then generate public passage and relation pages. Never silently collapse unexamined into zero or hypotheses into established history. No loss of earlier material.
