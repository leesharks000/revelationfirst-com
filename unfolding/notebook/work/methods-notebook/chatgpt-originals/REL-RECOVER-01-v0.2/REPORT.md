# REL-RECOVER-01 — instrument development from the Galatians–Revelation mappings

2026-12-06. Development corpus, not independent historical validation. User's instruction: learn to detect the manual pairings, then discover further ordered relations and validate on material not used to construct the instruments.

## Population
ord.json blob a2727297bb429738cbc35e4a16da7ee47a6838ef; generation ledger 6077bf958e5e4744648dc79f48498ebdecc1ef06. MorphGNT SBLGNT Gal b6ba67c907b35700e32a8fa00c0b30328472a992, Rev bf6fde5561b55eef837ae05067d270cdbc858c25 (not identical edition to Nestle 1904 seat). 149 Gal verses x 405 Rev verses = 60,345 candidates. 139 mapped queries, 389 expanded address pairs, 184 without an identical noun/verb/adjective/adverb lemma. Address pairs are not independent philological observations; not the 296 whole-ledger rows. Unmapped pairs are unknown, not confirmed negatives.

## First two exploratory runs (thread output; code not seated)
IDF exact content-lemma cosine; chapter-boundary constrained neighbor voting +/-2 Gal, +/-3 Rev; supervised lemma-pair cooccurrence weight log((observed+.25)/(expected+.25))*observed/(observed+2), positive only, fit on other five Gal chapters with equal per-query total weight. Baseline / local / learned / learned+local top-20 query hits: 80/85/74/79 of 139. Top-20 pair counts: 129/136/101/106 of 389. Learned word substitutions did not improve retrieval at fixed weights.
Second exploratory logistic feature fitting leave-one-Gal-chapter-out: exact cosine, IDF shared lemmas, exact lemma bigrams, neighbor maximum mean, window cosine at two sizes, current-to-window cosine, neighbor-exclusive anchors. Full no-prior top-20 pair recall 134/389, zero-exact 3/184; context-only 76/389, zero-exact 12/184; full+source reuse prior 139/389, zero-exact 3/184. Source reuse prior alone 72/389, zero-exact 34/184. Source prior from training chapters only. Neither chapter splits nor these numbers are independent confirmation; motifs recur across chapters. These runs were executed in JS but full runners not preserved in this packet.

## Seated experiment
29 manually designed domains, based on reading the development corpus, defined by Greek lemma prefix membership, no verse-address lookup in feature extraction. Score each Gal verse against every Rev verse with exact lexical IDF cosine, domain IDF cosine, domain-pair co-occurrence in +/-2 and +/-3 verse windows within chapters, combined scores. No supervised fitting in this run; domain dictionary is itself development supervision. Scores and full per-query top 10 lists, ranks of manual addresses, and unreviewed candidates in results JSON. v0.1 retained; v0.2 corrects collisions of χαρ with χαράγμα, λυ with lamp words. Remaining prefix ambiguity not exhaustively audited. Not a calibrated semantic parser or true relation/ordered graph instrument; co-occurrence is unordered.

|method|top 5 pairs|top 20 pairs|top 50 pairs|zero-exact top 20|
|---|---:|---:|---:|---:|
|lexical|83|129|169|0|
|domain|48|104|182|42|
|field pair cooccurrence|12|60|116|29|
|domain+field|46|113|190|44|
|combined|59|135|205|43|

Top-20 query hits 80/66/35/72/83 respectively (of 139). Random uniform ranking would expect 184*20/405=9.09 zero-exact hits, but this is not the appropriate statistical null: source address reuse, repeated fields, correlated verses, development selection and ranking ties must be accounted for. Source prior alone earlier returned 34; no valid independent significance inference. Lexical baseline zero score ties broken by verse order. Rankings are retrieval performance not precision, and no unreviewed candidate is validated by its rank.

## Next instrument
Independently annotate source and target passages into typed event/argument graphs without pairing addresses: identity/participant type, attribute, polarity, modality, speech act, function, temporal and causal relation, and provenance. Use manual pairings only to discover admissible graph rewrite families (POSITION, SPLIT, DIVIDE, INTERIORIZE, ALLEGORIZE, INVERT, TRANSFER, FRAME, SCHEMA). First recover the development mappings by family, report failure modes; then split by entire motif/field and external book, freeze code and dictionary, compare with source popularity and common-antecedent baselines. New predicted pairings must be independently adjudicated, including high-scoring decoys and ambiguous cases. Test direction separately by asymmetric rewrite constraints and documented known production histories, not by detection alone.

Reproduce seated run: node domain-field.cjs ord.json 69-Ga-morphgnt.txt 87-Re-morphgnt.txt > reproduced.json. Saved JSON wraps output with provenance. No independent Node rerun yet.
