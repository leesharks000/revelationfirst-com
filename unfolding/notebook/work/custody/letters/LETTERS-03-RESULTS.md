# LETTERS-03 — results

Custody notebook §5.19ca (design) and §5.19cb (results). Instrument `letters3.py`, sealed at b5b8c86, sha256 `7bf20a44c07863ed…`, run once unchanged. Breaches: none. Data: `letters3-results.json`.

## 1. The conventional reading, first

Aune's "prophetic edicts" reads the seven as a mixed form: the royal edict's frame, under τάδε λέγει and a title, holding the prophets' speech. On these slots that predicts two things:
- the seven sit away from the Greek letter (T1);
- the seven sit between the edict and the oracle, and T2 cannot choose between them.

## 2. Calibration: usable

| Measure | Value |
|---|---|
| Leave-one-out accuracy over 74 reference documents (oracle 39, edict 6, Greek letter 29) | 0.81 |
| Balanced accuracy | 0.74 |
| Majority rate | 0.53 |
| p against permuted labels | 0.0001 |

The instrument now sorts the Septuagint's three document kinds well above the majority guess.

**The written prophetic letters sort with the oracles,** although they were not in the reference set:
- Elijah's letter: cosine 0.61;
- Jeremiah to the exiles: 0.42;
- against Samaias: 0.48.

The Epistle of Jeremiah and Baruch's frame do not; they sit weakly with the Greek letter.

## 3. The tests: neither significant

| Test | Statistic | p |
|---|---|---|
| T1: the seven nearer the τάδε λέγει kinds than the Greek letter | 0.630 | 0.26 |
| T2: edict or oracle | +0.104 (toward the edict) | 0.85, two-sided |

All seven are far from the Greek letter (cosine −0.25 to −0.40). Six are nearest the edict, and Pergamum is nearest the oracle by 0.01.

T1's statistic takes the larger of two centroid cosines. Random six-member "edict" groups make that maximum easy to reach, so the test is weak by design. That is recorded here and not repaired.

## 4. What the slots show (descriptive)

Mean slot values. Positional slots are shares of units; body slots are rates per 100 words.

| Slot | Oracle | Edict | Greek letter | The seven |
|---|---|---|---|---|
| τάδε λέγει opening | 0.67 | 0.83 | 0.03 | 1.00 |
| τάδε λέγει ὁ + title | 0 | 0.50 | 0 | 1.00 |
| threat (rate) | 0.66 | 0 | 0.01 | 0.91 |
| promise (rate) | 0.21 | 0.12 | 0 | 0.70 |
| hearing (rate) | 0.04 | 0.11 | 0 | 0.65 |
| hearing formula at the close | 0.03 | 0 | 0 | 1.00 |
| conquering at the close | 0.03 | 0 | 0 | 0.86 |
| οἶδα (rate) | 0 | 0 | 0 | 0.65 |
| repentance (rate) | 0 | 0 | 0 | 0.65 |
| χαίρειν opening | 0 | 0 | 0.72 | 0 |

**The seven are built of three parts:**
1. The **edict's opening**: τάδε λέγει ὁ + title. Every one of the seven has it. Among the Septuagint documents, only the edicts carry the title.
2. The **oracle's body**: threat and promise at rate.
3. **A part that none of the 74 Septuagint documents carries.** "I know", the call to repent, the hearing formula at the close and the promise to the one who conquers. "I know" and repentance occur in no reference document at all. The two closing slots occur in a single oracle each.

This is Aune's mixed genre, shown by the slots. The third part is the seven's own.

**Where the New Testament letters fall.** They sit near the origin: mean largest cosine 0.14, against the seven's 0.34. They carry almost none of these slots.
- James is the one clear Greek letter (0.64, χαίρειν).
- Revelation's frame sits with the New Testament letters, near the origin, carrying the grace greeting and close. It does not sit with its own seven.

**The grace greeting.** χάρις with εἰρήνη, at both opening and close, occurs in no reference document, so it pulls toward nothing. The Pauline greeting has no Septuagint document precedent.

## 5. Standing

1. With a calibrated instrument, the seven separate from the Greek letter and sit between edict and oracle. The tests as sealed are not significant (T1's form is weak).
2. The seven carry a part of their own that the Septuagint's documents lack:
   - "I know";
   - repent;
   - the closing hearing formula;
   - the conqueror's promise.
3. Revelation's frame belongs with the New Testament letters, not with its seven. The two-form finding of LETTERS-01 holds under the instrument.

**Next, if wanted (queue 55).** Find where the Septuagint carries the seven's own part, beyond the documents:
- the prophetic calls to return (Zech 1:2–6, where τάδε λέγει κύριος, ἐπιστρέψατε and the fathers who did not hear stand together; Joel 2:12–14; Hos 14:2–9; Jer 3:12–22);
- the divine "I know" (οἶδα / ἔγνων in the oracles' charges).
