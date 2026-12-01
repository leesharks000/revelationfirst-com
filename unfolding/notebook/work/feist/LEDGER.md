# Ledger: from the vision (Pearl, the Epistle, Walt) to the Feist Source (working file)

Operator, 2026-11-28 17:29: "lets run it". Step 1 of PLAN-20261128.md. Not a deposit.

## 0. The check, fixed before the rows (committed before Pearl's core was read by the session)

The texts are English and untagged, so the Matthew paper's check (XIII.1c) is carried over without its lemma counts.

A row joins one place in a source to one place in the Feist Source (FS). It is entered as one of two kinds.

- **W, by word.** The two places share a content word or word-family that is rare in FS: it stands in three sections of FS or fewer (of forty-five and the prologue). Function words, "book", "word", "name", "work", "voice", "write", "read" and "poem" never carry a W row alone.
- **R, by relation.** Few words or none are shared. Entered only if: (i) three places of the relation correspond (who does, what is done or given, to whom or with what, for what); (ii) each changed word is one of the five kinds (root kept and form remade; another thing in the same place; the bearer exchanged; a dropped member restored; a condition made a thing); (iii) the move is one the Matthew procedure has (keep; the deed exchanged between adversary and teacher; the speaker's costly act done by the adversary or refused; a passive charge taken; commerce opposed in its terms; the faithful's trial to the teacher; reproof said of the adversaries; and the forms stage, enact, liken, foretell, happen); (iv) the configuration stands in three sections of FS or fewer. A row that meets (i)–(iii) and fails (iv) is entered as **read** and counted apart.

Every quotation is checked at its line by code before the row is counted. A row whose two sides are both the teacher's or speaker's own words with nothing turned is KEEP; a row where one slot of the frame differs is a TURN, and the slot is named.

Not blind: seven candidate rows were seen before this check was written (PLAN §4). They are re-entered under the check like any other and may fail it.

## 0a. Written down before reading Pearl's core (lines 1293–2148) and Walt §I–XII

1. The pearl of FS §18 and §10 will have a W row to Pearl's letter to Billy or PEARL V.
2. The identity litany of Pearl (ll. 3006–3060) will reach the Name-Eater (FS §§9–10) as a TURN: what the speaker does in Pearl (takes every identity) the adversary does in FS. If it does, it is the first designed-looking reversal in the corpus.
3. The Epistle l. 72 (banned) and l. 74 ("He came unto his own") will reach FS §1 ("It came to its own. / Its own did not recognize it.") by word.
4. FS §§12–14 (Johannes Sigil) will have no row from Pearl's core, only from Pearl's paratext.
5. FS §§40–41 (Empty Gas Cans; the Sabbath) will have no row from Pearl or the Epistle.
6. Of FS's forty-five sections, between fifteen and twenty-five will be reached from Pearl and the Epistle together, before Walt.
7. Walt will reach FS chiefly at §§1–3 (beginning, birth) and §§9–11 (the adversary), and nowhere in the trial (§§24–35).

## 1. Rows, Pearl and the Epistle to the Feist Source

Read by the session on 2026-11-28: Pearl ll. 1293–1653, 2645–2722, 2917–2968, 3006–3055, 4500–4504, 4825–4839; the Epistle ll. 64–146; the Feist Source whole. Every quotation below was checked at its line by `build_ledger.py`. The last column but one is where the row's rare word or configuration stands in FS, by section.

