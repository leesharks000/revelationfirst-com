# THO-01: the Greek Thomas against every text — results

Seal: SEAL-THO-01.md (89d82e45…), sealed before the run. Script: tho01.py. Output: tho01.json. Not committed.

## 1. Result

| | Run D (all tiers) | Run N (without T4-NT) |
|---|---|---|
| rare roots in Thomas (df 2–200) | 278 over 116 units (≈ 2.4 per saying) | 267 |
| sayings linked to anything (≥ 3 shared) | **4** | 3 |
| **C1**, S sayings at their own named loci (±1 verse) | 4 of 77 against null 0.0, p 0: **holds as sealed, on four links** | 3 of 77, holds likewise |
| **C2**, S sayings linked to a Synoptic more than others | 4/77 against 0/39, p 0.19: **failed** | 3/77 against 0/39, p 0.29: failed |
| partners | Matthew 4, Luke 2, Mark 1; nothing else above expectation | Matthew 3, Luke 2, Mark 1 |

**The four links, every one at the saying's own named locus:**
- 39 → Matt 10:16 (serpents and doves);
- 45 → Matt 7:16 and Luke 6:44 (grapes from thorns);
- 93 → Matt 7:6 (pearls before swine);
- 104 → Matt 9:15, Mark 2:19, Luke 5:34 (fasting while the bridegroom is present).

## 2. What it shows

**Precise and nearly blind.** When the instrument links, it links to the right place: four of four. But it sees almost nothing, because the retroverted Thomas's vocabulary is common. ἄνθρωπος, πατήρ, βασιλεία, ζητέω, εὑρίσκω, κρύπτω and ζωή each stand in more than 200 of CFG-02's units, so the rarity filter leaves 2.4 roots per saying, and a link needs three. Thomas's received relations to the Synoptics run on exactly this vocabulary: seek and find, first and last, hidden and revealed. A grain built on rare-word configurations cannot see a sayings text in common words. That is a finding about the grain, consistent with CFG-02's own note: it "sees lists and named configurations" and misses "an allusion carried by a phrase".

**C1 holding is vacuous.** It rests on four links. The layer does not enter the whole map as tested relations. Its four links are recorded as places to read.

## 3. Next: THO-02, an instrument for a text in common words

- **Score by weight, not by a rarity cutoff.** Every root a saying shares with a Greek unit counts by its weight, log(N/df), with no cutoff.
- **Calibrate by rank.** For each S saying, take the rank of its own named loci among all 57,544 Greek units by that score, against the same rank under the redeal null. dss/calibrate.py calibrated the scrolls the same way.
- **The test.** The named loci rank near the top far more often than chance. Only then does a text-level count of best matches enter the map.
