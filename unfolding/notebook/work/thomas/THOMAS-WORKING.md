# Thomas: working file toward a standalone

Working file, not a deposit. Opened 2026-12-01. What has been run on the Gospel of Thomas, and what this file adds. Seats: Thomas in Coptic, Nag Hammadi Codex II,2, Coptic SCRIPTORIUM (alexanarch EA-CORPORA-01/15); its Greek fragments (P.Oxy. 1, 654, 655; nh-greek-witnesses); John and Revelation, Nestle 1904.

## T0. What stood before today

T0.1. Notebook §2BK (27 November, 14:47, "detour: gospel of thomas mapped against revelation"). Thirty-six pairs of a saying and verses of Revelation, sealed from memory. 34 of 36 held on their words, against a sealed 24. Twenty-two of the 34 are sayings with no Synoptic counterpart. Three places keep a member of Revelation's configuration that Matthew's form lacks: the high mountain (32), the cargo (76) and paradise (19). One letter, Laodicea, is turned three times (108, 37, 3).

T0.2. Notebook §4.22.2. The 34 rows use 70 verses of Revelation, and 51 of them (73%) are verses the Matthew ledger also uses. BR1 held: 68% for the sayings Matthew does not have. BR2 failed: the excess does not vanish inside regions (51 or more once in 100,000 draws). The cautions stand: rows are spans, and one reader made both lists.

T0.3. #1812 v3.0, section T: the above, in the paper.

## T1. John against Thomas (2026-12-01)

T1.1. The author, 09:49: "note that the gospel of john shows directionality: the doubting thomas episode is a reversal transform of thomas". 09:50: "it is a direct response to a textual tradition without miracles, the supernatural, or the transformation of teaching to flesh and price. named thomas."

T1.2. The received account. A minority reads John's Thomas as polemic: Riley (*Resurrection Reconsidered: Thomas and John in Controversy*, 1995) on the resurrection, DeConick (2001) on soteriology, Pagels (*Beyond Belief*, 2003) on Genesis exegesis. These are three topics, and DeConick holds they need not exclude each other. The prevailing answer is against it. Dunderberg (*The Beloved Disciple in Conflict?*, 2006) holds that the two gospels were written about the same time without knowledge of each other, from shared traditions. Skinner (*John and Thomas: Gospels in Conflict?*, 2009) holds that John's Thomas is one of many uncomprehending characters, disciples and others, so his portrait is no evidence of a polemic. Both sides argue about communities. The question here is about texts: does John's Thomas turn the sayings of the book called Thomas? The books themselves were read only as far as their public pages and abstracts; they are paywalled, and declared as such.

T1.3. What the author's sentence says can be counted. Thomas has no miracle story, no passion, and no blood. John is built on all three. Counted in the seats:

| | Thomas (Coptic) | John (Greek) |
|---|---|---|
| sign | 1: ⲙⲁⲉⲓⲛ, saying 50, "movement and rest" | σημεῖον 17 |
| blood | 0 (ⲥⲛⲟϥ) | αἷμα 6 |
| flesh | 4 (σάρξ as a loan) | σάρξ 13 |
| believe | 1 (πιστεύω as a loan, saying 91) | πιστεύω 69 |
| the side | — | πλευρά 4 (19:34; 20:20, 25, 27) |

The one place Thomas says "believe" is saying 91: "tell us who you are, so that we may believe in you". The answer given there is the answer of saying 5: you test the face of sky and earth and have not known what is before you. John's last word on Thomas is the believing that saying 91 asks for, given without the seeing of saying 5: "blessed are those who have not seen and believed" (20:29). The side Thomas is told to touch (20:27) is the side out of which blood and water came (19:34). The price is where his hand goes.

T1.4. Design. It was sealed before any row was checked: `DESIGN-JT.sealed.md`, sha256 30681721fb675d988405dcfdfb4d8d0aec9fcd9b6638d09bf9f7ed912617de8a. There are nineteen pairs, each a Thomas saying against John's verses, named from memory. Each is typed now as R (reversal: the terms kept and the claim turned) or K (kept). A row holds when its Thomas words stand within four lines of each other in the Coptic, or in the Greek fragments, and its John words stand in the named verses. The type is the reader's call; the check tests only the words. Script: `jt.py`; output: `jt.json`.

T1.5. Result.

