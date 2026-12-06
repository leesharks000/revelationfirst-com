# SEAL-MAP-TS-02: the scrolls against every text, with a statistic chosen out of sample

Sealed after MAP-TS-01 part S failed and was diagnosed, before any MAP-TS-02 count was taken. 5 December 2026, about 00:10 (6 December). Instrument: mapts02.py. Not committed.

## 1. Why a second run

MAP-TS-01 part S failed all three calibrations (S1 11/108; S2 Baruch first; S3 Proverbs first). The diagnosis, run after the result on the calibration matrix (`mapts01-S1diag.json`):
- **The own book is right.** For each of the twelve largest biblical scrolls, its own Septuagint book is its top partner by raw count.
- **The null is not.** The expectation is nearly equal to the count (1QIsaᵃ–Isaiah 605 against 568).
- **Why.** The statistic, "units of X linked to at least one window of Y", saturates. A scroll carrying a book carries its vocabulary throughout, so windows rebuilt from random lines of the same scroll still link most of the book's units somewhere.

The bridge, the units, the rare-lexeme rule and the null are kept. Only the statistic changes, and it is chosen out of sample.

## 2. Unchanged from SEAL-MAP-TS-01

§2.1 space, §2.2 units, §2.3 rare lexeme, §2.5 null (each scroll's windows rebuilt from four random lines of the same scroll; 5 realizations; seed 20261205), §2.6 calibration population (108 scrolls, as computed in MAP-TS-01).

## 3. Candidate statistics, for a pair (Greek text X, scroll Y)

- **A. Linked pairs.** The number of (unit of X, window of Y) pairs sharing at least 3 rare lexemes.
- **B. Strict units.** The number of units of X linked to at least one window of Y at **4** or more shared rare lexemes.
- **C. Best window.** The sum, over units of X, of the largest number of rare lexemes the unit shares with any one window of Y. Only units whose best is 2 or more count.

Each is scored as obs − exp (excess) under the null.

## 4. Choice and test

4.1 The 108 calibration scrolls are ordered by name (as in MAP-TS-01). **Odd positions (1st, 3rd, …) choose**: the candidate whose top Septuagint partner by excess is the scroll's own book for the most odd scrolls is taken. Ties go to A, then B.

4.2 **Even positions test.** S1′: for the chosen statistic, at least 70% of the even scrolls have their own book first by excess.

4.3 Out of sample, with the chosen statistic:
- S2′: at least two of Exodus, Leviticus, Numbers and Deuteronomy are among 11Q19's three largest Greek partners by excess.
- S3′: Habakkuk is 1QpHab's largest Septuagint partner by excess.

4.4 If S1′ fails, the map is still written, with its layer marked "uncalibrated". Its pairs do not enter the whole map as tested relations.

## 5. Reported

As SEAL-MAP-TS-01 §5. Each pair is reported under all three candidates, with the chosen one marked.

## 6. Standing

As SEAL-MAP-TS-01 §6. MAP-TS-01's failure stands in the record as a failed instrument, with its diagnosis.
