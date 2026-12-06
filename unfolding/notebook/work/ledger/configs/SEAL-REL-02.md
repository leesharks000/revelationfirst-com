# SEAL-REL-02 — the relational grain: relations, not words, and not sequence

Sealed before the run. Instrument: rel02.py. Opposition table: opp-curated.tsv (sha256 e73e0c9c…). Not committed.

## 1. Why

1.1 The author, 17:54: "we have to find a way of measuring not just words but relations, beyond sequence".

1.2 REV-01 showed that one shared word at one verse pair is not a test (REV-01-RESULTS §3.4). A word shared is a fact about two vocabularies. A *relation* shared (who does what to whom) is a fact about two compositions, and it can be kept, turned, exchanged or inverted while the words stay put.

## 2. Instrument

2.1 Units: MACULA's frames for every verb in the NT (agent A0, patient A1, else A2), the subject taken from `subjref` where the frame names none. Pronouns and articles are resolved through MACULA's `referent` column, up to four steps. Roots as in cfg.py. Pre-run check (frames only, no matching): 24,371 frames. Rev 3:20 yields (τις, ἀνοίγω, θύρα); Lk 13:25 yields (οἰκοδεσπότης, κλείω, θύρα) and (κύριος, ἀνοίγω, θύρα).

2.2 Relations between a frame in book X and a frame in book Y, wherever each stands:
- KEEP: agent, verb and patient all equal.
- EXCHANGE: same verb, one argument equal, the other filled in both and different (the bearer or the object exchanged).
- TURN: one slot opposed by the curated table and one other slot equal (the act turned with patient or agent kept; or agent or patient turned with the act kept).
- INVERT: same verb, agent and patient swapped.
A match counts only if at least one kept root (or one member of the opposed pair) stands in ≤ 300 NT verses. Each frame pair is counted once.

2.3 No sequence: position enters only when a match is scored against a ledger locus.

2.4 Null: within each book, agents permuted among its frames and patients among its frames, verbs fixed; 10 draws, seed 20261205. Each book keeps its vocabulary, its verbs and its role counts. What changes is who does what to whom. So the excess over this null is relation beyond shared words.

2.5 Scoring against the ledger: REV-01's targets and held-out split, unchanged. A target is recovered when a match joins a frame in a verse of its locus (±2) in one book with a frame in its locus (±2) in the other. Null recall is the same count over the null draws.

## 3. Predictions

L1 (positive control). Mt–Mk and Mt–Lk: observed matches ≥ 3× null. Eph–Col ≥ 2× null.

L2 (relation beyond words, globally). Total matches over all NT pairs ≥ 1.5× null.

L3 (calibration on the Revelation relations, held out). MR recall (any type) ≥ 0.25, with null recall ≤ 0.10.

L4 (mode). GRr held-out recall ≥ GRg held-out recall. (The read Galatians rows are operations of speaker and frame, which this grain is built to see.)

## 4. Reported without prediction

4.1 Every NT book pair's matches by type, observed and null, with Revelation's pairs ranked among all 351 pairs by excess and by ratio. Nothing in the instrument knows which book is Revelation.

4.2 Every match is written out (rel02-matches.jsonl) with its type, loci and roots, so any reader can audit a relation without rerunning.

4.3 Family exclusivity (REV-01-RESULTS §4.4), run beside this: roots standing in a book and one or more of Matthew, Mark and Luke and in no other NT book, for every book, against the same expectation. It is not scored against a prediction.
