# BLIND-01 — results

Custody notebook §5.19bp (design) and §5.19bq (results). Scorer `score.py`, sealed at 8b3a913, sha256 `ff7ec06ed48814ee…`, run unchanged. Breaches: none. Corrected after review in §5.19br; see §9. 126 letters, 21 per condition, written by three models (haiku, sonnet, opus). Data: `blind-results.json`, `coverage.json`, `out/`. The letters themselves: `BLIND-01-COMPOSITIONS.md`.

**What the scorer can see.** It compares idf-weighted LEMMA and ROOT vectors, rare lemmas and surface 4-grams. It carries no PAIR, SPAN, OPP, FIELD, RECIP or frame kinds. BLIND-01 measured vocabulary and surface likeness, not the operations the cards taught.

## 1. The conventional reading, first and in full

Blind modern writers already know Revelation and Paul from their training. Masking the place names hides who each letter is addressed to, but it does not hide the corpus. What a writer makes from a source under a card measures what the card and the writer's memory do with that source. It does not measure an ancient process.

The controls carry the same card and the same memory:
- **Compression control:** Ignatius, under the compression card.
- **Expansion control:** seven other passages of Revelation, under the expansion card. These are Rev 4:1–8, 5:1–7, 7:9–14, 10:1–7, 12:1–6, 14:1–7 and 19:11–16.

Only a difference against a control counts.

## 2. The two arms

| Arm | Source | Rules (the card) | Length | Conditions |
|---|---|---|---|---|
| Compression (the conventional account run forward) | Paul, by unit | Revelation's way with scripture: compress, fuse, redistribute, invert, divide, transfer. Slots of the seven given bare. The source's "I" becomes the risen speaker's. | 95–230 Greek words | CP (each unit), CW (all nine letters into seven), CI (Ignatius control) |
| Expansion (the generative account run forward) | Rev 2–3, by church | Paul's way with scripture: unfold, interpret line by line, allegorize, apply, interiorize, divide, invert. Pauline slots. The apostle's voice. | 1,200–2,000 Greek words | EL (each letter alone), ER (with Revelation as store), EC (control) |

## 3. Compression: Paul → the seven

**S1 mapping.** For each Pauline unit, the church its compressed letter lands nearest, by the most common answer across writers:

| Pauline unit | Most common nearest church | Writers agreeing (of 3) |
|---|---|---|
| Corinth | Thyatira | 3 |
| Ephesus | Pergamum | 2 |
| Philippi | Sardis | 2 |
| Colossae | Pergamum | 2 |
| Galatia | Ephesus | 3 |
| Thessalonica | Thyatira | 3 |
| Rome | Thyatira | 3 |

All seven units have two or more writers agreeing, p 0.0013. The agreement is a pull toward a few churches, not a mapping:
- three units land on Thyatira and two on Pergamum;
- Smyrna, Philadelphia and Laodicea receive none;
- Thyatira has the broadest vocabulary of the seven (82 distinct lemmas against 40–68). Breadth may be what pulls; length alone cannot be, since cosine normalizes magnitude. Untested;
- of the within-Paul assignment in §5.19bf, two are repeated here: Philippi→Sardis and Thessalonica→Thyatira.

**S2 recovery** of the church letters' rare lemmas (NT df ≤ 15):

| | per 1,000 lemmatized content tokens |
|---|---|
| Paul compressed | 3.94 |
| Ignatius compressed | 0.00 |
| p | 0.0002 |

The card gives slots, not words. The slots alone gave Ignatius none of these lemmas; Paul under the same card gives them.

**S3 likeness** to the seven, overall: Paul 0.125, Ignatius 0.128, p 0.67. No difference.

**S4 leakage**, 4-grams shared with Revelation:

| | Rev 2–3 | rest of Revelation |
|---|---|---|
| Paul compressed | 0.0054 | 0.0038 |
| Ignatius compressed | 0.0017 | 0.0008 |

**CW**, all nine letters into seven, with each output letter's nearest church:

| Writer | Nearest churches |
|---|---|
| haiku | Ephesus, Thyatira ×2, Smyrna ×4 |
| sonnet | Ephesus ×2, Sardis, Smyrna ×2, Pergamum, Thyatira |
| opus | Thyatira ×2, Ephesus, Pergamum ×2, Sardis ×2 |

Haiku's CW draws on Romans only; see §6.

**Reading S2 and S4.** The conventional reading is open here. Paul's material may call up the writer's memory of Revelation more than Ignatius's does, whatever the order of composition, because Paul and Revelation share stock. What the result rules out is that the church letters' rare words come from the card.

## 4. Expansion: the seven → Paul

**S1 mapping.** All 42 expansions land nearest Corinth, 6 of 6 writers for every church. The sealed statistic (at least two of six agreeing, p 0.736) is too weak to test this: by chance that event has probability 0.957 per church. Unanimity on one unit for one church has probability 6×10⁻⁵ by chance, for all seven about 2×10⁻³⁵. It is not chance; one unit pulls every expansion. Corinthians has the broadest vocabulary of the units (1,250 distinct lemmas); whether breadth is the cause is untested. There is no mapping.

