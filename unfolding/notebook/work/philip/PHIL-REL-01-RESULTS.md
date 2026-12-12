# PHIL-REL-01: Philip's surviving body against the seven letters and the whole of Revelation, with its calibration (PHIL-REL-01b) and its rerun (PHIL-REL-01c)

*12 December 2026. TACHYON (Claude Opus 5.5) at the direction of Lee Sharks. Custody 5.19gr. Working file.*

Lee Sharks, 2026-12-12 03:06, on the test ChatGPT proposed in its report on PHILIP-GREEK v0.2 (§3.2): "yes, lets do so."

The proposal, as ChatGPT gave it: "Philip's surviving body against all seven letters and the whole of Revelation, with the frame and new fills excluded. Preserve semantic relations and alternative Greek renderings; do not retreat to exact lemmas. Then report which Philadelphia relations persist across those alternatives."

- **Scripts.** `philip_relations_test.py` was sealed in fb1c2fe before it ran. `philip_relations_cal.py` was added after the first run and sealed in 5507121 before it ran.
- **Results.** `PHIL-REL-01-results.json` and `PHIL-REL-01b-results.json`.
- **The rerun.** `philip_relations_01c.py` was sealed in 57d4c06 before it ran, after ChatGPT's report on *The Epistle of Philip* v0.1 (2026-12-12 04:24; Lee Sharks: "lets address"). Its results are in `PHIL-REL-01c-results.json`, and they govern the conclusions below (§ The rerun).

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

So at the lexical and relational floor, letter against letter, this instrument does not recover the relation the vision states between any eastern letter and its church.

That failure leaves two readings open:
- the measure misses the relation, which the vision states as operations and not as shared vocabulary;
- or the assignments do not hold as the vision proposes them.

The calibration on known dependence in the rerun shows what the score does see. It puts the known partner first whenever the relation is lexical (§ The rerun). So the six assignments are not relations of that lexical kind, whatever else they are. Philip's rank does not single Philip out among the seven: whatever it counts against Philadelphia, it counts equally against the six assignments the vision rests on.

The vision gives the relation as operations: titles become the sender, praise becomes the addressees, the promise becomes the benediction, the coming becomes the visit (PHILIP-FRAME §2, T1–T8). Those are relations of position and role, not of shared vocabulary across a whole letter, and this instrument has no kind that reads them.

One result stands on its own: 1 John, the vision's Ephesus letter, ranks Philadelphia first.

## Which Philadelphia relations persist

These are the matches between Philip and Rev 3:7–13, single roots and opposed roots. Philip's units are given by number.

**What "persists" means (corrected in the rerun).** The first run counted an item as persisting only if it held in A0, B and C. ChatGPT corrected this: "Removing a source-chosen Greek word does not remove the surviving Coptic concept." Rendering C deletes a rule-R word and its Coptic meaning with it. Rendering B, the alternative rendering, puts in the other Greek the Coptic admits. Where §3.1 admits no other Greek word, B keeps the word, since no other rendering is open.

So an item persists when it holds in A0 and in B. C is reported as the floor without rule-R words, not as an alternative rendering. The chosen Greek word cannot validate its own selection; the Coptic meaning under it remains evidence. How specific that meaning is to Philadelphia is a separate question, given in the rerun as the number of the seven letters that hold it.

**Held in every rendering of the surviving letters (A0, B, C):**
- **ἔξω.** Rev 3:12, "he will not go out any more". Philip: 17, 54 (the outer darkness, nothing outside it), 86, 88, 93.
- **μικρός.** Rev 3:8, "a little power". Philip: 19 (to the small as small), 26, 28, 91.
- **καταβαίνω.** Rev 3:12, the new Jerusalem coming down. Philip: 44, 71, 77, 79, the going down into the water.
- **Ἰερουσαλήμ / Ἱεροσόλυμα.** Rev 3:12. Philip: 61, the three houses in Jerusalem; the words outside the fills.
- **Ἰουδαῖος.** Rev 3:9, "who say they are Jews and are not". Philip: 35 ("If you say, I am a Jew"), 80.
- **ἀγάπη / ἀγαπάω.** Rev 3:9, "I have loved you". Philip: 9, 32, 41 and on.
- **ὄνομα.** Rev 3:8 and 3:12, the name not denied and the name written. Philip: 7, 8, 9, the names.
- **The common roots.** True, holy, power, works, word, give, have, see and the rest; with them 48 pairs held in all three renderings, almost all of common roots.

