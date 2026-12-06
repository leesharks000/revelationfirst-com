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

## 4. THO-02: calibrates

Seal: SEAL-THO-02.md (17c34401…), sealed before the run. Instrument: tho02.py; output tho02.json; log tho02.log. Runtime 60 s.
- Every shared root counts by weight ln(N/df), with no cutoff.
- The score is divided by √(the unit's own weight) so length does not win.
- Calibration is by the rank of each S saying's named Synoptic locus among all 57,544 Greek units, against 200 redeals of Thomas's roots.

| | run D | run N (no T4-NT) |
|---|---|---|
| S sayings whose named locus is in the top 100 | **55 of 77 (71%)** against null 4.4%, p < 0.005 | 54 of 77 (70%) |
| median rank of the named locus | **7**, against null 3,398, p < 0.005 | 7 |
| R1 | **holds** | holds |

**The instrument now finds Thomas's received parallels.** THO-01 linked 4 of 77; THO-02 puts 55 of 77 in the top 0.17% of the whole Greek corpus. The worst-placed loci are sayings 12, 11, 67, 51 and 110: ranks 10,502 down to 2,032.

**The text-level map is weak.**
- Counting sayings with a unit of a text in their top 10, the excess over the redeal null is: Matthew +15.0, Luke +10.2, John +7.2, Mark +6.9, 2 Esdras +6.7, Ezekiel +4.2, Acts +3.8 (D). These are the tested rows at excess ≥ 3 and obs ≥ 3.
- But the ratios are low: 1.08–1.26.
- The top-5 lists show why. With √ normalization, short verses carrying the narrative frame win the general ranking: "Jesus said to them", "Simon Peter", "the disciples" (John 18:4, Mark 1:37, John 8:59).
- A saying's own Synoptic locus is found because the content words are shared there. The best unit overall is often a frame verse.
- Revelation is at the null (9 against 8.7).

**Next (THO-03, to be sealed):** take the frame out of the score. Either remove the speech-frame roots (λέγω, Ἰησοῦς, μαθητής, εἶπον) by a rule fixed in advance, or score only Thomas's content after its frame, as the papyri delimit it. Then rerun the text-level map.

## 5. THO-03: the speech frame taken out

Seal: SEAL-THO-03.md (09680064…), sealed before the run. The author, 02:58: "yup. tho 03". Instrument: tho03.py (THO-02 with one change); output tho03.json; log tho03.log.

**The change.** A frame set, fixed from the roots the Greek Thomas carries, is removed from every saying: Jesus, say, disciple, Didymos Judas Thomas, Simon Peter, Mary, James, Matthew. Content names stay (John the Baptist, Adam, Israel).

| | THO-02 (D) | **THO-03 (D)** | THO-03 (N) |
|---|---|---|---|
| named Synoptic locus in the top 100 | 55 of 77 | **58 of 77 (75%)**, null 4.0% | 58 of 77 |
| median rank of the named locus | 7 (null 3,398) | **7** (null 3,906) | 8 |
| R1 | holds | **holds** | holds |
| sayings whose top unit is a gospel verse carrying "say" with "Jesus" or "disciples" (a check by root, reported) | 15 of 116 | **3 of 116** | |

**The text-level map, tested rows (excess ≥ 3, obs ≥ 3), run D:**

| text | obs | exp | excess | ratio |
|---|---|---|---|---|
| John | 77 | 63.9 | 13.1 | 1.21 |
| Luke | 74 | 62.8 | 11.2 | 1.18 |
| Matthew | 72 | 62.8 | 9.2 | 1.15 |
| Mark | 50 | 42.0 | 8.0 | 1.19 |
| **Revelation** | **16** | **12.1** | **3.9** | **1.33** |
| LXX Ezekiel | 26 | 22.6 | 3.4 | 1.15 |
| 1 John | 15 | 11.8 | 3.2 | 1.27 |

In run N (no NT backoff), Revelation stands at 15 against 12.1: excess 2.9, just under the entry rule. That relation partly rests on T4-NT words.

**What changed.**
- With the frame gone, Revelation enters the Thomas row for the first time; it stood at the null in THO-02. Its ratio is the highest of the tested rows, though small. John moves to the top of the gospels. 2 Esdras drops out: its THO-02 excess was frame.
- The best-unit lists now carry content:
  - saying 17 → 1 Cor 2:9 (what eye has not seen), the received parallel;
  - 5 → Luke 12:2 (nothing hidden);
  - 1 → Rev 9:6 (they will seek death and not find it, beside "will not taste death");
  - 19 → Rev 22:14 (the right to the tree of life, beside the five trees in paradise);
  - 16 → Rev 2:16 (the sword);
  - 85 → Rev 5:12 (worthy);
  - 2 → Rev 12:8; 96 → Rev 13:9 (who has an ear); 108 → Rev 14:5.
- These seven Revelation units in sayings' top fives are places to read, not tested pairs.

**Standing.** THO-03 is the Thomas layer for the whole map: calibrated by rank, frame-free. Its tested rows enter with obs, exp and excess.


## 6. THO-03 rerun on the repaired Philo seat, 6 December 2026

THO-03 was rerun unchanged after the Philo seat repair (see MAP-TS-RESULTS §6). The first run stays in git history (revelationfirst 2dbfab5).
- **Calibration unchanged:** 58 of 77 named Synoptic loci in the top 100; median rank 7; the null share moves from 4.0% to 4.4%. It holds.
- **The tested set changes.**
  - Run D tested 7 before: John, Luke, Matthew, Mark, Revelation, LXX Ezekiel, 1 John. It now tests 6: Luke 77 against 62.5, John 77 against 64.5, Matthew, Mark, LXX Ezekiel, 1 John. **Revelation leaves run D's tested set** (it had been 16 against 12.1).
  - Run N (NT-derived roots removed) tested Luke, John, Matthew, Mark, 1 John. It now tests Luke, John, Matthew, Mark and **Revelation** (15 against 11.9).
  - Revelation's place in THO-03 was already marked as resting partly on NT-derived roots. On the repaired seat it stands in run N and not in run D: the reverse of the first run. **Revelation stands at the entry line in both runs.**
