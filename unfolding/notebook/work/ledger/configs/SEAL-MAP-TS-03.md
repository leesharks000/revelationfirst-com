# SEAL MAP-TS-03 — the scrolls against every Greek text, third instrument
2026-12-06, sealed before the run. The author, 02:25: "lets go back to the whole corpus Thomas dss mappings." This implements route 1 of MAP-TS-RESULTS §3.

## What changes from MAP-TS-02 (all three, together; nothing else)
1. **Bridge sharpened.** Each Greek feature reaches only its top Hebrew lexeme in `dss/bridge.json`, and only if that lexeme's Dice score is at least 0.20. MAP-TS-02 reached up to four lexemes each.
2. **Expectation.** The contingency expectation on the raw counts replaces the redeal null: E[b,s] = R[b]·C[s]/T, computed over the matrix being ranked (Septuagint books only for calibration; every Greek book for the map). The score is the Pearson residual (O − E)/√E, with E > 0. This compares a pair with each text's general rate instead of subtracting the scroll's own vocabulary.
3. **A fresh calibration on targets never examined:** the continuous pesharim, against the book each comments on. The ten with at least 20 windows are used: 4Q169 → Nahum; 4Q171 → Psalms; 4Q161, 4Q162, 4Q163, 4Q165 → Isaiah; 4Q166, 4Q167 → Hosea; 1Q14 → Micah; 1Q16 → Psalms. 1QpHab (already seen in S3) is reported but not counted.

## Kept from MAP-TS-02
- The windows: up to 4 consecutive lines of one fragment. The lexeme filter: df ≤ 1.5% of windows, length ≥ 2. The Greek units: NT, Swete Septuagint (the repaired seat, AXN 0612 🏺🔴🏴🌹💎🕒), Philo, Josephus.
- **Primary statistic:** A, the number of (Greek unit, window) pairs sharing at least 3 lexemes. It is fixed now, not chosen on data, because the sharper bridge lowers overlaps. B (units at ≥ 4) and C (best window) are reported only.

## Tests
- **P1 (calibration).** A pesher is placed if its own book is first among the Septuagint books by Pearson residual on A. The instrument calibrates if at least 7 of the 10 are placed. Chance is about 2% each (some 50 books).
- **P2 (reported, seen before).** The 108 biblical scrolls under the same statistic, their own book first; and 1QpHab against Habakkuk.
- **P3.** Only if P1 holds do the non-biblical scrolls against every Greek book (NT, LXX, Philo, Josephus), by Pearson residual on A, enter the whole map as tested relations. Otherwise the layer is marked uncalibrated, as before.