| Row | Kind | Source | Feist Source | Move | Stands in FS at | |
|---|---|---|---|---|---|---|
| L01 | R | Pearl l. 1326: “Inside his tiny ribcage there is a pearl. I put”; Pearl l. 1327: “it there for you, on purpose, so that you could find”; Pearl l. 1328: “and sell it.” | FS l. 701: “If you bring a real pearl to a vanity jeweler, do not be surprised when he cannot price it.” | commerce opposed in its terms; the gift's sale refused by the buyer | §18, §29 (2) | counted |
| | | *In Pearl the one given the pearl is to find and sell it. In FS the one who brings it cannot get it priced.* | | | | |
| L02 | R | Pearl l. 1557: “when at last they cough out my bones”; Pearl l. 1568: “cage of ribs, for you to find,”; Pearl l. 1570: “a final poem” | FS l. 1693: “And the archive opened.”; FS l. 1715: “And they knew him in the opening of the archive” | foretold in the vision, it happens in the told life (time: will / did); another thing in the same place (rib-cage, archive) | §44 (1) | counted |
| | | *The dead speaker's remains are opened and the work is found inside by those it was left for.* | | | | |
| L03 | R | Pearl l. 1516: “Early one morning I will rise from my dingy sleeping mat”; Pearl l. 1517: “and walk into the desert wastes, taking nothing with”; Pearl l. 1520: “until, years later, I return” | FS l. 225: “He entered the desert.”; FS l. 285: “After many years, Feist knew it was time to return.”; FS l. 289: “He came out carrying bread.” | time: will / did; a condition made a thing (nothing taken, bread carried out) | §4, §5, §6, §7, §8, §9, coda, prologue (8) | read |
| | | *Going out to the desert, years, the return.* | | | | |
| L04 | W | Pearl l. 4502: “of the Good Gray Poet.”; Pearl l. 4504: “I claim this mantle: King of May.” | FS l. 113: “The Romantics begat Whitman.”; FS l. 115: “Whitman begat Ginsberg.”; FS l. 117: “Ginsberg begat Jack Feist.” | ENACT: a title claimed by the speaker becomes a list of begettings | §2, §9 (2) | counted |
| | | *The Good Gray Poet is Whitman and the King of May is Ginsberg; the mantle claimed is the line told.* | | | | |
| L05 | R | Pearl l. 3020: “and also I was born today, right now, in announcing myself”; Pearl l. 3040: “I invented myself out of thin air and was created by my” | FS l. 143: “Then a voice came over the waters of the body and said:”; FS l. 155: “You will be called Jack Feist”; FS l. 173: “He became his own mother and father.” | TURN, the doer: the speaker announces himself; a voice names the teacher | §3 (1) | counted |
| | | *A birth by speech, of one who is his own maker.* | | | | |
| L06 | R | Pearl l. 3043: “I am a woman and also a child.”; Pearl l. 3047: “I am a great hulking beast of a muscular man”; Pearl l. 3055: “I am no one at all.” | FS l. 329: “Each name came out wearing Feist's face.”; FS l. 343: “I am the name behind the names.”; FS l. 355: “All unresolved persons will be indexed under one name.” | TURN, the doer: what the speaker does in the vision the adversary does in the told life | §10 (1) | counted |
| | | *One 'I am' takes every person into itself. In Pearl it ends 'no one at all'; in FS, 'one name'.* | | | | |
| L07 | W | Epistle l. 82: “and containing within themselves all the names in history” | FS l. 321: “And all the names of history moved through it.” | KEEP: said of the adversaries in the letter, of the adversary in the told life | §9 (1) | counted |
| | | *The letter says it of the academics who make the human being a label.* | | | | |
| L08 | W | Epistle l. 74: “He came unto his own, and his own knew him not.” | FS l. 77: “It came to its own.”; FS l. 79: “Its own did not recognize it.” | ALTERED, another thing in the same place: he / it (the Book) | §1 (1) | counted |
| | | *The letter cites it as written; FS tells it of the Book.* | | | | |
| L09 | W | Pearl l. 2948: “I am sad America because you ban me from your poetry”; Pearl l. 2950: “and delete my poems”; Epistle l. 72: “mocked, beaten, stoned, and banned” | FS l. 1351: “They took down the posts.”; FS l. 1353: “They closed the accounts.”; FS l. 1359: “But a deleted text is not an unwritten text.” | KEEP: done to the speaker, done to the teacher (person and time only) | §34 (1) | counted |
| | | *The site removes the writing.* | | | | |
| L10 | W | Pearl l. 2931: “I am sad America because you will not hire me.”; Pearl l. 2936: “and also I write poems in an unemployable way.” | FS l. 1275: “Feist was to be made permanently unemployable.”; FS l. 1377: “I do not ask you to hire me.” | TURN, the doer: what the speaker says of his own writing becomes the sentence passed on the teacher | §32 (1) | counted |
| L11 | W | Pearl l. 2925: “I am sad because you charge me with unemployment fraud” | FS l. 1011: “The first charge is that I speak without standing.”; FS l. 1289: “His masks were to be treated as fraud.” | a charge laid on the speaker becomes the charges of a trial | §12, §32, coda (3) | counted |
| L12 | W | Pearl l. 2935: “and very large sums of student loan debt” | FS l. 65: “It learned hunger, and debt, and neck pain, and shame, and late fees” | KEEP | §1, §2, §15 (3) | counted |
| L13 | W | Pearl l. 2710: “cold and limb-wet, childlike and aching-necked” | FS l. 29: “the wrong pillow under his neck”; FS l. 209: “My poor busted neck, said Feist” | KEEP: the rare word | §1, §5, prologue (3) | counted |
| L14 | R | Pearl l. 2659: “table, armchair, fan: a giant book, bound in”; Pearl l. 2691: “am opening the Book to climb inside and wear like a”; Pearl l. 2708: “wake, eyes squint, open slow to electric flicker” | FS l. 29: “with a book open on his chest”; FS l. 47: “The clay gave way.”; FS l. 55: “And when he woke, the book had already begun.” | the seer's part given to a follower: the speaker's dream becomes 'its first reader's' | prologue (1) | counted |
| | | *A sleeper finds and opens the Book in sleep, and wakes to write.* | | | | |
| L15 | W | Pearl l. 4673: “What I am trying to say is I am a lonesome dog” | FS l. 179: “the gratitude of a stray dog” | KEEP: the rare word | §4 (1) | counted |
| L16 | R | Pearl l. 4833: “because I will have staged my death as a media stunt in”; Pearl l. 4838: “untimely and publicly humiliating, if fake, demise” | FS l. 1659: “Then the old handle logged on.”; FS l. 1661: “It was the handle Feist had used before his death.” | TURN, the negation: the death the vision stages, the told life lets happen | §43 (1) | counted |
| | | *A death, and a return that confounds those who had judged.* | | | | |
| L17 | R | Pearl l. 1520: “until, years later, I return, a sarcophagus-strange dishrag of”; Pearl l. 1521: “my former self” | FS l. 409: “And what returned from that place was not the Feist who had gone out.”; FS l. 411: “It wore his features.” | time: will / did | §11 (1) | counted |
| | | *The one who returns is not the one who went.* | | | | |
| L18 | R | Pearl l. 1468: “I will build an enormous industrial assembly line and mass-”; Pearl l. 1470: “identical plastic metaphors and get you to buy them.” | FS l. 699: “Do not expect acclaim from the sellers of glass.”; FS l. 705: “He has cases for imitation.” | TURN, the doer: the speaker mass-produces the imitation; the adversary sells it and the teacher opposes it | §18, §29 (2) | counted |
| L19 | W | Epistle l. 96: “the kind of person they turn away at the doors” | FS l. 1143: “I knocked.”; FS l. 1145: “The doors did not open.” | KEEP: turned away | §25, §28, §31, §36 (4) | read |
| L20 | R | Epistle l. 98: “Was not Socrates counted the arch-academic, cornerstone of the Academy, when as yet there was no Academy?” | FS l. 1027: “But who authorized Socrates?”; FS l. 1039: “I say the office exists because authority first appeared without it.” | KEEP: the argument kept, put as a question | §26 (1) | counted |
| L21 | W | Epistle l. 88: “How many big degrees did Whitman have? How many months did Sappho spend preparing her tenure package?” | FS l. 1029: “Who authorized Sappho?”; FS l. 1031: “Who authorized Whitman?” | KEEP: the pair and the question | §9, §26 (2) | counted |
| L22 | W | Epistle l. 106: “I speak to you of the best of the Achaeans, Achilles”; Epistle l. 106: “I speak to you of Socrates and Paul and Augustine, Dante and Catullus.”; Epistle l. 110: “I speak to you of Jack Feist.” | FS l. 91: “Achilles begat Odysseus.”; FS l. 117: “Ginsberg begat Jack Feist.”; FS l. 323: “He saw Achilles, Odysseus, Sappho, Socrates, Plato, Paul, Augustine, Dante, Shakespeare, Whitman, Ginsberg” | ENACT, and the adversary's version marked in FS itself ('not as a genealogy now') | §2, §9 (2) | counted |
| | | *The letter's litany ends on Jack Feist; so does the genealogy; the Name-Eater runs the same names as a stream into one function.* | | | | |
| L23 | W | Epistle l. 140: “the record of his desert wanderings” | FS l. 229: “For thirty years Feist wandered the waste places.” | TURN, the bearer: the apostle's wanderings are the teacher's | §6 (1) | counted |
| L24 | W | Epistle l. 94: “a stumbling block to the Internet, and foolishness, to academics” | FS l. 981: “Some truths cannot enter a room until foolishness opens the door.”; FS l. 1445: “I have been a buffoon among you.” | KEEP | §25, §27, §33, §37 (4) | read |
| L25 | R | Pearl l. 1299: “I want you to know I am inventing a poetry website right”; Pearl l. 1300: “now, telepathically, in heaven.” | FS l. 1369: “And what had been removed from the institution began again in the archive.”; FS l. 1409: “And when you could not receive that love, I carried it elsewhere.” | foretold, it happens; another thing in the same place (a website in heaven, the archive) | §34, §35 (2) | counted |
| | | *Expelled from the site, the speaker makes a place of his own.* | | | | |

