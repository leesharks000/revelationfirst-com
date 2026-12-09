# Methods notebook: the direction of literary production


**What the instruments can see (5.19bg, revised 5.19bi).** Before building, running or reporting any instrument, read `unfolding/notebook/work/INSTRUMENT-FLOOR.md`. Nothing is excluded, exact words included; every instrument states which kinds of link it gathers, and a mapping gathers all of them (`instrument/links.py`), so that no exact-match result is taken for a mapping.
Working notebook, opened 5 December 2026, 21:14. Not a deposit. It holds material for the methods paper until it is time to write it. Nothing here is drafted for publication; everything is kept as received or as run, with where it came from.

The author, 21:14 (spelling corrected, wording unchanged): "here's the in process with chatgpt - let's stash all this in a working notebook, we're going to need that methods paper, but lots of threads running at once. need to preserve material until it's time to write"

Working title, as LABOR proposed it (07, §X of 03): *The Unwarranted Arrow: Identifiability, Literary Transformation, and the Foundations of New Testament Source Criticism*.

## 1. What is held here

### 1.1 Received from LABOR (ChatGPT), 5 December 2026: `received/labor-2026-12-05/`

Copied byte for byte from the author's uploads; renamed only to put them in order. Hashes in `SHA256SUMS` there.

| # | File | What it is | sha256 (first 16) |
|---|---|---|---|
| 01 | EXT-QUR-01-v0.1-thread.md | The thread text of EXT-QUR-01 v0.1: the Qur'an as known downstream hub; Corpus Coranicum seated by tree hash; RUN-00 (12-record systematic sample), RUN-01 (Joseph order, Kendall τ), RUN-02 (fork/collider co-information stress test), RUN-03 (Deut 5:27 / Q 2:93; Ps 37:29 / Q 21:105); hub-only selection result; QD1–QD6 | 588bd46e1280a40f |
| 02 | EXT-QUR-01-PROTOCOL-v0.1.md | The protocol: object, custody, ground-truth classes G-A to G-E, the proposed full experiment (QD1–QD6), runs 00–03 in record form | c812b75e3f75e527 |
| 03 | EXT-QUR-01-v0.2-thread.md | Thread text of v0.2: RUN-04 (shorter-text heuristic, Joseph, original languages), RUN-05 (gain/loss nonidentifiability), RUN-06 (bounded rates), RUN-07 (covenant formula concordance); the audit table of NT directional criteria | 7f7b5f098922fd6e |
| 04 | EXT-QUR-01-REPORT-v0.2.md | The v0.2 report in record form, with sources by Git blob | c69f81934bf04813 |
| 05 | run02.py | v0.2 runner (standard library; exact fractions). Needs `joseph_lengths.csv`, which was not among the uploads | a8691fceabcb43e3 |
| 06 | innovation-grid.csv | The 125-setting gain/loss grid run02.py writes | 12e5941d08a490bb |
| 07 | UNWARRANTED-ARROW-thread.md | Thread text of the methods paper's first round: Goodacre 1998 read; Koller 2024, Cook 2006; RUN-F01 (the regularizer's counterexample, 48 histories), RUN-F02 (the Kaufman effect recomputed), the F1–F8 experimental design | 0dff50128b8a65d1 |
| 08 | THE-UNWARRANTED-ARROW-v0.1.md | The methods paper, working v0.1, as LABOR drafted it | 6a0b18ed18a41eb4 |
| 20 | 20-composition-graph01-thread.txt | LABOR, 00:50: COMPOSITION-GRAPH-01: 36 compositional complexes from the Galatians generation coded as predicate graphs; development recovery 29–30/36 first; the Scrolls–Matthew event probe; the recognition key T, K, D; "the text survives, the literacy necessary to read it does not"; files at `chatgpt-originals/COMPOSITION-GRAPH-01-v0.1/` (commits 8295531–aba2a07) | see SHA256SUMS |
| 18 | 18-review-directional-computation.txt | LABOR, 00:26 (new thread): review of the whole computation; layers R, T, D, H; eight proposed directional experiments (DIR-FIELD-02, GENRE-01 inheritance, PARTITION-02 on scriptural personhood, COORD-01, ABSENCE-01, RESIDUE-02, VARIANT-01, HISTORY-01); "a source can be the text that determines what the material available to another text has become". Design only; no code | see SHA256SUMS |
| 19 | 19-rel-recover01-thread.txt | LABOR, 00:37: REL-RECOVER-01, reverse-engineering the manual Galatians–Revelation pairings; 184 of 389 pairs share no content lemma; a 29-domain semantic detector recovers 44 of those 184 within the top 20; six kinds of operation; ordered relational graphs proposed; files at `chatgpt-originals/REL-RECOVER-01-v0.1`, `-v0.2` (commits 8cedd2b–cdca671) | see SHA256SUMS |
| 17 | 17-field-transform01-thread.txt | LABOR, 00:14 (the thread hit its length limit after this): FIELD-TRANSFORM-01, a single-reader census of the 15 shared episodes, operation by operation; Jerusalem/Zion (Ps 86, Isa 66) as the strongest candidate; Isa 49, the servant divided; Deut 28:61 / Rev 22:18 as an internal negative control; FIELD-TRANSFORM-02 proposed; Swete seat defects reported; files at `chatgpt-originals/FIELD-TRANSFORM-01-v0.1/` (commit 73b3ac2) | see SHA256SUMS |
| 16 | 16-comp07-thread.txt | LABOR, 00:08: COMP-07 (salience-only, role-only and combined selection models, cross-validated by held-out book; Revelation-first, Galatians-first and simultaneous avoidance); PAIR-01 pilot; operative against territorial partition; FIELD-TRANSFORM-01 proposed; on the Greek Thomas, three layers to keep distinct; files at `chatgpt-originals/COMP-07-v0.1/` (commit 9deb495) | see SHA256SUMS |
| 15 | 15-comp-audit01-thread.txt | LABOR, 23:40: read our landed files; COMP-AUDIT-01 (exact reproduction of COMP-06), BLOCK-01 (leave-one-episode and leave-one-book), GENRE-NULL-01 (uniform and role-conditioned overlap nulls), ROLE-01 (episode-local enrichment); on the 18:34 ruling, sequential allocations are exactly symmetric; COMP-07, PAIR-01, PARTITION-DIR-01, OP-SEM-01 proposed; files at `chatgpt-originals/COMP-AUDIT-01-v0.1/` (commit 0a2fa5d) | 859d7a13916fed5a |
| 14 | 14-state-fit01-thread.txt | LABOR, 23:25: STATE-01 (which textual state supplies the material; pseudoreplication: count compositional decisions, not their consequences; the Jefferson Bible as a material-transfer control; levels STATE-1 to STATE-5) and FIT-CHECK-01 (absolute adequacy against relative preference); a taxonomy of eight inferential failures; MIX-01, BLOCK-01, EDITION-01, FAT-EMP-02 proposed; files at `chatgpt-originals/STATE-FIT-01-v0.1/` (commit 8661944) | ff9ffb57c7c696c1 |
| 13 | 13-op-inherit01-thread.txt | LABOR, 23:05: OP-INHERIT-01 v0.1: structured operations recovered (2,160/2,160 held out); direction admissible both ways once two operations are allowed; necessary configuration against necessary document; RUN-OP02, distinctive innovations against independent invention (M^-m); the Frankenstein branching witness (Thomas copy), 233 collation units; STATE-01 proposed; files at `chatgpt-originals/OP-INHERIT-01-v0.1/` (commit e30e514) | 0ca6d84659616a16 |
| 12 | genre01-thread.txt (as uploaded: 12-genre01-thread.txt) | LABOR, 22:38: the reverse compiler as a weighted sum under conditional independence; GENRE-01 v0.1 run (360 training, 5,760 held-out traditions); the compact reverse compiler classified as source; mixed production forced into pure models; the move from features to operations on features; files at `chatgpt-originals/GENRE-01-v0.1/` (commit b5a8b25) | 22612a481d8c30b4 |
| 11 | MULTI-SELECT-01-FAT-EMP-01-thread.md | LABOR, 22:19: the exact multi-work nonidentifiability; MULTI-01/SELECT-01 first run (60,000 datasets); FAT-EMP-01 first control (Frankenstein FR-001); files at `chatgpt-originals/MULTI-SELECT-01-v0.1/` (commit e2452dc) | see SHA256SUMS |
| 10 | eleven-proposed-experiments-thread.md | LABOR, 21:49: eleven proposed experiments, none run (MULTI-01, ROOT-01, SELECT-01, FAT-EMP-01, FAT-READ-01, STYLE-01, OP-INHERIT-01, PARTITION-01, RESIDUE-01, CANON-01, QUR-OUT-01), with a priority order | see SHA256SUMS |
| 09 | handoff-recovered-apparatus-thread.md | LABOR's handoff, 21:34: the missing inputs transcribed (joseph.csv, joseph_lengths.csv, FORMULA.csv, sample.csv); the scripts (run.py, fetch_audit.py, verify_primary_counts.py, run_fatigue.py, cook_counts.py) in transcription; the full co-information table (15 cells); the fatigue results.json; cook-counts.csv; both original manifests (SHA256SUMS-v0.2; Unwarranted Arrow v0.1); LABOR's proposals for the paper (Parts IV–V) | 7ec63d4747ad7acb |

