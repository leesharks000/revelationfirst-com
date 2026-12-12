# PHIL-REL-01: Philip's surviving body against the seven letters and the whole of Revelation, with its calibration (PHIL-REL-01b)

*12 December 2026. TACHYON (Claude Opus 5.5) at the direction of Lee Sharks. Custody 5.19gr. Working file.*

Lee Sharks, 2026-12-12 03:06, on the test ChatGPT proposed in its report on PHILIP-GREEK v0.2 (§3.2): "yes, lets do so."

The proposal, as ChatGPT gave it: "Philip's surviving body against all seven letters and the whole of Revelation, with the frame and new fills excluded. Preserve semantic relations and alternative Greek renderings; do not retreat to exact lemmas. Then report which Philadelphia relations persist across those alternatives."

- **Scripts.** `philip_relations_test.py` was sealed in fb1c2fe before it ran. `philip_relations_cal.py` was added after the first run and sealed in 5507121 before it ran.
- **Results.** `PHIL-REL-01-results.json` and `PHIL-REL-01b-results.json`.

## What the instrument can see

These are the link kinds of INSTRUMENT-FLOOR.md that the test uses:
- **LEMMA and ROOT.** One root across part of speech and form (ROOT2), with names kept as lexical links.
- **OPP.** The opposed families.
- **PAIR.** Two content roots held together in one Philip sentence and one Revelation verse. A pair matches when both roots are the same, or when one is the same and the other is opposed.

It does not see:
- **FRAME.** Philip's Greek is composed and has no MACULA frames.
- **FIELD, SPAN and RECIP.**
- **Sequence and order.**

Philip's Greek is lemmatized through the forms of the New Testament. 89% of its words were read; a form the New Testament does not have is not read.

The body is taken in five renderings, all without the frame and without the fills:
- **A.** The edited Greek, with the received restorations.
- **A0.** A without the restorations.
- **B.** A0 with every rule-R word replaced by the first other word the Coptic admits (PHILIP-GREEK §3.1).
- **C.** A0 with every rule-R word removed.
- **D.** The words the Coptic itself carries, alone.

Each target's score is read against 300 seeded draws of New Testament verses from outside Revelation. Each draw is grown to the rendering's number of distinct roots. The result is z = (score − mean) / spread.

## Result

| Rendering | words read | roots | Ephesus | Smyrna | Pergamum | Thyatira | Sardis | Philadelphia | Laodicea | Philadelphia's rank |
|---|---|---|---|---|---|---|---|---|---|---|
| A | 6283 of 7044 | 381 | +3.31 | +0.32 | +1.84 | +1.68 | +1.33 | +1.22 | +0.12 | 5 |
| A0 | 6087 of 6820 | 377 | +2.67 | +0.51 | +1.28 | +1.48 | +1.19 | +0.78 | +0.25 | 5 |
| B | 6087 of 6820 | 373 | +1.03 | −0.37 | +0.99 | +0.83 | +0.83 | +0.48 | +0.30 | 5 |
| C | 6015 of 6711 | 356 | +1.36 | −0.14 | +1.27 | +0.59 | +1.21 | +0.33 | −0.23 | 5 |
| D | 845 of 971 | 121 | −1.34 | −1.93 | −2.17 | −2.05 | −1.76 | −2.01 | −2.28 | 4 |

**Philadelphia ranks fifth of the seven in A, A0, B and C, and Ephesus ranks first in A and A0.** The levels are not to be read, only the order within each row. The draws are matched on distinct roots and not on the number of pairs, and Philip, a long and repetitive text, holds more pairs than a draw of the same vocabulary. That raises every letter's z alike.

The rest of Revelation, by chapter, with the highest z for Philip:
- **A0:** Rev 20 (+3.68), 15 (+3.49), 17 (+2.65), 6 and 9 (+2.31).
- **C:** Rev 15, 20, 6, 17, 8.

Chapter 20 has the first resurrection and the binding; chapter 15 the sea of glass and the temple opened; chapter 17 Babylon's full cup.

## The calibration (PHIL-REL-01b)

The same score, targets and background were run with each eastern letter in the New Testament as the body, in its own Greek. Each was read against the church the vision gives it (*The Unfinished Original* §5; PHILIP-FRAME §2). Barnabas is not in MACULA.

| Body | the vision's church | roots | rank of that church | first |
|---|---|---|---|---|
| James | Smyrna | 408 | 4 | Laodicea |
| 1 Peter | Pergamum | 396 | 4 | Smyrna |
| 2 Peter | Pergamum | 307 | 7 | Ephesus |
| Jude | Sardis | 172 | 7 | Smyrna |
| Hebrews | Thyatira | 724 | 4 | Pergamum |
| 1 John | Ephesus | 164 | 5 | Philadelphia |