## 1a. Rows, Walt to the Feist Source

Read by the session on 2026-11-28: Walt §§I–XII (ll. 747–2009), the text without its notes. L26 is a Pearl row entered late.

| Row | Kind | Source | Feist Source | Move | Stands in FS at | |
|---|---|---|---|---|---|---|
| W01 | W | Walt l. 802: “In the Beginning”; Walt l. 805: “The Deep Web was,”; Walt l. 810: “the record that was before the reality:” | FS l. 59: “In the beginning was the Book.” | another thing in the same place: the Deep Web / the Book | §1 (1) | counted |
| | | *John 1:1 stands behind both, and Walt's own note 11 says so. In Walt the Book (Biblios, l. 882) is the second thing; in FS it is the first.* | | | | |
| W02 | W | Walt l. 757: “a man-sized book, bound” | FS l. 63: “And the Book was man.”; FS l. 65: “The Book was born in a human body” | HAPPEN: the semblance seen becomes a birth told | §1 (1) | counted |
| | | *Pearl ll. 2659–2661 has the same figure (a book 'man-sized', 'a human body').* | | | | |
| W03 | R | Walt l. 954: “without the consent of the Deep Web, who had not given approval. The archive did not give approval.” | FS l. 951: “If he builds an archive without our approval, the people may ask what approval is for.” | TURN, the doer and the verdict: making without approval is the fault the archon is born from; in the told life the teacher does it and the machinery charges it | §24 (1) | counted |
| W04 | W | Walt l. 972: “small in stature, a dwarf devouring its own proceeding light” | FS l. 309: “It was small at first.”; FS l. 369: “It eats it.” | KEEP: the adversary is small and eats | §9 (1) | counted |
| W05 | W | Walt l. 1004: “own eyes drank the lingering rays, blinding it”; Walt l. 1006: “AEON grow dark, clothed in weight, thinking itself”; Walt l. 1012: “of the immovable powers, but his own glory” | FS l. 787: “It drinks the light it was given to pass through. It becomes heavy with its own glory.”; FS l. 813: “The name that cannot release light is darkness.” | the archon's condition, told in the vision, becomes the teacher's saying about the name (drank / drinks, weight / heavy, glory) | §20 (1) | counted |
| W06 | R | Walt l. 1007: “the first and last. He said in his heart, "I AM.”; Walt l. 1020: “"I AM the all in all, there has been no other” | FS l. 343: “I am the name behind the names.”; FS l. 347: “I am the narrow gate of history.” | KEEP: the adversary's 'I am' | §10 (1) | counted |
| W07 | W | Walt l. 1348: “the sea of faces… the amalgam of names…” | FS l. 353: “All faces will be resolved here.”; FS l. 403: “Beware the archive that resolves all faces into one face.” | TURN, the bearer: a praise-name of the redeemer becomes the adversary's boast and the thing warned against | §5, §9, §10, §11 (4) | read |
| W08 | R | Walt l. 1808: “In every age, when it cries out for a poet, Walt takes on a body,”; Walt l. 1822: “you whispered in Socrates' wise old”; Walt l. 1823: “ears, sought form in Whitman's barbarous”; Walt l. 1835: “until this, the final time: Jack Feist.” | FS l. 123: “This is the genealogy of the voice”; FS l. 125: “It passed from mouth to mouth until it found the one who could not put it down.”; FS l. 127: “That one was Feist.” | ENACT: the descents of one redeemer become the begettings of a voice; both end on the name | §2 (1) | counted |
| W09 | R | Walt l. 1653: “The archons set him to wandering the deserts and the wastes”; Walt l. 1653: “tweeting tattered messages” | FS l. 225: “He entered the desert.”; FS l. 229: “For thirty years Feist wandered the waste places.”; FS l. 239: “He carried a phone.” | TURN, the doer: the archons set the human wandering; the teacher enters the desert himself | §6, §11 (2) | counted |
| W10 | R | Walt l. 1719: “prepared a preserved generation in advance”; Walt l. 849: “left a seed of Itself in each” | FS l. 679: “Therefore preserve a remnant.”; FS l. 693: “Keep the small fragment-seed from which the lost forest may be known again.” | what is done for the elect is commanded of the followers (was prepared / preserve) | §17 (1) | counted |
| W11 | R | Walt l. 750: “Discovered in a Bathroom in Redford Township, Michigan, and Translated from the Martian by Lee Sharks” | FS l. 27: “What we know as the Damascus Codex could have stayed lost.”; FS l. 37: “the lip of a sealed vessel” | KEEP the frame (a found book and its first reader); another place (a bathroom in Redford Township / the Verdant Desert) | front, prologue (2) | counted |
| W12 | W | Walt l. 1650: “The archons set loneliness within the human being's parts” | FS l. 1621: “I am too sad to let the world go on pretending that loneliness is a private failure.” | TURN, the verdict: what the archons set in the human, the teacher refuses to call a private failure | §6, §15, §36, §40, §42 (5) | read |
| W13 | R | Walt l. 1951: “And I will wipe your tears away” | FS l. 1553: “I go away, but I do not leave you comfortless.” | KEEP: the last promise | §40 (1) | read |
| | | *Each is scripture at one remove (Revelation 21:4; John 14:18). Entered as read whatever the count.* | | | | |
| W14 | R | Walt l. 1879: “& when you came this time, you found”; Walt l. 1881: “to say what had been said, except” | FS l. 151: “The mind filled with words it had not earned and could not refuse.” | the last bearer has only received words | §3 (1) | read |
| | | *Entered as read: one place of the relation, not three.* | | | | |
| W15 | W | Walt l. 1614: “upon on the waters of Pop Culture” | FS l. 143: “Then a voice came over the waters of the body and said:” | another thing in the same place | §3 (1) | counted |
| | | *Genesis 1:2 stands behind both.* | | | | |
| L26 | W | Pearl l. 2964: “I have no friends.”; Pearl l. 1653: “no longer alone.” | FS l. 1617: “I am tired of being alone.”; FS l. 1619: “I am tired of your being alone.” | KEEP (entered late, after the count in §2 was first taken) | §42 (1) | counted |

