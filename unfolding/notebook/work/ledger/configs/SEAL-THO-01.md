# SEAL-THO-01: the Greek Thomas against every text

Sealed before any count was taken, 6 December 2026, about 02:25. Instrument: tho01.py. Not committed.

## 1. The ruling

The author, 23:40: "lets run it", meaning the Greek Thomas (GTH-02) against every text. The order is the author's of 22:38: "relations across the whole, so that dependencies could be examined from the total relation map".

## 2. Units

- **Thomas:** 116 units (sayings 0–114 and the subtitle). Each unit is the set of Greek roots of `gth02-thomas-greek.json`: every resolved word's root, plus the papyrus roots where a papyrus span is aligned. Restored letters count.
- **Run D (decisive):** all tiers.
- **Run N:** T4-NT roots removed. It is reported beside D: a relation present in D and absent in N rests on the NT backoff.
- **The Greek side:** CFG-02's units, as in `cfg_multi.books` (NT verses, Septuagint verses, Philo and Josephus sections).

## 3. Instrument

3.1 **Rare root:** in 2 to 200 of CFG-02's units.

3.2 **Link:** a Thomas unit and a Greek unit share at least **3** distinct rare roots.

3.3 **For a pair (Thomas, X):** obs = the number of Thomas units linked to at least one unit of X. The number of X's units linked is reported beside it.

3.4 **Null:** Thomas keeps its vocabulary and loses its sayings. The rare roots of all Thomas units are pooled and redealt to units of the same sizes. 200 realizations, seed 20261205. exp = the mean.

## 4. Calibration (on the programme's sealed composition, thomas/composition.json, DESIGN-COMPOSITION sha256 55f89a12…)

The 77 sayings with a held S row name their Synoptic loci (89 rows).

**C1 (locus).** The share of S sayings linked to at least one of their own named loci (±1 verse) is at least 3 times its null share, and p ≤ 0.05 (one-sided, 200 realizations). In the null, a redealt unit keeps its saying's named loci.

**C2 (book).** S sayings are linked to at least one Synoptic gospel more often than the other sayings are, by Fisher's exact test, one-sided p ≤ 0.05.

**If C1 fails, the layer is marked uncalibrated**, and it enters the whole map only as places to read.

## 5. Reported

5.1 Every Greek text, ranked by excess: obs, exp, and X's units linked. D and N.
5.2 Thomas's partners within the NT, the Septuagint, Philo and Josephus, by excess.
5.3 For each saying, its best-linked units (most shared roots), as places to read.
5.4 The programme's R1 Thomas relations (John–Thomas 37, Revelation–Thomas 40, Matthew–Thomas 43, Luke 27, Mark 23, Septuagint 29, Philo 16): which of these pairs stand above expectation here.

## 6. Standing

Relation, not direction. The Greek Thomas is a retroversion by rule. Its leave-one-out recall is 0.42 and its precision 0.39 (GTH-02). Any single link may rest on a wrong root. What the run can carry is a count of links against chance.
