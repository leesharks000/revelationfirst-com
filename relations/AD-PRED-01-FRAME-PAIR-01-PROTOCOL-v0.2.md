# AD-PRED-01 / FRAME-PAIR-01 — preparation seal v0.2

9 December 2026 · Lee Sharks research programme; implementation by LABOR.

This adds a hashed input/packet and scoring-contract seal to v0.1. It is not a result, an independent reader return, or a historical priority finding. The original v0.1 design and all earlier forecasts remain unchanged. The administrator has seen the exploratory material and the Mark/Luke versus Matthew/John suggestion; no unexposed-admin claim is made.

## Files and stages

Start with [seal.json](architecture-tests/v0.2/seal.json). It records SHA-256 for each contract, reader packet, empty return template, shared text file and administration key, plus the builder/scorer/checker. Corpus provenance, editions, license and exact source hashes are in the administration key. All 28 inputs match the pinned text catalog: 27 Nestle 1904 NT books and one Coptic Thomas seat.

1. **Completed:** freeze source bytes, the candidate universe, exact scoring contract, all 56 group/Gospel cells, four reader packets, and empty templates. No affinity scores are computed by the packet builder.
2. **Next independent stage:** two family/episode coders supply a reconciled map before affinity scoring or key disclosure. The map must identify eligible evidence, exact row ranges, independent family clusters, overlapping/Synoptic links and the evidence for grouping. Its exact bytes must be hashed and registered before use. This map does not exist yet.
3. **Reader scoring:** two independent readers score under the contract. They must not receive the administrator key, forecast, exploratory readings or the other return. Identity recognition and prior exposure are recorded; the raw text is not redacted to manufacture blindness. No actual independent reader returns exist here.
4. **Analysis:** the scorer checks the packet seal, machinery hashes, family-map hash, declarations, all complete cells, exact unit ranges, nonoverlap and the lexical baseline. Missing/unknown values cannot become negative observations. Source-conditioned inference is blocked when common-source coverage is unknown or fewer than eight independent clusters are eligible.

Reader packets refer to the shared `reader-texts.json` by SHA-256; the administrator key must be excluded from delivery. All files are public, so this separation is an experimental instruction, not technical proof of compliance.

## FRAME-PAIR-01 primary population

Seven eastern **work** positions: James, 1 Peter, 2 Peter, 1 John, 2 John, 3 John, Jude. Seven western **address** groups: Corinth (1–2 Corinthians), Ephesus, Philippi, Colossae, Galatia, Thessalonica (1–2 Thessalonians), Rome. Thus sixteen epistolary texts form fourteen positions, compared with Matthew, Mark, Luke and John: twenty primary texts and 56 cells. Hebrews, Pastorals and Philemon are separate sensitivity populations; Acts and Revelation are outside this primary test. No missing author is silently supplied.

The frozen candidate universe is every native row in these full texts. Readers may identify role/sequence correspondences without shared vocabulary; a lexical shortlist is not an admissibility filter. Each complete cell permits up to three nonoverlapping evidence units, each tied to exact opaque row IDs. With fewer than three, zero filler is allowed only after explicit full-cell review. An unreviewed or ambiguous cell is never silently zero.

The authoritative scoring and thresholds are in [frame-contract.json](architecture-tests/v0.2/frame-contract.json): verbal and role/sequence channels 0–2; common-source coverage 0–2 or unknown; residue retained separately. Item affinity is `(verbal + roleSequence)/4`; the conditioned value multiplies by `(1 − commonSource/2)`. Scores are normalized by source-group and target token exposure, with equal group weight after address aggregation. Contrast is `(west − east)/(west + east)`; zero total evidence is flagged. Normalization is **within each Gospel**, never across the four contrasts in a way that would force mixed signs.

Report all six oriented two-plus-two partitions and all sixteen unrestricted assignments, including all-same; no-difference and ties remain admissible. The old Mark/Luke west suggestion is secondary and was never author-adopted. A best balanced fit does not establish balance. The frozen exploratory acceptance requires actual unrestricted two-plus-two signs, absolute contrasts at least 0.10, a unique winning balanced partition, global cluster-permutation p ≤ 0.05, four 95% cluster-bootstrap intervals excluding zero, and at least 80% stability under both family and epistolary-group deletion. The family null sign-flips whole four-Gospel vectors: enumerate through sixteen clusters; otherwise 10,000 draws, seed 20261209; `(b+1)/(N+1)`. The bootstrap has 2,000 cluster resamples with the same seed. These choices are explicit instrument settings, not an independently calibrated measure of literary dependence or historical direction.

The separate lexical baseline is full-row Greek token-set Jaccard, lowercase/diacritics/final-sigma normalized, no lemmatization or stop-word deletion, with the same group/exposure contrast. It cannot substitute for independent role/sequence coding. The evidence cap and exposure normalization still need calibration before any general confirmatory claim.

## AD-PRED-01: what is and is not sealed

The two AD reader packets support **retrospective independent re-audit** of the complete Revelation and Coptic Thomas seats: every body/vesture item, commission, withholding, act and closure, with alternative senses and absences. Five exposed anchor descriptions are registered in [ad-contract.json](architecture-tests/v0.2/ad-contract.json). The prior 22 member classifications and 115 unit verdicts are not given to readers; their existence and exposure remain declared.

Thomas 22/37/114 against Revelation 1/3/12 is already known. This packet does not turn it into a new prediction. Coptic physical row labels are not silently promoted to logion alignment. Internal closure must be checked before assigning external occupants; unsearched, absent, ambiguous, internally fulfilled, candidate occupied and independently supported loss remain different states.

The genuinely prospective AD test remains **unsealed**: it needs a target set withheld from position-generation readers, exact position/multiplicity/closure/operator and rival-model commitments before target release, and known-direction plus reverse/retrospective calibration under the same information budget. No causal or historical priority result is available from the preparation seal.

## Separate legacy FRAME extractor lineage

FRAME-01/02/03 in `unfolding/notebook/work/ledger/frames/` are relation extractors, not FRAME-PAIR-01. Their recorded precision ≥ 0.60 and recall ≥ 0.40 thresholds failed for both argument roles. They remain ineligible for use on additional corpora. No repair or fresh acceptance is claimed here. Their reported pre-execution seal chronology is retained as a source assertion; this pass does not independently authenticate it.

## Reproduction and status

Build/verify packet bytes with `python relations/api/v1/build-architecture-seal.py --source-dir <pinned-corpus-directory> [--check]`. Run synthetic mathematics and gate checks with `python relations/api/v1/check-architecture-seal.py`. No synthetic fixture is a reader return. After the packet commit, `python relations/api/v1/score-frame-pair.py --lexical-baseline` computes the separately reported baseline. Primary reader analysis requires `--returns A.json B.json --family-map map.json --baseline-file baseline.json`; incomplete or unsealed inputs are rejected.

No messages to independent readers were sent. Methods and passage evidence counts are unchanged. Preparation acceptance is distinct from independent scoring, calibration and historical inference.