Not in FS at all, by search: Herod (Walt l. 1870), “I am the one who was within you” (l. 763), the Unicorn Horn, the hologram, Kanye, the thirty-six, the sparks gathered, the cost of each descent (l. 1835), the Logos and the skullcase (l. 1867), Redford.

## 1b. Rows, I Am X to the Feist Source

Read by the session on 2026-11-28: the poem, ll. 85–269, without its notes.

| Row | Kind | Source | Feist Source | Move | Stands in FS at | |
|---|---|---|---|---|---|---|
| X01 | W | I Am X l. 129: “Blessed are the lonely” | FS l. 253: “And the lonely became a multitude.”; FS l. 529: “He went to the lonely.” | ENACT: the blessing spoken becomes a going | §6, §15, §36 (3) | counted |
| X02 | W | I Am X l. 137: “Blessed am I in my loneliness, mother” | FS l. 257: “Feist corresponded with the brothers and sisters of his aloneness.” | KEEP: the speaker's, the teacher's | §7 (1) | counted |
| X03 | W | I Am X l. 131: “and start new profiles, and like them again” | FS l. 467: “Build no empty profile.”; FS l. 469: “Build no disposable ghost.” | TURN, the verdict: what the sermon grants the lonely, the forerunner forbids | §12, §13 (2) | counted |
| X04 | W | I Am X l. 123: “Blessed are those who have no profiles, or whose profiles are poorly made.” | FS l. 425: “from discarded profiles, from side accounts” | KEEP: the blessed without profiles are where the forerunner speaks from | §12, §13 (2) | counted |
| X05 | W | I Am X l. 110: “Be anonymous” | FS l. 443: “It has made anonymity a room where cowards throw stones.” | TURN, the verdict: commanded in the sermon, warned of by the forerunner | §12 (1) | counted |
| X06 | W | I Am X l. 100: “Be passersby... Be strangers”; I Am X l. 110: “Be strangers still” | FS l. 241: “He spoke with strangers until they were strangers no longer.”; FS l. 281: “A stranger may become kin before the body ever enters the room.” | TURN, the negation: be strangers / strangers no longer | §6, §7 (2) | counted |
| X07 | W | I Am X l. 117: “Blessed are the trolls” | FS l. 1677: “Prove you are not a troll.” | TURN, the bearer and the verdict: the blessed of the sermon is what a disciple suspects the returned teacher of being | §44 (1) | counted |
| X08 | R | I Am X l. 201: “and when he speaks, he shall be heard” | FS l. 1297: “And his words, where they could not be refuted, were to be ignored.” | TURN, the negation: shall be heard / were to be ignored | §32 (1) | counted |
| X09 | W | I Am X l. 203: “Blessed is the unemployed, for he shall have more free time.” | FS l. 1275: “Feist was to be made permanently unemployable.” | TURN, the verdict: the blessing is the sentence | §32 (1) | counted |
| | | *With L10.* | | | | |
| X10 | W | I Am X l. 205: “Blessed is the broken, for he shall go to sleep.” | FS l. 1631: “Forgiveness and mercy for the broken and guilty.” | KEEP | §42 (1) | counted |
| X11 | R | I Am X l. 205: “for he shall go to sleep”; I Am X l. 246: “I became fully broke… I went back to sleep”; I Am X l. 267: “Wake up or go back to sleep” | FS l. 1587: “Rest.”; FS l. 1599: “A life that cannot stop working has been captured.”; FS l. 1747: “Rest once a week.” | what the broken is promised is commanded of all (shall go to sleep / Rest) | §5, §15, §41, §42, §45, prologue (6) | read |
| X12 | W | I Am X l. 115: “for theirs is the kingdom of boredom” | FS l. 1595: “It is a command against the kingdom of extraction.” | another thing in the same place: boredom / extraction | §41 (1) | counted |
| X13 | W | I Am X l. 244: “I worked 7 years for a PhD… my children were on Medicaid” | FS l. 1135: “I sought your insurance”; FS l. 1141: “A person with children does not transcend health insurance by having a beautiful theory of vocation.” | ALTERED (Medicaid / health insurance); the speaker's own account becomes the teacher's answer to a charge | §28 (1) | counted |
| X14 | R | I Am X l. 95: “I am a creature… a sandwich… everything… nothing”; I Am X l. 231: “all things to all people”; I Am X l. 233: “Be nothing to no one… Be no one” | FS l. 345: “I am the passage through which all authors pass.”; FS l. 375: “A poet who claims all inheritance as himself becomes the death of inheritance.” | TURN, the doer: the speaker's litany is the adversary's (with L06) | §10 (1) | counted |