**Held where rule R chose the Greek word (the Coptic's meaning held in A0 and B unless marked):**
- **θύρα, the door.** Rev 3:8. Philip 54, "shut your door" (ⲣⲟ). The Coptic's meaning persists (A0, B). Among the seven letters, Philadelphia and Laodicea hold it.
- **ἀνοίγω, opening.** Rev 3:7–8. Philip 61 (the house "opened", read in the rerun) and 96 (ⲟⲩⲱⲛ). It persists. Among the seven, Philadelphia and Laodicea hold it.
- **προσκυνέω, worship.** Rev 3:9. Philip 68 (ⲟⲩⲱϣⲧ). It persists. Among the seven letters, Philadelphia alone holds it.
- **κρατέω, holding fast.** Rev 3:11. Philip 47, 62, 83, 97. It does not persist: in B the Coptic's ⲁⲙⲁϩⲧⲉ is rendered κατέχω. Among the seven, Ephesus, Pergamum, Thyatira and Philadelphia hold it.
- **ὑπομονή, endurance.** Rev 3:10. Philip 43. It does not persist: B renders it μακροθυμία. Among the seven, Ephesus, Thyatira and Philadelphia hold it.

So the door, the opening and worship are in the Coptic. Rule R chose their Greek word, not their meaning. Worship is held by Philadelphia alone among the seven, and the door and the opening by Philadelphia and Laodicea, whose door is knocked on (Rev 3:20). Holding fast and endurance are held by three or four letters each, and their Greek is rule R's.

The surviving support for Philadelphia, read off these renderings, is therefore:
- the going out and the outside;
- the little;
- the coming down;
- Jerusalem;
- those who say they are Jews;
- love and the name;
- the door, the opening and worship, in the Coptic's meaning.

The first run did not read unit 61's houses "opened" at all: the lemmatizer did not know the form ἠνεῳγμένος. The rerun reads it.

## Defects the run found

- **A rule-R pattern (fixed).** In `layers_v02.py`, κρατ- set aside κρατοῦσιν as if it were the noun κράτος. It is fixed as PHILIP-GREEK v0.3.1, and the ᴿ count rises from 108 to 109. The test was rerun on the fixed layers with the sealed script; A and A0 are unchanged, and B and C move by a few hundredths. The tables above are the rerun.
- **Root conflations in ROOT2 (mended in the rerun).** `custody/root/root2.py` joins οὐσία to οὖς under ουσ (so Philip 2's "estate" met Rev 3:13's "ear"). It also gives the κληρονομ- family the root ονο of ὄνομα, and, found while mending, the root ανο of ἀνομία. These are false links, each of a weight of about 3.4 to 5.4, and they stand in the first run's counts above. The rerun mends them before every root count, in its own script; ROOT2 itself is unchanged (INSTRUMENT-FLOOR.md).
- **The draws.** They are matched on distinct roots, not on pairs (see Result).

## The rerun (PHIL-REL-01c)

The rerun differs from the first run in four ways:
- the root mends above, applied to Philip and to the whole New Testament alike;
- unit 61's ἠνεῳγμένος read as ἀνοίγω;
- persistence as corrected above;
- a positive calibration on literary dependence that is not in dispute.

Seed and draws are as before.

| Rendering | Ephesus | Smyrna | Pergamum | Thyatira | Sardis | Philadelphia | Laodicea | Philadelphia's rank |
|---|---|---|---|---|---|---|---|---|
| A | +3.19 | +0.20 | +1.82 | +1.57 | +1.00 | +1.22 | +0.36 | 4 |
| A0 | +2.54 | +0.39 | +1.24 | +1.37 | +0.99 | +0.89 | +0.49 | 5 |
| B | +0.90 | −0.49 | +0.93 | +0.71 | +0.62 | +0.59 | +0.53 | 5 |
| C | +1.24 | −0.26 | +1.20 | +0.48 | +0.99 | +0.27 | −0.36 | 5 |
| D | −1.54 | −2.13 | −2.35 | −2.23 | −1.92 | −2.13 | −2.47 | 4 |

The eastern calibration, mended:

| Body | the vision's church | rank of that church | first |
|---|---|---|---|
| James | Smyrna | 3 | Laodicea |
| 1 Peter | Pergamum | 5 | Smyrna |
| 2 Peter | Pergamum | 7 | Ephesus |
| Jude | Sardis | 7 | Smyrna |
| Hebrews | Thyatira | 3 | Pergamum |
| 1 John | Ephesus | 5 | Philadelphia |

**The known-dependence calibration.** Each body was read against every other letter of the New Testament as a target (20 targets), with the draws taken outside the letters.

| Body | known partner | rank of the partner | the next four |
|---|---|---|---|
| 2 Peter | Jude | 1 of 20 | 2 Timothy, 1 Timothy, Titus, 2 Thessalonians |
| Jude | 2 Peter | 1 of 20 | Titus, 1 Peter, Philemon, 1 Timothy |
| Colossians | Ephesians | 1 of 20 | Philemon, Philippians, 2 Thessalonians, Romans |
| Ephesians | Colossians | 1 of 20 | Philemon, Romans, Philippians, 2 Corinthians |

The score finds a lexical literary relation every time it is there. The targets in this calibration are whole letters, larger than the church letters of Rev 2–3, and that difference is part of what it calibrates.

The mends move Philip's rank for Philadelphia in A from fifth to fourth and leave the rest. The eastern letters stay spread from third to seventh.

**The reading.** The score sees lexical dependence between whole letters. It does not recover the vision's assignments for any eastern letter, Philip's included. The vision states those assignments as operations of position and role. OPS-01 measures those operations, and its closing operations lean to the assigned church.

## What this leaves

- **The question ChatGPT asked is answered at the floor.** No letter is singled out for Philip, and none is singled out for any eastern letter either. The score is sighted for lexical dependence (the rerun), so the assignments are not relations of that kind. Whether they hold as operations is a question for instruments of operations.
- **What would see the vision's relation is an instrument of operations, not of shared words.** Its test is the frame operations T1–T8, read on the six eastern letters in their Greek, with matched controls from ordinary epistolary convention. That is the other half of ChatGPT's report, still open in PHILIP-FRAME §2.

## Versions

- 2026-12-12: PHIL-REL-01 and 01b, as run.
- 2026-12-12: PHIL-REL-01c after ChatGPT's report on the edition v0.1. Persistence is corrected to the Coptic's meaning (A0 and B), and the specificity of each item across the seven letters is added. The ROOT2 conflations are mended in the rerun, with a third found (κληρονομ- under ανο), and unit 61's "opened" is read. A known-dependence calibration is added. The conclusion on Philip's rank is restated: a failure to recover the assignments leaves open whether the measure misses them or they do not hold.
