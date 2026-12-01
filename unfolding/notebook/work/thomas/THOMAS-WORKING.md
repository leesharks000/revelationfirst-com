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

D1 (sealed: 14 or more) held. The count is 16 of 19 by the rule, or 14 at the intended saying: J11 and J14 both hit sayings other than the one named. This was corrected at the review of 10:54 (T4); the earlier figure of 15 had counted J14's hit at 91. Every row that failed, failed on my keys and not on the relation, so the three would need resealing to count.

T1.6. Where the reversals stand. The calls were mine and were made before the check (D2). Every pair that falls in a Thomas scene of John was called R: J1, J3, J4, J5, J6 and J7, all holding. So was every pair that falls on flesh, sign and price: J9, J10, J17, J18 and J19, of which three hold. Among the other eight, only J16 was called R. The pattern in John's Thomas scenes:

- Thomas is the book of hidden sayings written by Didymos (prologue). In John, Jesus has said nothing in secret (18:20), and Thomas is "called Didymus" each time he appears (11:16; 20:24; 21:2). The twin name is kept and the secrecy denied.
- In Thomas the one who finds the interpretation will not taste death (prologue, 1). John's Thomas first speaks to propose dying: "let us go, that we may die with him" (11:16).
- Thomas asks, through the disciples, to be shown the place where Jesus is (24); the answer there is the light within a person of light. In John Thomas says "we do not know where you are going" and is answered with a person: "I am the way" (14:5–6). The place is moved from within the hearer to the speaker.
- Thomas is given what no hand has touched (17). In John, Thomas will not believe unless he puts his hand in the side, and he is told to put it there (20:25, 27).
- Thomas's mouth cannot say whom the speaker is like, and the speaker is no master to him (13). In John, Thomas makes the confession the book closes on: "my Lord and my God" (20:28).
- Knowing what is before one's face is the way to what is hidden (5); Thomas's one "believe" asks for exactly this (91). In John, seeing is the lesser way: "blessed are those who have not seen and believed" (20:29).
- Thomas's only "sign" is movement and rest (50). John closes the Thomas scene with signs: "many other signs Jesus did … these are written that you may believe" (20:30–31).

In each the terms are kept and the claim is turned. That is the frame of 4.17.5 with the predicate negated.

T1.7. The composite at John 20:19–29 (D3, sealed). It held as sealed. Corrected at the review of 10:54 (T4): its members are of two kinds, and only one kind is a lexical composite.

- **Revelation's members** (lexical, three): the one standing in the midst (20:19, 26 ~ Rev 5:6); "my Lord and my God" (20:28 ~ 4:11, "our Lord and God"); "be not faithless but faithful" (20:27 ~ 2:10, γίνου πιστός; the only two places).
- **Thomas's members, lexical** (one): the name Didymus, which Revelation has nowhere. "The hand" is not a Thomas member that Revelation lacks: χείρ is in Revelation often. The sealed check paired it with πλευρά, and the side is John's own: Thomas has no side.
- **Thomas's members, transformational** (two): what no hand has touched (17) turned into the hand put into the side; knowing what is before the face (5) turned into the blessing of those who have not seen. These are not in Thomas as words. They are John's results, and the operator that connects them to Thomas (INVERT) is part of the evidence for them, not a given.

So the lexical composite rests on Revelation's three and Thomas's one, and the one is a name, which tradition could carry without the book. The transformational composite is stronger in kind and weaker in proof: it needs the operator shown, and §T1.6's reversals are the showing. Taken together, the scene needs Revelation by its words and Thomas by its words at one point and by its claims at two. That is enough to say John answers both. It is not enough to make the conflation rule decide the order alone. Thomas needs Revelation at its own counterpart (28: ἔστην ἐν μέσῳ). The order Revelation, Thomas, John is what the lexical and transformational evidence together point to; the name alone would not.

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