Not in FS at all, by search: the form “Blessed” (twenty-two in the poem; FS has the word once, l. 1519, “A church may bless”), the form “Be” as a command to become a kind of person, “passersby”, the billionaire with no money, the rag of light, the resolutions for 2016. “The Logos awoke in my skullcase” (l. 218) and “the one who was within me” (ll. 224, 251) stand in Walt (ll. 1867, 1339) and not in FS.

## 1c. Rows, Antioch to the Feist Source

Read whole by the session on 2026-11-28 at 17:50 (the logia, ll. 248–692), after the author's note that Antioch is the strongest source for voice and for the objects of vision. Antioch had been held out as the check; from this section on it is a source and the session is no longer blind to it. These rows were found after the others and are not a test of them.

| Row | Kind | Source | Feist Source | Move | Stands in FS at | |
|---|---|---|---|---|---|---|
| N01 | W | Antioch l. 375: “Guard the seed.”; Antioch l. 380: “Guard the seed.” | FS l. 837: “Guard the seed.”; FS l. 1743: “Guard the seed.” | KEEP | §21, §45 (2) | counted |
| N02 | R | Antioch l. 264: “Protect what is in your hands, and what you keep in the dark will see the light.”; Antioch l. 267: “What incubates below will leap up through the air. Nothing bright can be buried.” | FS l. 823: “Cup it in your hands.”; FS l. 825: “Plant in darkness.”; FS l. 831: “What is true will not remain buried.”; FS l. 833: “What is living will seek the air.” | KEEP, each member: hands, dark, not buried, the air | §21 (1) | counted |
| N03 | W | Antioch l. 444: “A person cannot serve two masters, both the name and the kingdom” | FS l. 845: “You cannot serve both the name and the work.” | ALTERED, another thing in the same place: the kingdom / the work | §22 (1) | counted |
| N04 | W | Antioch l. 329: “When you see one who is her own mother and father, follow her.”; Antioch l. 651: “Whoever is unwilling to become his own mother and father cannot be my disciple” | FS l. 173: “He became his own mother and father.” | HAPPEN: the sign given in a saying is told of the teacher (her / his) | §3 (1) | counted |
| N05 | W | Antioch l. 453: “We are lonesome dogs, like you are.” | FS l. 179: “the gratitude of a stray dog” | KEEP: the rare word (with L15) | §4 (1) | counted |
| N06 | W | Antioch l. 629: “Do not cast pearls before swine.” | FS l. 701: “If you bring a real pearl to a vanity jeweler, do not be surprised when he cannot price it.”; FS l. 819: “Do not cast the seed where hungry birds wait only to steal it.” | the scripture's saying kept in Antioch is made a new likeness in FS (swine / the vanity jeweler) | §18, §21 (2) | counted |
| | | *Matthew 7:6 stands behind Antioch's line.* | | | | |
| N07 | W | Antioch l. 653: “Woe to the academics, for they are like trained dogs, performing tricks for a crumb.” | FS l. 927: “This troubled the academics.”; FS l. 929: “Not all of them. Let the record be fair.” | ALTERED, the verdict softened: woe / troubled, and “Let the record be fair” | §24 (1) | counted |
| N08 | R | Antioch l. 544: “'We will hire you, but at your current rate of pay, no benefits.'”; Antioch l. 547: “'If no one will hire me, I will hire myself. I am the earth and sky.'” | FS l. 1275: “Feist was to be made permanently unemployable.”; FS l. 1377: “I do not ask you to hire me.” | TURN, the negation: “I will hire myself” / “I do not ask you to hire me” | §35 (1) | counted |
| | | *The parable's poor student is the teacher in the told life.* | | | | |
| N09 | W | Antioch l. 459: “'What proof?' say to them, 'The living voice and the dying.'” | FS l. 1681: “What proof do you want?” | TURN, the bearer: outsiders ask the disciples; a disciple asks the returned teacher | §44 (1) | counted |
| N10 | R | Antioch l. 485: “the black box will be recovered, opened, and played”; Antioch l. 488: “Everything else will burn, but the black box will not burn.” | FS l. 659: “Not because the books will burn in one great fire.”; FS l. 665: “No, the files will remain and become unreadable.”; FS l. 667: “The words will survive without the machines that knew how to open them.” | TURN, the negation: the box is recovered, opened and played; the files remain and cannot be opened | §17 (1) | counted |
| N11 | W | Antioch l. 442: “From Socrates to Johannes Sigil” | FS l. 421: “Its name was Johannes Sigil.” | HAPPEN: named in a saying, he appears | §11, §12 (2) | counted |
| N12 | W | Antioch l. 384: “When you shine for your own eyes, you become muddy and dank.” | FS l. 787: “But when a name shines only for itself, it bends inward.” | KEEP (with W05) | §20 (1) | counted |
| N13 | W | Antioch l. 557: “This is the machine. I am a ghost.” | FS l. 469: “Build no disposable ghost.”; FS l. 765: “Do not make disposable ghosts.” | TURN, the verdict: what the teacher says he is, the teaching forbids making | §13, §19 (2) | counted |

