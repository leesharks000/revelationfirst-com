# CFG-01, sealed before the first run (5 December 2026)

Instrument: configuration finder v0.1 (cfg.py), New Testament internal, MACULA Nestle 1904.
- Members: content lemmas mapped to ROOT (rel.py). Match types: SAME (one root), OPP (opposed roots: rel.py's privative rule and 39 hand pairs), LNN (different roots whose Louw-Nida entries are neighbours, the same section and within 2 entries).
- A configuration link: two or more member matches between book X and book Y, all within 3 consecutive verses on each side, with distinct roots, total rarity score at or above T (sum of log(N/df)).
- Null: Y's verses cyclically shifted by a random offset, 20 times; expected links per book pair.
- No direction is computed. Order of members (kept / reversed / mixed) is recorded as data only.

Predictions (relation detection, not direction):
P1. Among all book pairs with at least 100 verses each side, the five highest observed/expected ratios include at least four of: Matthew-Mark, Matthew-Luke, Mark-Luke, Ephesians-Colossians, 2 Peter-Jude (Jude is short; it is admitted to P1 by name).
P2. Jude 4-18 and 2 Peter 2:1-3:3 share at least 5 configuration links.
P3. Configurations whose members include at least one OPP match occur above their null in the true alignment by a ratio of at least 2 (pooled over all book pairs).
P4. LNN-only configurations (no SAME member) occur above null by a ratio under 1.5: the Louw-Nida neighbour level carries little, as FIELD did in 4.17.2.
P5. Order of members in links that are above null: kept more often than reversed (the Synoptic parallels dominate).