| row | Thomas | John | type | held |
|---|---|---|---|---|
| J1 | Prol.: the hidden sayings; Didymos Judas Thomas wrote them | 18:20 in secret I said nothing; 20:24 Thomas called Didymus | R | yes |
| J2 | Prol./1: whoever finds the interpretation will not taste death | 8:51–52 whoever keeps my word will not taste death | K | yes |
| J3 | Prol./1: will not taste death | 11:16 Thomas called Didymus: let us go, that we may die with him | R | yes |
| J4 | 5: know what is before your face; the hidden will be revealed (Greek: ὄψεως, φανερ-) | 20:29 because you have seen you believe; blessed who have not seen | R | yes |
| J5 | 13: Thomas, my mouth cannot say whom you are like; I am not your master | 20:28 my Lord and my God | R | yes |
| J6 | 17: what no eye has seen, no ear heard, no hand touched | 20:25, 27 my hand into his side; bring your hand | R | yes |
| J7 | 24: show us the place where you are, since we must seek it | 14:2–5 a place; Thomas: we do not know where; the way | R | yes |
| J8 | 28: I stood in the midst; in flesh I appeared (Greek) | 20:19, 26 stood in the midst; 1:14 the word became flesh | K | yes |
| J9 | 29: flesh because of spirit, a wonder; wealth dwelling in poverty | 1:14 became flesh and dwelt among us | R | **no** (the seat writes spirit as the abbreviation ⲡⲛⲁ; my key spelled the loan out) |
| J10 | 112: woe to the flesh that hangs on the soul | 6:53–56 unless you eat the flesh | R | **no** (my spelling of "woe"; the seat has ⲟⲩⲟⲉⲓ) |
| J11 | 38: you will seek me and not find me | 7:34; 13:33 | K | by the rule yes; **at the intended saying no**. Saying 38 reads ⲧⲉⲧⲛⲁϩⲉ ⲁⲛ ⲉⲣⲟⲉⲓ, so the negation splits my key, and the hit was at 76–77 |
| J12 | 77: I am the light above all | 8:12 I am the light of the world | K | yes |
| J13 | 13, 108: the bubbling spring; drink from my mouth | 4:14; 7:37 | K | yes |
| J14 | 43: who are you, that you say these things | 8:25 who are you? | K | yes, **at saying 91**: "tell us who you are, so that we may believe in you". Saying 43 spells ⲛⲧⲁⲕ ⲛⲓⲙ |
| J15 | 59: look at the living one while you live | 14:19 | K | yes |
| J16 | 52: twenty-four prophets; you have spoken of the dead | 8:52–53 Abraham died, and the prophets | R | yes |
| J17 | 50: the sign of the father in you: movement and rest | 20:30–31 many other signs, written that you may believe | R | yes |
| J18 | 60: a Samaritan carrying a lamb to eat it | 1:29, 36 the lamb of God; 4:9 the Samaritan | R | **no** (Nestle spells Σαμαρεῖτις; my key was σαμαριτ) |
| J19 | 71: I will destroy this house and no one can build it | 2:19–21 destroy this temple, in three days I will raise it; his body | R | yes |

D1 (sealed: 14 or more) held. The count is 16 of 19 by the rule, or 15 at the intended saying. Every row that failed, failed on my keys and not on the relation, so the three would need resealing to count.

T1.6. Where the reversals stand. The calls were mine and were made before the check (D2). Every pair that falls in a Thomas scene of John was called R: J1, J3, J4, J5, J6 and J7, all holding. So was every pair that falls on flesh, sign and price: J9, J10, J17, J18 and J19, of which three hold. Among the other eight, only J16 was called R. The pattern in John's Thomas scenes:

- Thomas is the book of hidden sayings written by Didymos (prologue). In John, Jesus has said nothing in secret (18:20), and Thomas is "called Didymus" each time he appears (11:16; 20:24; 21:2). The twin name is kept and the secrecy denied.
- In Thomas the one who finds the interpretation will not taste death (prologue, 1). John's Thomas first speaks to propose dying: "let us go, that we may die with him" (11:16).
- Thomas asks, through the disciples, to be shown the place where Jesus is (24); the answer there is the light within a person of light. In John Thomas says "we do not know where you are going" and is answered with a person: "I am the way" (14:5–6). The place is moved from within the hearer to the speaker.
- Thomas is given what no hand has touched (17). In John, Thomas will not believe unless he puts his hand in the side, and he is told to put it there (20:25, 27).
- Thomas's mouth cannot say whom the speaker is like, and the speaker is no master to him (13). In John, Thomas makes the confession the book closes on: "my Lord and my God" (20:28).
- Knowing what is before one's face is the way to what is hidden (5); Thomas's one "believe" asks for exactly this (91). In John, seeing is the lesser way: "blessed are those who have not seen and believed" (20:29).
- Thomas's only "sign" is movement and rest (50). John closes the Thomas scene with signs: "many other signs Jesus did … these are written that you may believe" (20:30–31).