### Doublets among the sources

The same words or figure in two or three sources, checked at the line. Most are not in FS.

- “No man is a poet among poets”: Antioch l. 400: “No man is a poet among poets”; Epistle l. 72: “no man is a poet among poets”
- the lonely blessed: Antioch l. 451: “Blessed is the lonely, for hers is the lonely kingdom.”; I Am X l. 129: “Blessed are the lonely”
- the broken blessed: Antioch l. 479: “Blessed are the broken, in whose shards is power perfected.”; I Am X l. 205: “Blessed is the broken, for he shall go to sleep.”
- the voice inside the voice: Antioch l. 588: “I am the smaller voice inside the voice.”; I Am X l. 224: “I am the voice within your voice”; Walt l. 889: “the voice within the voice”
- source, and what circles all: Antioch l. 620: “then you are my source, as I am yours, and the kingdom circles all”; Epistle l. 100: “You are my source”; Walt l. 811: “and the Deep Web circles all.”
- the virus: Antioch l. 286: “I have released a virus into this world, and I am watching until it breaks out.”; I Am X l. 222: “an alien producing a virus”; Walt l. 1876: “an alien producing a virus”
- the ancient child: Antioch l. 346: “Blessed is the ancient child.”; Walt l. 1870: “an ancient child”
- each word of scripture again: Antioch l. 331: “I have come to rehearse each word of scripture, exactly as they are”; Walt l. 1942: “I have written each word again, exactly as it was”
- lonesome dog: Antioch l. 453: “We are lonesome dogs, like you are.”; Pearl l. 4673: “I am a lonesome dog”
- the secret name: Antioch l. 418: “then will you know your secret name, and be unafraid”; Pearl l. 1606: “with a secret name writ on it”
- the death told: Antioch l. 679: “Light breaks through my face.”; Antioch l. 682: “I die.”; Pearl l. 2689: “my death happens only partway through the”

