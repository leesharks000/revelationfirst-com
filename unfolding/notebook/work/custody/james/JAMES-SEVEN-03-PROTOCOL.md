# James against all seven: retrieval and order

JAMES-SEVEN-03 · 10 December 2026 · exploratory development protocol

Question: does James preferentially relate to Smyrna and Philadelphia, and do its relations with all seven addresses exhibit source order or circular neighborhood, without a one-to-one assignment?

This protocol was written before inspecting the new score output. Earlier James readings and candidate relations are already known. This is not a blinded or sealed confirmatory experiment.

## Source and instrument

Run unmodified LINKS v0.3.1 at Revelation First commit `a63cc2468f772fd1a99a8b986f386449f06a5b46`, with MACULA Greek Nestle1904 pinned at Alexanarch commit `bb9ae0e293d08e107b0f12eb0b51258dabebc863`, SHA256 `c7cf33b8273c0f549e3582d1610603c86210c18e1f245bb80a69281622385fa5`. The adapter changes only the input path before import. The input is CC BY 4.0 (Clear-Bible/macula-greek; attribution Biblica).

Coverage: lemma, root families, opposed roots, meaning subdomains, paired roots, frames with agent/patient and heuristic polarity/voice, labelled frame transforms, short cross-verse spans, and reciprocity. All NT supplies rarity and upstream kind weights. Scores are James verse → every Revelation verse; no church boundary limits the candidate search. Wider and discontinuous relational structures are not fully represented. The artifact exports selected Greek witnesses and kind contributions, not just aggregate cells.

Views retained:

1. **Upstream direct:** unmodified weighted direct score. Kind weights are learned using true local verse order.
2. **Upstream context:** unmodified direct plus bounded context.
3. **Balanced direct, no SPAN:** an explicitly new sensitivity view: equally average LEX, FRM and REC groups, averaging kinds within the first two; omit SPAN, learned weights and context. This view is not independently calibrated. It is the primary order diagnostic because it does not explicitly reward aligned neighborhoods or cross-verse adjacency.

## Fair comparison of differently sized addresses

For each James verse and view, retain the top 5% of the whole Revelation candidate scores (ceil(0.05 × Revelation verse count)); include positive ties at the boundary. No positive score means no retained partner. This is a retrieval budget, not a threshold establishing that a literary relation exists.

For each church, report the fraction of James verses with at least one retained candidate in it. Compare that fraction with every contiguous Revelation window of exactly the same number of verses, including windows crossing chapter boundaries. Report its midrank percentile among those windows. This controls the extra opportunities a longer target gets, while retaining clustering. These percentiles are descriptive ranks, not independent probabilities or mapped coverage.

Repeat the same comparison inside the fixed 23-section continuous James inventory used in JAMES-SMYRNA-01. Every unit may relate to multiple churches or none. These units organize reporting only; they do not limit the scoring spans. Keep the whole-Revelation results, and report both within-letter and outside-letter strong partners.

## Order and circular adjacency

For each view, let P be the 23 × 7 matrix of same-length-window percentiles. Use A = max(P − 0.5, 0), retaining all above-median candidates. Do not pick one church per row and do not optimize a bijection.

**Linear order:** for all pairs of James sections u < v, accumulate A[u,a] × A[v,b] for distinct churches a and b. Compute the signed fraction agreeing with the received church order 1–7. Enumerate all 5,040 church-label orders, holding the full matrix fixed. Report forward rank and the two-direction tail for absolute order agreement. A best retrospective order is descriptive only and is not adopted.

**Circular neighborhood:** for adjacent James sections, accumulate the same weighted distinct-church transitions. Compute their mean shortest distance around the received seven-address circle. Enumerate all 5,040 source-label orders; report the fraction with equal or smaller distance. Rotations/reflections represent the same circle and are included uniformly. This tests neighborhood, not a claimed chronology or a complete wheel transform.

A large search over arbitrary rotations, inversions and per-unit transforms could fit almost any matrix. Those additional models are not fitted in this run. No significance gate is selected after seeing results; permutation tails remain conditional on the instrument and reporting units, with multiple views disclosed.

## Interpretability and limits

Before treating a weak result as evidence against architecture, inspect recovery of supplied James relations: life-crown, poor/rich, assembly, feet, keeping/world, wretched rich, gold/fire, dead faith/Sardis, works/faith, completeness, false claims, mouth/tongue, plus three wider-Revelation witnesses. These are development checks, not independent held-out trials.

Review the strongest candidates at every address, including Laodicea, Sardis, Thyatira, Ephesus and Pergamum. Distinguish lexical evidence, semantic relation, and a reader’s proposed transform. Context-only gains and uncertain frame witnesses remain visible. If the instrument cannot recover key relations, its ranking/order result is correspondingly limited.

No registry observations are added merely by exporting these exploratory scores. No historical direction is inferred. The hypothesis concerns ordered many-to-many relationships between the epistles and the internal epistles; it does not require one book to occupy one church slot.
