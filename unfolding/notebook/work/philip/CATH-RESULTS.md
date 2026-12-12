# CATH-01 to CATH-03: Philip's language and themes between the Catholic and the Pauline letters

*12 December 2026. TACHYON (Claude Opus 5.5) at the direction of Lee Sharks. Custody 5.19gt. Working file.*

Lee Sharks, 2026-12-12 03:41: "okay. but none of them really strongly match their letter. what we need is a comparison establishing its difference vs the catholic and pauline epistles, by language and theme. does it belong with the catholic epistles more than its been conceived or given credit for?"

Three tests, each sealed before it ran:
- **CATH-01** (`philip_catholic_test.py`, sealed 935a9b6).
- **CATH-02** (`philip_catholic_test2.py`, cfa2173), added after CATH-01's result.
- **CATH-03** (`philip_fronts_test.py`, 60cd4b9), added after CATH-02's.

Results are in `CATH-01-results.json`, `CATH-02-results.json` and `CATH-03-results.json`.

## The conventional reading

The convention reads NHC II,3 as a Valentinian anthology, and reads its New Testament through what it quotes and echoes. That is Paul, John and Matthew:
- **Paul:** "flesh and blood will not inherit the kingdom" (1 Cor 15:50, unit 17); "love builds" (1 Cor 8:1, unit 86).
- **John:** "whoever does not eat my flesh and drink my blood" (John 6:53, unit 17); "the truth will make you free" (John 8:32, unit 95).
- **Matthew:** 3:10, 3:15, 6:6, 15:13 and 27:46 (units 95, 71, 54, 97, 56).
- **The one Catholic echo:** "love covers a multitude of sins" (unit 86), which is 1 Pet 4:8 and Jas 5:20 as much as Prov 10:12.

On that reading, the letters Philip keeps company with are Paul's.

## What is measured

Two measures, both of the whole body:
- **Language:** the roots of its content words (ROOT2).
- **Theme:** the Louw–Nida domains of its content words. The function domains (relations, discourse referentials, names) are left out.

Every text is lemmatized the same way, through the forms of the New Testament.

Philip is read in two renderings:
- **C:** the witnessed and read Greek, without the rule-R words. Rule R chose words from the eastern letters and Revelation, so those words would lean the result east by construction.
- **D:** the Greek words the Coptic itself carries, which no choice of this edition made.

The frame and the fills are left out of both.

## CATH-01: the Catholic–Pauline axis

The index is a log-odds of the Catholic letters against the Pauline: above zero leans Catholic, below zero Pauline. It is calibrated on the twenty letters, each placed with its own book left out of the training. The axis separates the groups imperfectly (AUC 0.78 for language and 0.82 for theme). Five Catholic letters stand above every Pauline letter. 1 Peter and 1 John fall among Paul's letters.

| Text | language | theme |
|---|---|---|
| **Philip, C** | **+0.33** [0.21, 0.45] | **+0.23** [0.07, 0.38] |
| **Philip, D** | −0.06 [−0.36, 0.23] | **+0.31** [0.06, 0.58] |
| the Pauline letters (range) | −0.38 to +0.02 | −0.32 to +0.06 |
| the Catholic letters (range) | −0.40 to +1.02 | −0.60 to +0.51 |
| 2 Peter | +0.36 | +0.51 |
| Hebrews | +0.17 | +0.08 |
| Barnabas | +0.38 | +0.12 |
| 1 Clement | +0.22 | +0.05 |
| Ignatius (seven letters) | −0.37 to +0.14 | −0.41 to +0.12 |
| Matthew, Mark, Luke | +0.50, +0.44, +0.40 | +0.39, +0.34, +0.26 |
| John | +0.81 | +0.43 |
| Revelation | +0.45 | +0.81 |

Brackets are 95% intervals from resampling Philip's 97 units.

**Philip's language and themes stand outside the range of every Pauline letter, on the non-Pauline side, by more than its interval.** Its language sits with 2 Peter and Barnabas, and its themes with James and Jude. The Coptic's own Greek words lean Catholic in theme. In language they are neither.

What carries the lean (rendering C):
- **The Catholic side, in language:** εἰμί (the copula, 256 times), κόσμος, υἱός, ποιέω, ἀλήθεια, ἀγάπη, ὁράω, πατήρ, ὕδωρ.
- **The Pauline side, in language:** πᾶς, ἄνθρωπος, δύναμις, πνεῦμα, γίνομαι, δύναμαι, ἄλλος, γυνή, δοῦλος, θνητός.
- **The Catholic side, in themes:** places and the world (LN 1), moral qualities (88), motion (15), physical events (14), natural substances (2).
- **The Pauline side, in themes:** quantity (59), people (9), the processes of life (23), communication (33).