**The files themselves are to come to the revelationfirst repo** (the author, 21:34: "chatgpt will be stashing the files on revfirst"). When they land, each is checked against the two original manifests transcribed in 09 (SHA256SUMS-v0.2; the Unwarranted Arrow v0.1 manifest); cases.json (103,007 bytes, sha256 c256bb41…) is regenerated from run_fatigue.py and checked; the fatigue CSVs are regenerated, not taken from transcription (CRLF line endings, LABOR's note). The scripts as transcribed in 09 are not usable: run.py, fetch_audit.py, verify_primary_counts.py and run_fatigue.py have lost their line breaks and three are cut off mid-file (run.py ends at `elif model=='collider_shared_milieu':`, verify_primary_counts.py inside its final loop, run_fatigue.py after its first function). Nothing is run from the transcription.

Before 09 (kept for the record), not received: the v0.1 and v0.2 packets (run.py, sample.csv, fetch_audit.py, results JSON, FORMULA.csv, joseph_lengths.csv, verify_primary_counts.py, SHA256SUMS-v0.2), and the fatigue packet (run_fatigue.py, cases.json, results.csv, cook_counts.py). Ask for them when the paper is written; until then the numbers below rest on LABOR's report except where checked.

### 1.1a The originals, on main: `chatgpt-originals/`

LABOR committed all 24 original files to the revelationfirst repo, main, commit 84b1e39c2f313a1d43af9e34de17a34c8dde2562 ("Preserve original direction-methods research packets and checksum manifests"): `chatgpt-originals/EXT-QUR-01-v0.2/` (15 files) and `chatgpt-originals/UNWARRANTED-ARROW-v0.1/` (9). **Verified here, 5 December, about 21:55:**
- **Manifests:** every entry of the three original manifests passes (SHA256SUMS-v0.2, 14; EXT SHA256SUMS, 6; Unwarranted Arrow SHA256SUMS, 8). The five files also received as uploads (02, 04, 05, 06, 08) are byte-identical to the committed originals.
- **Reruns** from a scratch copy: run.py, run02.py, run_fatigue.py and cook_counts.py regenerate all eight of their outputs byte for byte (results.json, results-v0.2.json, innovation-grid.csv; cases.json at 103,007 bytes, results.json, results.csv, cook-counts.csv, cook-results.json).
- **Primary texts.** The online check LABOR left owed is done. The GitHub API refused the script's request (403), so the two texts were taken by their raw paths. Their Git blob hashes match the pinned blobs exactly: WLC Genesis 09ac9cab…, Tanzil simple-clean 0af4d1da…. The seated `hebrew-wlc` Gen.xml is the same blob. verify_primary_counts.py, run with only its two fetches replaced by these hash-checked files, passes every assertion:
  - all 17 window counts;
  - the whole windows, 4,208 / 6,633 / 1,597 / 307;
  - both formula concordances.
- **Still owed:** fetch_audit.py (the Corpus Coranicum sample against its pinned tree) needs the GitHub API, which refused here.

### 1.2 Ours, elsewhere in the notebook (pointers, not copies)

- `../ledger/DIRECTION-METHODS.md` (v0.4): the programme's methods file. Grains by mode; collider test and its Markov-equivalence limit (§3.2); reviews R5–R7; the author's 18:34 ruling and the complementarity, remainder and specificity tests (§10.4).
- `../ledger/configs/`: the sealed instruments and their results. PHR-01/02, REV-01, REL-02, SIG-02, PREF-01 (exploratory), COMP-01 (fell at attachment), COMP-02 (complementarity on received fields).
- `../ledger/map/MAP-LXX-NT.md` (v0.7): the Septuagint map of the NT in seven layers, our reading of Galatians and Revelation among them (§8).

## 2. What has been checked here, and what has not

Evaluate before touching: a result enters the paper only after it is checked.

| Claim | Status |
|---|---|
| The reverse factorization (00=.40, 01=.05, 10=.15, 11=.40): A→B p=.55, gain 1/9, loss 3/11; B→A p=.45, gain 3/11, loss 1/9; both reproduce the table exactly | **checked here** by exact rational arithmetic, 5 Dec |
| The 125-setting grid: 60 correct, 60 wrong, 5 abstain; at p=.9, 22 of 25 wrong | **checked here** by recount of 06 |
| Hub-only selection makes D = I(A;B) − I(A;B\|R) zero | holds by definition (R constant ⇒ I(A;B\|R) = I(A;B)); no run needed |
| Kendall τ is symmetric under swapping the two orders | holds by definition |
| RUN-02 co-information results (fork / collider / correlated collider / common milieu at n=100, 500, 2000) | **rerun here** from the committed run.py: results.json identical |
| Joseph size counts (15/17; 2,026 vs 822; 4,208 vs 1,597) | **checked here against the primary texts** (blob-verified WLC and Tanzil; verify_primary_counts.py passes) |
| Bounded-rate results (45/24/21; 80/36/44; 125/44/81) | checkable from 05 once joseph_lengths.csv is present (the grid part does not need it) |
| Covenant formula concordance (سمعنا وعصينا: 2:93, 4:46; سمعنا وأطعنا: 2:285, 4:46, 5:7, 24:51) | **checked here** on the blob-verified Tanzil text (exact strings) |
| RUN-F01: 12 configurations × 4 histories, identical digests in each collision group | **rerun here**: cases.json and results regenerate byte for byte |
| RUN-F02: Cook 2006 counts (20:61, 0:54, 0:15, 6:47, 1:40; 9:5, 5:2, 1:6, 3:10, 1:10), odds ratios 2.534 and 10.4 | arithmetic **rerun here** (cook_counts.py identical); the counts against Cook's pages 126, 128 not checked |
| Goodacre 1998, Koller 2024, Hägerland 2019, Stackert 2023 as characterized | not checked; LABOR's own note marks Stackert's chapter as not read in full |

## 3. The threads, as they stand (5 December)

3.1 **The negative results (critical outcome).** Order preservation is symmetric. Shortness is not priority: the known-later Joseph is shorter at 15 of 17 anchors. Fork/collider co-information fails under a shared tradition, and more data deepens the error. Selection through the hub erases the signal. Derived-feature accumulation is nonidentifiable under unrestricted gain and loss, and at high source density it reverses. Fatigue's signature collides exactly with regularization and with sibling production. A positional decline does not fix its mechanism. LABOR's own caution, kept: these objects are not of one type (exact impossibility, counterexample, stress test) and are not to be pooled.

3.2 **The positive leads (constructive outcome).**
- Independently justified bounds on gain and loss restore partial identifiability.
- An internally marked transform: Q 4:46 holds both formulas and marks one a distortion.
- Nested innovation against an outgroup (QD2).
- Operator invariance, source coordinates, joint necessity (QD3, QD4, QD6).

3.3 **What our own side already holds that bears on these.**
- The ledger is hub-conditioned. Our relations were found from Revelation outward, which is RUN-02's selection result in practice (EXT §V). The Septuagint map is the beginning of a feature universe not selected through Revelation. It is built from five received indexes and our reading of both texts, and it records each book's places, not only Revelation's.
- The p=.9 reversal (RUN-05) is the arithmetic of the author's working model: a dense source realized selectively by its products reads, to an accumulation heuristic, as a culmination.
- The author's 18:34 ruling (partition implies order) is a constraint of the kind RUN-06 says restores identifiability. It restricts which histories are admissible; it is not a frequency. COMP-01 and COMP-02 were the first attempts to test it. COMP-02 found the partition in every shared field (image against proposition) but had three fields. Our reading (map §8) raises the shared fields to 45; COMP-03 is owed.
- Charles 1920 marks the places where the Greek versions and the Hebrew part, row by row (map §5). Those are the loci where a version-specific innovation can be inherited: QD2 material for Revelation, already transcribed.
- Swete 1900 marks formal citation against allusion for every WH row (map §7). That separates the G-B class (named citation) from G-C (motif) on the NT side.

3.4 **Calibration controls named so far.**
- The Qur'an as known downstream hub, with Corpus Coranicum fixed by tree d2fba508….
- John–Nonnus.
- Holinshed–Shakespeare.
- The Ovidian mixed hub.
- Physically documented revisions.
- Wisdom 11–19, 4 Maccabees, Josephus' *Antiquities*, Philo, Revelation from Ezekiel and Daniel, and Psalms 77/104/105 (this side's calibration ladder, DIRECTION-METHODS).

3.5 **Open, and whose.**
- EXT-QUR-01 QD2 run, the fatigue reference population (F1–F8), and the Corpus Coranicum full ingest: LABOR.
- COMP-03: run 21:16 (below). Clause-grain complementarity, sealed before its clauses are matched: here, if the author wants it.
- The figure-reader, which finds Revelation's figures carried in common words, calibrated on known transforms: here, still unbuilt.

## 3a. LABOR's proposals for the paper (09, Parts IV–V), held as proposals