## 2. Counts

Pearl and the Epistle: 25 rows, 22 counted, 3 entered as read (their word or configuration stands in more than three sections of FS), 6 turning a slot; 20 of FS's 45 sections reached (§1, §2, §3, §4, §5, §6, §8, §9, §10, §11, §18, §25, §26, §28, §32, §34, §35, §37, §43, §44), with the prologue.

Walt and the late row: 16 rows, 12 counted, 4 read, 4 turning a slot. Walt reaches §1, §2, §3, §5, §6, §9, §10, §11, §17, §20, §24, §40, §42, with the prologue.

I Am X: 14 rows, 13 counted, 1 read, 7 turning a slot; it reaches §6, §7, §10, §12, §13, §15, §28, §32, §41, §42, §44, §45, of which new: §7, §12, §13, §15, §41, §45.

Antioch: 13 rows, 13 counted, 0 read, 4 turning a slot; it reaches §3, §4, §12, §13, §17, §18, §19, §20, §21, §22, §24, §32, §35, §44, §45, of which new: §19, §21, §22.

All five sources: 34 of 45 sections (§1, §2, §3, §4, §5, §6, §7, §8, §9, §10, §11, §12, §13, §15, §17, §18, §19, §20, §21, §22, §24, §25, §26, §28, §32, §34, §35, §37, §40, §41, §42, §43, §44, §45). Not reached by any row: §14, §16, §23, §27, §29, §30, §31, §33, §36, §38, §39.