The axis is a Pauline-against-the-rest axis as much as a Catholic one. The Gospels and Revelation fall on its Catholic side too, and two of the Catholic letters fall on its Pauline side. So CATH-01 shows that Philip is not Pauline in language or theme. It does not show that Philip is Catholic.

## CATH-02: the nearest of eight groups

The groups are the Catholic letters, the Pauline letters, the Synoptics, John, Acts, Revelation, Hebrews and the Apostolic Fathers. Each group is drawn 200 times, at 2,000 content tokens a draw, so group size does not decide. Language is compared on rarity-weighted roots and theme on domain proportions. Calibrated on the letters and the Synoptics, the measure places a text in its own group 87% of the time by language and 61% by theme. Paul's letters and the Synoptics are placed well. The Catholic letters are placed poorly: James, 1 Peter and 1 John go elsewhere.

Philip's nearest groups (C), with the spread of a group's draws about 0.017:
- **Language:** John (0.552), the Apostolic Fathers (0.547), Paul (0.517), the Synoptics (0.510), the Catholic letters (0.500).
- **Theme:** the Apostolic Fathers (0.839), the Catholic letters (0.814), Paul (0.808), Hebrews (0.786).

D, the Coptic's own Greek:
- **Language:** Paul (0.285), the Apostolic Fathers (0.275), the Catholic letters (0.272).
- **Theme:** the Apostolic Fathers (0.725), Hebrews (0.723), the Catholic letters (0.717), Paul (0.690).

**Philip's vocabulary is nearest John's Gospel, and its themes are nearest the letters of the Apostolic Fathers.** In theme the Catholic letters come second, ahead of Paul. In the edition's Greek the gap is within the spread; in the Coptic's own Greek it is about a spread and a half.

## CATH-03: the vision's two fronts

*The Unfinished Original* does not make the Catholic letters a group of their own. They are the eastern front, the letters filed by name, with Matthew and John beyond them. The western front is Paul's letters, filed by place, with Luke and Mark beyond them.

**The fronts are not word families by this measure.** Placed with their own book left out, the books land on their own front 68% of the time by language and 56% by theme, and most of the eastern books land west. So the comparison below carries little instrumental weight.

| Philip | East | West |
|---|---|---|
| C, all books, language | **0.578** | 0.556 |
| C, all books, theme | 0.780 | **0.798** |
| C, letters only, language | 0.519 | 0.514 |
| C, letters only, theme | 0.820 | 0.809 |
| D, letters only, language | 0.264 | **0.283** |
| D, letters only, theme | **0.731** | 0.692 |

Over the whole fronts, Philip's language leans east, by its John, and its themes lean west. Letters against letters, the edition's Greek does not choose. The Coptic's own Greek leans to the eastern letters in theme, by about two and a half spreads, and to Paul's in language.

## The answer, at this floor

**It is less Pauline than the convention credits.** Its citations are Paul's, John's and Matthew's. Its language and themes, taken whole, stand outside every Pauline letter (CATH-01).

**The pull away from Paul is John's and the next generation's, more than the Catholic letters' as a block.**
- By vocabulary Philip is nearest John's Gospel. Its strongest words on the axis are John's: κόσμος, ἀλήθεια, ἀγάπη, υἱός, πατήρ, ὕδωρ.
- By theme it is nearest the Apostolic Fathers' letters, and then the Catholic letters.

**Where the evidence is cleanest, the Catholic side wins on theme.** That is in the Greek the Coptic itself carries:
- against Paul on the axis (+0.31, interval clear of zero);
- among the groups (Catholic ahead of Paul);
- between the fronts (the eastern letters ahead of the western).

**The Catholic letters do not hang together as a family by this measure.** That is true even for their own members: 1 Peter and 1 John fall among Paul's letters on the axis, and James, 1 Peter and 1 John are placed elsewhere among the eight groups. A text cannot be shown to belong to a group the measure cannot recover. In that sense the question is outrun by its own category. The grouping the measure does recover is Paul's.

## Limits

- **Words and domains, not syntax, roles, order or form.** The epistolary features of PHILIP-GREEK §3.2 are not measured here.
- **The edition's Greek was composed under rule 1.** The words read by sense are this edition's choices, and D is the check on them.
- **ROOT2's two false links** (INSTRUMENT-FLOOR.md) stand in the counts.
- **Three tests, run in sequence, each added after the last one's result.** Each was sealed before it ran. They are reported together, and none is tuned after its run.