T1.10. The state of T1 after T2 and T4, stated plainly (the reviews of 11:29). On the pairing rate, the Thomas scenes are not distinguishable from any other speech in John (T2: 3 of 3 against a base of about a third, p 0.05 to 0.08). They are distinguished by two things:
- the reversals (T1.6), which are this reader's calls and need the blind second reader before they carry anything;
- the composite (T1.7), whose lexical members are checked words (Revelation's three and the name Didymus), but which T4 showed does not decide the order alone.

Until the second reader has typed the reversals, the John–Thomas argument is on hold. The compositional account (T7) does not depend on it.

## T2. The random speech baseline (2026-12-01, 10:40)

T2.1. The author: "lets run the random speech baseline". Thirty verses of John containing a verb of saying were drawn with a fixed seed (20261201) from the 400 such verses left after the eleven already tested (`baseline-draw.json`). The speaker of each was read, and a Thomas counterpart named from memory, or none. All of it was sealed before any Thomas line was looked at (`DESIGN-BASELINE.sealed.md`, sha256 55bf91b6b79281981ee56e5b6124bde751a3cc1610f816a6f5145ac96299515b). It was then checked by the rule of T1.4 (`baseline.py`, `baseline.json`). One key, for 16:19, used saying 38's seated spelling, which had been seen at J11. That is disclosed in the seal.

T2.2. Result. Eleven of the thirty verses were given a counterpart; nineteen were "none". **Ten of thirty pair (33%)**, against a sealed 8 or fewer: B1 failed. Among speeches by characters other than Jesus or the narrator, **5 of 14 pair (36%)**, against a sealed 3 or fewer: B2 failed. The seal's text says "of 15"; its table gives 14. Each hit was looked at in the seat and is the saying named: 46, John the Baptist (3:26); 13, the spring (4:10); 6, fasting and alms (6:28); 99, the brothers and the mother (7:3); 2, marvelling (7:21); 50, whence you came (8:14); 105, the son of a harlot (8:41); 22, a hand for a hand, a foot for a foot (13:9); 61, the things of my father (16:15); 38, you will seek me (16:19). 92 against 16:4 did not hold.

T2.3. What it does to T1.8.

| set | pair | rate |
|---|---|---|
| John's Thomas speeches | 3 of 3 | 100% |
| the other uncomprehending characters (controls) | 4 of 7 | 57% |
| random speeches, other speakers | 5 of 14 | 36% |
| random speeches, all | 10 of 30 | 33% |

One reader naming from memory finds a Thomas counterpart whose words hold for about a third of John's speeches. That is the base rate. The controls do not stand clear of it: 4 of 7 against 5 of 14, one-sided Fisher p = 0.32. The Thomas speeches stand at the edge of it: 3 of 3 against 5 of 14, p = 0.08; against all thirty, p = 0.05. With three speeches nothing is decided by the rate. So the rate does not carry the Thomas scenes. What carries them is what T1 found beside the rate: every Thomas-scene pair is a reversal of a named Thomas saying (T1.6), and the scene at 20:19–29 is a composite that needs both books (T1.7). The baseline pairs were not typed for reversal. That typing has to be done blind, by a second reader, on both sets.

T2.4. The base rate is a finding of its own. A third of John's speeches stand at a Thomas saying, as one reader names them. That says how much the two books share, and it is a ceiling on any argument from pairing alone.

## T3. Thomas against Revelation: a taxonomy, and what in Revelation can tell direction (2026-12-01, 10:40)

T3.1. The author, 10:40: "lets run more on revelation, distiguish a transform taxonomy in terms of thomas, see if theres anything that can tell direction from rev". 10:43: "thomas puts them in a bind either way. either they have to admit that a majority of nt texts and others seem to be drawing on rev, or they have to admit rev is drawing on a gnostic gospel. either way."

T3.2. Design sealed before any check (`DESIGN-REVDIR.sealed.md`, sha256 6d318ea4a205dda52b201273e5d202508c16e3e0f70d47734e4ec671da8d882c); script `revdir.py`, output `revdir.json`. Disclosed in the seal: three Coptic strings used as keys had been seen while checking the John run.

T3.3. The taxonomy, over the 34 rows of §2BK that held. These are the reader's calls, sealed.

| operator | what it does | rows | n |
|---|---|---|---|
| KEEP | the terms and the claim carried | 2, 4, the ear, 10, 13, 16, 21 (sickle), 32, 62, 64, 88, 93, 104 | 13 |
| DENARRATE | a member of a vision scene made a saying or parable | Prol., 19, 23, 28, 52, 56/80, 60, 61, 75, 98 | 10 |
| INVERT | the terms kept, the claim turned | 3, 37, 76, 83/84, 108, 114 | 6 |
| MODE | the end moved to now | 11, 18, 51, 111 | 4 |
| INWARD | what is above moved within | 77 | 1 |

Twenty-one of the 34 change something. The changes take a fixed direction from vision to saying: the scene becomes an utterance (DENARRATE), the future becomes the present (MODE), the claim is negated (INVERT), the heaven moves within (INWARD). No row adds a scene, a time to come, or a place above to what Revelation has. Stated as the calls stand, not tested: each call could be read the other way, as Revelation dramatizing a saying.

T3.4. R1, vocabulary. Fourteen lemmas are Greek loans in Thomas shared with the Revelation verses of their rows, each counted per 1,000 words (Revelation 9,832 words; Thomas 6,776 seated units). As run, 10 of 14 are denser in Revelation and the sealed two thirds held. **But the count for παράδεισος was wrong.** The script transliterated ει; the seat spells ⲡⲁⲣⲁⲇⲓⲥⲟⲥ, once. Corrected, Thomas is the denser for it (0.15 against 0.10), and the count is **9 of 14, below the sealed two thirds: failed.** Denser in Revelation: πηγή, μυστήριον, εἰκών (barely), μαργαρίτης, πόλεμος, προφήτης, ἄγγελος, νυμφίος, πόλις. Denser in Thomas: παράδεισος, ἀρχή, ἀνάπαυσις, πτῶμα, καρπός. The second list is Thomas's own vocabulary: the beginning, the rest, the corpse, the fruit. It is the furniture Thomas turned into its own terms, which is the INVERT and MODE rows again. R1 was the weakest test and tells little either way.

T3.5. R2, who corrects whom. This held.

- (a) In five rows, Thomas sets out a Revelation-shaped expectation as someone's question or claim and corrects it. All five hold on the seat:
  - 3: "if those who lead you say to you: see, the kingdom is in the sky";
  - 18: "tell us how our end will be"; answered, stand in the beginning;
  - 37: "when will you appear to us"; answered, undress without shame;
  - 51: "when will the rest of the dead come, and when the new world"; answered, what you look for has come;
  - 52: "twenty-four prophets spoke in Israel"; answered, you have left the living one and spoken of the dead.
- (b) Revelation's quoted positions number eight in the letters and Babylon. Two pair with a Thomas saying on words, as named before the check:
  - 3:1, Sardis: "you have a name that you live, and you are dead", against Thomas 11, "the dead are not alive, and the living will not die";
  - 3:17, Laodicea: "you say: I am rich, I have grown rich, I need nothing", against Thomas 81, "whoever has become rich, let them reign". The answer comes at 3:21: the throne is given to the one who conquers.
- The review of 10:54 asked for a third proposition, the one with directional force: that Thomas's corrections keep members of Revelation's configuration that distinguish it from other expressions of the same expectation. This was checked across the New Testament (Nestle 1904), not sealed in advance:
  - 37: garments and shame together stand only at Rev 3:18 and 16:15. The second of these is the coming as a thief, so it is also the appearing.
  - 18: ἀρχὴ καὶ τέλος stands only at Rev 21:6 and 22:13.
  - 52: twenty-four stands only in Revelation (4:4, 4:10, 5:8, 11:16, 19:4).
  - 51: the rest (ἀναπα-) with the dead stands only at Rev 14:13.
  - 3 does not hold. Kingdom with sea is Matt 13:47, the net, and not Revelation.
  - So four of the five corrections keep a configuration that, within the New Testament, only Revelation has. That holds only inside the New Testament. Across the seated Jewish books (T5) every one of the four stands outside it; Revelation remains the nearer locus at 37 and 51, and not at 18 and 52.
- So it runs five to two. Thomas answers Revelation's expectation as a question put to it five times. Revelation rebukes a position shaped like a Thomas saying twice, both in the letters. That is the author's bind, in the text. The five are the horn on which Thomas draws on Revelation. The two are the horn on which Revelation answers a Thomasine position: a church that says it lives and is rich and needs nothing, told it is dead and poor. The two would make the letters to Sardis and Laodicea the earliest witness to the Thomas position, and Revelation the earliest text to argue with it.

T3.6. R3, order. Spearman's rho, Thomas saying number against Revelation verse order, over the 34 rows: **0.313**. The seal was |rho| < 0.3, so this **failed**, narrowly; t ≈ 1.86 on 32 degrees of freedom, p ≈ 0.07. Thomas runs weakly in Revelation's order. Its early sayings go to Revelation's early chapters more often than chance would have them do. That is not enough to say it was excerpted in sequence, and it is too much to ignore. A test sealed before running would see whether it holds inside the letters and the close.

T3.7. R4, the composite, the rule that decided John 20, applied to the Synoptic-shared rows. A saying is a composite when it holds a member that is in Revelation and not in the Synoptic parallel, and a member that is in the parallel and in Revelation nowhere. **3 of 5 hold, against a sealed 4: failed.**

- Saying 3. Revelation's poverty (3:17) and Luke's "the kingdom is within you" (17:21; ἐντός is nowhere in Revelation). Composite.
- Saying 21. Revelation's sickle "in his hand" (14:14) and Mark's "at once" (4:29; εὐθύς is nowhere in Revelation). Composite.
- Saying 76. Revelation's cargo and Matthew's one pearl found. Composite, but the cargo is a relation and not a word (γόμος, φορτίον), so this one is weaker than the other two.
- Saying 32 fails. Matthew's "cannot be hidden" has a counterpart in Revelation after all: the kings hide (6:15–16).
- Saying 16 fails on my key. "House" as οἰκ- matched οἰκουμένη (3:10; 12:9; 16:14). Revelation has no οἶκος, but that is post hoc and is not counted.

On 32, the review of 10:54 is right that a shared root is not a shared member: Revelation's kings hide themselves (6:15–16), and Matthew's city cannot be hidden. The relational member, the impossibility of concealing a city, is in Revelation nowhere. That is post hoc and not counted, as with 16.

By the rule, then, three sayings of Thomas are later than both Revelation and a Synoptic Gospel (Luke at 3, Mark at 21, Matthew at 76). The rule puts John after Thomas at 20:19–29 (T1.7). The chain the rule allows, where it applies: Revelation, then a Synoptic Gospel, then Thomas at these sayings, then John at the Thomas scene. On the received dating, Thomas taking from the Synoptics is the dependence view of the long dispute. Here it comes with Revelation beside it, and with Revelation before both.

After T5 (the reviews of 11:29): **the composite rule no longer gives an order at 3, 21 or 76.**
- At 21, the Revelation member "in his hand" stands in the Genesis Apocryphon (1Q20 15:10).
- At 76, the cargo's word is not Revelation's.
- At 3, the poverty was never distinctive.

Each of the three Revelation members has a home outside Revelation, so none of them now needs Revelation. The rule gave an order at three sayings, and T5 broke it at all three. What remains for direction at these sayings is the configurational argument (T3.5) and the operators (T3.3).

T3.8. What can tell direction from Revelation, as it stands now:
- **The composite rule** decides where a member cannot be had from one source. As run here, it gave Revelation → Thomas at 3, 21 and 76 (with a Synoptic), and Revelation and Thomas → John at 20:19–29. After T5 it gives no order at 3, 21 or 76 (see above), and after T4 the John scene's order rests on the lexical and transformational members together. It remains the one instrument that can give an order, and at present it gives none by itself.
- **Who corrects whom** gives five to two. It does not give an order by itself: a correction presupposes what it corrects, but the presupposed position need not be written in the other book. It does give the shape of the bind, and it locates the reverse horn exactly: Sardis and Laodicea.
- **The operators** run one way, vision to saying. That is a description of the calls, not a test.
- **Vocabulary and order** tell little: R1 failed and R3 is weak.

T3.9. What this is and is not. One reader's calls and lists, checked for their words; the cautions of 4.22.1 stand. The composite rule is the strongest instrument here. It needs members checked as words on every side, with absences checked against the whole of Revelation, as 32 showed. And it needs more rows than five.

## T4. The review of 10:54, checked

The author pasted a review of this file. Claim by claim:

- **J11 and J14 both hit unintended sayings, so 14 at the intended saying, not 15.** Checked: saying 43 spells ⲛⲧⲁⲕ ⲛⲓⲙ, so J14's only hit is 91. Correct; written into T1.5.
- **The composite at 20:19–29 mixes a lexical member with transformational ones; Thomas has no wounded side.** Checked. Thomas has no side, and Revelation has χείρ in many verses. So the only lexical Thomas member Revelation lacks is Didymus. Correct; T1.7 rewritten.
- **Saying 32: the active hiding of persons is not the concealment of a city.** Correct as a reading. It is post hoc and not counted; written into T3.7.
- **The correction instrument needs a third proposition: kept members that distinguish Revelation's configuration.** Run across the New Testament: 4 of 5 hold. Written into T3.5.
- **The reverse horn: the unit is the whole Laodicean letter against Thomas's distributed configuration (3, 37, 108, and now 81). The alternative is that Revelation answers a position later attested in Thomas without knowing the finished book.** Both taken into the owed list. A position and the book in which it survives are distinct chronological questions.
- **Distinguish KEEP from INVERT among the baseline speeches, with a second reader typing blind and naming the purpose unprompted, as in the Community Rule run.** Owed; it cannot be done by this reader, who knows the hypothesis.
- **The review's own proposals, recorded as its own:**
  - the architecture of three operations: Matthew narrativizes, Thomas denarrates and internalizes, John embodies and reverses. Marked there as proposed, not an established sequence;
  - the purpose of Thomas's transforms: the conversion of eschatological expectation into present interpretive availability;
  - the strongest hypothesis: John makes the person named Thomas give up the epistemology of the book named Thomas, as #1819 makes Peter the Community Rule embodied. It is a textual authority made into a character, which is the author's 09:49–09:50 claim given a mechanism.
- The review says it read the whole file and did not rerun the scripts. It asks nothing that was not checkable here.

## T5. Thomas against Philo, the Scrolls, the Septuagint and the rest (2026-12-01, 10:59)

T5.1. The author, 10:59: "and we need to check thomas against philo, dss, and so on".

T5.2. The received account first. Readers of Thomas have long set its standing one, its single ones and its male-and-female beside Philo and the Judaism of Alexandria, and its light beside the Qumran sons of light. On that account Thomas is a sayings collection with a Jewish-Hellenistic interior, and Revelation does not come into it. The run asks two things of that account. (A) Can Thomas have the members of T3.5 and T3.7 from these books without Revelation? (B) Where does Thomas's own furniture, the part Revelation lacks, stand?

T5.3. Design sealed before any run (`DESIGN-JEWISH.sealed.md`, sha256 bdff01babf085a25934c29624c6380f1538d3ac16f49da3bbd26ca1b225ba7b3); script `jewish.py`, output `jewish.json`. Seats as on disk:
- the Septuagint (Swete), Philo (31 works), Josephus (AJ, BJ, CA, Vita), the non-biblical Scrolls (Hebrew and Aramaic, line-tagged);
- Charles's Testaments and Geffcken's Sibyllines, both as Greek OCR;
- 4 Ezra (Violet), read by hand for one row.
- Declared not keyable: 1 Enoch (Ge'ez), the Hermetica (unreadable Greek OCR). Josephus is read as a source, not a control (14:16, 27 Nov).
- Disclosed in the seal: three outside loci were in the reader's memory before the run (AJ 8.280, Sirach 38:23, 4 Ezra 14:45), and the last was seen in the seat while checking its format.

T5.4. Part A, the way out of the bind. **Both predictions held.** All six configurations stand outside the New Testament (sealed: 4 or more), and Philo carries five (sealed: 3 or more). Read hit by hit:

| row | outside, read | nearer to Thomas (a call) |
|---|---|---|
| A1 (37) garment with shame | Hos 2:9 (the garments taken so as not to cover shame); Sir 29:21; Exod 22:26–27, "the garment of his shame", which Philo makes the λόγος covering the shames of life (Somn 1.92–109); 1QS 7:12–14, walking naked or the hand out from under the garment so that the nakedness is seen, punished | **Revelation.** 3:18 and 16:15 carry seeing, nakedness and shame together with the appearing, as 37 asks "when will you appear". No outside locus has the appearing. 1QS 7 is the same act turned: there exposure is punished, in Thomas undressing without shame is the condition of seeing. |
| A2 (18) beginning and end | Wis 7:18 (the beginning, end and middle of times, given as knowledge); Philo, Plant 93 (God the beginning and end of all), Opif 82, Migr 56, Spec 1.29, 1.157; Josephus AJ 8.280 (God the beginning and end of all) | **Wisdom 7.** Thomas 18 is not a divine self-name. It is knowing the end by standing in the beginning, and Wisdom 7:17–18 is knowledge of beginning and end given to the one who seeks it. Revelation's 21:6 and 22:13 are God speaking. |
| A3 (52) twenty-four | The number is everywhere (24,000 dead, Num 25:9; the twenty-four priestly courses, AJ 7.365; fingers; years). As a body of prophetic speech, only 4 Ezra 14:45: the twenty-four books to be laid open (in the versions; the Latin number is unstable in Violet's apparatus) | **4 Ezra.** Thomas's twenty-four prophets "spoke in Israel"; 4 Ezra's twenty-four are the books. Revelation's twenty-four are elders who fall and sing. The courses (1 Chr 24, AJ 7.365) are the elders' own usual source. |
| A4 (51) rest of the dead | Sir 38:23 ἐν ἀναπαύσει νεκροῦ, the very phrase; Wis 4:7; Job 3:23 LXX (death is rest for a man); Josephus BJ 7.349 (Eleazar: souls freed of the body have rest), 4.385, 5.454, 5.515 | **Split.** The phrase is Sirach's: Thomas's ⲧⲁⲛⲁⲡⲁⲩⲥⲓⲥ ⲛⲛⲉⲧⲙⲟⲟⲩⲧ is ἡ ἀνάπαυσις τῶν νεκρῶν. The pairing with the new world, the other half of the question, is Revelation's alone here (14:13 with 21:1, 5). |
| A5 (21) sickle in hand | **1Q20 (Genesis Apocryphon) 15:10, "a sickle in his hand"** (מגלא בידה), a figure from the south in Noah's dream; Jer 27:16 LXX, holding a sickle in the time of harvest; 1 Kgdms 13:20, Deut 16:9 (bare sickles) | **Revelation still**, by members: 14:14–16 has the hand, the sickle, the reaping and the ripeness. But the member T3.7 needed from Revelation, "in his hand", is not Revelation's alone. |
| A6 (76) cargo | **Key defect:** `\bγομο` caught Gomorrah. Read by hand: φορτίον with trade or ships stands in Philo (Sacr 32, Fug 82, Spec 1.186, Legat 146, 251), Josephus (AJ 2.32, BJ 1.172) and Acts (21:3, 27:10). Revelation has γόμος, not φορτίον, and Thomas's loan is φορτίον (ⲫⲟⲣⲧⲓⲟⲛ). | **Not Revelation**, on the word. On the word, 76 is not a composite. Thomas's word is Philo's, Josephus's and Acts's. One relation is left on Revelation's side and is not counted: Rev 18:11–12 is the only place where merchants, cargo and pearls stand together, which Matthew's merchant and pearl lack. |

T5.5. What A does to the bind. Proposition 3 of T3.5 holds only at New Testament scope. In the Jewish books every one of its four members has a home. Row by row, Revelation remains the nearer locus at 37 (the appearing with the shame) and at 51 for the new world. It is not the nearer locus at 18 (Wisdom), 52 (4 Ezra) or 76 (the word). The composites lose members:
- at 21, "in his hand" is the Genesis Apocryphon's as much as Revelation's;
- at 76, the cargo's word is not Revelation's;
- at 3, the poverty was never distinctive.

So the composite rule's chain at 3, 21 and 76 (T3.7) no longer needs Revelation at those sayings. A shared Jewish stock would do. What survives in the bind is configurational, not lexical:
- the correction of an expectation that is Revelation's in its combination (37, 51);
- five to two in who corrects whom (T3.5);
- the operators running from vision to saying (T3.3).

The author's horn on which "rev is drawing on a gnostic gospel" is not touched by A: it rests on Sardis and Laodicea (T3.5 b). Nor is the reverse question decided: Revelation may take its members from the same books. That is the Philo-to-Revelation programme of 27 Nov, and A is consistent with it: on that reading Wisdom, Sirach, Philo and 4 Ezra are layers that both Revelation and Thomas draw on, and the question becomes which of the two keeps a layer and which recombines it.

T5.6. Part B, Thomas's own furniture. Loci per corpus:

| | LXX | Philo | Jos. | T12P | Sib. | Scrolls | NT−Rev | Rev |
|---|---|---|---|---|---|---|---|---|
| B1 the standing one | 2 | 8 | 0 | 0 | 0 | – | 2 | 1 |
| B2 drunk / sober / not thirsty | 4 | 48 | 2 | 0 | 1 | 0 | 2 | 0 |
| B3 neither male nor female | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| B4 image with light | 3 | 22 | 3 | 0 | 1 | 0 | 1 | 0 |
| B5 naked, garment put off | 13 | 14 | 2 | 3 | 0 | 7 | 1 | 2 |
| B6 know yourself | 0 | 3 | 0 | 0 | 0 | – | 0 | 0 |
| B7 rest with sabbath | 14 | 17 | 6 | 0 | 0 | 3 | 0 | 0 |
| B8 sabbatize the sabbath | 5 | 0 | 0 | 0 | 0 | 9 | 1 | 0 |
| B9 the solitary, the one | 1 | 63 | 1 | 0 | 12 | 11 | 0 | 0 |
| B10 body or world a corpse | 5 | 31 | 20 | 0 | 0 | – | 10 | 0 |
| B11 light within | 24 | 40 | 9 | 0 | 7 | 12 | 4 | 0 |
| B12 mysteries to the worthy | 0 | 6 | 3 | 0 | 0 | 1 | 0 | 0 |
| B13 inside as outside | 16 | 29 | 4 | 0 | 0 | – | 1 | 0 |
| **configurations carried** | 10 | **11** | 9 | 1 | 4 | 6 of 9 | 8 | 2 |

- B-i, Philo at least 8 of 13: **held** (11).
- B-ii, Revelation at most 3: **held** (2: B1, B5).
- B-iii, the Scrolls at most 4 of 9: **failed** (6).
- B-iv, Philo more than any other corpus, and denser than the Septuagint and Josephus: **held**, narrowly on the first (11 against the Septuagint's 10), clearly on the second (37.2 loci per 100,000 words against 8.8 and 10.6).

T5.7. The B hits read:
- **Philo's are the thing itself, not near misses.**
  - B1: ὁ ἑστώς is God, and the sage stands beside the standing God. Abraham "was standing before the Lord" (Post 23–27, Conf 30, Mut 54, 87). Thomas's "they will stand as single ones" (16), "stand at the beginning" (18) and "they will stand as a single one" (23) are this (the seat: ⲥⲉ ⲛⲁ ⲱϩⲉ ⲉⲣⲁⲧ ⲟⲩ ⲉ ⲩ ⲟ ⲙ̄ ⲙⲟⲛⲁ ⲭⲟⲥ; ⲉ ⲩ ⲟ ⲟⲩⲁ ⲟⲩⲱⲧ).
  - B2: the sober drunkenness, μέθη νηφάλιος (Opif 71, LA 1.84, 3.82). Thomas has both of Philo's drunkennesses: the bad one of 28 ("I found them all drunk") and the good one of 13 ("you have become drunk from the bubbling spring that I measured out").
  - B6: γνῶθι σαυτόν (Fug 46, Somn 1.57, Legat 69).
  - B10: the body a corpse carried by the soul (LA 1.108, 3.69–72; Gig 15).
  - B12: the mysteries not to be spoken to the uninitiated (Cher 48, Sacr 60).
- **B3 fell to a key defect.** The key required οὔτε and missed Philo's elided οὔτ'. Read by hand, after the run and not counted: Opif 134, the man after the image, "neither male nor female" (οὔτ' ἄρρεν οὔτε θῆλυ); Somn 2.184; and Gal 3:28 (οὐκ ἔνι ἄρσεν καὶ θῆλυ). Counted, Philo would carry 12. The correction does not change the finding; it strengthens it. B-i held at 11 and holds at 12.
- **B9's Philo count is inflated** by arithmetic (μονάς); the Sibyllines' 12 are numerals. The real solitary is Philo's μόνωσις and the θεραπευταί (Vit Cont).
- **The Scrolls' six:**
  - B5 is 1QS 7:12–14 again: nakedness exposed and punished, which Thomas 37 turns into the condition of seeing. This is the same Community Rule the Last Supper transforms (#1819), and a candidate INVERT, not counted as one.
  - B7: 4Q476, the rest of the sabbath.
  - B11: the sons of light (1QS 1:9, 3:13, 3:24). That is a light given to a lot, not a light within, so it is a near miss for 24.
  - B8: mostly the bare verb (a loose key), with Jubilees at 4Q216 7:9, "to keep sabbath with him in heaven and on earth".
  - B9: CD 20, "the teacher of the yaḥid".
  - B12: one weak hit.
- **The Septuagint's ten** carry apparatus noise in several rows (Isa 50:9, Lev 18:11). Its real weight is in B7 and B8 (Lev 23:32, Exod 16:30, the land's sabbaths at 2 Chr 36:21) and in B13.

T5.8. What B gives. Thomas's own furniture is Philo's. Of the thirteen configurations chosen as what Revelation lacks, Philo has eleven (twelve by hand), in the same senses, and in Philo's own work they are allegorical readings of the Septuagint. Read with T3, a single picture fits the counts, stated as a picture and not tested: **the members Thomas shares with Revelation are turned from vision into saying, and the room they are turned into is Philo's.** The standing, the single one, the image in light, the rest, the naked soul, the body a corpse, the knowing of oneself: these are where Thomas puts Revelation's expectation when it corrects it. That is the author's 09:50 claim about Thomas given a location: "a textual tradition without miracles, the supernatural, or the transformation of teaching to flesh and price". Philo is such a tradition, in extant text.

T5.9. Two things this opens, neither tested:
- **Thomas 13 as a composite of Revelation and Philo.** The spring that is measured out is Revelation's (the spring of the water of life, 21:6; the water of life at 22:1, 17). The good drunkenness from it is Philo's (LA 3.82, θεία μέθη). Revelation has drunkenness only as Babylon's (17:2, 6). If that holds, it is the composite rule with Philo as the second source, not a Synoptic Gospel. The spring-with-drunkenness key tried after the run was unusable (μεθ catches μεθ' for μετά), so this needs its own sealed key.
- **The triangle with John.** John 20 makes the person named Thomas give up seeing-and-touching (T1.7, T4). In Philo, seeing is the highest sense and the sage stands. If Thomas is Revelation set in Philo's room, John's scene answers both rooms at once.

T5.10. What this is and is not. One reader's keys on seats that differ in kind (verse, section, OCR line). Two keys were defective (B3 and A6) and are reported as they fell. The A-close calls are calls. The Hebrew keys are loose (`מת` and `ישבת` are short). 1 Enoch and the Hermetica are missing. Philo is the largest Greek corpus here after the Septuagint, which is why B-iv is also given per word.

## T6. The received account, and where this cuts (2026-12-01, 11:10)

T6.1. The author, 11:10: "lets dig into current Thomas scholarship, see where this is most explosive"; 11:14: "lets build it". This section is the received account for the standalone, read from open sources. Paywalled works are declared, not pursued (T6.9).

T6.2. The received account, in full, first.
- **Dependence.** The live question is Thomas against the Synoptics. Gathercole (*The Composition of the Gospel of Thomas*, CUP 2012; commentary, Brill 2014) and Goodacre (*Thomas and the Gospels*, Eerdmans 2012) argue familiarity, each by finding Synoptic redaction in Thomas. Patterson, Kloppenborg and Denzey Lewis replied in JSNT 36.3 (2014), and Goodacre and Gathercole rejoined there. Revelation is not a term in the exchange.
- **Date.** About 120 CE is the usual figure (Ehrman's blog gives it as the common one; DeConick puts the final form at about 120 too, with a kernel of 30–50).
- **Revelation.** The default is that it had no effect. Asked whether gnostic thought reacted against Revelation's Divine Warrior, Ehrman answers that nothing indicates Revelation had an effect "one way or the other", since it was not popular in the first two centuries.
- **John against Thomas.** Riley (*Resurrection Reconsidered*), DeConick (*Voices of the Mystics*) and Pagels (*Beyond Belief*) see John writing against a Thomas position, on different topics (resurrection; vision mysticism and soteriology; Genesis exegesis). Skinner (*John and Thomas: Gospels in Conflict?*, 2009) answers that John's Thomas is ordinary characterization, with no polemic. DeConick's reply: three readings that differ on the topic do not make the polemic speculative.
- **The interior.** Miroshnikov, *The Gospel of Thomas and Plato* (Brill 2018, open access), reads the world as corpse (56, 80), μοναχός and "standing" against the Middle Platonists, Philo among them. That is the room of T5.8, already in the field.
- **Origin.** It is still open. Baker (*Religions* 16, 2025) argues for Mesopotamia and Edessa from the twin motif. Poirier (NTS 2024, open access, an SNTS main paper ahead of a new edition) reviews Edessa, Antioch, Jerusalem and Alexandria.
- **Papyri.** P.Oxy. 5575 (vol. 87, 2023): a second-century collection mixing Matthew and Luke with sayings otherwise known only from Thomas. One editor (Fish) tentatively raised the possibility that it was material Thomas used.

T6.3. **First cut: the kernel is a hypothetical apocalypse where an extant one exists.** DeConick's rolling corpus has an apocalyptic Kernel (30–50) and accretions that interiorize it "in the face of its failure". That is T3.3's operator list in her terms: MODE (the end moved to now) and INWARD (what is above moved within). Her model gets the apocalyptic layer by reconstruction. T3.5 and T5.5 find the corrected expectation in an extant book, at the scope T5 allows: at 37 (the appearing with garments and shame) and at 51 (the rest of the dead with the new world). There the combination is Revelation's alone across the seated Jewish books. The single members are common stock (T5.4); the combinations are not. This is the Q paper's argument at Thomas: a hypothetical layer credited with what an extant text can be checked for. Owed: DeConick's kernel list (*Recovering the Original Gospel of Thomas*, 2005, pp. 97–98) set against the T3 rows, to see how many kernel sayings are Revelation rows.

T6.4. **Second cut: John answers Thomas in Revelation's words.** The Riley–DeConick–Pagels against Skinner dispute runs between two books. T1.7 puts a third into it. The lexical members of 20:19–29 that are not Thomas's are Revelation's: the one standing in the midst (5:6), "my Lord and my God" (4:11), "become faithful" (2:10). If that holds, two received positions fall at once. Skinner's no-polemic reading falls, because the scene is a composite answer to Thomas. Ehrman's no-effect default falls, because Revelation supplies the answer. The field's own reading of the scene helps here: Glenn Most (*Doubting Thomas*, Harvard 2005) argues that John takes pains to show Thomas did not touch. The hand is offered and not used, against Thomas 17's "what no hand has touched" (T1.6, INVERT). In what could be reached, nobody puts Revelation into the John–Thomas question.

T6.5. **Third cut: Thomas 37 reverses a beatitude of Revelation.** Rev 16:15: I come as a thief; blessed is the one who watches and keeps his garments, lest he walk naked and his shame be seen. Thomas 37: when will you appear, when shall we see you? When you undress and are not ashamed (P.Oxy. 655: ὅταν ἐκδύσησθε καὶ μὴ αἰσχυνθῆτε). The received reading is J. Z. Smith, "The Garments of Shame" (HR 5, 1966). There the undressing, the shamelessness, the treading and the children are all paralleled in baptismal discourse, with Genesis 2:25 behind them. That accounts for the act and not for the question. The appearing is Revelation's (T5.4 A1), and 1QS 7:12–14 has the same act turned (T5.7). Textual caution: Riley (HTR 88, 1995) reads the end as "you will come to", not "you will see". The appearing stays in the disciples' question either way.

T6.6. **Fourth cut: the bind lands on both camps.**
- The early camp (Patterson, DeConick) needs Thomas in the first century. Then Sardis and Laodicea (T3.5 b) make Revelation the earliest text that argues with a Thomasine position: the church that says it lives and is rich.
- The late camp (Gathercole, Goodacre, about 120) gets a Thomas that corrects Revelation's expectations (five rows), against the no-effect default.
- Neither model has a place for it, because the debate was framed without Revelation.
- Under the standing rule (27 Nov, 14:07) neither camp's date weighs anything here. The bind is stated in their terms because it is their bind.

T6.7. **What survives the received literature.** These are calibrations, not losses.
- 52: the twenty-four as the books is received (Grant and Freedman, after Gärtner), and agrees with T5 (4 Ezra 14:45).
- 18: Simon Joseph (2021) reads the beginning and end as an Urzeit / Endzeit correlation common in apocalyptic Judaism, which agrees with T5's call for Wisdom 7.
- The composites at 3, 21 and 76 are weaker again. P.Oxy. 5575 shows mixed Synoptic and Thomas collections on papyrus, on top of T5.5's losses.
- T5.8, the Philonic room, confirms Miroshnikov rather than overturning him. What is new is the pairing: Revelation's expectation is what is moved, and Philo's room is where it is moved to.

T6.8. Order for the standalone, revised at the reviews of 11:29 (the earlier order put the John scene first):
1. Philo's room (T5 B), the finding the field lacks as a pairing.
2. The compositional account (T7), led by the rich who reign (1 Cor 4:8, Rev 3:17–21, Thomas 81 and 110).
3. The bind (T3, with T5 A's weakening).
4. John against Thomas (T1, T2), as the case that does not yet stand and that the account does not require.
5. The reception (T6).

On this order the strongest finding leads, and the John scene stands where its state puts it (T1.10). The first paragraph places the Thomas file beside the Irenaeus note (#1820) and the Dead Sea Scrolls note (#1819), as the same method at three stages: count what the extant texts can do, leave the residue open, and posit no hypothesis to fill it.

T6.9. Declared, not pursued (paywalled):
- Gathercole's commentary (Brill 2014) and *Composition* (CUP 2012);
- Goodacre, *Thomas and the Gospels*;
- Skinner 2009;
- Most 2005;
- DeConick's monographs;
- the JSNT 2014 exchange.

Not read though open: Miroshnikov 2018 (OAPEN). The fetch needed an approval that went unanswered, so only its contents page was seen. Before the standalone says that nobody connects Thomas with Revelation at 37 and 51, the commentaries' parallels for those sayings have to be checked. What stands now is "in what could be reached".

T6.10. Sources reached:
- Ehrman, "The Most Famous Non-Canonical Gospel: The Gospel of Thomas", ehrmanblog.org (the exchange on Revelation; the date)
- DeConick, "The Original Gospel of Thomas", VC 56 (2002) 167–199 (core.ac.uk); aprildeconick.com (the interiorization of the apocalypse; the reply to Skinner)
- Rosson, "The Rolling Gospel of Thomas" (2006), review of DeConick 2005
- Skinner 2009, catalogue records (WorldCat; Loyola)
- Kloppenborg review of Goodacre, TJT 30.1; SJT review of Gathercole and Goodacre; JSNT 36.3 contents (Cambridge Core citation list)
- Miroshnikov 2018, contents (helda.helsinki.fi; OAPEN)
- Baker, *Religions* 16.2 (2025) 151 (mdpi.com)
- Poirier, NTS 2024 (Cambridge Core, open access)
- Riley, HTR 88 (1995) 179–81, abstract; Smith 1966 as cited on earlychristianwritings.com and intertextual.bible
- Most 2005, contents (JSTOR)
- Joseph 2021, BL record
- P.Oxy. 5575: textandcanon.org (Holmes); The Daily Beast; Religion News Service
- earlychristianwritings.com, saying 52 (Grant and Freedman on Gärtner)

## T7. An account of Thomas from extant sources (2026-12-01, 11:16)

T7.1. The author, 11:16: "lets build the alternate compositional account of thomas, from the sources".

T7.2. The received accounts first (T6.2). All three need something that no one has seen.
- **DeConick's rolling corpus:** an apocalyptic Kernel (30–50) and accretions that interiorize it.
- **The independence school:** a sayings tradition apart from the Synoptics.
- **The dependence school (Goodacre, Gathercole):** the Synoptics, a remainder left to tradition, and an order explained by catchwords.

T7.3. The account built here admits only extant texts. For each unit (the prologue and 114 sayings) it names the extant places that stand at it, checks that the words stand there, and leaves what nothing supplies as residue. The residue is held open as unexplained, since a fusion composition can innovate (27 Nov, 16:41).
- The design and the whole ledger (170 rows, beside the 34 Revelation rows of 2BK) were sealed before any check: `DESIGN-COMPOSITION.sealed.md`, sha256 55f89a120f39c05d6a67a61f4f3a9a07fa6e5f427fed5fe8dcebdd55b4528a8e. The script `composition.py` reads the ledger out of the sealed file; output `composition.json`.
- The 34 Revelation rows of 2BK enter as checked on 27 Nov.
- Declared: the check is on the source side only. The Thomas side is the saying as numbered in the editions, because the seat is not numbered by saying (its 101 label-runs merge several sayings). The ledger is the standard parallels as the reader knows them, plus T5, and several of its rows were seen in T5's run.

T7.4. Result. **All six predictions held.**

| | sealed | result |
|---|---|---|
| C1 units with a holding row | ≥ 100 of 115 | **109** |
| C2 residue | ≤ 15 | **6**: 46, 48, 70, 74, 97, 102 |
| C3 units with a Synoptic row | ≥ 55 | **77** |
| C4 non-Synoptic units supplied by another extant source | ≥ 80% | **32 of 38** (84%) |
| C5 order: rho with Thomas's order | < 0.3 | Matthew **0.053** (38 units), Luke **0.128** (26), Mark **0.048** (23) |
| C6 units supplied by Philo alone | ≤ 5 | **3**: 49, 87, 112 |

Units by source class (a unit counts once per class): Synoptics 77, Revelation 40, the Septuagint and Hebrew Bible 20, John 19, Philo 16, the letters 13, the Scrolls 2, Plato 1. Synoptics only: 38. Synoptics and Revelation together: 24.

T7.5. The nine rows that failed, read at the seat after the run (post hoc, not counted):
- Six are key or numbering defects, and the words stand:
  - 17, Isa 64:3 (Swete numbers it 64:4);
  - 37, Gen 2:25 (Swete's 3:1);
  - 46, Matt 11:11 (Nestle spells Ἰωάνου);
  - 48 and 106, Matt 17:20 (μετάβα, not μετάβηθι);
  - 111, Isa 34:4 (ἑλιγήσεται);
  - 53, Jer 4:4 (σκληροκαρδίαν).
- 23, Deut 32:30: Swete's text has the one who chases a thousand without the two who rout ten thousand. The Hebrew has both (אחד אלף ושנים יניסו רבבה).
- 95, Exod 22:25: no τόκον, which is my memory's error.

Counted by hand, 46 and 48 leave the residue. **The residue proper is four sayings: 70, 74, 97, 102.**
- 70: bring forth what is in you.
- 74: many around the drinking trough, none in the well.
- 97: the woman whose jar of meal leaked on the road.
- 102: the dog in the manger, which is Aesop's and not seated here.

T7.6. The account, as the sources give it.

**The lead locus: the rich who reign.** Three texts stand at one position. 1 Cor 4:8: "already you have become rich; without us you have begun to reign" (ἤδη ἐπλουτήσατε, χωρὶς ἡμῶν ἐβασιλεύσατε). Rev 3:17–21: Laodicea says "I am rich" and is told it is poor, and the throne is given to the one who conquers. Thomas 81: "whoever has become rich, let them reign; whoever has power, let them renounce it". Thomas 110: "whoever has found the world and become rich, let them renounce the world". The position is achieved wealth as the ground of sovereignty.
- Paul **ironizes** it: the claim that the condition is already met.
- Revelation **reassigns** it: the throne goes to the one who conquers, not to the one who is rich.
- Thomas **affirms and then relinquishes** it: sovereignty is to be renounced.

The directional question the reviews of 11:29 propose is local motivation, not who is conventionally alive first: which formulation needs the fewest imported premises, and which carries terms most naturally explained by the others (owed, T9).

**The account in six moves.** A note on the word "supplies" below (the reviews of 11:29): the map is not directional. Each holding row is an extant counterpart, a candidate supplier, and the counts are mapped candidates, not demonstrated dependencies or amounts of borrowed text. That matters most for John. T1 argues Thomas before John at the Thomas scenes, so John's 19 rows are not taken as John supplying Thomas. Each is one of four relations: Thomas → John, John → Thomas, a common extant antecedent, or unresolved. They are unassigned, and the 19 rows are now a directionality test of their own: does one operation explain them all, or do clusters need different directions (owed, T9)? The same holds for the letters, the Synoptics and Revelation, where the bind of T3 is the direction argument and this map is not.

Thomas is a sayings book whose units all but four have extant counterparts, by six moves:

1. **The Synoptic sayings, with their frames stripped and their order dropped** (77 units). No Synoptic order survives: rho 0.05 with Matthew, 0.13 with Luke, 0.05 with Mark. This is the received finding put to a count, and it rules out a running excerpt of any Synoptic Gospel.
2. **Revelation's furniture, moved to now and inward** (40 units, 16 of them non-Synoptic). It is the only source whose order Thomas weakly keeps (rho 0.31, T3.6, on a different sample of rows: owed, a single run over both). Twenty-four units join a Synoptic saying with a Revelation member. That is the composite of T3.7, which T5.5 weakened at the member level.
3. **John and the letters at the points where Thomas speaks of itself** (John 19 units, the letters 13):
   - the living one and the twin (0; John 20:24);
   - "you will seek me and not find" (38, 59);
   - the flesh and the spirit (28, 29);
   - the scriptures that testify (52; John 5:39–40);
   - circumcision of the heart (53; Rom 2:29);
   - what eye has not seen (17; 1 Cor 2:9);
   - the two made one (22, 106; Eph 2:14–15);
   - and **1 Cor 4:8 at 81 and 110**: "already you are rich, already you reign". Paul mocks the Corinthian position, Revelation rebukes it at Laodicea (3:17, 21), and Thomas 81 states it as its own ("whoever has become rich, let them reign") and then renounces it ("whoever has power, let them renounce it"). The reverse horn of T3.5 b has a third witness, and it is Paul.
4. **The Septuagint and the wisdom books** (20 units):
   - Deut 30:12–13 under 3 (not in heaven, not beyond the sea);
   - Sir 51:26–27 under 90 (the yoke and the rest);
   - Sir 24:21 under 108, where Wisdom's "those who drink me will thirst again" is turned twice: in Thomas the drinker becomes as the speaker, in John 4:14 the drinker never thirsts;
   - Isa 34:4 under 111, Revelation's own source for the rolled heaven;
   - Wis 7 under 18 and 77;
   - Gen 1–3 under 19, 37, 83–85;
   - Lev 23:32 under 27;
   - Bar 3:38 and Job 1:21 under 28;
   - Eccl 10:9 under 77, the one who splits wood.
5. **Philo's room** (16 units; T5.8): the image and the light, the naked soul, the body a corpse, the solitary, the knowing of oneself, the sober drunkenness, the mysteries for the initiated, circumcision allegorized, the moulded man and the man after the image. Philo alone supplies only three (49, 87, 112), the solitary and the body-and-soul sayings. Everywhere else Philo stands beside another source, which is the shape the Matthew work ruled for him (27 Nov): Philo through a place another text holds.
6. **Plato once**: the lion and the human inside (7; Republic 588d–589b).

T7.7. What the account does.
- It supplies 111 of 115 units from extant texts, counting by hand, or 109 by the sealed rule, without a hypothetical layer.
- Against DeConick, the apocalyptic material she assigns to a lost Kernel has an extant counterpart, Revelation, and the interiorizing operators of her accretions are what T3 found Thomas doing to Revelation's members.
- Against the independence school, the non-Synoptic half of Thomas is not without sources: 32 of 38 units are supplied, by Revelation (16), Philo (11), John (10), the Septuagint (10) and the letters (8).
- Against the catchword account of order, the sources give one ordered relation, weak, and it is with Revelation. The catchwords are not tested here: owed.

T7.7a. How thin (the reviews of 11:29).
- Of the 109 units with a holding row, **12 hold on a single key only**: 15, 30, 49, 54, 57, 59, 68, 82, 92, 103, 105, 110. Several of those keys are phrases of two or more words (γεννητοῖς γυναικῶν, δύο ἢ τρεῖς, μακάριοι οἱ πτωχοί).
- **97 hold on two or more keys**, or on a 2BK row.
- **Unit coverage is not compositional coverage.** A holding row does not account for a whole saying. The next version reports both: units with a counterpart, and how much of each saying's configuration, its argument and its transformation, the counterparts account for. Only the second makes the comparison with the rolling corpus meaningful.
- **The pattern is not the rule.** Twenty-four units join a Synoptic saying with a Revelation member (T7.4). That is the pattern. The composite rule (T3.7) is stricter: a member in Revelation that no one else has. T5 qualified three cases at the member level (their members have homes elsewhere). That does not refute the pattern; what stands against it at those three is the homes.

T7.7b. The residue (the reviews of 11:29). The four unsourced sayings may not be gaps. Thomas 70, "if you bring forth what is in you, what you have will save you", reads as the compositional purpose of the whole book in one sentence. The least sourceable sayings may be the most direct expressions of the composer's own operation. Residue is not evidence of a missing source by default. Test (owed): the residue's vocabulary and purpose set against the operators found elsewhere in Thomas.

T7.8. What it is and is not.
- It is a total source map, not a total derivation (the distinction of 27 Nov, 15:48). It names suppliers and checks their words. It does not code the operators beyond T3's 34 rows, and it does not weigh any row's direction.
- One reader made the ledger from the parallels he knows, and many rows are the commentaries' own.
- Several rows are thin (single keys such as 24's ὁδόν and 82's οὐ μακράν), and they hold by being loose.
- A unit counts once per source, and so does a rich row. 28 has five sources, and 42 has one key pair in Hebrews.
- Owed:
  - the operators over all 204 rows (170 and the 34 of 2BK) on the one scheme (`sources/SCHEME.md`);
  - a blind second reader;
  - the Thomas side keyed once the seat is segmented by saying;
  - a single order test across Revelation and the Synoptics;
  - the catchwords.

## T8. The reviews of 11:29, checked

The author pasted three reviews of this file without comment. Claim by claim:

**Review A (a summary with three priorities).**
- Its figures match the file: 16 of 19, 14 at the intended saying; the counts; 34 rows and the operators; 11 of 13 and 37.2 per 100,000; 109 and 111 of 115.
- One overstatement: "eliminating the need" for DeConick's kernel. The file's claim is that the account does not need it (T7.7). That is the claim kept.
- Its three priorities are taken into the owed list: the J reseal, Thomas 13, and DeConick with the commentaries.

**Review B (eight fixes).**
1. T1's state: correct, and written as T1.10. The lexical members of 20:19–29 are checked words, not calls. That is the one point added to the review's sentence.
2. T3.7's failure stated as failure: correct, and written there and in T3.8. The review says T5 broke the rule "at two of the three". Checked: it broke at all three, since at 3 the poverty has homes everywhere, so the rule's member no longer needs Revelation.
3. The key defects' effect: correct. B3 is written at T5.7. A6 is written at T5.4, with one relation left on Revelation's side, not counted: merchants, cargo and pearls stand together only at Rev 18:11–12.
4. The thin rows: counted, 12 single-key and 97 with two or more (T7.7a).
5. The rule against the pattern: correct (T7.7a).
6. T6.7's heading: taken.
7. The standalone's order: taken (T6.8), Philo's room first and the John scene fourth.
8. Blockers against record: taken (T9, marked). Checked: the six named are the ones without which a claim of the standalone stands on one reader's calls or an unkeyed side.

The review's connection is recorded as its own: the Irenaeus note, the Dead Sea Scrolls note and this file are one method at three stages. It also names the strongest sentence, T7.7's 111 of 115 without a hypothetical layer.

**Review C (the Philonic hermeneutic).** Its figures match `jewish.json` and `composition.json` (11, 10, 9, 8, 6 of 9, 4, 2, 1 of 13; 94.8%; 84.2%).
- **Recorded as its hypothesis:** Thomas applies a Philonic hermeneutic to materials that include Revelation and the Synoptic sayings. So there are two source functions, the supplier of the material and the supplier of the operation performed on it. This is the step past T5.8. T5.8 placed Revelation's members in Philo's room. The review proposes that the room is also the means of the moving.
- **Thomas 13 and 28 tested together.** The opposition of good and bad drunkenness is the operator to test, not the spring alone. Revelation's drunkenness is all Babylon's (17:2, 6; 18:3): checked, and it agrees with T5.9. Taken into the owed list.
- **The rich who reign:** the review's table is taken into T7.6 as the lead locus. Its directional instrument (fewest imported premises, local motivation) is taken into the owed list.
- **Unit and compositional coverage:** taken (T7.7a).
- **John's 19 rows:** correct. Calling them supplies imported an order that T1 disputes, so they are now unassigned among four relations, and the rows are themselves a directionality test (T7.6).
- **DeConick:** the review's comparison is recorded. The rolling corpus has a kernel, accretions, interiorization after failure, and development across stages. The extant-source account has Revelation, compositional transformation, Philonic reinterpretation of the visionary, and a single literary undertaking. Its proposed test, which Revelation configurations remain in the sayings DeConick assigns to accretions, is taken.
- **The architecture, recorded as the review's and marked hypothesized:** Philo and the Jewish books; then Revelation, the visionary realization; then Matthew, which narrativizes; Thomas, which interiorizes; and John, which embodies and reverses. The arrows are not dates. This agrees with the architecture of the review of 10:54 (T4).
- **The residue:** 70 as the composer's own operation, taken (T7.7b).
- The review says it read the file through to the end and ran no scripts. It asks nothing that could not be checked here.

## T10. The reviews of 12:07, the reseal, and the deposit (2026-12-01)

The author pasted two reviews of the standalone and wrote: "lets address, close any remaining gaps, spxi treat, and deposit..this one will also need to go to revfirst, and maybe an unfolding there". Claim by claim:

**Review D (difference as evidence of reception).**
- The principle is taken into the standalone at 2.3: the systematic absence of a source's defining characteristic may be the product of its reception, and a work's apparent distance from another may measure what it has done to it.
- The review's table of operations is rebuilt on this file's checked rows (18, 37, 51, 111, 108, 81). Its first row, "the kingdom is coming / spread upon the earth", is not a checked row: Thomas 113 has no 2BK pair, and Revelation 12:10 has the kingdom as already come.
- The figure as interpreter (Philo's exegete becomes Thomas's speaker) is taken into 4.5.
- The full title is taken: *Be Passersby: Revelation in Philo's Room — The Gospel of Thomas from Extant Sources*.
- Its two tightenings are taken. A counterpart is not a derivation (5.7, 9.1). A reconstructed document is distinguished from oral transmission (2.1).

**Review E (eleven fixes).** Checked against the draft.
- Taken: 1 (table legend; the scrolls out of nine, since four of the thirteen have no Hebrew key, checked in `DESIGN-JEWISH.sealed.md`), 2 (density), 3 (the criterion of choice), 4 (the twelve single-key units named), 5 (position and book as the ordinary source-critical move), 6 (the one test that lifts section 7), 7 and 8 (conditionals), 11 (0.3 trimmed).
- 9 misread the draft. The "Counted here" column has no entry "D"; that column is in #1812's table, not this paper's. A key was added anyway.
- 10 is partly right. The no-dates rule is stated once, in 2.2, with a pointer at 0.4. The sentences at 3.1 (the proposed 66, unused) and at 6.5 (neither camp's date weighed) say different things and stay.

**The reseal.** J9, J10 and J18 resealed in the seated spellings (ⲡⲛⲁ; ⲟⲩⲟⲉⲓ; σαμαρειτ), `DESIGN-JRESEAL.sealed.md`, sha256 854a265753fbf5749eca9f6957291bddff287e74d691731b5abefbb7882d4eb5, `jreseal.py`, `jreseal.json`. **All three hold.** That is 19 of 19 with the resealed rows; the figure of record stays the sealed 16. Item 1 of T9 is closed.

**At deposit.** The other blockers of T9 (items 3, 7, 12, 17, 18) are outstanding, and the standalone says so at 9.3 and 10. The author's word to deposit is given with them outstanding, as #1819 was deposited with its owed list.

## T11. The Synoptics before Thomas: an inference not yet justified (2026-12-01, 13:04)

The author, 13:04: "why does be passersby assume thomas borrowing from the synoptics rather than the reverse? esp when it seems clear john is responding to thomas. thomas would make sense as a first stop along the way from transforming revelation. im not saying we need to make the argument that thomas preceded the synoptics; but i think the synoptics preceding Thomas is an inference that hasnt been sufficiently justified".

Checked against #1821 v1.0. The order is assumed at three places: 0.5 (the table), 5.4 (the first move, "frames stripped") and 8.5. Nothing in the counts supports it:
- the order count is symmetric;
- frames stripped and frames added are one observation;
- the composite rule of T3.7 presupposed that the Synoptic member originated with the Synoptic writer.

The John rows had already been unassigned (T8). The same correction was not carried to the Synoptic rows, and that is the slip.

Drafted as v1.1 (`THOMAS-STANDALONE-v1.1-draft.md`, not reissued): the three places are rewritten, with a new 2.9 that sets out the four reasons and the one observation leaning the other way (32, 76, 19: Thomas keeps Revelation's member where Matthew lacks it). A sealed order test is added to 9.3. The paper does not argue Thomas first.

## T9. Owed, in order

Items marked **[blocker]** must be done before deposit (review B, 8). The rest are the research record.

1. **[done, T10]** Reseal J9, J10 and J18 with the seated spellings and rerun them. Report them as resealed rows, not as the sealed ones.
2. Done in T2 for John's speeches. Still owed: a non-pairing control book, named at the same rate, and blind reversal typing of the baseline and the controls.
3. **[blocker]** A second reader's sealed Thomas lists, for both Revelation and John. This is the forking-paths problem of 4.22.1.
4. John 20 read through with Revelation 5 (the weeping, none found worthy, "do not weep", the one standing; runs.json "the seer's part given to Mary and to Thomas"). Mary's half of the scene against Thomas 114 and 21.
5. The generating law for Thomas over all seven letters, starting with Laodicea.
6. Matthew 13 with Thomas as a layer.
7. **[blocker]** A full map of the 114 sayings by the seated Coptic, read in order, each with Revelation, John and the Synoptics or none. That map is the body of the standalone.
8. The composite rule over every Synoptic-shared saying of Thomas, with members sealed as words and absences checked against all of Revelation (T3.7, T3.9). Saying 16 resealed with οἶκος.
9. Sardis and Laodicea as the reverse horn (T3.5 b). The whole letter to Laodicea against Thomas 3, 37, 81 and 108 as one distributed configuration, and Sardis against 11, with the letters' own anchors (the local references) set against what the sayings lack. The alternative to test beside it: Revelation answering a position Thomas later attests, without the book.
10. R3 resealed inside regions: the letters, the throne, the close.
11. Proposition 3 (T3.5) widened past the New Testament: done in T5 (A). Still owed: 1 Enoch (Greek fragments, if seated) and the Hermetica (a readable seat).
12. **[blocker]** A second reader, blind, to type KEEP and INVERT over the baseline, the controls and the Thomas scenes, and to name the purpose unprompted.
13. Thomas 13 and 28 together as a Revelation–Philo composite (T5.9, T8 C): the good and the bad drunkenness as one operator, with a sealed key; then the composite rule run over every T3 row with Philo as the second source.
14. 1QS 7:12–14 against Thomas 37 as an INVERT, typed by the second reader of item 12.
15. The Philonic map: the 114 sayings typed for Philo's configurations, to see whether the room of T5.8 is the whole of Thomas outside its Revelation and Synoptic rows.
16. DeConick's kernel sayings set against the T3 rows (T6.3), and which Revelation configurations remain in the sayings she assigns to accretions (T8 C).
17. **[blocker]** The commentaries' parallels for 37 and 51 checked before the standalone claims the Revelation link is unnoticed (T6.9).
18. **[blocker]** The composition (T7): operators over all 204 rows (170 and the 34 of 2BK) on the one scheme; a blind second reader; the seat segmented by saying and the Thomas side keyed; one order test across Revelation and the Synoptics; the catchword account tested against the source order.
19. 1 Cor 4:8 with Rev 3:17, 21 and Thomas 81 and 110 as one configuration (T7.6). Direction by local motivation: which formulation needs the fewest imported premises.
20. John's 19 rows in T7 as a directionality test: one operation or several clusters (T7.6).
21. Compositional coverage beside unit coverage (T7.7a).
22. The residue (70, 74, 97, 102) against the operators elsewhere in Thomas (T7.7b).
23. The Philonic hermeneutic (T8 C): whether Philo's operations, not only his configurations, account for Thomas's transformations of the Revelation and Synoptic rows.
24. The order of Thomas and the Synoptics (T11): a sealed test over every saying in Revelation, Thomas and a Synoptic Gospel, the composite rule applied only where a member's origin is shown independently.
