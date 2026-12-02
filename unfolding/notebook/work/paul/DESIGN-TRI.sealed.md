# DESIGN-TRI — the letters of Peter, James, John and Jude as intermediaries between Revelation and Paul (sealed before any count)

Sealed 2026-12-01, before any count. Working file PAUL-WORKING.md, P10. Script tri.py, bound to this hash.

The author, 23:37: "on this citation reading, and given what we found in peter, were going to have to triangulate the epistles of peter, james, and john - which we know work more linguistically directly with rev - as intermediary transforms. worth a try."

## The anchors (fixed before the count, from P2–P8)

Twenty places where a letter of Paul's nine and Revelation were read together. Each is given as Revelation verses / Paul verses.
A1 greeting: Rev 1:4 / Gal 1:3 · A2 the deed for sins: Rev 1:5 / Gal 1:4 · A3 doxology: Rev 1:6 / Gal 1:5 · A4 firstborn of the dead: Rev 1:5 / Col 1:18 · A5 the works: Rev 2:2, 2:19 / 1 Thess 1:3 · A6 the searcher: Rev 2:23 / Rom 8:27 · A7 the recompense: Rev 2:23 / Rom 2:6 · A8 time to repent: Rev 2:21 / Rom 2:4 · A9 thief and watch: Rev 3:2–3, 16:15 / 1 Thess 5:2–6 · A10 trumpet, cloud, caught up: Rev 4:1, 11:12, 12:5 / 1 Thess 4:16–17 · A11 woman in labour: Rev 12:2 / 1 Thess 5:3 · A12 perdition and the signs of the lie: Rev 13:13–14, 17:8 / 2 Thess 2:3–9 · A13 pillar: Rev 3:12 / Gal 2:9 · A14 tree, curse, nations: Rev 22:2–3 / Gal 3:13–14 · A15 the excluded and inheritance: Rev 21:7–8 / Gal 5:19–21 · A16 labour, birth, persecution: Rev 12:2–13 / Gal 4:19–29 · A17 teaching and stumbling block: Rev 2:14 / Rom 16:17 · A18 tribulation and poverty: Rev 2:9 / 2 Cor 8:2 · A19 deceiving and fornication: Rev 2:20 / 1 Cor 6:9 · A20 the curse on altering: Rev 22:16–19 / Gal 1:8–9.

## Instrument

Lemma families of MACULA Nestle 1904 (the family rule of scripts/rel.py), content words only. A family is *marked* if it stands in 120 or fewer verses of the New Testament. For each anchor: S = the marked families shared by the Revelation verses and the Paul verses. The catholic corpus K = James, 1–2 Peter, 1–3 John, Jude. For each anchor, the *best window* is the run of three consecutive verses in one book of K holding the most members of S (ties: the window holding fewest families outside S, then the earliest).

Each anchor is classed:
- **through**: every member of S stands in the best window (a path Revelation → K → Paul is not ruled out by vocabulary);
- **past**: Paul shares at least one member of S with Revelation that the best window lacks (Paul has Revelation's matter that the intermediary does not carry);
- **none**: S is empty (the anchor is configurational; this instrument cannot see it).
For each anchor the families Paul shares with the best window and not with Revelation are listed (what an intermediary would add).

## Predictions

Q1. At least five of the twenty anchors are *through*.
Q2. Of the anchors that are not *none*, at least half are *past*.
Q3 (described). Which book of K is best for each anchor, and whether one position carries most of them.

Nothing here bears on direction between K and Paul or K and Revelation. Counts are reported as they fall.