**S2 recovery** of Paul's rare lemmas that are absent from Revelation:

| | per 1,000 lemmatized content tokens |
|---|---|
| Church letters expanded (EL + ER) | 25.94 |
| Control passages expanded (EC) | 29.18 |
| p | 0.93 |

The church letters, unfolded by Paul's rules, recover Paul's own vocabulary no better than the throne room, the scroll, the woman or the rider unfolded by the same rules.

**S3 likeness** to Paul: expansions 0.395, control 0.369, p 0.001.

**S4 leakage**, 4-grams shared with Paul: EL 0.0094, ER 0.0118, EC 0.0083.

## 5. Cross and lists

**Cross.** A mutual pair is a Pauline unit and a church that land nearest each other in both arms. There is one, p 0.69.

| Pauline unit | Compression lands nearest | Expansion of that church lands nearest |
|---|---|---|
| Corinth | Thyatira | Corinth |
| Ephesus | Pergamum | Corinth |
| Philippi | Sardis | Corinth |
| Colossae | Pergamum | Corinth |
| Galatia | Ephesus | Corinth |
| Thessalonica | Thyatira | Corinth |
| Rome | Thyatira | Corinth |

**Lists.** Number of the seven units on which each arm agrees with each ancient list:

| List | Compression agrees | Expansion agrees |
|---|---|---|
| Muratorian | 0 | 1 |
| Victorinus | 0 | 1 |
| Tertullian | 1 | 1 |
| Working assignment (§5.19bf) | 2 | 1 |

## 6. Coverage, recorded as data

Haiku and sonnet drew on the long packets only in part. The table gives the deepest reference each writer cites (`coverage.json`).

| Packet | haiku | sonnet | opus |
|---|---|---|---|
| CP-U1, Corinthians | 1 Cor 5:7 | 1 Cor 8:1 | 1 Cor 16:13; 2 Cor 13:2 |
| CP-U7, Romans | Rom 11:22 | Rom 6:17 | Rom 16:20 |
| CW, all nine letters | Romans only, to 8:14 | all nine | all nine |

The short units (Ephesians, Philippians, Colossians, Galatians, Thessalonians) were drawn on to their ends. Corinth→Thyatira and Rome→Thyatira each rest on two truncated writers out of three. Haiku's seven CW letters are a compression of Romans 1–8 only.

The environment restarted during the expansion run. All files were recovered and checked before scoring: Opus wrote EC-K7 again, and Opus's ER letters were written after the restart.

## 7. Standing

1. The compression arm gives one positive difference against its control: Paul compressed by Revelation's rules recovers the church letters' rare words, and Ignatius recovers none (S2). The conventional reading of that difference remains open.
2. The expansion arm gives no difference on Paul's own words (S2, p 0.93).
3. Neither arm gives a mapping. Compressions are pulled toward Thyatira and Pergamum, expansions toward Corinth. This agrees with §5.19bd–5.19bn.
4. Direction is not concluded.

## 8. Next (queue 48, 49)

BLIND-02 would change three things:
- give the long packets in parts, so that every writer covers the whole source;
- score with every kind links2 carries;
- score S1 against breadth-matched shuffles of the seven, and test unanimity as unanimity;
- add a third control to S2: Paul compressed under a card with no slots, to separate what Paul's material calls up from what the slots call up.

Before BLIND-02, RECOVER-01 (queue 49): the same letters with citations hidden. Does the instrument recover each letter's packet and each sentence's cited verses?

## 9. Corrections (§5.19br)

All points below were checked against `score.py` and `out/` before any change.

| Point | Finding |
|---|---|
| Coverage | The scorer has lexical kinds only (LEMMA, ROOT, rare lemmas, 4-grams). It sees no operations. |
| S1 expansion | The statistic tests "at least two of six agree", which has probability 0.957 by chance. The observed unanimity is far rarer (see §4). |
| S2 rates | Per 1,000 lemmatized content tokens. Per Greek word: compression Paul 2.64, Ignatius 0.00; expansion 14.87, control 16.85. |
| Forms the NT attests | CP 0.970, CW 0.974, CI 0.840, EL 0.911, ER 0.930, EC 0.907 of output tokens. |
| Names | The code does not remove names. R holds 11; none occurs in any compression. Names out: compression 3.94 against 0.00; expansion 25.94 against 29.11, p 0.92. |
| R items scoring in compressions | φλόξ 4, βάρος 3, αἰσχύνη 2, ῥάβδος 2, βίβλος 2, μοιχεύω 2, συντρίβω 2, πλουτέω 1, ψεύδομαι 1. None in CI. |
| Working assignment | Two matches (Philippi–Sardis, Thessalonica–Thyatira), not one. |
| Grouped permutation | Keeping each writing job together: compression S2 p < 0.0002, S3 0.55; expansion S2 0.93, S3 0.0008. |
| Length | Not the cause by itself (cosine normalizes magnitude). Breadth is a candidate, untested. |

The standing in §7 is unchanged.