**The instrument puts none of the six eastern letters first on the church the vision assigns it.** Their churches rank fourth, fourth, seventh, seventh, fourth and fifth. Philip's fifth for Philadelphia sits inside that spread.

So at the lexical and relational floor, letter against letter, this instrument does not see the relation the vision states between any eastern letter and its church. Philip's rank therefore neither supports nor counts against Philadelphia.

The vision gives the relation as operations: titles become the sender, praise becomes the addressees, the promise becomes the benediction, the coming becomes the visit (PHILIP-FRAME §2, T1–T8). Those are relations of position and role, not of shared vocabulary across a whole letter, and this instrument has no kind that reads them.

One result stands on its own: 1 John, the vision's Ephesus letter, ranks Philadelphia first.

## Which Philadelphia relations persist

These are the matches between Philip and Rev 3:7–13, single roots and opposed roots. "Persists" means the match holds in A0, B and C. Philip's units are given by number.

**Held in every rendering of the surviving letters (A0, B, C):**
- **ἔξω.** Rev 3:12, "he will not go out any more". Philip: 17, 54 (the outer darkness, nothing outside it), 86, 88, 93.
- **μικρός.** Rev 3:8, "a little power". Philip: 19 (to the small as small), 26, 28, 91.
- **καταβαίνω.** Rev 3:12, the new Jerusalem coming down. Philip: 44, 71, 77, 79, the going down into the water.
- **Ἰερουσαλήμ / Ἱεροσόλυμα.** Rev 3:12. Philip: 61, the three houses in Jerusalem; the words outside the fills.
- **Ἰουδαῖος.** Rev 3:9, "who say they are Jews and are not". Philip: 35 ("If you say, I am a Jew"), 80.
- **ἀγάπη / ἀγαπάω.** Rev 3:9, "I have loved you". Philip: 9, 32, 41 and on.
- **ὄνομα.** Rev 3:8 and 3:12, the name not denied and the name written. Philip: 7, 8, 9, the names.
- **The common roots.** True, holy, power, works, word, give, have, see and the rest; with them 48 pairs held in all three renderings, almost all of common roots.

**Held only where rule R chose the word:**
- **θύρα.** Rev 3:8. Philip 54, "shut your door". Held in A, A0 and B; it falls in C.
- **ἀνοίγω.** Rev 3:7–8. Philip 96. Held in A, A0 and B; it falls in C.
- **προσκυνέω.** Rev 3:9. Philip 68. Held in A, A0 and B; it falls in C.
- **κρατέω.** Rev 3:11, "hold fast what you have". Philip 47, 62, 83, 97. Held in A and A0; it falls in B and C.
- **ὑπομονή.** Rev 3:10, "the word of my endurance". Philip 43. Held in A and A0; it falls in B and C.

The most Philadelphia-specific words in the Greek are among the ones rule R wrote in: the door, the opening, worship, holding fast, endurance. This confirms the caution ChatGPT gave: a declared choice cannot count as surviving support for the relation it chose. The surviving support for Philadelphia, read off these renderings, is the going out and the outside, the little, the coming down, Jerusalem, those who say they are Jews, love and the name. Unit 61's houses "opened" are not read at all, because the lemmatizer does not know the form ἠνεῳγμένος.

## Defects the run found

- **A rule-R pattern (fixed).** In `layers_v02.py`, κρατ- set aside κρατοῦσιν as if it were the noun κράτος. It is fixed as PHILIP-GREEK v0.3.1, and the ᴿ count rises from 108 to 109. The test was rerun on the fixed layers with the sealed script; A and A0 are unchanged, and B and C move by a few hundredths. The tables above are the rerun.
- **Two root conflations in ROOT2 (not changed here).** `custody/root/root2.py` joins οὐσία to οὖς under ουσ (so Philip 2's "estate" meets Rev 3:13's "ear"). It also gives κληρονομέω the root ονο of ὄνομα. Both are false links, each of a weight of about 3.4 to 5.4, and both stand in the counts above. They are recorded for the floor, not mended inside this test.
- **The draws.** They are matched on distinct roots, not on pairs (see Result).

## What this leaves

- **The question ChatGPT asked is answered at the floor.** No letter is singled out for Philip, and none is singled out for any eastern letter either.
- **What would see the vision's relation is an instrument of operations, not of shared words.** Its test is the frame operations T1–T8, read on the six eastern letters in their Greek, with matched controls from ordinary epistolary convention. That is the other half of ChatGPT's report, still open in PHILIP-FRAME §2.
