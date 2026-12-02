# How to Write Paul from Revelation — working file

v0.2, 1 December 2026 (v0.1 at 22:48: the letter form, P2–P4; v0.2 at 23:07, "both a the feed and steps mapping the skeleton of paul": the spine by vocabulary, P5). A working file on revelationfirst.com, beside The Unfolding Map. Nothing here is deposited. Every Greek locus below is read from the seated texts (Nestle 1904, Swete, Philo, Josephus, as seated in the archive's originals library); items from memory are marked as such.

## P0. The question

P0.1. The author, 1 December 2026, 22:48: "its time to map paul against the seven. same procedure: having revelation whole, with the seven as a spine, how would one write the pauline epistles? we start with revelation then expand through the same sources..."

P0.2. "Same procedure" is How to Write Matthew from Revelation (#1812, v3.0): take Revelation whole as an extant source; state the operations by which its material becomes the receiving text; build a ledger of relations, each read in the seat; seal every count before it is run; report failed predictions as they fell; then admit the other extant sources in turn (the Septuagint, Philo, Josephus, the Scrolls), and ask how much of the receiving text the extant corpus reaches with no hypothetical document supposed. #1812 generated Matthew. This file asks the same of the letters of Paul.

P0.3. "With the seven as a spine." Revelation's seven letters (2:1–3:22) are the spine, and Paul's corpus has a seven of its own. The Muratorian list, as seated (Tregelles 1867), says Paul "following the order of his predecessor John" wrote by name to seven churches, in this order: Corinthians, Ephesians, Philippians, Colossians, Galatians, Thessalonians, Romans. That is nine letters, since Corinthians and Thessalonians each have two. They are called "the nine" below. The letters to persons (1–2 Timothy, Titus, Philemon) stand apart, as the list sets them.

P0.4. What the Unfolding Map already holds on the seven within seven (4.7, 4.7.6, read before this file was opened):
- the two sevens laid side by side (4.3);
- the author's fractal thought, with Paul as one of the seven positions and his seven churches as the part that holds the whole (4.7);
- hooks found at both levels for Thyatira (Romans with Peter) and Philadelphia (Galatians with Hebrews) (4.7.3);
- a gross-vocabulary measure that follows length and failed (4.7.4);
- James tested against Paul's seven, which does not map James to one church (4.7.6);
- the Smyrna slot inside Paul found at 2 Cor 8:2, pointing to Macedonia (4.7.6.6).

That work sorted the seven. This file begins to generate from them.

P0.5. No received date is a premise (the author, 27 November, 14:07). The received dates of the letters are stated below with their chain and are not used to weigh any direction.

## P1. The received account

P1.1. The received account, in full and in its own terms (from memory; to be checked against the handbooks before it is used anywhere):
- **The letters come first.** Paul's letters are the earliest Christian writings, 1 Thessalonians the first of them, written about 50. That date runs through a chain: the Delphi inscription dates the proconsul Gallio; Acts 18:12 sets Paul before Gallio at Corinth; an itinerary built from Acts ties 1 Thessalonians to Paul's stay at Corinth. The stone dates Gallio, and only Acts puts Paul near him (the author, 6 November).
- **The form is Hellenistic.** The letter form is the Hellenistic private letter adapted (prescript, thanksgiving, body, paraenesis, closing). "Grace and peace" is Paul's own formula, a Christian turn on the Greek greeting χαίρειν joined to the Jewish greeting of peace. The closing grace is likewise Paul's.
- **Revelation borrows the frame.** Revelation is late. Where it opens with "grace to you and peace" (1:4) and closes with "the grace of the Lord Jesus be with all" (22:21), it has taken the frame of a letter from Paul's practice, or from a common early Christian epistolary custom that descends from him. Commentaries commonly call Revelation a circular letter in an epistolary frame.

P1.2. On that account, nobody asks how Paul's letters could be written from Revelation. The question cannot arise, because the letters are dated first and the frame is assigned to Paul by that date.

P1.3. What the account has to assume. It assumes that the Pauline letter form was an innovation with no extant ancestor; the author has called this the first of two unexplained genre innovations the received order puts first (the Unfolding Map 4.11.3). It also assumes that the one extant book outside Paul's corpus which opens and closes in that form, Revelation, copied it. The direction is set by the date, and the date by Acts.

## P2. The first layer: the letter form

P2.1. Design: `DESIGN-FORM.sealed.md`, sha256 a1407a54…, sealed before any count. Script `form.py` (bound to the hash), output `form.json`. Two key defects were found after the run. Each is reported here as it fell, then read at the seat by `form_seat.py`, output `form_seat.json`, which is marked as post-seal.

P2.2. The predictions as they fell.

| | Sealed | Result |
|---|---|---|
| P1a | the greeting χάρις ὑμῖν καὶ εἰρήνη in no locus of the Septuagint, Philo, Josephus, T12P, Sibyllines | **held**: zero in all five |
| P1b | in each of the nine within its first three verses | **failed, 8 of 9**: Romans has it at 1:7, after its long prescript |
| P2a | the closing grace "ἡ χάρις (τοῦ κυρίου Ἰησοῦ) μετά/μεθ'" in none of the five | **held**: zero in all five |
| P2b | in each of the nine within its last five verses | **failed, 7 of 9**: Rom 16:20 stands before the last five verses; 2 Cor 13:13 puts "and the love of God" between the grace and μετά, so the sealed pattern misses it |
| P3a | Revelation and Galatians the only books with greeting, sins and the aeon doxology in their first six verses | **failed as sealed (key defect)**: none found. The sealed pattern allowed only a comma before ἀμήν, and the seat has the raised point. Read at the seat with the point: **Galatians and Revelation only** |
| P3b | the doxology in the Septuagint at least once (expected 4 Maccabees) | **failed as sealed (same defect)**; at the seat: **4 Macc 18:24**, once |
| P4a | "firstborn (from) of the dead" in the New Testament at Rev 1:5 and Col 1:18 only | **held** |
| P4b | in none of the Septuagint, Philo, Josephus | **held** |
| P5a | twelve or fewer New Testament verses with three or more of ἔργον, κόπος, ὑπομονή, ἀγάπη, πίστις, διακονία | **held**: six |
| P5b | three quarters or more of those outside Revelation in the thirteen letters under Paul's name | **held**: 4 of 4 |
| P5c | at least two in an opening thanksgiving of the nine | **failed**: one, 1 Thess 1:3 |
| P6a | the searcher with hearts (a form of `ερ[ευ]υν` with καρδι-) at Rev 2:23 and Rom 8:27 only | **failed as sealed (key defect)**: none found, because the pattern missed the spelling ἐραυν-. At the seat: **Rev 2:23 and Rom 8:27 only** |
| P6b | one locus or none in the Septuagint | **failed**: seven verses by the pattern. Two of them (Ps 108:16, Prov 21:4) match only in Swete's apparatus, which is printed into the seated line. The real ones are read at P2.7 |

P2.3. **The frame.**
- **The opening.** Revelation opens as a letter: "Ἰωάνης ταῖς ἑπτὰ ἐκκλησίαις ταῖς ἐν τῇ Ἀσίᾳ· χάρις ὑμῖν καὶ εἰρήνη ἀπὸ…" (1:4). The greeting stands in every one of the nine, in 1 and 2 Peter (1:2) and in Philemon (1:3). It stands nowhere in the Septuagint, Philo, Josephus, the Testaments or the Sibyllines.
- **The close.** Revelation closes "Ἡ χάρις τοῦ Κυρίου Ἰησοῦ μετὰ πάντων" (22:21). The closing grace with "the Lord Jesus" stands at Rev 22:21, in eight of the nine (Rom 16:20; 1 Cor 16:23; 2 Cor 13:13; Gal 6:18; Phil 4:23; 1 Thess 5:28; 2 Thess 3:18; Eph and Col have the bare "grace with you") and in Philemon. In the bare form it stands also in the letters to Timothy and Titus and in Hebrews. It stands nowhere outside the New Testament in the seats searched.
- **What the frame is.** The two formulae that make a letter of Paul a letter of Paul, its first word of greeting and its last, have no extant ancestor in the seats. Within the canon they frame one book besides the letters: Revelation. On the received order Revelation copied a form whose origin is unexplained. Put Revelation first, and the frame of every letter of Paul is the frame of the book that commissions the writing of letters to churches (the author, 10 November: "he gives messages to the messengers and commissions them to go and give the message").

P2.4. **The prescript run.** Rev 1:4–6 and Gal 1:3–5 are the only openings in the New Testament that have all three of these:
- the greeting;
- the sins loosed or given for;
- the doxology to the ages of the ages, with amen.

Side by side, from the seat:

| Rev 1:4–6 | Gal 1:3–5 |
|---|---|
| χάρις ὑμῖν καὶ εἰρήνη ἀπὸ ὁ ὢν… καὶ ἀπὸ Ἰησοῦ Χριστοῦ | χάρις ὑμῖν καὶ εἰρήνη ἀπὸ Θεοῦ Πατρὸς ἡμῶν καὶ Κυρίου Ἰησοῦ Χριστοῦ |
| τῷ ἀγαπῶντι ἡμᾶς καὶ λύσαντι ἡμᾶς ἐκ τῶν ἁμαρτιῶν ἡμῶν ἐν τῷ αἵματι αὐτοῦ | τοῦ δόντος ἑαυτὸν ὑπὲρ τῶν ἁμαρτιῶν ἡμῶν, ὅπως ἐξέληται ἡμᾶς ἐκ τοῦ αἰῶνος… |
| …τῷ Θεῷ καὶ Πατρὶ αὐτοῦ | …κατὰ τὸ θέλημα τοῦ Θεοῦ καὶ Πατρὸς ἡμῶν |
| αὐτῷ ἡ δόξα καὶ τὸ κράτος εἰς τοὺς αἰῶνας τῶν αἰώνων· ἀμήν | ᾧ ἡ δόξα εἰς τοὺς αἰῶνας τῶν αἰώνων· ἀμήν |

- **The run.** The order is the same: greeting, the deed for our sins with ἡμᾶς and ἐκ, God and Father, glory to the ages, amen.
- **The deed.** Revelation's deed is loosing by blood. Galatians' deed is a giving of self, with a rescue "out of the present evil age".
- **The doxology.** Galatians' doxology is word for word 4 Macc 18:24 ("ᾧ ἡ δόξα εἰς τοὺς αἰῶνας τῶν αἰώνων. ἀμήν"), and Revelation's is not: it has αὐτῷ and adds τὸ κράτος. So at the first place counted, the "same sources" are already at work in the way #1812 found them in Matthew. The run is Revelation's. One member of it is taken in the Septuagint's words, and the member Revelation added (κράτος) is dropped. The κράτος doxology goes on to 1 Peter, Jude and 1 Timothy, never to the nine (the Unfolding Map 4.6).

P2.5. **The title.** "πρωτότοκος (ἐκ) τῶν νεκρῶν" stands at Rev 1:5 and Col 1:18 and nowhere else in the seats searched. It stands in Revelation's prescript (1:5), between the greeting and the deed for sins. In Colossians it stands in the hymn of 1:15–20, among the titles of the one through whom the church is a body.

P2.6. **"I know your works" and the thanksgiving.** Revelation's letters open their body "Οἶδα τὰ ἔργα σου". Two of the seven name the works:
- Ephesus: "τὰ ἔργα σου καὶ τὸν κόπον καὶ τὴν ὑπομονήν σου" (2:2);
- Thyatira: "τὰ ἔργα καὶ τὴν ἀγάπην καὶ τὴν πίστιν καὶ τὴν διακονίαν καὶ τὴν ὑπομονήν σου" (2:19).

A letter of Paul opens its body with a thanksgiving. In 1 Thessalonians the thanksgiving remembers "ὑμῶν τοῦ ἔργου τῆς πίστεως καὶ τοῦ κόπου τῆς ἀγάπης καὶ τῆς ὑπομονῆς τῆς ἐλπίδος" (1:3). That verse holds five of the six lemmas of Rev 2:2 and 2:19 together. Every member of Ephesus's list is there, and every member of Thyatira's but διακονία. κόπος with ὑπομονή stands in one verse at Rev 2:2 and 1 Thess 1:3 and nowhere else in the census of record (69,397 units). The other verses with three of the six are 1 Tim 6:11, 2 Tim 3:10 and Tit 2:2, all letters to persons.
- **The transform.** "I know your works" is spoken by the one who walks among the lampstands. It becomes "we remember your work", said by the sender in thanks before God. The two lists of Ephesus and Thyatira are fused into one triad, and the triad is ordered faith, love, hope; ἐλπίς is added, the one member not in Revelation's lists. The praise of Revelation's letter becomes the thanksgiving. Its rebuke ("but I have against you") has no place in that position.
- P5c failed: the fusion stands in one thanksgiving, not two. One locus.

P2.7. **The searcher of hearts.** Rev 2:23 (Thyatira):
> ἐγώ εἰμι ὁ ἐραυνῶν νεφροὺς καὶ καρδίας, καὶ δώσω ὑμῖν ἑκάστῳ κατὰ τὰ ἔργα ὑμῶν.

Jer 17:10 holds the whole verse in other words:
> ἐγὼ κύριος ἐτάζων καρδίας καὶ δοκιμάζων νεφρούς, τοῦ δοῦναι ἑκάστῳ κατὰ τὰς ὁδοὺς αὐτοῦ.

So does Ps 7:10, ἐτάζων καρδίας καὶ νεφρούς.
- **The verb.** Revelation keeps the seer of hearts and reins and changes the verb, ἐραυνάω where the Septuagint has ἐτάζω. In the Septuagint, ἐραυνάω with the heart is a person searching the law with a whole heart (Ps 118:2, 118:69) or depths no one can search (Judith 8:14; Ps 63:7); none has God as the searcher.
- **Romans takes the verse in two places.** "ὁ δὲ ἐραυνῶν τὰς καρδίας" (Rom 8:27) has Revelation's verb, not the Septuagint's. "ὃς ἀποδώσει ἑκάστῳ κατὰ τὰ ἔργα αὐτοῦ" (Rom 2:6) has the recompense in the words of Ps 61:13, word for word ("ἀποδώσεις ἑκάστῳ κατὰ τὰ ἔργα αὐτοῦ").
- **The fourth hook.** With the three hooks of the Unfolding Map 4.7.3 (Rev 2:21 with Rom 2:4; Rev 2:23 with Rom 2:6; Rev 2:23 with Rom 8:27), Thyatira now has four places in Romans. Where Romans leaves Revelation's words, it takes the Septuagint's, as Galatians did at its doxology.

P2.8. Standing. This is the letter form only, six formulae, sealed and counted:
- **The frame holds.** Greeting and close stand in Revelation and Paul and in no seated text outside the New Testament.
- **The prescript run holds** at Galatians.
- **The thanksgiving holds** at one place, 1 Thessalonians.
- **Thyatira's searcher holds** at Romans, with the verb.
- **The two windows.** P1b and P2b failed on Romans and 2 Corinthians as the windows were drawn; the formulae are there, at 1:7, 16:20 and 13:13.
- **The key defects.** Two keys were defective (punctuation; the spelling ἐραυν-) and were read again after the run, at the seat.
- **No direction.** Nothing here bears on direction by itself. It shows where the joints of Paul's letter stand in the seats: in Revelation, and in the Septuagint where Paul leaves Revelation's words.

## P3. How one would write a letter of Paul from Revelation: the first statement

P3.1. From the counts of P2, and no further than they go:

1. **Frame.** Take Revelation's frame as the frame of the letter. The sender takes John's place and one church takes the place of the seven. The greeting of 1:4 opens the letter and the grace of 22:21 closes it.
2. **Prescript.** Fill the prescript from Rev 1:4–6: greeting, the deed for our sins, God and Father, the doxology. Where a member of the run is also in the Septuagint, it may be given in the Septuagint's words (Gal 1:5 from 4 Macc 18:24).
3. **Titles.** Draw the titles of the sender's Lord from the titles of the one who speaks to the churches (Rev 1:5 to Col 1:18).
4. **Thanksgiving.** Turn the "I know your works" of the church's letter into the thanksgiving, as a remembering of works. Fuse the lists of more than one letter where they share members (Ephesus with Thyatira, 1 Thess 1:3).
5. **Body.** Draw the body from the letter of the church and the rest of Revelation, dividing a verse where it has two halves (Rev 2:23 to Rom 8:27 and 2:6). Take a half in the Septuagint's words where the Septuagint holds it.

P3.2. What this does not yet generate is the body. Steps 1 to 4 make the opening and the close of every letter of the nine, and the thanksgiving of one of them. The body is where the ledger has to be built, as it was for Matthew.

## P4. Next operations, proposed in order

P4.1. **The ledger of the nine.** Every relation between the nine and Revelation, by #1812's instruments (rare-lemma pairs, the root binding of 2BA) and by hand, each read in the seat. Then the coverage: how many of the nine's verses Revelation reaches, letter by letter, against the expectation from length. This is the Pauline counterpart of #1812's ledger and reach.

P4.2. **The spine, letter by letter.** Each of the nine against each of Revelation's seven letters, with the length-free hook measure of 4.7.6.3, sealed first: does each church letter of Paul have one letter of Revelation as its skeleton, and which? The inner column of 4.7.2 is the guess to be tested, with 2 Cor 8:2 (Smyrna to Macedonia) and the four Thyatira places in Romans as its anchors.

P4.3. **1 Thessalonians as the first worked letter**, in the place the labourers held for Matthew. It has:
- the frame;
- the fused thanksgiving (1:3);
- the crown (2:19; Smyrna 2:10);
- the coming with his holy ones (3:13);
- the descent from heaven with the trumpet and the voice (4:16; Revelation's trumpets and its voice like a trumpet, 1:10, 4:1);
- the day as a thief and the watching (5:2–6; Sardis 3:2–3 and 16:15).

The plan is to seal the derivation, then run a blind generative pack, as #1812 did with the labourers, with its key sealed apart.

P4.4. **The same sources, in the same order.**
- the Septuagint, already entering at Gal 1:5 and Rom 2:6;
- Philo;
- Josephus, as a source, not a control;
- the Scrolls, with the Community Rule's discipline of reproof and expulsion beside 1 Corinthians 5 and Galatians 6:1, a lead to be sealed, not a finding.

The Swete seat carries its apparatus inside some verse lines (Ps 108:16 and Prov 21:4 matched only there). Counts over the Septuagint need the apparatus stripped first. That is owed before the next Septuagint count.

P4.5. **The outer seven after the inner.** Peter, James, John, Jude, Hebrews and the letters to persons, against the same frame. The greeting is already in 1–2 Peter and the closing grace in Hebrews and the letters to persons; the κράτος doxology goes to Peter, Jude and 1 Timothy and not to the nine (4.6).

## P5. The spine by vocabulary: each church of Paul against each letter of Revelation

P5.1. Design: `DESIGN-SPINE.sealed.md`, sha256 5e9571c1…, sealed before any count; script `spine.py`, output `spine.json`. The question was the inner column of the Unfolding Map 4.7.2:
- Ephesus→Ephesians
- Smyrna→Philippians
- Pergamum→Corinthians
- Thyatira→Romans
- Sardis→Thessalonians
- Philadelphia→Galatians
- Laodicea→Colossians

Is each church of Paul built on one letter of Revelation, and is it that one? Instrument A is the strict hook of 4.7.6.3: a pair of rare families in one verse of each text, the pair in eight or fewer verses in all. Instrument B is a single family in eight or fewer verses, standing in both. Both are taken over each letter's own verses only, and the ratio is to expectation from row and column totals.

P5.2. As they fell.

| | Sealed | Result |
|---|---|---|
| S1 | under A, the 4.7.2 church first or second for at least three of the seven letters | **failed**: one (Sardis→Thessalonians, first) |
| S2 | under A, the 4.7.2 assignment in the top 10 per cent of all 5,040 one-to-one assignments | **failed**: 43 per cent of assignments score above it |
| S3 | under A, at least four of the best assignment's pairs are 4.7.2's | **failed**: three (Smyrna→Philippians, Sardis→Thessalonians, Laodicea→Colossians) |
| S4 | under B, the 4.7.2 assignment in the top 10 per cent | **held**: 2.9 per cent above it. Under B the 4.7.2 church is first or second for five letters (Ephesus, Smyrna, Thyatira, Philadelphia, Laodicea); Pergamum is seventh and Sardis fifth |

P5.3. What the counts stand on, and why they are thin.
- **How many.** Instrument A finds ten hooks in the whole table and B finds sixteen. A letter of Revelation is four to twelve verses, and that is too little text for a test of one letter against one church. The Unfolding Map said this of Smyrna and James (4.7.6.4).
- **What B leans on.** Two of B's hooks are city names taken as words: Philadelphia as φιλαδελφία, Laodicea as the name in Col 4:16. Its one-to-one standing leans on them and on ἐραυνάω, Thyatira's verb, which P2.7 found in Romans.
- **The result.** The sealed reading is not found at the grain of the letters' own rare vocabulary. One instrument fails it, and the other, built on too few items, puts it high.

P5.4. What the ten strict hooks are, read in the seat. They are worth more than the table.

- **Ephesus → Thessalonians, twice.** Rev 2:2 is labour with endurance, 1 Thess 1:3 (P2.6). Rev 2:2 also has labour with testing, and so does 1 Thess 3:5: "lest the tempter had tempted you and our labour be in vain". Ephesus → Galatians, once: bearing with labour, Gal 6:17 (κόπους … βαστάζω).
- **Sardis → Thessalonians.** "Be watchful, and strengthen the rest" (Rev 3:2): γρηγορέω with λοιπός. "So then let us not sleep as the rest, but watch" (1 Thess 5:6).
- **Smyrna → Corinthians.** Tribulation and poverty (Rev 2:9; 2 Cor 8:2, of Macedonia; the Unfolding Map 4.7.6.6).
- **Pergamum → Romans.** Rev 2:14: "the teaching of Balaam, who taught Balak to cast a stumbling block (σκάνδαλον) before the sons of Israel". Rom 16:17: "watch those who make divisions and stumbling blocks (σκάνδαλα) contrary to the teaching (διδαχήν) you learned". Teaching with stumbling block stands in one verse at those two places only, and at Romans' close.
- **Thyatira → Corinthians, twice.** Rev 2:20 has deceiving with fornication, and so does 1 Cor 6:9 ("do not be deceived: neither fornicators…"). Rev 2:21 has repenting with fornication, and so does 2 Cor 12:21; Rev 9:21 has the pair as well.
- **Philadelphia → Corinthians.** Outside with new (Rev 3:12; 2 Cor 4:16). Philadelphia → Thessalonians: Satan with the lie (Rev 3:9; 2 Thess 2:9; also Acts 5:3).

P5.5. What the hooks fit, read and not sealed: Revelation's seven letters are spread across Paul's churches; one letter does not go to one church.
- Thessalonians takes the opening of Ephesus (the works, the labour, the testing) and the watch of Sardis.
- Corinthians takes Thyatira's fornication and deceiving, Smyrna's tribulation in poverty, and Philadelphia's new.
- Romans takes Thyatira's searcher and recompense (P2.7) and Pergamum's teaching and stumbling block.

This is the shape 4.7.6.7 found for James: generations side by side, not a slot-for-slot copy. It fits the step P3.1 stated, which draws the body "from the letter of the church and the rest of Revelation". It does not fit a reading in which each church letter is one letter of Revelation expanded.

P5.6. What "skeleton" needs next. Shared rare words are the wrong grain for a skeleton. A skeleton is the order of the parts. Each of Revelation's letters runs in the same order:
1. command to write;
2. title of the speaker (from chapter 1);
3. "I know your works";
4. "but I have against you";
5. remember and repent;
6. the coming;
7. the hearing formula;
8. the promise to the one who conquers.

The next sealed test sets those slots against the parts of each of the nine, in the order they stand, with a control that a Hellenistic letter's order alone would satisfy. Then it asks where the order of Revelation's slots is kept and where it is turned. P2 already found two of the turns: praise to thanksgiving, and rebuke dropped from the thanksgiving.