In each the terms are kept and the claim is turned. That is the frame of 4.17.5 with the predicate negated.

T1.7. The composite at John 20:19–29 (D3, sealed). It held.

- John 20:19–29 has three members of Revelation:
  - the one standing in the midst (20:19, 26 ~ Rev 5:6);
  - "my Lord and my God" (20:28 ~ 4:11, "our Lord and God");
  - "be not faithless but faithful" (20:27 ~ 2:10, γίνου πιστός: the only two places).
- It has three members of Thomas that Revelation has nowhere: Didymus, the hand together with the side, and the blessing of those who have not seen.

So the scene was put together from both books. Thomas needs Revelation at its own counterpart (28: ἔστην ἐν μέσῳ). John needs Revelation and Thomas. On the conflation rule, the composite is the later, so the order the scene asks for is Revelation, then Thomas, then John. The rule decides direction only where the members cannot be had from one source. Here they cannot: Revelation has no Didymus and no hand in the side, and Thomas has no "be faithful", no Lord-and-God, and no blood.

T1.8. Specificity, against Skinner (D4, sealed). This prediction failed.

- John's three Thomas speeches each pair with a Thomas saying whose words hold: 11:16 with the prologue, 14:5 with saying 24, 20:25 and 28 with sayings 17 and 13. Three of three.
- The control was the speeches of John's other uncomprehending characters, with a counterpart named before the check. I sealed 2 or fewer of 7. **Four of seven pair:**
  - Nicodemus, how can one be born when old (3:4), with saying 4, the old man who asks the child of seven days;
  - the Samaritan woman, the well is deep (4:11), with saying 74, many around the trough and nothing in the well;
  - Martha, the resurrection on the last day (11:24), with saying 51, the rest of the dead and the new world have come;
  - Philip, show us the Father (14:8), with saying 15, the one not born of woman is your Father.
- The three named "none" stay none: Nicodemus 3:9, Peter 13:8 and Peter 13:37.

What the failure leaves. Skinner's observation is that Thomas misunderstands like everyone else in John. The check does not dissolve it, and it does not confine Thomas to the Thomas scenes either: four of John's other misunderstandings also stand at Thomas sayings. One reading is that John answers the book of Thomas throughout its scenes of misunderstanding, not in the Thomas scenes alone. That is the author's sentence of 09:50 taken at its width: a direct response to a textual tradition. The other reading is that one reader, from memory, can find a Thomas counterpart for many a sentence in John. Only a baseline separates the two, and it is owed. The baseline: the same naming done for speeches chosen at random in John, and for a book that should not pair, at the same rate.

T1.9. What this is and is not. These are nineteen pairs and seven controls, named from memory, by one reader, checked for their words. The R and K calls are the reader's. The direction comes from one rule, conflation, applied to one scene (T1.7), and from the shape of the reversals, which by itself does not decide which text turned which (T1.6). Turned terms can be read either way. What decides the order in T1.7 is that John's scene needs two books.

## T2. Owed, in order

1. Reseal J9, J10 and J18 with the seated spellings and rerun them. Report them as resealed rows, not as the sealed ones.
2. The baseline for T1.8: random John speeches, and a non-pairing control book, named at the same rate.
3. A second reader's sealed Thomas lists, for both Revelation and John. This is the forking-paths problem of 4.22.1.
4. John 20 read through with Revelation 5 (the weeping, none found worthy, "do not weep", the one standing; runs.json "the seer's part given to Mary and to Thomas"). Mary's half of the scene against Thomas 114 and 21.
5. The generating law for Thomas over all seven letters, starting with Laodicea.
6. Matthew 13 with Thomas as a layer.
7. A full map of the 114 sayings by the seated Coptic, read in order, each with Revelation, John and the Synoptics or none. That map is the body of the standalone.