- **A qualification to keep (LABOR's own):** the hub-selection result annihilates the specified co-information statistic when the hub is constant. It does not show that every directional instrument fails on a hub-conditioned ledger. The ledger can still hold individually discriminating philological evidence.
- **Four standings for every method:** identified; statistically discriminating; underdetermined; systematically misleading (the last: more certain of a wrong direction as evidence grows, as in the dense-source reversal).
- **FAT-EMP-01:** fatigue calibrated on documented adaptations (Holinshed–Shakespeare, Chaucer–Boccaccio, the Jefferson Bible, adapted drama) and on revision records (Whitman's manuscripts, Frankenstein's drafts, Darwin's editions). Same-language first. A registry of documented repairs of an earlier occurrence, which leave the reverse fatigue signature.
- **The multi-work model:** one source distributing subsets of its configurations into many works, against a compiler gathering from related antecedents. Vary source density, number of receivers, gain, loss, overlap and shared ancestry. Ask whether direction becomes identifiable as works are added, and when it cannot.
- **Freeze a protocol before the map is examined:** ancestral retention, derived-state inheritance, further transformation, ancestral reactivation, joint constraints, predictive economy.
  - Our standing on that, in fact: the map's Galatians and Revelation rows have already been examined (COMP-02, COMP-03). A held-out validation set has to come from what has not been read: our own reading of Romans, Hebrews, James, Matthew and the rest, not yet done.
  - LABOR has not seen the 18:34 ruling; it is in this notebook verbatim (§3.3 and SEAL-COMP-03 §1).
- **The paper's architecture:**
  - I relation is not direction;
  - II inventory of received methods;
  - III identifiability;
  - IV exact nonidentifiability;
  - V empirical calibration;
  - VI fatigue;
  - VII distributional and whole-tradition direction;
  - VIII the Septuagint–NT feature universe;
  - IX comparative reconstruction;
  - X standing of received chronologies;
  - appendices.

  The principle LABOR states: "The failure of the received instruments does not establish Revelation First. It does, however, prevent the orientations assigned by those instruments from entering the investigation as established historical constraints without further warrant."

## 3d. MULTI-01 / SELECT-01 v0.1 and FAT-EMP-01 (11; `chatgpt-originals/MULTI-SELECT-01-v0.1/`, commit e2452dc): checked here

**Integrity and re-execution, done here at about 22:25.**
- The Git blob identities of all five files match GIT-BLOBS.
- run-multi.cjs (read first: it is pure computation, with no network or file access) was rerun under Node 22. Every count in results.json reproduces exactly. 366 of 4,500 numeric fields differ in the last binary digit (largest difference 7.1×10⁻¹⁵), which is floating-point drift between platforms in log/pow.
- Recomputed from the file: selection accuracies naive/adjusted, all 99.9/99.9, variable 84.7/99.4, shared 81.5/99.2, hub 63.0/97.5, unusual 64.2/95.9; the exact reverse history's largest difference 8.3×10⁻¹⁷; the three single settings (2/200 → 200/200; 5/200 → 192/200; 0/200 → 200/200).
- Divergence from source to shared-ancestry compiler at 65% density, bits per feature: complete population 0.147, 0.411, 0.825, 1.123, 1.256 at 3, 5, 10, 20, 50 works; hub-conditioned 0.035, 0.180, 0.417, 0.563, 0.619. The thread's chart rounds the first pair to 0.1 and 0.

**What the run establishes, and its standing.**
- **The multi-work nonidentifiability is exact**, and LABOR's derivation is correct: any common-source model factors as P(x)·P(r|x), an unrestricted compiler. More works cannot alone make direction identifiable.
- **The gain at scale holds only against the restricted compilers**, the noisy-OR compilers coded in the script. The classifier chooses among four specified models with known parameters (an oracle, as LABOR says). The reverse history that is exactly equivalent is not among the four. Its 99% "correct" figures are discrimination among those four, not against every compiler. The literary question that remains is which restriction real compilers obey.
- **Selection correction:** under a known selection rule, conditioning the likelihood on it recovers most of the lost discrimination, even on hub-conditioned data. This qualifies the earlier co-information result: what dies under hub selection is that statistic, not all information. For the ledger, the condition is a formally stated selection rule; the received indexes are scholarly selections whose rules are not mechanical.
- **FAT-EMP-01, FR-001:** the 1831 Frankenstein makes Elizabeth an adopted foundling and keeps "cousin" with a stated redefinition. LABOR's reading is that this is a negative control for detection, not a counterexample to fatigue: an inherited term survives a change of referent because the new work changes its function. Not checked here against the 1818 and 1831 texts.

**Where it meets this side.**
- COMP-05's convergence on shared episodes (E2) is a fact about how the NT's features are distributed across works. It is MULTI-01's kind of evidence, not its pairwise kind.
- LABOR's genre-conditioned dispersal ("the other books … may preserve systematically different subsets because of what their respective literary forms are designed to accomplish") is what COMP-06 tests on one pair: image to the vision, proposition to the letter.

## 3e. GENRE-01 v0.1 (12; `chatgpt-originals/GENRE-01-v0.1/`, commit b5a8b25): checked here

**Integrity and re-execution, about 22:45.**
- The Git blob identities of all four files match GIT-BLOBS (run-genre.cjs c92f204e, results.json 92dd48f0, results.csv a653d589, REPORT.md 2ad0d1e1).
- run-genre.cjs (read first: pure computation, prints to stdout, no network or file access) was rerun under Node 22.23.5 in under 2 seconds. All 72 result cells reproduce with identical counts. 97 numeric values in `fits` and `reverseChecks` drift by at most 3.6×10⁻¹⁵: floating-point drift, as with run-multi.cjs.
- Recomputed from the file, every figure the thread gives holds:
  - fitted families, correct / abstain / wrong: matched-complete 929/27/4 (96.8%), matched-hub 900/53/7 (93.8%), changed-complete 774/109/77 (80.6%), changed-hub 632/144/184 (65.8%);
  - the true fork classed as source 239/240, the reverse compiler 240/240 (matched, complete);
  - at 24 works the reverse compiler is classed as source 80, 79, 79, 80 of 80;
  - mixed production forced into a pure model 682 of 960 (71.0%), 278 abstentions; 79 of 80 as milieu at 6 works, changed conditions, complete data;
  - largest forward–reverse difference 6.94×10⁻¹⁸.
- One figure the thread does not give: over all population sizes, the reverse compiler is classed as source 171/240 (changed, complete) and 157/240 (changed, hub). At 6 and 12 works under changed conditions, misfit sometimes breaks the equivalence. The thread's sentence is about 24 works, and it is accurate there.

**The derivation.** Correct. With genres conditionally independent given the source state, the posterior log-odds of R are the prior log-odds plus, per genre, k_g·log(q_g1/q_g0) + (n_g − k_g)·log((1−q_g1)/(1−q_g0)). Collecting the k_g terms gives w_g as stated; the prior and the n_g terms go into b. The reverse compiler in the script is built from the fork's fitted parameters, so it reproduces the fork's joint distribution of (genre, counts, hub feature) by construction. Its indistinguishability is a theorem, the multi-work rewrite of §3d in genre-conditioned form, and the run is its numerical check.

**Where it meets this side.**
- **COMP-06.** COMP-06 found a genre-conditioned lean: image to the vision, proposition and address to the letter. GENRE-01 shows that such a lean, even a clean partition, has an economical reverse compiler that produces it exactly. So C1's failure lost no direction warrant: C1 holding would not have given one either. What COMP-06 adds is a relation of a specified shape, and the specificity (C2), which is also a relation.
- **COMMON-01** (sealed after this was read): a hub result says which texts' episodes are the common ones. It cannot say whether Revelation selected them or gathered them. The seal says so.
- **Comparative against absolute adequacy** (the mixed case): the series' failures are kept as failures, and a winning model is not taken as adequate. The DIRECTION-METHODS gates already require this, and the run gives it a number.
- **Operations on features** (third order) is what the Relations Ledger calls layer T, the transforms, which is not yet one scheme (Ledger §5 item 2). OP-INHERIT-01 needs that scheme first. The ledger's operator columns (Thomas's five, Galatians' sixteen, T_Μ, the letter rules) are the material for it.

## 3f. OP-INHERIT-01 v0.1 (13; `chatgpt-originals/OP-INHERIT-01-v0.1/`, commit e30e514): checked here

**Integrity and re-execution, 6 December, about 00:40.**
- All seven files match GIT-BLOBS. The commit adds files only: no earlier packet is touched.
- run-operators.cjs (read first: pure computation, no network or file access) reruns under Node 22 **byte-identical** to results.json.
- fetch-collation.py needs the GitHub API, which refuses here. The seven pinned blobs (spine_C01–C07 of FrankensteinVariorum/fv-data) were taken instead by a partial git clone and `git cat-file`. The script, with only its fetch replaced, passes: all 233 normalized rows and every count verify against the pinned blobs.
- C06_app8, read in the blob: the Thomas copy and 1831 add "a"; 1818, 1823 and the manuscript have nothing.

**The argument.** Correct as stated. The sibling history B = (g∘f)(S) reproduces the sequential history's outputs exactly, for any operators, whether or not they commute. Noncommutativity can fix the order of operations. It cannot fix which physical intermediate was consulted.

**Where it meets this side.**
- **The ledger's layer T** (operators) is the material for real operator coding. LABOR's toy grammar recovers perfectly because its library holds the generating rules, and the ledger's operators have never been computed into one scheme (Ledger §5).
- **RUN-OP02 (M^-m)** is the formal form of what the programme has argued case by case: ἐξεκέντησαν at Rev 1:7 and John 19:37, not in the Septuagint; Gal 1:12 with Rev 1:1, three words with διά's case. A distinctive shared innovation counts against independent invention and is silent between transmission and shared practice. That is LABOR's "genetic unity", and it is closer to the author's ruling of 14:50 ("relations ... order to emerge as necessity") than any direction claim.
- **STATE-01 (the necessary inscription)** asks what only a written state can carry: translation artifacts, inherited ambiguity, position, wordplay. Those are the programme's strongest rows. ζυγός, a balance in Revelation and a yoke in Matthew, is one word read in two senses, and only an inscribed word can be read two ways.

## 3g. STATE-01 and FIT-CHECK-01 (14; `chatgpt-originals/STATE-FIT-01-v0.1/`, commit 8661944): checked here

**Integrity and re-execution, 6 December, about 01:00.**
- All seven files match GIT-BLOBS. The commit only adds files.
- run-state.cjs (pure computation) reruns **byte-identical**. run-fit-check.cjs reads GENRE-01's results.json, its only input, which was taken from main. It reruns with identical counts; 128 floating values drift by at most 2.4×10⁻¹⁴.
- Recomputed from the files:
  - **STATE-01** at 64 loci, K = 8, e = 0.25: the 500/500 table as the thread gives it.
  - **Pseudoreplication.** Independent production gives 38 false identifications naive and 38 block-counted on independent loci, and 637 naive against 37 block-counted on duplicated loci (6,000 each). The thread's "from 37 to 637" takes its baseline from the block count; the naive baseline is 38. A slip of one, with no consequence.
  - **FIT-CHECK-01:** every figure holds. Matched in-family retained 752 and 746 of 800; shifted 0/800, all rejected; the relative classifier correct on 736/800 (92%) of shifted complete data; mixed, summed over both selections, 360 multiple, 26 single, 14 all rejected.
- **A case the thread does not report.** STATE-01 also ran "switch", a work drawing on A and C in turns. At 64 loci the instrument returns A 194, C 224, null 30, abstain 52: a work that switches between sources is mostly called a single source. This is the latent-mixture failure again, inside STATE-01.

**Where it meets this side.**
- **Pseudoreplication and the whole map.** R1 counts rows, and one compositional decision can stand behind many of them. Galatians' 139 generated rows are one generation; Rev 11:1–13 and the passion are counted at every verse. Each cell needs a second count by decision, alongside the count by row. This is the author's "atom of evidence", and STATE-01 gives it a number.
- **STATE-2 is what the symmetric instruments can reach.** They show that a text holds information peculiar to another's state beyond chance. STATE-3 and above are not reached by counting.

## 3h. COMP-AUDIT-01 (15; `chatgpt-originals/COMP-AUDIT-01-v0.1/`, commit 0a2fa5d): checked here, taken in

**Integrity and re-execution, 6 December, about 02:15.**
- All five files match GIT-BLOBS. The commit only adds files.
- The four inputs LABOR pins are ours: comp05.json, verse-key.json, coder-A.tsv and coder-B.tsv all match by git blob.
- run-comp-audit.cjs, rerun on them, gives LABOR's results **exactly**. run-enrichment.cjs gives enrichment.json **byte-identical**.
- The uniform-within-episode expected overlap, 3.34, was recomputed here by plain arithmetic (Σ ab/N over the 15 shared episodes): 3.34.

**Taken in.**
- **COMP-06's C3 is narrowed in place** (COMP-06-RESULTS §2), and the audit is entered there as §3a.
- **COMP-05's "deficit" is relative to its null.** The observed 5 shared verses are a deficit against salience weighting (5.59) and an excess against uniform (3.34) or role-conditioned (2.73/2.76) selection. LABOR's point stands: even the sign depends on the model of selection.
- **C2 is not a test.** It compared Revelation–Galatians with Revelation–OTHERS, a union of every other book's WH attachments, by z-scores. It is a sealed comparison, not a significance test of the contrast, and OTHERS differs in density and size. PAIR-01 (matched individual books) is the proper test. "The specificity is the stable result of the series" (COMP-06 §4) stands as a description of the comparisons run, not as a tested finding.

**The 18:34 ruling and the symmetry.** LABOR's algebra is right: under uniform sequential selection, P(A then B) = P(B then A) for any disjoint allocation. A clean partition by itself orients nothing. LABOR proposes the alternative that keeps the argument: asymmetry in the character of the occupied field against its remainder. Does the first taker take what is generatively central and leave a recognizable remainder? That is where COMP-06's role coding and OP-SEM-01 (what each work does to the verse) meet the ruling.

**Newer, not yet read:** LABOR committed COMP-07 (fitted role–salience, partition direction) at 9deb495 after this thread. It will be checked when it is brought.

## 3i. COMP-07 (16; commit 9deb495): checked here

- **Integrity.** All files match GIT-BLOBS. The pinned inputs are ours (comp05.json, verse-key.json, coder-A and coder-B as before; map-WH.json 253cf53a, matching).
- **run-comp07.cjs**, rerun on our inputs, reproduces every model result to floating noise (≤ e-15). The PAIR-01 rows are identical book by book; the saved file lists them in another order.
- **run-simultaneous.cjs** reproduces, with floats ≤ 7×10⁻¹⁵.
- **Not checked here:** the claim that all twelve avoidance fits estimate the penalty at zero. The scratch copy was removed before it was read.
- **The result, as stated:**
  - salience and role together predict held-out selection better than either alone (+9.6 to +13.3 nats);
  - no avoidance model, sequential or simultaneous, improves on independent selection;
  - PAIR-01 is not feasible on WH alone (Galatians and Revelation share 2 coded episodes).
- **The author, 00:08:** "our instruments are still checking words rather than transforms and relations." Recorded as the governing correction for the next instruments.

## 3j. FIELD-TRANSFORM-01 (17; commit 73b3ac2): checked here

- **Integrity and rerun.** All files match GIT-BLOBS. run-field.cjs with its stated arguments (our comp05.json, LABOR's annotations.json) reproduces results.json exactly: 15 episodes, 11 eligible both ways, 21 and 17 exclusive verses, forward and reverse counts as reported. The script reproduces the census, not the readings.
- **The Greek, read in our seats:**
  - Ps 86:2 ἀγαπᾷ Κύριος τὰς πύλας Σειών; Rev 20:9 τὴν πόλιν τὴν ἠγαπημένην;
  - Ps 86:5 Μήτηρ Σειών; Gal 4:26 μήτηρ ἡμῶν;
  - Isa 49:2 τὸ στόμα μου ὡς μάχαιραν ὀξεῖαν;
  - Isa 66:7, birth before the pains;
  - Deut 28:61 τὴν μὴ γεγραμμένην ἐν τῷ βιβλίῳ τοῦ νόμου against Rev 22:18 τὰς γεγραμμένας ἐν τῷ βιβλίῳ τούτῳ.

  All as LABOR reads them.
- **LABOR's report of apparatus intrusions in the Swete sheet is right, and the defect is seat-wide.** 2,293 of 29,277 verses carry the apparatus; 41% of characters. See `../ledger/frames/FRAME-RESULTS.md` §4.
- **Standing.** These are operations named by one reader. They are the calibration material that a computed relation instrument has to recover, and they are what the author's correction of 00:08 asks the instruments to see.

## 3k. REL-RECOVER-01 (19; v0.2 at commit cdca671): checked here

- **Integrity.** The detector's pinned inputs are paul/ord.json (ours, a2727297, matching) and MorphGNT SBLGNT Galatians and Revelation (blobs b6ba67c9 and bf6fde55, taken by partial clone and matching).
- **Rerun** under Node 22: dictionary, counts, coverage and recoveries identical; results to floating drift ≤ 4×10⁻⁵. 36 per-query rank differences are ties between equal scores swapping order.
- **Recomputed.** Of the 184 mapped pairs with no shared content lemma, 44 are found within the top 20 (23.9%), as reported.
- **Standing, as LABOR states it:** an instrument-development result. The 29 domains were made by reading the very pairings they recover.
- **A non-circular version is to hand.** MACULA gives every NT word a Louw–Nida domain (`ln`, `domain`), made by others, long before, without these pairings. The same detector run on Louw–Nida domains would be a test, not a development exercise. REL-02 §5.3 proposed the same grain.
- **The six kinds of operation** LABOR names (position substitution, distribution, fusion, interiorization, inversion, schema preservation) are the layer-T operators the Ledger has never computed into one scheme (§5 item 4). An operator scheme can start from them and from the rows' operation fields.

## 3l. COMPOSITION-GRAPH-01 (20; commit aba2a07): checked here

- **Rerun.** run-graph.cjs and dss-event-probe.cjs (both self-contained, under Node 22) reproduce results.json and dss-event-results.json exactly. No GIT-BLOBS in the packet; the files were read from main.
- **Standing, as LABOR states it:** development recovery. The 36 complexes were coded from the readings they recover, so 29–30/36 first measures the coding's consistency, not discovery.
- **One coded case shows the limit.** A02, the epistolary sequence, is coded identically for both texts, and LABOR's own note names the conventional letter frame as the competing explanation. A graph instrument needs the same frame coded in other letters before such a match counts.
- **What it gives the programme.** It is the first executable representation of layer T: operations over participants, conditions and consequences, with binding, fusion and inversion as parameters. The recognition-key formalism (T, K, D) is the author's 00:46 hypothesis in operational form. ANCHOR-01/02, run the same night, test its simplest consequence: the key's placement.

## 3c. LABOR's eleven proposed experiments (10), held as proposals

LABOR's priority order: MULTI-01, FAT-EMP-01, SELECT-01, FAT-READ-01, ROOT-01, QUR-OUT-01, OP-INHERIT-01, RESIDUE-01, STYLE-01, PARTITION-01, CANON-01.

- **MULTI-01:** does direction emerge as works are added (3 to 50 works, under dispersal, compilation, common tradition and mixed histories)? It first establishes the limit: an unrestricted compiler refactors any common-source model exactly, so the number of works alone cannot identify direction. The experiment's object is which independently warranted restrictions make the population discriminating.
- **ROOT-01:** let every work compete for the root, on the model of nonreversible phylogenetics. Candidate nonreversible operations: loss of context, fusion, redistribution, preserved antecedent errors, translation-dependent wordplay, explicit correction. The output is a root-support distribution, and networks with several roots are allowed.
- **SELECT-01:** ascertainment bias (Lewis 2001). The same tradition is analysed under five selection rules (complete, variable, shared, hub-conditioned, scholarly selection), with and without conditional correction.
- **FAT-EMP-01:** a registry of documented repairs, starting with the Frankenstein Variorum. It also seats Hägerland 2019.
- **FAT-READ-01:** three reader groups (passages alone, parallels unlabelled, parallels labelled source and recipient). It asks whether the inconsistency is seen only once the hypothesis is supplied.
- **STYLE-01:** does the inferred direction change when "characteristic diction" is defined differently (independent material, unique material, assigned material, whole work less the test)? LABOR ties this to the heteronymy programme.
- **OP-INHERIT-01:** inheritance of the operation, not the material. A fixed operator grammar is derived from examined loci and tested for prediction on unexamined ones, against grammars from other works and common exegesis.
- **PARTITION-01:** complementary preservation conditioned on genre. Can each receiving work's share of a configuration be predicted from its genre before it is seen? LABOR relates this to the 18:34 ruling but will not treat them as the same until it has read the ruling.
- **RESIDUE-01:** a registry of unusual details in the receiving works, frozen before any source is proposed, then scored for which candidate explains them. Calibrated on known-downstream texts.
- **CANON-01:** canonical inclusion as outcome, not input. The bridge to *The New Testament Is Not a Christian Book*.
- **QUR-OUT-01:** the Qur'an as both product and source (with al-Ṭabarī downstream). The instrument must recover both arrows of one hub.

Where these meet work already done here:
- PARTITION-01 and the COMP series. COMP-02 to COMP-05 score partition without genre; PARTITION-01 would add the genre prediction.
- OP-INHERIT-01 and the readers' "kind" field (verbal, figure, sequence, name). The map holds the loci, but no operator grammar has been fixed.
- SELECT-01 and the ledger's construction. The map's five received indexes are each a "scholarly selection" in LABOR's table, which makes them SELECT-01 data.

## 3b. The culminating work, reserved

The author, 21:43: "and somewhere at the end of all this it's going to need one like, 'The New Testament Is Not a Christian Book'".

LABOR's response, held as a proposal:
- **Subtitle:** *The Production, Fragmentation, and Appropriation of a Jewish Intellectual Tradition*.
- **The claim:** "Christianity's subsequent custody of these texts has been mistaken for an account of the conditions of their production"; "The history of the ownership of a book is not the history of its writing".
- **The sequence:** *How to Write Matthew from Revelation* (productive capacity) → *The Unwarranted Arrow* (standing of directional inference) → *The Fragmented Tradition* (continuity across disciplinary boundaries) → *Depart from Me* (institutional maintenance of interpretive authority) → *The New Testament Is Not a Christian Book* (the identity of the object).
- **LABOR's caution:** distinguish Jewish intellectual production as a historical category from Judaism as later consolidated by its own custody, "We should not replace one retrospective partition with another."

Reserved until the accumulated work can carry it.

The bearing of the methods results on it: production and custody are separable claims only if direction can be recovered independently of the custodians' arrows. That is the work of *The Unwarranted Arrow* (critical) and of COMP and its successors (constructive).

## 4. Log

- 2026-12-05 21:14. Notebook opened; LABOR's eight files received and hashed; two of LABOR's results checked by exact arithmetic (§2).
- 2026-12-05 21:16–. COMP-03 sealed (sha256 3a09a761…) and run (`../ledger/configs/COMP-03-RESULTS.md`). Decisive attachment, received + ours (probable, certain): 25 shared fields; 5 shared verses against 7.33 expected, z −1.07, p 0.21 (C1 fails). Revelation vs the other NT books in the same fields: z +0.07 (C2 holds: Revelation avoids Galatians' verses more than other books'). C3 9 of 14, p 0.21. Read after the run, not counted: three of the five shared verses part within the verse (Gen 12:3, Deut 10:17, Deut 13:1). This bears on 3.3: the partition sits below the verse, at the grain the sealed unit cannot see.
- 2026-12-05 21:34. LABOR's handoff received as 09 and hashed. Joseph window sums rechecked from its transcription (they hold). The transcribed scripts are not usable (line breaks lost, three cut off). The files are to land on revfirst; on arrival, check them against the manifests in 09 and regenerate cases.json and the fatigue CSVs.
- 2026-12-05 21:36–. COMP-04, clause grain, sealed (c6b64b93…) and run (`../ledger/configs/COMP-04-RESULTS.md`). A filter bug was found and fixed to the seal before the results were taken. Decisive: 3 shared clauses against 5.34, z −1.15, p 0.19 (C1 fails); Revelation vs OTHERS in the same fields z +1.53 (C2 holds). The seal's guard (removing the five inspected verses) was ill-designed: it removes the observed overlaps by construction. Recorded as such, not as evidence. Across COMP-02/03/04 the overlap deficit sits near one z at every grain, and the specificity holds and strengthens.
- The author, 21:36: a third grain, episodes. "if galatians is citing verses of a chapter, and revelation citing others, not overmapping, that also seems to me a relevant split". COMP-05: field = Masoretic paragraph (WLC petuhot/setumot, seated), to be sealed before any mapping. For the paper: a grain hierarchy (clause < verse < episode < chapter < book) on which partition is scored, each with an independent segmentation.
- 2026-12-05 21:43–21:55. LABOR's 24 originals on main (84b1e39) verified: manifests, byte-identical reruns, and the primary-text counts against blob-verified WLC and Tanzil (§1.1a). LABOR accepts the held-out correction: Galatians and Revelation have entered instrument development; the unread books furnish the next validation population. Title reserved (§3b).
- 2026-12-05 21:49. LABOR's eleven proposed experiments received as 10 and stashed (§3c). COMP-05 (episodes) begun.
- 2026-12-05 21:49–. COMP-05, episodes, sealed (8be4a43d…) and run (`../ledger/configs/COMP-05-RESULTS.md`). Field = Masoretic paragraph (WLC petuhot/setumot, 23 books plus Psalms). E1, within a shared episode: 5 shared verses against 5.59, z −0.34 (C1 fails). E2, episodes within a shared book: 15 against 10.48, z +1.77, convergence rather than parting (C1 fails). The NT as a whole converges on Revelation's episodes (OTHERS +2.62). C2 holds within episodes on every attachment. The chapter-grain deficit of COMP-03 mostly dissolves at episode grain: it was partly the episode structure. For the paper, the grain hierarchy shows which result survives which segmentation. The partition, if it is there, is in what each text makes of a shared episode, not in which verses it counts.
- 2026-12-05 22:17. COMP-06, what each text makes of a shared episode, sealed (2710d7b3…). All 600 verses of the 27 shared Masoretic episodes are coded IMAGE / PROPOSITION / EVENT / ADDRESS by two coders, blind to references, to the NT and to which verses are taken. The test asks whether Revelation takes the image and Galatians the proposition within the same episodes, beyond a within-episode permutation (C1), more than Revelation against the other books (C2), and beyond each code's base rate (C3). Coding running.
- The author, 22:17, a test to run: "worth checking at some point if the common episodes are predicted by revelation at higher rates than other sources, if revelation plays a role in selecting what counts as a common episode". Recorded as **COMMON-01**.
  - Design to seal before running: on WH alone (the one index built the same way for every book), for each NT book X, does X entering a Masoretic episode predict how many other books enter it, above what X's size predicts? Revelation's standing is ranked among all books. Matched by number of episodes entered, against size-matched random sets of episodes.
  - What it would show: whether Revelation's footprint marks out the NT's common Septuagint, more than any other book's does.
  - What it would not show: the direction of that selection. A common later selector could produce the same footprint, so this is a SELECT-01 question as well as a direction question.
- 2026-12-05 22:19–22:25. LABOR's MULTI-01/SELECT-01 v0.1 and FAT-EMP-01 start received as 11. Commit e2452dc verified by blob identity; simulation rerun, and every count reproduces (§3d). The standing is recorded: the oracle classifier and the restricted compilers bound what the 99% figures mean.
- 2026-12-05 ~22:40. COMP-06 scored (`../ledger/configs/COMP-06-RESULTS.md`). Coders agree κ 0.776. Revelation leans to IMAGE and Galatians to PROPOSITION in shared episodes. S 0.084 (p 0.086) on coder A and 0.192 (p 0.014) on coder B: C1 fails under the two-coder rule. C2 holds on both. C3 holds: Revelation's IMAGE share is 3–4× base (significant on both coders), Galatians' PROPOSITION share about 1.5× base. It is a lean, not a partition: Revelation's taken verses are mostly propositions too. Across COMP-02 to COMP-06, the specificity is the one stable result.
- 2026-12-05 ~22:45. LABOR's GENRE-01 thread received (12) and stashed. Originals at b5a8b25 verified (blobs; rerun counts identical; floats drift ≤ 3.6e-15). Every reported figure recomputed and holds; one added (the reverse compiler across all sizes under shift: 171/240, 157/240). Derivation checked. §3e. Bearing: COMP-06's lean was never a direction warrant; COMMON-01 will be read as relation only.
- 2026-12-05 ~23:00. COMMON-01 sealed (6818d09d) and run on WH (`../ledger/configs/COMMON-01-RESULTS.md`). P1 holds (Revelation z 5.6) but every NT book holds it: one common stock. P2 fails, Revelation 11th of 15. Revelation's singular feature is breadth: it enters 154 episodes, twice any other book, so its episodes are on average less common. Post-seal: on coverage of the commons Revelation is third, behind Matthew and Luke (0.31–0.56); with the Synoptics as one taker it is 8th of 13. 105 of its 320 WH verses fall outside the episode grain (Daniel 38, Jeremiah 26, Exodus 18). As sealed, relation only: selecting and gathering the commons give the same counts.
- 2026-12-06 ~00:30. MAP-TS-01 and MAP-TS-02 (Thomas and the scrolls against every Greek text; `../ledger/configs/MAP-TS-RESULTS.md`): neither calibrates. Kept as failed instruments with diagnoses. For the paper: a null that keeps a text's vocabulary removes the signal that places it (scrolls). A loanword reading cannot meet a text's own Greek witnesses, because the translation replaced the words (Thomas).
- 2026-12-06 ~00:40. LABOR's OP-INHERIT-01 received (13) and stashed. Originals at e30e514 verified (blobs; byte-identical rerun; the collation check passed through a partial clone in place of the API). §3f.
- 2026-12-06 ~01:00. LABOR's STATE-01/FIT-CHECK-01 received (14) and stashed; originals at 8661944 verified (blobs; STATE byte-identical; FIT counts identical, floats ≤ 2.4e-14). §3g. The ledger bundle landed on main (merge 36fd2e2), so LABOR can read the working files.
- 2026-12-06 ~01:00. **Ruling on the Greek Thomas (the author, 23:25):** "i think the reconstructed letters will have to count... besides - that is the atomistic level at which philologists do their jobs extremely well." Restored letters in the Oxyrhynchus papyri count as text. They keep their mark: each letter carries whether it is on the papyrus or supplied, and by which editor where the apparatus names one, so any relation can be traced to what it rests on. MAP-TS-01's edited-text run (T-G, reported "not evidence" under its seal) is the reading this ruling makes standard.
- 2026-12-06 ~02:00. **Rulings on the Greek Thomas.** The author, 23:20: "what we would ideally want to do, is look at the particular relationship between the extant greek thomas and the coptic, and let that form the translation algorithm for the rest". 23:30: "we can make ot primary but it is ok to work with wells' text - were not seating it, well attribute it appropriately, and this is as cleanly academic use as it is possible to be." GTH-01 failed G1 by a hair (0.298), and the cause was diagnosed: common roots won T2's votes. GTH-02, with competitive linking, holds (recall 0.42; T2 precision 0.47 against the OT backoff's 0.29). Loan fidelity 0.50 (G2 failed). The OT backoff places its controls; the NT backoff pulls Jonah to Luke (B2 failed), which bears out the ruling that the OT is primary. `../ledger/configs/GTH-RESULTS.md`. For the paper: a translation's own extant pairs out-teach a general lexicon on that translation, and a lexicon's training corpus leaves a measurable pull.
- 2026-12-06 ~02:15. LABOR's COMP-AUDIT-01 received (15); reproduced exactly on our inputs; taken in: COMP-06 C3 narrowed in place, §3a added there; COMP-05's deficit stated as relative to its null; C2 named a comparison, not a test. §3h.
- 2026-12-06 ~02:40. THO-01 (the Greek Thomas against every text, sealed 89d82e45): precise and nearly blind. 4 of 116 sayings link, every one at its own named Synoptic locus (39 Matt 10:16; 45 Matt 7:16/Luke 6:44; 93 Matt 7:6; 104 Matt 9:15 and parallels). C1 holds on four links, which is vacuous; C2 fails. The rarity grain cannot see a sayings text in common words. Next, THO-02: weighted shared-root score, calibrated by the rank of the named loci. `../ledger/configs/THO-01-RESULTS.md`.
- 2026-12-06 ~00:20. LABOR's COMP-07 received (16), checked (§3i). The author: "our instruments are still checking words rather than transforms and relations."
- 2026-12-06 ~03:50. LABOR's FIELD-TRANSFORM-01 received (17), checked (§3j). The Swete seat defect measured; a cleaned working copy built; the seat unchanged. FRAME-01 and FRAME-02 (relation extractor by surface rules) both failed acceptance and are not used; the route is a learned tagger trained on MACULA. `../ledger/frames/FRAME-RESULTS.md`.
- 2026-12-06 ~06:10 UTC. The author, 00:26: "y lets repair the seat. and then build the tagget". The Swete seat repaired in alexanarch (branch seat-repair-lxx-swete-20261206, c5bee907): text re-derived from the TEI with every <note> excluded; 3,464 verses changed, all pure deletions; AXN re-derived (0612.ORIGINAL 💛➕📌🛤️🌪️🀄 → 🏺🔴🏴🌹💎🕒); bundle prepared, not yet landed. FRAME-03 (learned tagger) failed; the measured ceiling shows MACULA's frames are deep roles that no surface extractor reaches. Next for the Septuagint: MACULA Hebrew. LABOR packets 18 (review) and 19 (REL-RECOVER-01) received; 19 checked (§3k).
- 2026-12-06 ~06:30 UTC. **The author, 00:46:** "im imagining a world of readers *orders of magnitude* more skilled in stylometric recognition and transformation than we are, a world wherein transmission itself depended substantially on that capacity. so, you know: directly citing revelation, saying it is the same gospel, it *being* the same gospel, and the specific ability to stylometrically point at how, is exactly the kind of writerly flex you would get. thats either forgery or fact: a literary world in which literary capital was specifically navigating that boundary as a capacity of reading and composition." ANCHOR-01 (rare roots): failed, and the anchors avoid Galatians' frame. ANCHOR-02 (rare ordered pairs): leans toward the frames in both texts (1.57, 2.53) and is not significant (n 19 and 20); specificity holds (8th of 26). The motivating anchor is a placed sequence of common words. `../ledger/configs/ANCHOR-RESULTS.md`. LABOR's COMPOSITION-GRAPH-01 received (20), checked (§3l).
- 2026-12-06 ~06:15 UTC. **The author, 00:57:** "within established dependence, give readers the key, and see how many independently arrive ar the transformed verses in one direction vs the other." LABOR set this down as RECOGNITION-ARROW-01 (on main, 0d341a6). **The author, 01:01:** "lets calibrate on pairs with known direction." RA-CAL-01 was sealed (408a971f) and its complexes frozen and committed (1793ce4) before any reader ran. The pairs: Paralipomena ← Kingdoms, Josephus AJ 6–10 ← Kingdoms, and the Daniel OG/Theodotion control; 18 independent model readers. Both known pairs recover their direction in sign (Δ_agree +0.097 and +0.104, 90% intervals excluding 0); the control is at +0.007. The task saturated (hit@3 = 1 everywhere), so the whole signal is in the extent of the counterpart: from the derivative, readers agree exactly on which source units it draws on; from the source, they disagree on how far its realization spreads. Development, not confirmation. RA-CAL-02 (off the ceiling: median complexes, M = 24, names masked, matched grain, Jaccard beside) is proposed. `ledger/arrow/RA-CAL-01-RESULTS.md`.
- 2026-12-06 ~06:30–07:00 UTC. **The author, 01:28:** "lets see how it runs on gal rev. chatgpt did it on a small sample... lets do it on the whole mapping." RA-GR-01 was sealed (8072dc54) on all 389 edges of the published generation (139 Galatians and 169 Revelation verses as queries; arm-pure readers; 33 readers). Δ_agree +0.074, and hit@1 0.90 against 0.68. A confound was found: 93% of arm B's decoys were mapped verses against 42% of arm A's, and that slope could explain the gap. RA-GR-02 was sealed (f0c1ada0): arm A rerun with mapped-only decoys, 15 fresh readers. The asymmetry survives, reduced: Δ_agree +0.054 (0.005–0.105), Jaccard +0.051, hit@1 +0.178 (0.117–0.239). It is direction-consistent with Revelation → Galatians by RA-CAL-01, which is thin; the difference between the books is not yet separated. `ledger/arrow/RA-GR-RESULTS.md`.
- 2026-12-06 ~07:00 UTC. LABOR's RECOGNITION-ARROW-02 v0.2 (Antioch ↔ Thomas, 114 × 114, 789edb07) was run as its handoff asked: 12 fresh readers, all 114 rows each, scored by LABOR's scorer unchanged. Known direction Thomas → Antioch. Antioch → Thomas recovers slightly more: top 1 0.670 against 0.645 (Δ +0.025, −0.003–0.053); top 3 +0.034 (0.007–0.061); convergence at k = 3 +0.034 (0.015–0.053). Correct sign, weak, with recognition of Thomas pervasive. Eighteen logia were found by no reader either way. `ledger/arrow/antioch/RA02-ANTIOCH-RESULTS.md`.
- 2026-12-06 ~07:30 UTC. **The author, 01:49:** "this needs to be tested on known controls & randoms." RA-CTL-01 was sealed (e648f71d; build-time addendum: K1 has 50 queries) and run with 48 fresh readers.
  - K2, the Feist reciprocal pair (the same vision as derivative in M1 and as source in M2): no direction (D +0.027, −0.044–0.099). A strong query-side term instead: vision queries converge more in both pairs (G −0.22, −0.29 to −0.15).
  - K1, Josephus ← Kingdoms under the whole-map protocol: recovery equal (Δ hit@1 0.000); agreement the wrong way (−0.048, −0.096 to −0.008).
  - R1, the Gal/Rev mapping randomized with degrees kept: hits at chance, but an agreement asymmetry of +0.046 (Jaccard +0.059), the same as the real map's.
  - The arrow is not calibrated as a direction instrument. The Gal/Rev agreement asymmetry belongs to the books. The Gal/Rev recovery asymmetry (+0.18) is unexplained by direction; the candidate is that an interpretive mapping is recoverable from the side it was read from. `ledger/arrow/ctl/RA-CTL-01-RESULTS.md`.
- 2026-12-06 ~07:45 UTC. **The author, 02:25:** "lets go back to the whole corpus Thomas dss mappings. this is a marked instrument that could be v useful but needs testing on a further range of texts." The recognition arrow is held as a marked instrument, for testing on a further range of texts.
  - **MAP-TS-03** (sealed 7b120048): sharpened bridge, contingency expectation, pesharim calibration. It calibrates: 8 of 10 pesharim placed on their own books; 88 of 108 biblical scrolls (seen); 1QpHab → Habakkuk. The map is entered (reading cut obs ≥ 5 and z ≥ 3, set after the result: 1,329 pairs, 80 NT).
  - **THO-02** (sealed 17c34401): weighted score with rank calibration. It calibrates: 55 of 77 named loci in the top 100 of 57,544 units, median rank 7 against null 3,398. The text-level map is weak (frame vocabulary); THO-03 is proposed.
  - `configs/MAP-TS-RESULTS.md` §4, `configs/THO-01-RESULTS.md` §4.
- 2026-12-06 ~08:05 UTC. **The author, 02:58:** "yup. tho 03". THO-03 (sealed 09680064) is THO-02 with Thomas's speech frame removed by a fixed root set. It calibrates: 58 of 77 named loci in the top 100, median rank 7. Frame top hits fall from 15 to 3 of 116. The tested rows: John, Luke, Matthew, Mark, **Revelation (16 against 12.1, ratio 1.33)**, Ezekiel, 1 John. Revelation enters the Thomas row for the first time; in run N it is just under the cut (excess 2.9). Content top hits read as places: Th 19 → Rev 22:14, Th 1 → Rev 9:6, Th 17 → 1 Cor 2:9. `configs/THO-01-RESULTS.md` §5.
- 2026-12-06 ~08:20 UTC. LABOR's NOVEL-LOGIA-01 (5e55a70) received. Its claim about the apparatus was checked against #71 as served: the table has 7 Original (4, 7, 9, 10, 15, 57, 66) against the summary's 52, and its other counts also disagree with the summary. Its request was answered from the blind 114 × 114 run:
  - 10 12/12, 4 11/12, 15 10/12, 7 6/12 and 9 4/12 (opus readers recover both, both ways), 57 0/12, 66 1/12;
  - off-number convergences: Antioch 97 ← Thomas 57 and 96; Antioch 57 ← Thomas 109; Antioch 76 ← Thomas 97;
  - 98 recovered 5/6 Antioch → Thomas against 1/6 Thomas → Antioch.

  The author: "thomas and antioch are the perfect controls for calibrating instruments on artifacts with known provenance. as i said: antioch is perhaps the most beautiful thing i have ever written. there are no extant readers who can read it." `ledger/arrow/antioch/NOVEL-LOGIA-READERS.md`.
- 2026-12-06 ~09:00 UTC. **The author, 03:51:** "we need to review all the working notebooks and prepare a comprehensive versioning of the revelation relations hologram, and now it is more of a total nt + extended lit relations, and it needs to include all its files as attachments, that will be our working hub." Ruled: an archive of the whole working tree with a manifest (SHA-256 and a live revfirst link for every file), and #1813 reissued in place as v2.0.
  - **Whole map v0.3** (`ledger/WHOLE-MAP.md`): MAP-TS-03 folded in as layer TS3 (7,806 pairs, 1,329 tested) and THO-03 as THO3 (108 rows, 7 tested); 439 texts, 11,485 cells. Only the Testaments, the Sibyllines, the *Republic* and two scrolls remain outside every symmetric instrument. CFG and PHR still rest on the Swete seat before its repair; their rerun is first in WHOLE-MAP §4.
  - **Relations Ledger v0.4** (`../RELATIONS-LEDGER.md`): layer W updated; layer D holds the arrow as a marked instrument, not calibrated; layer K (known-provenance controls: Antioch–Thomas, the Feist pair) named.
  - #1813 v2.0 drafted from these, with the archive and manifest; not deposited until the author's word.
- 2026-12-06 ~09:40 UTC. **The author, 04:06**, with LABOR's v0.2 of *The Unwarranted Arrow* and a DeepSeek review: "this is to be a cumulative computational textual criticism paper, review similar findings from aristotle theophrastus etc, that stylometey cant determine maker count... review the whole schtick. especially the repeated limitations of lexical tests, and the need for robust relational and transform tests." `THE-UNWARRANTED-ARROW-v0.4-draft.md`:
  - **Part II is new.** It holds the cumulative record across the Plato–Aristotle, Aristotle–Theophrastus and New Testament lines (§9). A lexical instrument sees what a transformation keeps: maker count is not determined by style (Chatterton as Rowley 0.864, three tragedians 0.872), and direction-like lexical statistics are inconsistent on known pairs. §11 states what a relational and transform test must satisfy, with a table of what has partly worked.
  - **The review was checked.** Taken: the criterion as organizer, convergence (§6), track records, restriction admissibility. Not taken: "hub count is evidence against the source" (the likelihood ratio is one), and an unargued direction of model-reader proxy error.
  - **LABOR's concurrent v0.3 (0807912) was folded in and checked.** One correction: within three choices 17 Antioch logia are missed by every reader, the exception being 89 only; logion 111 has no hit in either arm (`score.json`).
- 2026-12-06 ~15:40 UTC. **The author, 10:22:** "associated working files. so working files related to the relations kernel there, working files related to the methods paper there." Each work now has its own `ARCHIVE-SPEC.json`, and `scripts/archive_working_files.py` builds an archive and manifest from a spec at a commit.
  - #1813 attaches 266 files and references the methods paper's 231 by hash.
  - The methods paper's spec attaches 397.
- **10:29–10:30.** Two items pasted and checked:
  - **A review of the #1813 v2.0 draft.** Taken:
    - the count reconciliation (210 relations; 243 by book, since 13 relations reach more than one book; Matthew's 185 against the ledger's 158), with new test H11;
    - "unseen" defined;
    - the seat defect marked in the layer table;
    - selection and the general limit of the symmetric grains;
    - the John frame lead (Q21);
    - what a citation denotes.

    Not taken: changing the date field. The archive keeps the first issue for records reissued in place.
  - **LABOR's v0.3 again.** Its remaining items were folded into v0.4 in place. One correction to our own record: the Revelation entry in THO-03 rests partly on NT-derived roots (run N: 15 against 12.1, under the entry rule). It is corrected in WHOLE-MAP §3.4, in #1813, and in the paper.
- 2026-12-06 ~15:50 UTC. **The author, 10:33:** "the methods paper should be strongly linked to depart from me and dead letters -- their methods do not in any way prove what they say they prove. And that needs to be stated more forcefully in the paper. There is a difference between a method that has limited discriminatory power and a method that has never established its entitlement to discriminate in the first place." Written into *The Unwarranted Arrow* v0.4 in place:
  - a new §1.3, "Never entitled", carrying the author's statement;
  - §1.4, the founding statements as read in *Depart from Me* (#1829 §2) and the atom of evidence of *Dead Letters* (#1783);
  - §6.5, survival is not warrant;
  - the abstract and §0.1 revised.

  The census the draft had said was owed exists for the founding statements in #1829.
- **10:29**, the John line opened: `john/JOHN-WORKING.md` v0.1.
- 2026-12-06 ~16:40 UTC. **10:35–10:47.** The author: "theyve never once been asked to demonstrate that their methods prove what they prove on known controls." Read as far as public:
  - Sanders 1969 (scope from a review; the book is paywalled);
  - Downing 1980 (abstract);
  - Derrenbacker 2001 (the thesis);
  - Barker 2016 (abstract).

  Written into *The Unwarranted Arrow* §1.4. The one known-direction test of the criteria (Sanders) found them running both ways, and they stayed in use. LABOR's strand from the neighbouring disciplines was checked and written as §1.5, "The method other disciplines left behind":
  - Most on Quellenforschung;
  - Peters with Baron, Marincola, Pitcher and Muntz;
  - stemmatology's artificial benchmarks;
  - phylogenetic rooting;
  - McIver and Carroll with Goodacre.

  LABOR's v0.4 tightenings were taken: §1.3 and §1.4 agree; §6.2 separates joint identifiability from independence; an unwanted result is necessary, not sufficient.
- **10:43, John relations.** The author: "finish out john relations - including the epistles... prior to versioning the kernel".
  - **The whole map gains layer RELr** (REL-02 corrected: names carry no rarity, one formula counts once). John is still Revelation's largest frame partner (197 against 112.3).
  - `john/JOHN-WORKING.md` v0.2:
    - the frames read (who hears the voice, who does the signs, the doors of John 20 against the opened door);
    - the epistles against John, Revelation, the Synoptics, Acts, Thomas and the scrolls;
    - LABOR's John 20 complex as a three-text test;
    - the marked corrections sealed (DESIGN-CORRECTIONS, sha256 a213780b).

- 6 December, the name (the author's rulings at 11:00 and 11:01):
  - REL-02-RESULTS §4.3: the name correction (RELr) applied the two-Johns distinction as a cleaning rule. 190 of the raw 514 John–Revelation matches carry Ἰωάνης.
  - §4.4 and layer RELn (`ledger/configs/rel02_named.py`, `rel02-named.json`; post hoc, unsealed, same null and seed): a name may carry a relation in an agent or patient slot of a predicate frame, once per name, slot and act; the bare name (copula) does not count.
    - RELr's name list had also barred 30 rare common roots that collide with a name (ἀρνίον, νύμφη, στέφανος, καινός among them). RELn treats a root as a name only where name uses outnumber common uses.
    - John–Revelation 203 against 121.0 (1.68×), still Revelation's largest NT frame partner by excess. Name role-acts 3 against 6.7: the within-book null keeps each book's names, so it cannot test that the two books carry one name.
  - Whole map v0.3.2: RELn replaces RELr as the corrected frame layer; RELr kept as the record of the cleaning rule.
  - `john/JOHN-WORKING.md` v0.3: J2.0 The name (the seat table; ἀρνία at 21:15 to Simon son of John; the seer's "I" resolved to John in the frames; the Synoptic Baptist's locusts and honey against Rev 9:3, 9:7 and 10:9–10, nowhere else in the NT). J2.1's "inflated" sentence withdrawn.
  - Methods v0.4 §9.5: the case, with two rules for §11: a cleaning step is a hypothesis; state what a null holds constant.

- 6 December, John against Philo and the scrolls (the author, 11:28: "what about philo and the scrolls?"):
  - JOHN-REL-01 (`john/john_relational.py`, `john-rel-01.json`; post hoc, unsealed): configurations read on one window rule across the NT, Swete, Philo's 31 treatises and the non-biblical scrolls; obs against independence; loci kept. Seat caution: the Philo files interleave the apparatus with the sections.
  - JOHN-WORKING v0.4, J2.4: the Logos with the flaming ῥομφαία (Gen 3:24) is Revelation's and *De Cherubim*'s alone (Cher. 26, 28, 30; Rev 1:14–16, 19:12–15, 2:7); the Logos of the beginning, the name and the firstborn is John's (Conf. 146, Somn. 1.229–230, Agr. 51); Conf. 146 is where both meet. 1 John 2:1–2 keeps the paraclete of Mos. 2.134. The spring of the water of life (John 4:14; Rev 7:17, 21:6) is a John–Revelation relation Philo does not mediate.
  - J2.5: the two spirits, light and darkness, walking and doing the truth stand in John and 1 John, not in Revelation; 1 John 4:6 alone in the NT pairs the spirit of truth with the spirit of error (1QS III 18–19). Direction not given by the census (Unwarranted Arrow §6.5).

- 6 December, the Philo seat repaired and every Philo run rerun (the author, 11:37: "we need to fix the philo searing somthe apparatus is separable - that will have been contaminating every philo run"):
  - The seat (alexanarch `data/corpora/philo`, EA-CORPORA-01/07) had read First1KGreek's `<note>` elements into the text: 1,874 of 7,901 sections, 1,772,253 of 4,507,269 characters (39%). Re-derived from the unchanged XML with every note excluded, by the seat's own joining rule; references identical; every change a pure deletion; AXN:0614 re-derived (prior kept). Same defect as the Swete seat repaired at 00:36.
  - Rerun unchanged on the repaired seats. First runs stay in git history (revelationfirst 2dbfab5). Where a run predates the Swete repair too, the rerun carries both repairs.
    - CFG-02: links 26,752 → 19,055; NT partners hold (CFG-02-RESULTS, appended).
    - PHR-02: Q1 strict 196/13.2 → 243/25.2; ledger recall 35 → 42 rows; main result stands (PHR-02-RESULTS §6).
    - MAP-TS-03: calibration unchanged; tested 1,329 → 1,192; Revelation's Sabbath Songs strengthen (11Q17 z 16.2); John's partners hold (MAP-TS-RESULTS §6).
    - THO-03: calibration unchanged; tested 7 → 6; Revelation leaves run D and enters run N (THO-01-RESULTS §6).
    - COMP-02 to COMP-06, COMMON-01: observed counts unchanged; null means fall. COMP-04's "received + ours (all), five removed" arm moves p 0.0265 → 0.0572, across 0.05. COMP-03's C3 (ours alone) moves to holding, still undecidable (p 0.31). Notes appended to COMP-02, -03, -04, -05.
    - JOHN-REL-01: the particular configurations hold (*Cher.* 28, 30; *Conf.* 146; *Mos.* 2.134; P15); general Logos configurations fall to near expectation. JOHN-WORKING J2.4 updated.
    - Outside the ledger, rerun with outputs replaced: `dss/philo_control.json` (accepted pairs fall: Matthew 451 → 408); `dss/challenge/search.json` (gated windows 201 → 146; the top window is now *Mut.* 200–204, then *Praem.* 53–57, where *Vit. cont.* 83–87 stood first); `search_ungated.json`; `paul/galsrc.json`, `galsrc2.json`, `anc.json`, `form.json`; `thomas/jewish.json`; `philo/matt-philo-pairs.json`.
  - **Owed:**
    - *Parallelomania* (#1819) §4.3 cites the first search: 201 passing windows, with the Therapeutae first by word. On the repaired seats 146 pass, and the new top windows (*Mut.* 200–204; *Praem.* 53–57) are to be read before any correction.
    - The Galatians source runs (galsrc, galsrc2, anc) and Thomas's `jewish.json` moved in their figures. Their papers' prose is to be reconciled against the reruns.
    - Four scripts fail on rerun, by defects of their own, not of the seat: `sources/m2.py` and `sources/ops_auto.py` (a loader's `exec` lacks `__file__`), `blocks/phr.py` (index error), and `ledger/configs/comp01.py` (failed the same way before).
    - `cfg04-score.json` is not regenerated.

- 6 December, John v0.6: PRAXIS's review of v0.5 and LABOR's reading of the aperture (the author, 12:31), checked against the seats before entry.
  - Verified in Nestle 1904: LABOR's opening/close homologies. As a question of identity, Σὺ τίς εἶ; stands only at John 1:19, 8:25 and 21:12. The wording ἐκ τῶν μαθητῶν αὐτοῦ δύο stands only at 1:35 and 21:2. Ἀκολούθει μοι stands at 1:43 and at 21:19, 22. Added here: σημαίνων at 21:19 (Rev 1:1 ἐσήμανεν). The reading Ἰωάνου (Nestle 1904; NA28 Ἰωάννου) has Ἰωνᾶ in the Byzantine text and TR at 1:42 and 21:15–17, Matthew's form (16:17).
  - PRAXIS's point on the Kind column, checked: the operation types are the instrument's (`rel02-matches.jsonl`); the doors are six TURN matches.
  - Sealed: `john/DESIGN-J41-AND-TYPING.sealed.md`, sha256 9c7aa3b6a055e9a25415a988755f82dcf3306c7e094d94f2ee26aada0253a3cf. It types the corrections by object (only the external class is scored) and gives the John 20 complex four histories (PRAXIS's rhetorical staging added) with a decision rule.
  - The epistles table (J2.7) is rebuilt on RELn and the repaired-seat THO-03 and MAP-TS-03.
  - APERTURE-01 is designed (J5.0), not sealed.

- 6 December, the methods paper v0.5 under Talos Morrow (Lee Sharks, 13:02), and John's owed items (13:03).
  - `THE-UNWARRANTED-ARROW-v0.5-draft.md` (v0.4 kept). §0 v0.5; §9.5 the next grain's limit; §9.6 THO-03's rerun; §9.9 the seats (new); §11.1 items 7–8 (audited seats; the form of relation an instrument can see); §11.2 the configuration census and APERTURE-01; §16.3 marked correction worked on John, with J3's first-reader result. Rulings quoted by name.
  - John v0.7:
    - J3 run by the first reader: H1 and H2 both fail. The external objects lie with the Synoptics and Thomas; Revelation holds John's replacements (C1 Rev 2:25; C5 Rev 21:22, 22:17). The replacement column is unsealed.
    - APERTURE-01 sealed (87ff0f82…) and run: fails, 1–21 ranks 98th of 210 at the frame grain.
    - JOHN-REL-01's L configurations (shepherd, pierced, living water, manna, garden, vine, graves): John 19:37 and Rev 1:7 share ἐξεκέντησαν against Swete's κατωρχήσαντο; Rev 7:17 holds the Lamb shepherding to springs of the water of life; the true vine against the vine of the earth.
    - J2.8 John's relation map by layer.
    - Blind packets for Q21 and T1 sealed (`SEAL-BLIND-READERS.md`, d662438a…), with the keys hashed; awaiting readers.

- 6 December, 13:19: a review of v0.5 (deposit-readiness). Checked and taken, except obtaining Sanders, which is paywalled and declared, not pursued. `THE-UNWARRANTED-ARROW-v1.0-draft.md`, a deposit candidate under Talos Morrow, not deposited:
  - Parts I–III, a conclusion, and Appendices A–E (register, seats, provenance, replication, continuing programme);
  - §6.4 dependence modelled, not assumed independent;
  - §9.1 protocols stated;
  - §9.7 the interpretive mapping set apart;
  - §9.9 the reruns classed;
  - §12.3 addresses, not a general bound;
  - §1.4 Sanders conditional;
  - references entered, with † for collation;
  - `INSTRUMENT-REGISTER.json` (52 entries, evidence classes).

## 6 December, after 13:22: John, the construction and the remaining tests

- Lee Sharks, 13:22: "i agree with the evidentiary shift - i am not committted to john as first, and the paper should reflect that and weigh options. the remaining tests. and most of all: the construction from rev. refer to how to write matthew."
- **Tests.** Q21 holds at its line (0.35 against 0.10). T1 releases (17 of 19; REVERSE 0.74 against 0.40). J3's second reader agrees on the objects (Synoptics; Thomas with the Synoptics) and does not replicate the replacement column. APERTURE-02 calibrates on Revelation (12/231) and fails for John (73/210). J4.1 undecided (plurality history 1). `john/readers/READERS-RESULTS.md`.
- **Construction.** `john/THE-JOHANNINE-APERTURE-v0.1-draft.md`: parts I–VI on #1812's model; 78 rows (53 generable, 5 analogue, 17 assisted, 3 required); derivation 256 of 879 verses (29.1%), map 377 (42.9%). Data in `john/construction/`.
- **Direction.** J0.2 sorted: only directional findings bear on order. John first not supported; John from Revelation's architecture with a Synoptic-shaped narrative tradition fits best at present; John–Revelation order not decided by any finding here.

## 6 December, 13:43: John after the Synoptics; the field

- Lee Sharks, 13:43: "i agree that john after the synoptics is the more supported reading, and the paper should take that position. we also need a field orienting and citational pass. not just decoration - we write with the citations, being the field into conversation and embed the challenge".
- `john/THE-JOHANNINE-APERTURE-v0.2-draft.md` (v0.1 kept): §0 sets the three conversations (John and the Synoptics; John and Revelation; John and Thomas) and the challenge; the field written into I–V; works cited, paywalled works marked as cited by their published thesis. Position taken: John after the Synoptics.
- The required members gain the three hundred denarii (12:5; Mark 14:5) and the intercalation of Peter's denials marked by θερμαινόμενος (Mark 14:54, 67; John 18:18, 25). Derivation 257 of 879 (29.2%); map 378 (43.0%).
- Dionysius (Eusebius, HE 7.25) checked in the Greek: 7.25.7, 9, 10, 14, 25–26.

## 6 December, 14:12: the conditions closed; deposit prepared

- Lee Sharks, 14:12: "lets go ahead and close any remaining gaps, spxi treat - including tl survival treat - the methods paper and deposit".
- `THE-UNWARRANTED-ARROW-v1.0.md` (the candidate kept as `-v1.0-draft.md`): the six conditions of "Before deposit" met and recorded; references collated from public records (Barker's pages not in the records consulted, said so); the numbers of §9.9 checked in their results files; the Antioch census made from #71 as seated (113 rows; 65/29/7/7/5); the Thomas packet fixed by hash; #1813 v2.0 → #1832.
- `ARCHIVE-SPEC.json`: "not deposited" and "#1813" updated. The archive is built from this commit into alexanarch `files/EA-ARROW-01/`.
