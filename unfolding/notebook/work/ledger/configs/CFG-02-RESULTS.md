# CFG-02: the configuration finder across corpora: results

5 December 2026. The seal is `SEAL-CFG-02.md` (sha256 5248b161…). The scripts are `cfg_multi.py` and `lem.py`. Outputs are `cfg04-multi.json`, which holds every pair of the 117 books, and `cfg04-multi-links.jsonl`, which holds 26,752 links.

## The lemmatizer (the author's ruling: build our own)

- **What it is trained on.** `lem.py` is trained only on MACULA's tagging of the New Testament.
- **Held-out test.** It was measured on the New Testament book by book, with each book held out of training. Of 71,411 content tokens:
  - 76.6% are forms seen elsewhere, and 99.9% of those are right;
  - 8.7% are resolved by stripping endings, and 95.5% of those are right;
  - 9.3% are new.
- **New forms.** For forms it has never seen, the key is the first six letters after an augment is stripped. Measured on the held-out New Testament, that key keeps 43% of same-lemma pairs together at 96.5% purity. This is the weakest part.
- **Coverage across the corpora.** Of content tokens: forms 506,506; stems 149,586; new 292,185. Philo's and Josephus's vocabulary lies largely outside the New Testament, so roughly a third of all content tokens go through the weak key.

## The run

- 57,544 units in 117 books: the New Testament's verses, the Septuagint's verses, and Philo's and Josephus's sections.
- 23,791 rare roots (2 to 80 units).
- SAME members only. OPP was left out after it failed as a class in CFG-01.
- 26,752 links observed against 6,493 expected under the null, a ratio of 4.1.

## Against the seal

| | Prediction | Result |
|---|---|---|
| Q1 | Kingdoms–Paralipomena: ≥ 2 pairs in the top 20 by ratio (≥ 100 units each side) | **held.** 3 Kgdms–2 Par 5th, 4 Kgdms–2 Par 13th, 2 Kgdms–1 Par 16th |
| Q2 | for ≥ 80% of Philo's treatises, the top Septuagint partner by excess is a Pentateuch book | **held: 25 of 31.** The six others go to the Maccabees (*De Abrahamo*, *In Flaccum*, *Legatio*), Wisdom (*Quod omnis probus*), Esther (*De gigantibus*) and Daniel (*De aeternitate*) |
| Q3 | for the *Antiquities*, ≥ 3 of the top five Septuagint partners are historical books | **held: 5 of 5.** 1 Maccabees, 3 Kingdoms, Exodus, 1 Esdras, Esther |
| Q4 | Matthew: Isaiah and the Psalms both in the top five Septuagint partners | **failed.** Isaiah is 2nd. The Psalms are not in the top five. 1 Paralipomena is first, through the genealogy |
| Q5 | Revelation: ≥ 2 of Ezekiel, Daniel, Isaiah in the top five | **failed.** Ezekiel is 3rd. Exodus is 1st and 1 Paralipomena 2nd |

**The overall top of the table is the known parallels:**
- Daniel OG–Theodotion (355);
- Leviticus–Numbers;
- 3 Kingdoms–2 Paralipomena;
- Matthew–Mark;
- the two Esdras;
- 1–2 Maccabees.

The instrument finds the relations everyone already knows to be there, across corpora, with no list given to it.

## What Q4 and Q5 show: the instrument's grain

- **What a link needs.** Three or more rare roots within three units on each side.
- **What it sees.** Lists and named configurations: genealogies, tribes, stones, theophanies, garments.
- **What it misses.** A Psalm quoted in common words, or an allusion carried by a phrase. Matthew's Psalms and Revelation's Isaiah and Daniel run on just that kind of material.
- **What follows.** Mapping relations "more substantially" needs a second instrument at the grain of the phrase: ordered sequences of roots, common words included, with an opposed root allowed in a slot. Configurations alone will not do it.

## Revelation's links to the other corpora, as found

This is a reading of the links, with each locus as the instrument gives it.

**The stones**
- Rev 21:19–20 with Exod 28:17–19 and 36:17–19 (six stones, score 51.4).
- Rev 21:19–20 with Ezek 28:13 (five).
- Rev 21:18–20 with *War* 5.234 (six: the high priest's stones).
- Rev 21:19–20 with *Antiquities* 3.168 (four).
- Rev 21:19–20 with Philo, *Leg.* 1.81 (four).
- Rev 4:3 with the same places (three).

The archive's *Two Lists of Stones* (#1592) set De lapidibus beside Revelation. These are the Jewish lists, and they are found unaided.

**The tribes**
- Rev 7:6–8 with Ezek 48:33–34.
- Rev 7:6–8 with Philo, *Somn.* 1.34–35.
- Rev 7:6–8 with *Antiquities* 1.306–308.
- Rev 7:6–8 with 1 Paralipomena (three places).
- Rev 7:6–8 with Exod 1:3–4.

**Lightning, thunder, earthquake, hail**
- Rev 8:5–7, 11:19 and 16:18 with *Antiquities* 6.27 and 6.92.
- The same places with Philo, *Mos.* 1.118 and *Decal.* 44.

**The priest's girdle**
- Rev 1:13 with Ezek 9:11–10:2 (ποδήρης, ζώνη).
- Rev 15:6 with *Antiquities* 3.153–154 (linen, girdle, breast).

**Two links to Philo the ledger did not have**
- Rev 14:10, the cup mixed unmixed, with *Quod deus* 77–78 (ἄκρατος, κεράννυμι, ποτήριον).
- Rev 9:2, the furnace, smoke and darkness, with *Her.* 249–251.

Those two go to the Philo layer of the ledger, as places to read. Josephus's *Antiquities* is Revelation's largest cross-corpus partner by excess: 8 links against 0.2 expected.

## Next

1. **The phrase-grain instrument.** It works on ordered root sequences, keeps common content words, and allows SAME, KIN and OPP in each slot, with a null of the same design. It is calibrated on the Gospels' named Septuagint citations (G1) before anything else. This is where "curse + bless" belongs. OPP failed when added as a member of a configuration (CFG-01 P3). An opposed word in an otherwise kept phrase is a different and sharper test.
2. **OPP conditional on SAME anchors** (CFG-01, next).
3. **The scrolls**, through the Greek–Hebrew bridge of dss/bridge.py.
4. **Frames** (A0/A1/A2) in the New Testament.


## Rerun on the repaired seats, 6 December 2026

The first run stood on the Swete and Philo seats before their repairs (both had read their apparatus into the text; see PHR-02-RESULTS §6). CFG-02 was rerun unchanged. `cfg04-multi.json` and `cfg04-multi-links.jsonl` are replaced; the first run stays in git history (revelationfirst 2dbfab5). This rerun does not separate the two repairs' effects.
- **Links 26,752 → 19,055. Pairs 2,818 → 2,195; Philo pairs 1,966 → 1,602.**
- **The NT findings hold.**
  - Revelation's partners: *Antiquities* 8, Exodus 5, Ezekiel 4 (was 3), 1 Paralipomena 3 (was 4), *De vita Mosis* 2, *War* 2.
  - John's: Mark 6, Matthew 4, Luke 4, Song of Songs 2 (was 3).
  - Matthew's: Mark 63 (was 53), Luke 41 (35), Isaiah 5, 1 Paralipomena 5 (7).
- `cfg04-score.json` was not regenerated in this pass and still scores the first run.
