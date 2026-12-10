# RECOVER-01 — results

Custody notebook §5.19bs, queue 49. Design sealed in `recover.py` before the run (eabae3d, sha256 `1806e4320b03f61e…`). Run once, unchanged. Breaches: none. Data: `recover-results.json`.

The question: given the 126 BLIND-01 letters with headings and citations hidden, does the instrument recover what each writer used? Two levels:
- each letter's packet;
- each sentence's cited verses.

The writers' citations are the key.

## 1. The conventional reading, first

The writers' citations are their own claim. A writer is likely to cite the verse whose words they carried. That makes lexical kinds favoured by the key itself. So recovery here shows what this instrument can see in these modern constructions. It says nothing about how far an ancient compression or expansion travels from its source.

## 2. What the instrument can see

- **Kinds:** LEMMA, ROOT (across part of speech and form), FIELD, OPP, PAIR, SPAN (a pair fused in one unit or spread over a unit and its neighbour), RECIP.
- **Not seen:** the frame kinds (role exchanged, voice turned, polarity turned inside a frame), since generated Greek has no syntax tree; order beyond one neighbour.
- **Same path for both sides:** source and generated Greek are lemmatized the same way.
- **Coverage:** share of output tokens in forms the NT attests: CP 0.970, CW 0.974, CI 0.840, EL 0.911, ER 0.930, EC 0.907.

## 3. Citation audit

| | Sentences | Keyed | References in pool | Outside the assigned packet | No citation |
|---|---|---|---|---|---|
| CP | 221 | 221 | 440 | 0 | 0 |
| CW | 200 | 200 | 376 | (no single packet) | 0 |
| CI | 173 | 173 | 336 | 0 | 0 |
| EL | 1,417 | 1,352 | 1,497 | 0 | 67 |
| ER | 1,426 | 1,416 | 2,200 | 637 (the rest of Revelation, as allowed) | 10 |
| EC | 1,395 | 1,354 | 1,518 | 0 | 41 |

No reference was unparsed or outside its pool.

## 4. Packet level

| Condition | Letters | Hits, raw | Hits, normalized |
|---|---|---|---|
| CP (Pauline unit) | 21 | 21 | 21 |
| CI (Ignatian epistle) | 21 | 21 | 21 |
| EL (church letter) | 21 | 21 | 21 |
| ER (church letter) | 21 | 21 | 21 |
| EC (control passage) | 21 | 21 | 21 |

Chance is 3 of 21. Every letter is traced to its own source, with or without the normalization against breadth.

## 5. Sentence level

The instrument under test (ALL) against the null of citations permuted among sentences. Pools: CP and CW, 1,764 verses; CI, 205 sections; EL, ER and EC, 405 verses.

| Condition | hit@1 | hit@10 | null hit@10 | MRR | Median rank | p |
|---|---|---|---|---|---|---|
| CP | 0.887 | 0.986 | 0.031 | 0.924 | 1 | 0.001 |
| CW | 0.920 | 0.995 | 0.036 | 0.949 | 1 | 0.001 |
| CI | 0.844 | 0.965 | 0.118 | 0.890 | 1 | 0.001 |
| EL | 0.649 | 0.895 | 0.104 | 0.736 | 1 | 0.001 |
| ER | 0.716 | 0.924 | 0.113 | 0.789 | 1 | 0.001 |
| EC | 0.637 | 0.881 | 0.073 | 0.722 | 1 | 0.001 |

p 0.001 is the floor of 1,000 permutations. Recovery is detected in every condition, for local and distributed sentences, and for the combination as a whole (recall@10, all p 0.001).

## 6. What the kinds add

hit@1 and distributed recall@10 by configuration:

| Condition | LEMMA hit@1 | ALL hit@1 | LEMMA recall@10 | ALL recall@10 | SPAN alone hit@10 |
|---|---|---|---|---|---|
| CP | 0.891 | 0.887 | 0.846 | 0.832 | 0.710 |
| CW | 0.895 | 0.920 | 0.870 | 0.847 | 0.765 |
| CI | 0.838 | 0.844 | 0.749 | 0.775 | 0.792 |
| EL | 0.526 | 0.649 | 0.641 | 0.745 | 0.883 |
| ER | 0.641 | 0.716 | 0.673 | 0.731 | 0.887 |
| EC | 0.521 | 0.637 | 0.645 | 0.748 | 0.861 |

- **Compression:** the writers carried the source's own words, and exact lemmas recover them as well as all kinds do.
- **Expansion:** all kinds recover more than lemmas alone. In EL, the first-ranked verse is the cited one 65% of the time against 53%, and combination recall rises from 0.64 to 0.75. The gain comes mostly from SPAN: alone it ranks the cited verse in the top ten 86–89% of the time. Unfolding spreads a verse's pairs across sentences, and SPAN sees that.
- **OPP and RECIP:** alone each recovers almost nothing (hit@10 under 0.09). They are sparse, few sentences carry them, so they cannot rank by themselves. That is not evidence that they carry nothing.
- **Untested differences:** the differences between configurations were not tested for significance in the sealed design. They are reported, not concluded.

## 7. Reading, as fixed before the run

1. The audited sources are recovered in every condition, at both levels. For these constructions the instrument is not silent.
2. That gives the missing historical mapping (§5.19bd–5.19bq) more weight. Run forward in either direction, both procedures leave a trace that this instrument follows back to the source, 21 times in 21:
   - Paul compressed by Revelation's rules;
   - the seven expanded by Paul's rules.
3. The limit, stated with it:
   - The writers' transformations stay close to their sources' words, and the key favours that. An ancient composition may travel much further.
   - Revelation draws on many sources at once, never on one alone.
   - The frame kinds, which would see role and voice turned, cannot be applied to generated Greek.
4. Direction is not concluded.

## 8. Next (queue 50)

RECOVER-02, sealed before it runs: the same instrument and the same packet-level test, applied to the real texts. It would score:
- each church letter against the seven Pauline units, as if it were a compression;
- each Pauline unit against the seven church letters, as if it were an expansion.

The 21-of-21 recovery here is the calibration. It would also add the frame kinds, which work on the real texts because MACULA parses them.
