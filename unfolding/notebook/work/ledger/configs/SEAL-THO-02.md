# SEAL THO-02 — the Greek Thomas against every text, by weight and rank
2026-12-06, sealed before the run. The author, 02:25: "lets go back to the whole corpus Thomas dss mappings." This implements THO-01-RESULTS §3. THO-01 was precise but nearly blind, because Thomas speaks in common words and a rarity cutoff left 2.4 roots per saying.

## Units (as THO-01)
- **Thomas:** 116 units from `gth02-thomas-greek.json`.
  - Run D: all tiers, plus the papyrus roots, with restored letters counting.
  - Run N: without T4-NT.
- **The Greek side:** CFG-02's 57,544 units (`cfg_multi.books`): NT and Septuagint verses (the repaired seat), and Philo and Josephus sections.

## Score (no cutoff)
- **Weight:** every root gets w(r) = ln(N/df(r)) over CFG-02's units. Roots absent from the Greek side are ignored.
- **Score of saying s against unit k:** Σ w(r) over the roots they share, divided by √(Σ w(r) over all of k's roots). The division keeps long Philo and Josephus sections from winning by length.

## Calibration (as THO-01, by rank)
- The 77 held S sayings name their Synoptic loci (`thomas/composition.json`), ±1 verse.
- For each S saying, the best rank of any of its loci among all 57,544 units, rank 1 being the highest score.
- **Null:** the roots of all Thomas units are pooled and redealt to units of the same sizes (200 realizations, seed 20261205). Each redealt unit keeps its saying's named loci.

**R1 (holds if both):**
- (a) the share of S sayings whose named locus ranks in the top 100 (0.17% of units) is at least 3 times its null share, with one-sided p ≤ 0.05;
- (b) the median best rank is lower than the null's, with one-sided p ≤ 0.05.

Run D decides; run N is reported beside it.

## The map (only if R1 holds; otherwise places to read)
- For each saying, its top 10 units.
- For each Greek text, obs = the number of sayings with at least one unit of that text in their top 10. exp = its mean under the same redeal null. Texts are ranked by excess and also given as obs/exp.
- The whole map's Thomas rows enter as tested relations at excess ≥ 3 and obs ≥ 3.

## Reported
- R1 for both runs, and per saying the rank of its own named locus.
- Each saying's top 5 units, as places to read.
