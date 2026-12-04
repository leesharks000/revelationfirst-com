# Reading surface v1 · 2026-12-04

Base: f5e4cafeeceaed20116aba1cb2326239403168c0. This is a presentation revision, not a revision of research objects. The original HTML is retained in order by insertion-only edits. Original MSP colophons describe earlier renders; their original exact bytes remain at the pinned base. No research data, source Markdown, identifiers, scripts for derivations, or frozen material have been removed or replaced.

- All 55 previous index pages retain their paths. The shared masthead supplements, rather than replaces, original local navigation.
- The library organizes the public routes already present in the sitemap. The relation atlas is a static view of the 34 existing gospel relation rows; derived and assigned labels remain distinct. Reversing its view does not change the proposed historical arrow.
- Long-form articles receive section anchors and a collapsible contents rail; tables get keyboard-focusable horizontal scrolling. The desktop rail uses CSS sticky positioning. The existing dark/cream palette and self-hosted Plex fonts are retained.

After any existing HTML generator runs, run `node scripts/apply_reading_surface.cjs` to restore the presentation layer. Library and atlas are static snapshots: refresh when source lists/data change. The existing sitemap and llms.txt remain intact apart from added routes and presentation lastmod updates.

Verification performed: insertion-only check on every modified existing HTML page (UTF-16 code units, preserving emoji and Greek); base-tree comparison for no deletions; no replacement of source data. Not tested in a browser; inspect preview, keyboard and executable demonstrations before merging. This does not certify updated cryptographic render hashes for the existing MSP colophons.