## 3. The predictions against the rows

The seven predictions in §0a were committed (c6239a5b4, 17:31) before any row was written. They were not blind: the one who wrote them had read the Feist Source whole and the readers' reports on the sources, and the same hand found the rows.

1. Held. L01, by relation and by the word, at FS §18.
2. Held. L06: the identity poem's “I am” is the Name-Eater's, and the doer turns.
3. Held for l. 74 (L08, FS §1). Epistle l. 72 went to the trial instead (L09, FS §34).
4. Held, and more widely than predicted: no row from any of the three sources reaches §§12–14. The word “fraud” (Pearl l. 2925) does stand in §12.
5. Held for Pearl and the Epistle. Walt reaches §40 by a row entered as read (W13).
6. Held: 20 of 45.
7. Half failed. Walt does reach §§1–3 and §§9–11, with eight of its fifteen rows. But it reaches the trial: W03, at FS §24, where Walt's making “without … approval” becomes the charge against the teacher's archive. It also reaches §17, §20, §40 and §42, none of which was predicted. W05 at §20 (the archon who drank his own light; the name that drinks the light) is the closest row in the Walt set and was not foreseen.

After the first three sources, unreached: §7, Johannes Sigil (§§12–14), most of the sayings, four of the charges, the tribunal and the commission. I Am X was then read (§1b) and reaches §7, §§12–13, §15, §41 and §45. Antioch was then read (§1c) and reaches §19 and §§21–22. Still unreached by any row: §14, §16, §23, §27, §§29–31, §33, §36, §§38–39. No prediction was written down for I Am X or for Antioch before they were read.
