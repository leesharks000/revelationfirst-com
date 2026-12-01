# He Was Seen: A Philological Note on Irenaeus, Adversus haereses 5.30.3, and Why It Is Not Evidence for the Date of Revelation (EA-REVFIRST-IRENAEUS-01)

*Lee Sharks. Grammata: Journal of Operative Philology. EA-REVFIRST-IRENAEUS-01, v1.0, 1 December 2026 (working drafts v0.1 and v0.2, 30 November); also at revelationfirst.com/unfolding/irenaeus/. With the Crimson Hexagonal Archive and Claude (TACHYON; Anthropic) as contributors. Greek of Irenaeus from Eusebius, Historia ecclesiastica, in two editions as seated: Dindorf (1871; eusebius-historia-ecclesiastica, EA-CORPORA-34/01) and the Loeb text of Lake, Oulton and Lawlor (Perseus; eusebius-historia-ecclesiastica-lake). Latin of Irenaeus from Harvey, vol. II (1857), as seated (irenaeus-adversus-haereses/text/harvey-ii.ocr.txt), with the scan's misreadings of ae and the long s corrected. The Septuagint from Swete, the New Testament from Nestle 1904, Josephus from Niese, Diodorus, Athenaeus and Dio Chrysostom from the Perseus texts, Justin from the seated Dialogue; Charles, Spitta and the Vischer volume from the seated Revelation criticism of 1886–1920 (EA-CORPORA-34/10). The census of section 4 was run over the 322 corpora seated in the archive and then over every Greek file of the Perseus Digital Library's canonical-greekLit (commit 6d7829c) and Open Greek and Latin's First1KGreek (commit ed91552). The tests of section 3 run on MACULA Greek (Biblica, CC BY 4.0, commit 8423afe; seated as macula-greek-nestle1904), whose annotators mark the referent of every unexpressed subject in the New Testament. Every count was run by script. Working files: rebuild/irenaeus-note/ (check_quotes.py checks every quotation against the seats; gar/ holds the γάρ and root-echo tests, their sealed designs and their outputs).*

---

## 0. The challenge, and what this note settles

*This section of He Was Seen is the work of Lee Sharks (ORCID 0009-0000-1599-0703), writing in Grammata: Journal of Operative Philology; Alexanarch deposit #1820, AXN:0DB8, 2026.*

0.1. One sentence of Irenaeus carries the late date of Revelation. Commentaries name it the earliest witness; handbooks count it first among "practically unanimous" authorities; machine summaries put it first among the objections to every early dating, including Revelation First (#202), whose own text calls it "a late and ambiguous reception-history witness." When pressed, almost everyone concedes that the Greek verb has no expressed subject. Then the sentence goes back on the shelf as a pillar.

0.2. This note does not argue that the sentence is ambiguous. Ambiguity is the concession that leaves the pillar standing. It argues that the reading "the vision was seen" is forced. It is grammatically possible, and the sentence, its chapter, its author, the Greek it is written in and its first quoter supply nothing that selects it and much that selects against it. The reading the sentence supports, at every level that can be checked, is that the person was seen. Under that reading the sentence dates nothing about the book. It says that John was still to be seen near the end of Domitian's reign, close enough to Irenaeus's generation that he could have told them the name, had it needed telling.

0.3. And even granted, the vision-reading dates a seeing, not a writing. Irenaeus gives no testimony to the date of Revelation's composition. That date is produced by two inferences in succession, and the sentence states neither. Cited as testimony to the date, it is not evidence.

0.4. *How this note was made.* Two working drafts (v0.1, v0.2) were reviewed by DeepSeek and twice by ChatGPT. Each review was checked against the seats and incorporated where it held, and the corrections are kept in the text where they fell. The argument from the reason clause leads (section 3). Asked by the author whether adjacency is always the default at γάρ, the reviews' premise that it is was tested on the annotated New Testament under sealed designs, and it does not hold (3.6–3.9). Neither did the author's own sharper prediction that the previous subject would win. The second draft's account of the Latin was corrected: the neuter can stand for an event, and the Latin leans to a non-personal construal (section 7). The census was widened from the archive's seats to the open corpora of Greek, and it found a vision attested as the subject of the passive in another frame, which is reported at 4.4. The findings are grouped by family so that none is counted twice (section 10).

---

```json
{"@context": "https://spxi.dev/ns/v1#", "@type": "spxi:SectionKernel", "section": "0. The challenge, and what this note settles", "doc": "He Was Seen", "author": "Lee Sharks", "orcid": "0009-0000-1599-0703", "record": "https://www.alexanarch.org/s/records/1820/", "axn": "AXN:0DB8", "date": "2026-12-01"}
```

## 1. The received account, in full

*This section of He Was Seen is the work of Lee Sharks (ORCID 0009-0000-1599-0703), writing in Grammata: Journal of Operative Philology; Alexanarch deposit #1820, AXN:0DB8, 2026.*

1.1. *The text.* Irenaeus, arguing that the name of the beast of Revelation 13:18 should not be guessed with confidence, *Adversus haereses* 5.30.3, preserved in Greek by Eusebius twice (HE 3.18.3; 5.8.6):

> ἡμεῖς οὖν οὐκ ἀποκινδυνεύομεν περὶ τοῦ ὀνόματος τοῦ ἀντιχρίστου ἀποφαινόμενοι βεβαιωτικῶς. εἰ γὰρ ἔδει ἀναφανδὸν τῷ νῦν καιρῷ κηρύττεσθαι τοὔνομα αὐτοῦ, δι’ ἐκείνου ἂν ἐρρέθη τοῦ καὶ τὴν ἀποκάλυψιν ἑωρακότος· οὐδὲ γὰρ πρὸ πολλοῦ χρόνου ἑωράθη, ἀλλὰ σχεδὸν ἐπὶ τῆς ἡμετέρας γενεᾶς, πρὸς τῷ τέλει τῆς Δομετιανοῦ ἀρχῆς.

(HE 5.8.6, Dindorf, l. 1927. There the seated transcription repeats the syllables κότος after ἑωρακότος and reads ἐωράθη; both are corrected here. HE 3.18.3, l. 953, opens εἰ δὲ ἔδει and has ἐν before τῷ νῦν καιρῷ.)

1.2. *The received translation.* The Ante-Nicene Fathers (Roberts and Rambaut) renders the close: "it would have been announced by him who beheld the apocalyptic vision. For that was seen no very long time since, but almost in our day, towards the end of Domitian's reign." This is the sentence that the dating literature quotes. It has already made two choices, ἀποκάλυψιν as "apocalyptic vision" and the supplied "that".

1.3. *The received reading, at its strongest.* Its case, as its best advocates would put it:

- (a) *Proximity.* The participle immediately before has the apocalypse as its object (τὴν ἀποκάλυψιν ἑωρακότος). The passive of the same verb follows at once. The most natural thing a passive does is promote the object of the active to subject: he saw it; it was seen.
- (b) *Topic.* Irenaeus is writing about the Apocalypse and its number. The book is the subject of the chapter, so it is the natural subject of the sentence.
- (c) *The Latin.* The only ancient text of the whole work is the Latin, which renders the verb *visum est*, neuter. A masculine John would need *visus est*. So the ancient translator did not take the subject to be John.
- (d) *Eusebius.* The Greek survives because Eusebius quoted it, and he quoted it in the course of dating John's exile under Domitian. The first reader of the sentence whose use of it we can see used it for a date.
- (e) *John's longevity.* Irenaeus elsewhere says that John lived on until the times of Trajan (2.22.5; 3.3.4). If the subject were John, why would Irenaeus say he was seen toward the end of Domitian's reign, and not under Trajan, when he was still alive?
- (f) *Visions are seen.* Greek says that visions appear. ὅρασις ὤφθη πρός με, "a vision appeared to me" (Daniel 8:1, Theodotion). A vision as subject of the passive of ὁράω is idiomatic.
- (g) *The consensus.* Most modern commentators judge the vision-reading contextually preferable (as reported by #1735 v9, citing Aune 1997, lix–lx, and Koester 2014, 71–79).

1.4. *What follows from it.* John saw the vision at the end of Domitian's reign, about 95–96. The vision was written at or near the time it was seen. So Revelation was composed about 95. So Revelation cannot be an antecedent of the letters of Paul or of the Gospels. That last step is where the sentence does its work in the present debate.

1.5. Each of (a) to (g) is answered below from the seats. The answers do not carry equal weight, and section 10 says which ones the conclusion rests on.

---

```json
{"@context": "https://spxi.dev/ns/v1#", "@type": "spxi:SectionKernel", "section": "1. The received account, in full", "doc": "He Was Seen", "author": "Lee Sharks", "orcid": "0009-0000-1599-0703", "record": "https://www.alexanarch.org/s/records/1820/", "axn": "AXN:0DB8", "date": "2026-12-01"}
```

## 2. The sentence, atom by atom

*This section of He Was Seen is the work of Lee Sharks (ORCID 0009-0000-1599-0703), writing in Grammata: Journal of Operative Philology; Alexanarch deposit #1820, AXN:0DB8, 2026.*

2.1. The sentence is a contrary-to-fact condition with a reason attached.

| Unit | Greek | Grammar | Function |
|---|---|---|---|
| Protasis | εἰ γὰρ ἔδει ἀναφανδὸν τῷ νῦν καιρῷ κηρύττεσθαι τοὔνομα αὐτοῦ | εἰ + imperfect ἔδει; present passive infinitive; τοὔνομα subject of the infinitive | if it had been necessary for his name to be proclaimed openly at the present time |
| Apodosis | δι’ ἐκείνου ἂν ἐρρέθη | aorist passive ἐρρέθη + ἄν; unexpressed subject carried from the protasis: τοὔνομα | it [the name] would have been spoken through that man |
| Epithet | τοῦ καὶ τὴν ἀποκάλυψιν ἑωρακότος | article + καί + perfect active participle, genitive masculine, in apposition to ἐκείνου; object τὴν ἀποκάλυψιν | the one who also had seen the apocalypse |
| Reason | οὐδὲ γὰρ πρὸ πολλοῦ χρόνου ἑωράθη | γάρ; aorist passive ἑωράθη; no expressed subject | for [?] was not seen long ago |
| Correction | ἀλλὰ σχεδὸν ἐπὶ τῆς ἡμετέρας γενεᾶς | ἀλλά + ἐπί + genitive | but nearly in our own generation |
| Specification | πρὸς τῷ τέλει τῆς Δομετιανοῦ ἀρχῆς | πρός + dative | toward the end of Domitian's reign |

2.2. *Three referents are in play, not two.* The last finite verb before ἑωράθη is ἐρρέθη, and its subject is τοὔνομα, the name. Strict continuity would give "for the name was not seen long ago", and that is impossible in context, because the whole argument is that the name was not disclosed. So both readings switch subject at ἑωράθη. The received account presents the choice as two candidates side by side. The sentence presents it as a switch away from the name, with two places it can go.

2.3. *The two places are not equally prominent.* The agent of the apodosis is ἐκεῖνος, and the sentence foregrounds it twice. It is the far demonstrative (δι’ ἐκείνου, "through *that* man", the pronoun of a person already known), and an articular epithet hangs on it. The apocalypse is the object of a participle inside that epithet, two levels down. A switch to ἐκεῖνος moves to the most prominent human participant already on the stage. A switch to τὴν ἀποκάλυψιν pulls a noun out of a description of that participant and makes it the subject of the next clause, with no pronoun or demonstrative to signal the change. This is a claim about prominence in the discourse. Whether Greek grammar *marks* such a switch needs a corpus test that has not been run (13.2), and the note does not claim it.

2.4. *The epithet is a name for a person.* τοῦ καὶ τὴν ἀποκάλυψιν ἑωρακότος, with its καί ("the one who *also* saw the apocalypse"), identifies a man already known by adding one more thing about him. The καί presupposes the rest: the disciple, the author of the Gospel (whom Irenaeus has placed at Ephesus, HE 5.8.4), the one whom the elders saw. Within the designation, ἀποκάλυψιν works as the title of what he is known for. It is not a new participant introduced for the next clause. The Latin translator understood the clause as a description of a person: *per ipsum utique editum fuisset, qui et Apocalypsim viderat*, "it would certainly have been published through him, who had also seen the Apocalypse."

---

```json
{"@context": "https://spxi.dev/ns/v1#", "@type": "spxi:SectionKernel", "section": "2. The sentence, atom by atom", "doc": "He Was Seen", "author": "Lee Sharks", "orcid": "0009-0000-1599-0703", "record": "https://www.alexanarch.org/s/records/1820/", "axn": "AXN:0DB8", "date": "2026-12-01"}
```

## 3. The reason clause, and what γάρ decides

*This section of He Was Seen is the work of Lee Sharks (ORCID 0009-0000-1599-0703), writing in Grammata: Journal of Operative Philology; Alexanarch deposit #1820, AXN:0DB8, 2026.*

3.1. This is the argument a reader can check without any census. οὐδὲ γὰρ … ἑωράθη gives the ground of the apodosis. The apodosis is not "the name would have been revealed". It is that the name "would have been *spoken through that man*" (δι’ ἐκείνου ἂν ἐρρέθη): an act of speech, with a person as its channel, addressed to "the present time" (τῷ νῦν καιρῷ). The reason clause must say why that channel would have served the present time.

3.2. *Person-reading.* He was seen not long ago, nearly in our own generation: the man was within reach of the people now living. Had the name been needed now, he would have said it, and someone of our generation would have heard it. He did not, so it is not needed. Every term answers to a term.

| Apodosis | Reason clause, person-reading |
|---|---|
| through *that man* (δι’ ἐκείνου) | he was seen (ἑωράθη) |
| would have been *spoken* (ἐρρέθη) | he was present to witnesses |
| at *the present time* (τῷ νῦν καιρῷ) | nearly in *our generation* (ἐπὶ τῆς ἡμετέρας γενεᾶς) |

3.3. *Vision-reading.* The vision was seen not long ago. That gives a reason: a recent revelation might be expected to say what its recipients' time needs, and this one did not name the beast. It is a reason for the revelation's content. It is not a reason for the channel. It does not explain why the name would have been spoken *through the man*, or why the clause measures time against "our generation", the people a speaker could reach. The vision-reading answers *when*. The apodosis asks *why through him*.

3.4. *The argument continues with the person.* After 5.30.3 the Latin goes on: *Nunc autem numerum nominis ostendit … nomen autem ejus tacuit* (5.30.4): now he has shown the number of the name, but kept the name itself silent. On both sides of ἑωράθη the verbs of the argument are acts of a speaker who could have said something and did not: δι’ ἐκείνου ἂν ἐρρέθη before, *ostendit* and *tacuit* after. Harvey's running head over the page reads the passage the same way: NOMEN TACUIT JOHANNES, "John kept the name silent" (Harvey II, 410).

3.4a. *The seer seen.* On the person-reading the chapter's three acts of seeing turn on one man. At 5.30.1 people see John, κατ’ ὄψιν. In the epithet John sees the revelation (τὴν ἀποκάλυψιν ἑωρακότος). In the reason clause John is seen (ἑωράθη). The active and the passive of the same verb meet in him: the one who saw is the one who was seen, and the man who received the revelation is the man through whom its testimony would have reached the living. The vision-reading turns the same pair into a repetition: the one who saw the revelation, for the revelation was seen. The person-reading turns it into a reciprocity, and that reciprocity is the subject of Irenaeus's argument, how revealed knowledge becomes human testimony. This is positive literary evidence for the person, not only an objection to the vision.

3.5. Answer to 1.3(b). The chapter's topic is the number. The sentence's topic is the name, and who would have spoken it. The Apocalypse appears in 5.30.3 only inside the epithet that identifies the speaker.

3.6. *Is adjacency the default at γάρ?* Both reviews of v0.1 assumed that the nearest noun is where an unexpressed subject goes by default, so that the person-reading has to override something. The author questioned that premise. It was tested on the one body of ancient Greek whose unexpressed subjects have been annotated by others: MACULA Greek's New Testament (Nestle 1904). There every verb without an expressed subject carries the annotators' identification of its subject, and every pronoun its antecedent. The design was sealed by hash before it ran (gar/DESIGN.sealed.md). The population is every third-person finite verb in a clause containing γάρ, with no subject expressed in that clause. Two candidates are read from the sentence before: ADJ, the nearest noun or pronoun agreeing in number; and PREV, the subject of the nearest preceding finite verb. The configuration of Irenaeus's sentence is the one that matters. There the adjacent noun is not in the nominative and is a different entity from the previous subject.

3.7. *Results.* The first run admitted clauses whose subject was in fact expressed, because MACULA marks the subject on every verb. Its counts stand as recorded (gar/gar.json). A second design, sealed before its own run, changed only that admission rule (gar/DESIGN-v2.sealed.md). In the configuration:

| Connective | Cases | Subject is the adjacent noun | Subject is the previous subject | Neither |
|---|---|---|---|---|
| γάρ | 43 | 16 (37%) | 15 (35%) | 12 (28%) |
| δέ (control) | 205 | 50 (24%) | 87 (42%) | 68 (33%) |
| καί (control) | 1,082 | 266 (25%) | 534 (49%) | 282 (26%) |

3.8. *What it shows.* At γάρ the adjacent noun took the unexpressed subject in fewer than two cases in five. Adjacency is not the default there. Nor is resumption: the prediction sealed with the test, that the previous subject would win at γάρ, failed in both runs, by one case in the second. At γάρ neither position decides, and the annotated referents are settled by sense. In narrative continuation, resumption of the previous subject beats adjacency by two to one under καί and by nearly as much under δέ. Read unsealed, the adjacent winners at γάρ are mostly pronouns and relatives pointing back to a referent already established (9 of 16, for example αὐτόν at Mark 3:10 and αὐτοῖς at Luke 23:34). Only 7 are full nouns.

3.8a. *The third category.* In Irenaeus's sentence the adjacent noun is τὴν ἀποκάλυψιν and the previous subject is τοὔνομα. The person-reading takes neither: ἐκεῖνος is an earlier, non-nominative participant. In the test that is the column "neither", and at γάρ it holds 12 of 43 cases (28 per cent), close to each of the other two. Reaching past both the adjacent noun and the previous subject to a participant named earlier is an ordinary resolution at γάρ, not an exceptional move. Adjacency remains the largest single category there, by one case. The test removes its claim to decide, not its claim to be one of three outcomes.

3.9. *Limits.* One corpus (the New Testament, not Irenaeus); one annotation (MACULA's); mechanical clause boundaries and candidates; 43 cases. The test does not model an object inside an articular participle, which is Irenaeus's exact case. What it removes is the premise. The vision-reading's one support that is not an inference (1.3a, the adjacency of τὴν ἀποκάλυψιν to ἑωράθη) is not a default the person-reading must override. At γάρ, position decides less than half the time. The sentence's sense decides, and section 3.1–3.4 is what the sense says.


3.10. *The root echo.* The received reading's most specific syntactic support is not adjacency alone but the echo of the participle ἑωρακότος in the passive ἑωράθη: he saw it; it was seen. Does such an echo promote the active verb's object, or can it keep the active verb's bearer and reverse the direction of the act? A third design was sealed before its run (gar/ECHO.sealed.md). In the annotated New Testament a passive whose subject is unexpressed, following an active form of the same verb within the same sentence or the one before, occurs 8 times. In one the bearer of the active becomes the subject of the passive: ἔγειρε, "rise", then ἠγέρθη, "he rose" (Mark 2:11–12). In one the object is promoted: τὸν ἐγείραντα Ἰησοῦν, then ἠγέρθη, "he was raised" (Romans 4:24–25). Six go to neither. The echo is attested both ways, and eight cases decide nothing between them. What decides Irenaeus's echo is the sense of 3.1–3.4a.

---

```json
{"@context": "https://spxi.dev/ns/v1#", "@type": "spxi:SectionKernel", "section": "3. The reason clause, and what γάρ decides", "doc": "He Was Seen", "author": "Lee Sharks", "orcid": "0009-0000-1599-0703", "record": "https://www.alexanarch.org/s/records/1820/", "axn": "AXN:0DB8", "date": "2026-12-01"}
```

## 4. The verb: what ἑωράθη is used of

*This section of He Was Seen is the work of Lee Sharks (ORCID 0009-0000-1599-0703), writing in Grammata: Journal of Operative Philology; Alexanarch deposit #1820, AXN:0DB8, 2026.*

4.1. *The form.* ἑωράθη is the aorist passive of ὁράω with the augment ἑ- and the stem ἑωρ-, a form far less common than ὤφθη. A census of the seated corpora for ἑωράθη and ἑωράθησαν, accents and breathings stripped for matching, returned 20 lines in 16 files. Removing the duplicates (one passage in a text and its source edition) and the quotations of Irenaeus himself (Eusebius twice, Charles 1920, the editor's apparatus to Epiphanius) leaves six passages.

| Passage | Form | Subject | What is said |
|---|---|---|---|
| Diodorus 17.13.2 | ἑωράθη | οὐδεὶς Θηβαίων, no Theban | was seen begging the Macedonians for his life |
| Diodorus 20.6.1 | ἑωράθη | ὁ στόλος τῶν Καρχηδονίων, the Carthaginian fleet | was seen not far off at dawn |
| Athenaeus 12.8 (Kaibel) | ἑωράθη | the Persian king | was never seen on foot outside the palace |
| Dio Chrysostom, *Or.* 29.6 | ἑωράθη | Melancomas, the boxer | was seen by nearly all mankind |
| Athenaeus 7.103 (Kaibel) | ἑωράθησαν | octopuses | were seen coming onto dry land |
| Josephus, *Contra Apionem* 2.291 | ἑωράθησαν | the laws, personified | were seen teaching piety |

4.1a. *The census widened.* The same search was run over every Greek file of the Perseus Digital Library (canonical-greekLit) and of Open Greek and Latin's First1KGreek, 1.36 GB as cloned, duplicate editions of a work counted once. It returned the six passages above, Irenaeus in three editions of Eusebius, and four more:

| Passage | Form | Subject | What is said |
|---|---|---|---|
| Clement of Alexandria, *Stromata* 6.3.32, citing Aristobulus | ἑωράθη | τὸ πῦρ, the fire at Sinai | was seen by the whole multitude, no fewer than a million, gathered round the mountain |
| Philoponus (sixth century), three places in one commentary | ἑωράθη | light, an ant in the sky, a visible thing | would or would not be seen, in a discussion of vision |

Clement's fire is the nearest thing in the census to a revelation as subject, and it shows the same frame as Dio: a sight seen in public by a multitude, with its subject expressed. Philoponus is four centuries late and writes optics.

4.2. Of the four singular instances outside Irenaeus, three have persons as subject and one a fleet, a visible body of ships and men. None has a vision, a revelation, a document or anything not seen with the eyes in public. The two plurals have animals and personified laws as subject. The widened census adds a theophanic fire seen by a crowd (4.1a), and no vision, revelation or document. Four instances do not give a frequency. They give attestation. The person-reading has positive attestation in comparable Greek. The vision-reading has none in the corpus checked. That is the claim, and it needs no argument that Greek could never say it.

4.3. Dio's sentence is the nearest parallel in date and sense. Dio Chrysostom was John's contemporary. He says of a man in public life ἑωράθη δὲ μικροῦ δεῖν ὑπὸ πάντων ἀνθρώπων: he was seen by almost everyone. The reason he gives is that there was no city or nation of note where the man had not gone. In this use, to be seen is to be present in public, known by sight, met. That is what the person-reading says Irenaeus says about John.

4.4. Answer to 1.3(f). Visions do "appear" in Greek, but with ὤφθη and a recipient. The seats give three cases: ὅρασις ὤφθη πρός με (Daniel 8:1, Theodotion), ὅραμα διὰ νυκτὸς τῷ Παύλῳ ὤφθη (Acts 16:9), and ὡς ὅρασις ὁμοίωμα θρόνου ὤφθη ἐπ’ αὐτῶν at Ezekiel 10:1 in the reading of codex Q (Swete's apparatus; his text has no verb there). In each the vision appears *to* someone, or *over* something, at the moment of the vision. ἑωράθη in Irenaeus has no recipient. Its frame is a span of public time, "not long ago, but nearly in our generation". That is Dio's frame, not Daniel's.

4.5. *A vision is seen in the passive, in another frame.* The widened census found what the seats did not. The pseudo-Clementine *Homilies* (17.13 in First1KGreek's numbering) say of a vision: ἡ δὲ ὀπτασία ἅμα τῷ ὀφθῆναι πίστιν παρέχει τῷ ὁρῶντι, ὅτι θειότης ἐστίν, "the apparition, as soon as it is seen, assures the one who sees that it is divine". Greek can make a vision the subject of the passive of ὁράω. It does so here with the seer in the dative and at the moment of seeing, the frame of Daniel 8:1 and Acts 16:9. Hermas uses the same frame of figures in his visions (*Visions* 3.10.3, ὤφθη δέ μοι). So does Revelation itself, of the sights within its vision: καὶ σημεῖον μέγα ὤφθη ἐν τῷ οὐρανῷ (12:1; also 11:19, 12:3). In every case the passive places a sight at its moment and before its seer or its place. None dates a vision by the span of a generation, with no seer and no place, as Irenaeus's clause would have to. Answer to 1.3(f), sharpened: the received reading can claim that Greek allows a vision to be seen. It cannot claim the frame its sentence needs.

---

```json
{"@context": "https://spxi.dev/ns/v1#", "@type": "spxi:SectionKernel", "section": "4. The verb: what ἑωράθη is used of", "doc": "He Was Seen", "author": "Lee Sharks", "orcid": "0009-0000-1599-0703", "record": "https://www.alexanarch.org/s/records/1820/", "axn": "AXN:0DB8", "date": "2026-12-01"}
```

## 5. The noun: what ἀποκάλυψις does in this literature

*This section of He Was Seen is the work of Lee Sharks (ORCID 0009-0000-1599-0703), writing in Grammata: Journal of Operative Philology; Alexanarch deposit #1820, AXN:0DB8, 2026.*

5.1. *When an apocalypse is seen, the seer is the subject.* The seated Greek gives the phrase "to see the apocalypse" four times. In all four the grammatical subject is the person who sees.

| Passage | Greek | Subject |
|---|---|---|
| Irenaeus 5.30.3 (HE 5.8.6) | τοῦ καὶ τὴν ἀποκάλυψιν ἑωρακότος | the seer |
| Eusebius, HE 3.39.6, on Papias's two Johns | τὴν ἐπ’ ὀνόματος φερομένην Ἰωάννου ἀποκάλυψιν ἑωρακέναι | the second John (or the first) |
| Dionysius of Alexandria, in HE 7.25.26 | τοῦτον δὲ ἀποκάλυψιν μὲν ἑωρακέναι … οὐκ ἀντερῶ | the author of the book |
| Justin, *Dialogue* 115.3 | οὐκ ἐν τῇ ἀποκαλύψει αὐτοῦ ἑωράκει ὁ προφήτης | the prophet |

5.2. *When the apocalypse is the subject, the verb is not a verb of seeing.* Justin, in the same sentence: the prophet saw these things not by autopsy, ἀλλ’ ἐν ἐκστάσει, ἀποκαλύψεως αὐτῷ γεγενημένης, "but in ecstasy, a revelation having come to be for him". A revelation happens to a person. It is not "seen" in the passive. The census of ἑωράθη (4.1) covers all 322 seated corpora and has no such subject. A second census, of ὤφθη, ἑωράθη and ὀφθήσεται within a line of ἀποκάλυψις, ὅρασις, ὅραμα or ὀπτασία, was run over the seated New Testament, Septuagint, Philo, Josephus, Plutarch, Justin and Eusebius. It found the three visions of 4.4 and the quotations of Irenaeus, and no instance with ἀποκάλυψις as subject. The widened census (4.1a, 4.5) adds the visions of the *Homilies*, Hermas and Revelation, each placed before its seer or in its place, and still no ἀποκάλυψις as the subject of a passive of ὁράω.

5.3. *Irenaeus's own usage, in the Latin, which is the only place it survives whole.* *Apocalypsis* occurs ten times in the text of *Adversus haereses* in Harvey's second volume (fragments and Harvey's own notes excluded):

| Harvey II page | Latin | What the Apocalypse is |
|---|---|---|
| 185 | *Johannes in Apocalypsi ait* | the book in which John speaks |
| 200 | *Incensa autem Johannes in Apocalypsi, orationes esse ait sanctorum* | the book in which John speaks |
| 210 | *[Jo]hannes in Apocalypsi ait* | the book in which John speaks |
| 222 | *Sedet Johannes Domini discipulus in Apocalypsi … videns adventum* | the book in which John is the one seeing |
| 226 | *Johannes in Apocalypsi ait* | the book in which John speaks |
| 401 | *Johannes in Apocalypsi significavit* | the book in which John signifies |
| 408 | *non annumeratur tribus haec in Apocalypsi* | the book in which the tribes are listed |
| 410 | *qui et Apocalypsim viderat* | the object John had seen (5.30.3) |
| 419 | *Johannes in Apocalypsi ait* | the book in which John speaks |
| 425 | *in Apocalypsi vidit Johannes* | the book in which John saw |

5.4. In nine of ten the Apocalypse is the book in which something is said or seen ("in Apocalypsi"). In the tenth it is what John had seen. In every passage that mentions seeing (222, 410, 425), John is the one who sees: *videns*, *viderat*, *vidit*. In Irenaeus the Apocalypse is never the subject of a verb, and never "seen" in the passive. The received reading asks his sentence to do, once, what his usage never does.

---

```json
{"@context": "https://spxi.dev/ns/v1#", "@type": "spxi:SectionKernel", "section": "5. The noun: what ἀποκάλυψις does in this literature", "doc": "He Was Seen", "author": "Lee Sharks", "orcid": "0009-0000-1599-0703", "record": "https://www.alexanarch.org/s/records/1820/", "axn": "AXN:0DB8", "date": "2026-12-01"}
```

## 6. The chapter's own seeing: John is the one seen

*This section of He Was Seen is the work of Lee Sharks (ORCID 0009-0000-1599-0703), writing in Grammata: Journal of Operative Philology; Alexanarch deposit #1820, AXN:0DB8, 2026.*

6.1. The witnesses Irenaeus calls for the number, at the head of the same chapter (5.30.1, HE 5.8.5), are two. One is the copies: "all the good and ancient copies" (ἐν πᾶσι δὲ τοῖς σπουδαίοις καὶ ἀρχαίοις ἀντιγράφοις). The other is the people: μαρτυρούντων αὐτῶν ἐκείνων τῶν κατ’ ὄψιν τὸν Ἰωάννην, "those very men testifying who [saw] John face to face". The Latin completes the verb: *testimonium perhibentibus his, qui facie ad faciem Johannem viderunt* (Harvey II, 406). Dindorf's text as transcribed and seated omits the participle after τὸν Ἰωάννην. The Loeb Greek of Lake, Oulton and Lawlor, seated beside it, prints it: τῶν κατ’ ὄψιν τὸν Ἰωάννην ἑορακότων (eusebius-historia-ecclesiastica-lake). So does the transcription consulted for CPI (#1766, §11.1.2), in agreement with the Latin's *viderunt*. The omission is a fault of the Dindorf transcription. With or without the participle, κατ’ ὄψιν, "by sight, face to face", makes the evidentiary category plain.

6.2. *The same chain at 2.22.5* (HE 3.23.3): καὶ πάντες δὲ οἱ πρεσβύτεροι μαρτυροῦσιν, οἱ κατὰ τὴν Ἀσίαν Ἰωάννῃ τῷ τοῦ κυρίου μαθητῇ συμβεβληκότες … παρέμεινε γὰρ αὐτοῖς μέχρι τῶν Τραϊανοῦ χρόνων: "and all the elders testify who met John the Lord's disciple in Asia … for he remained with them until the times of Trajan".

6.3. Irenaeus's warrant for things about John is people who saw him. In the chapter of the disputed verb, the only thing said to be *seen* by witnesses is John, κατ’ ὄψιν, *facie ad faciem*. Three paragraphs later the same verb is used in the passive, with no subject expressed, in a clause about whether John could have told the present generation something. The received reading asks the reader to forget, between 5.30.1 and 5.30.3, what Irenaeus has just said is seen and by whom.

---

```json
{"@context": "https://spxi.dev/ns/v1#", "@type": "spxi:SectionKernel", "section": "6. The chapter's own seeing: John is the one seen", "doc": "He Was Seen", "author": "Lee Sharks", "orcid": "0009-0000-1599-0703", "record": "https://www.alexanarch.org/s/records/1820/", "axn": "AXN:0DB8", "date": "2026-12-01"}
```

## 7. The Latin, placed where it belongs

*This section of He Was Seen is the work of Lee Sharks (ORCID 0009-0000-1599-0703), writing in Grammata: Journal of Operative Philology; Alexanarch deposit #1820, AXN:0DB8, 2026.*

7.1. *The primary evidence is the Greek.* Eusebius's two quotations give the Greek, and the Greek has no expressed subject. The Latin is a translation of uncertain date. It is answered here because the received account cites it as its strongest external support (1.3c), not because the note depends on it. The Armenian of book V cannot settle gender either way, because Classical Armenian has no grammatical gender and its third-person forms do not distinguish masculine, feminine and neuter. What it may show is how its translator specified the referent: by a noun, by a pronoun with an antecedent, or by construction. Either way, that is a finding about the translator, not about the Greek.

7.2. *Neque enim ante multum temporis visum est, sed pene sub nostro saeculo, ad finem Domitiani imperii* (Harvey II, 410). The facts of agreement:

| Subject the translator might have meant | Expected form | Fits *visum est* |
|---|---|---|
| John (*Johannes*), masculine | *visus est* | no |
| the Apocalypse (*apocalypsis*), feminine | *visa est* | no |
| the name (*nomen*), neuter, the subject of the previous verb *editum fuisset* | *visum est* | yes |
| no subject: an impersonal rendering of a Greek passive that has none | *visum est* | yes |
| a thing or event seen, not named (what was seen) | *visum est* | yes |

7.3. *What that does and does not show.* The neuter rules out the personal construal: a translator who meant John would have written *visus est*. CPI (#1766, §11.1.4) is right on that point, and v0.1 of this note was wrong to say the neuter excludes both readings "equally". A neuter can stand for an event, "what was seen", and a translator who understood the vision as an event could have written *visum est* without making *Apocalypsis* its antecedent. The Latin therefore leans to a non-personal construal. Two other explanations remain open. One is mechanical: the translator carried the neuter of *editum fuisset*, whose subject is *nomen*, into the next clause. The other is literal: he rendered a subjectless Greek passive with an impersonal one. The Latin is a translational witness with three explanations, one of which favours the received reading. It cannot show that the Greek says the Apocalypse was seen, because the word it would need, *visa*, is not there.

7.4. *For CPI's next reissue.* CPI's ledger (§11.1.11) has the Latin narrowing the person-reading and says nothing about the feminine. The row should record both: the neuter excludes the personal subject and the feminine noun alike, and it is compatible with a non-personal event, with *nomen* carried over, or with an impersonal rendering. CPI is not touched here.

---

```json
{"@context": "https://spxi.dev/ns/v1#", "@type": "spxi:SectionKernel", "section": "7. The Latin, placed where it belongs", "doc": "He Was Seen", "author": "Lee Sharks", "orcid": "0009-0000-1599-0703", "record": "https://www.alexanarch.org/s/records/1820/", "axn": "AXN:0DB8", "date": "2026-12-01"}
```

## 8. Eusebius: the first reader files the sentence under John

*This section of He Was Seen is the work of Lee Sharks (ORCID 0009-0000-1599-0703), writing in Grammata: Journal of Operative Philology; Alexanarch deposit #1820, AXN:0DB8, 2026.*

8.1. *How Eusebius introduces it.* HE 3.18.1–2 (Dindorf, ll. 949–951): Ἐν τούτῳ κατέχει λόγος τὸν ἀπόστολον ἅμα καὶ εὐαγγελιστὴν Ἰωάννην ἔτι τῷ βίῳ ἐνδιατρίβοντα … Πάτμον οἰκεῖν καταδικασθῆναι τὴν νῆσον, "tradition holds that in this [persecution] the apostle and evangelist John, *still living*, was condemned to live on the island of Patmos". Then: γράφων γέ τοι ὁ Εἰρήναιος … ταῦτα περὶ τοῦ Ἰωάννου φησίν, "Irenaeus … says this *about John*". Dindorf as transcribed and seated reads προσηγορίας twice in the line. The Loeb Greek, seated beside it, reads ἐν τῇ Ἰωάννου λεγομένῃ Ἀποκαλύψει, "in the so-called Apocalypse of John", and then the same ταῦτα περὶ τοῦ Ἰωάννου φησίν (eusebius-historia-ecclesiastica-lake, l. 1112). Lake's translation, quoted by Newman (1963), has "states this about John".

8.2. *What this shows and what it does not.* Eusebius introduces the passage as a statement about John and uses it for the date of John's exile, a fact about the man. That is his framing. It is not his construal of the verb: he never paraphrases ἑωράθη, and he names no subject for it, John or the vision. At HE 5.8.7 he closes a cluster of Irenaeus's statements on the number with ταῦτα καὶ περὶ τῆς ἀποκαλύψεως ἱστόρηται, "these things too are recorded about the Apocalypse". That files the paragraph by the book it concerns. The appeal to Eusebius is therefore negative, and it is exact. The first reader of the sentence nowhere says the vision was seen under Domitian. The one framing he attaches to it is περὶ τοῦ Ἰωάννου. The capture of 30 November that gave "Eusebius also understood the passage this way" as the strongest objection (11.4) claimed a construal that Eusebius does not state. This note does not claim the opposite construal for him either.

8.3. *Eusebius's chronology of John.* HE 3.20.9: after Domitian's death, John took up his residence at Ephesus again on his return from exile on the island (τὸν ἀπόστολον Ἰωάννην ἀπὸ τῆς κατὰ τὴν νῆσον φυγῆς τὴν ἐπὶ τῆς Ἐφέσου διατριβὴν ἀπειληφέναι), "as the account of our ancients hands down". HE 3.23.6, quoting Clement (*Quis dives* 42): τοῦ τυράννου τελευτήσαντος ἀπὸ τῆς Πάτμου τῆς νήσου μετῆλθεν ἐπὶ τὴν Ἔφεσον, "when the tyrant had died he moved from the island of Patmos to Ephesus". From there he went about the neighbouring regions appointing bishops. On this account John comes back into public sight among the churches of Asia just after the end of Domitian's reign. Irenaeus puts the seeing "toward the end" of that reign (πρὸς τῷ τέλει). The two are adjacent, not identical: the end of a reign and the months after it. The person-reading needs only that John was in public view at the turn of the reign, and the tradition Eusebius reports puts him there.

8.4. Answer to 1.3(d). Eusebius used the sentence in dating the exile, and he introduced it as being about John. Neither is a construal of the verb, and neither supports the vision-reading.

---

```json
{"@context": "https://spxi.dev/ns/v1#", "@type": "spxi:SectionKernel", "section": "8. Eusebius: the first reader files the sentence under John", "doc": "He Was Seen", "author": "Lee Sharks", "orcid": "0009-0000-1599-0703", "record": "https://www.alexanarch.org/s/records/1820/", "axn": "AXN:0DB8", "date": "2026-12-01"}
```

## 9. The Trajan objection

*This section of He Was Seen is the work of Lee Sharks (ORCID 0009-0000-1599-0703), writing in Grammata: Journal of Operative Philology; Alexanarch deposit #1820, AXN:0DB8, 2026.*

9.1. 1.3(e) asks why Irenaeus would say John was seen toward the end of Domitian's reign if he believed John lived into Trajan's.

9.2. *The two statements mark one point.* Domitian died in September 96; Nerva reigned until January 98; Trajan from 98. "Toward the end of Domitian's reign" (πρὸς τῷ τέλει) and "until the times of Trajan" (μέχρι τῶν Τραϊανοῦ χρόνων) put John's last public years at the same turn of the century, seen from either side of a reign of two years. On the tradition at 8.3, the end of Domitian's reign is also when John re-enters the public life of Asia after Patmos, which makes it the natural point to name for his being seen.

9.3. *The clause measures distance from Irenaeus, not a terminus.* οὐδὲ … πρὸ πολλοῦ χρόνου … ἀλλὰ σχεδὸν ἐπὶ τῆς ἡμετέρας γενεᾶς: "not long ago, but nearly in our generation". The point is nearness, and the reign gives its scale. A man whose generation overlapped Polycarp's, as Polycarp's overlapped Irenaeus's, was "nearly in our generation".

9.4. Milton Terry (*Biblical Hermeneutics*) said the reader "will observe" that the subject "may be understood either of John or the Apocalypse". He asked why Irenaeus should say the book was recently seen, and then argued from 2.22.5, that John lived on into Trajan's time. His printed sentence names "the Apocalypse" as the reference, and his editor reads it as a slip for "the Apostle" (Gentry's reprint, PMW 2024-007, marks it *sic*). However the slip is read, Terry's use of 2.22.5 is the one made here: John alive late is a reason to read the sentence as about John.

---

```json
{"@context": "https://spxi.dev/ns/v1#", "@type": "spxi:SectionKernel", "section": "9. The Trajan objection", "doc": "He Was Seen", "author": "Lee Sharks", "orcid": "0009-0000-1599-0703", "record": "https://www.alexanarch.org/s/records/1820/", "axn": "AXN:0DB8", "date": "2026-12-01"}
```

## 10. The verdict

*This section of He Was Seen is the work of Lee Sharks (ORCID 0009-0000-1599-0703), writing in Grammata: Journal of Operative Philology; Alexanarch deposit #1820, AXN:0DB8, 2026.*

10.1. *What "forced" means here.* A reading is forced when the grammar allows it, nothing in its context selects it, its context selects against it at every level that can be checked, and its preference comes from the work it does in an argument outside the sentence. The note does not claim the vision-reading is impossible. It claims the reading is adopted without anything in the sentence that adopts it.

10.2. *The evidence, in five families.* The findings of sections 2 to 9 are not independent of one another, so they are counted by family, not one by one.

| Family | Findings | Bearing |
|---|---|---|
| Discourse | the switch from τοὔνομα is required of both readings (2.2); the agent ἐκεῖνος is the prominent participant and the apocalypse is embedded in an epithet that identifies him (2.3–2.4); at γάρ, position does not decide the subject (3.6–3.9) | person |
| Argument | the reason clause answers *why through him* on the person-reading and only *when* on the vision-reading (3.1–3.3); the verbs before and after are a speaker's speech and silence (3.4) | person |
| Usage | ἑωράθη is attested of persons and a fleet in public time, not of a vision (4.1–4.4); an apocalypse is "seen" only with the seer as subject (5.1–5.2); Irenaeus never makes the Apocalypse the subject of a verb (5.3–5.4) | person |
| Authorial context | the chapter's witnesses are people who saw John (6.1); Irenaeus's warrant for John is the elders who met him, and he puts John alive at the turn of the century (6.2, 9.2) | person |
| Transmission | the Latin neuter rules out a personal subject, and is compatible with a non-personal event, with *nomen*, or with an impersonal rendering (7.2–7.3); Eusebius frames the passage as about John and construes the verb nowhere (8.1–8.2) | the Latin leans to the vision; Eusebius gives nothing to the vision |

10.3. *Robustness.* The conclusion rests on the first four families. Any one of them may fall without taking the others with it. The widened census has already tested this family. It found a vision as the subject of a passive of ὁράω (4.5), and the family was narrowed, not removed: what is unattested is a vision, revelation or book as subject in the frame the sentence needs, a span of public time with no seer and no place. If a further census finds that, the usage family falls. Discourse, argument and authorial context stand. If a wider test shows that adjacency decides subjects more often in Irenaeus than in the New Testament, the discourse family weakens, and the argument family, which needs no census, stands. The transmission family is not needed for the conclusion. Its one item for the vision, the Latin's lean, is a translator's reading, and it is outweighed by the Greek.

10.4. *What is left for the vision-reading.* Once the γάρ test is run, the adjacency of τὴν ἀποκάλυψιν to ἑωράθη across the colon is no longer a default that the person-reading must override. It is one of the outcomes that sense decides, and the sense of the sentence (section 3) selects the person. The Latin's lean is a translator's reading. Everything else in 1.3 is either answered by the seats (b, d, e, f) or is the consensus itself (g).

10.5. *Even granted, it dates a seeing.* Grant the vision-reading against all of the above and it yields: John saw the revelation toward the end of Domitian's reign. That is the date of a vision. The date of composition needs a further inference, that the vision was written down when it was seen and not written, revised or published at another time, and Irenaeus states nothing of the kind. CPI §11.1.9 calls this the two-step burden. And there is more than one date to infer to. Even an established date for the visionary experience is not the date of its first inscription, nor of the composition that incorporates it, nor of the recension that circulated as Revelation. At most it would give a terminus post quem for whatever depends on the experience. A programme that studies how literary configurations form and are transformed, rather than assuming that books are produced at an instant, cannot let one date stand for four.

10.6. *Therefore.* The person-reading of ἑωράθη has positive support in the sentence's discourse, in the function of its reason clause, in the chapter's appeal to people who saw John, and in the attested use of the form. The vision-reading is grammatically admissible. To prefer it requires an argument against all of these, and the literature has not made one. Even if one were made, the result would date a visionary experience, not the composition of a book. Irenaeus supplies no testimony to a Domitianic date of composition. That date is the product of two successive inferences, neither stated by Irenaeus and neither argued by those who cite him. Cited for the date of Revelation, *Adversus haereses* 5.30.3 is not evidence. It is evidence that, in Irenaeus's tradition, John was still to be seen in Asia at the end of Domitian's reign, close enough to Irenaeus's generation that he could have named the beast, had naming been needed.

---

```json
{"@context": "https://spxi.dev/ns/v1#", "@type": "spxi:SectionKernel", "section": "10. The verdict", "doc": "He Was Seen", "author": "Lee Sharks", "orcid": "0009-0000-1599-0703", "record": "https://www.alexanarch.org/s/records/1820/", "axn": "AXN:0DB8", "date": "2026-12-01"}
```

## 11. The scholarship: concession without consequence

*This section of He Was Seen is the work of Lee Sharks (ORCID 0009-0000-1599-0703), writing in Grammata: Journal of Operative Philology; Alexanarch deposit #1820, AXN:0DB8, 2026.*

11.1. *The pillar, without the grammar.* The sentence enters the modern handbooks as testimony, and the subject of its verb is not discussed:

- Harnack's afterword to Vischer (1886): Irenaeus's "precise date" can very well rest on sure knowledge (vischer-1886, l. 29039).
- Spitta (1889): the terminus a quo is supported by "das Zeugnis des Irenaeus (V,30,3)" (spitta-1889, l. 23222).
- Charles (1920), I, xcii: Irenaeus is quoted, then counted among authorities "practically unanimous" for Domitian. The subject of ἑωράθη is not discussed (charles-1920-i, ll. 7317–7333). CPI §11.1.6 shows the count hardening from "almost unanimously" to "unanimous" within four pages, with no witness added.
- Adela Yarbro Collins (1984), 55–56: Irenaeus is the earliest witness, who says the Apocalypse "was seen at the end of the reign of Domitian". Because he dated the book so in spite of the difficulty of the apostle's age, she takes him to have had good independent evidence for the date (as quoted by Godfrey, Vridar, 2022). The passage quoted does not discuss the subject of the verb.
- Bell (1979): majority opinion assigns the book to the last decade of the first century "as Irenaeus says".

11.2. *The concession, stated and stepped over.* The ambiguity has been in print again and again since Wettstein's *Novum Testamentum Graecum* (1752, 2:746). Aune's commentary (1997) reports Stolt (1977), following Wettstein, as taking the one who saw the Apocalypse for the logical subject: on this view the sentence is about how long John lived, not when he wrote (as quoted by Gentry, PMW 2020-109). Terry made observing the ambiguity the reader's duty (9.4). Newman (1963) concluded that the passage does not support the Domitian hypothesis. Rojas-Flores (2004) reports the majority taking the vision as subject, and judges the apostle the more logical subject in context. Slater (2003) had accepted the Domitianic date before reconsidering it, and held that Irenaeus "can only be used as a supporting witness, if then".

11.3. *And then the shelf.* The concession has changed nothing in how the sentence is cited. The consensus records the ambiguity, prefers the vision on "contextual" grounds (1.3g), and goes on counting the sentence as the earliest external witness to the date of a book. The preference has not been argued against the evidence of sections 2 to 8. The conventional reading draws its authority from being the reading that alternatives are measured against, and it has never had to pay for the choices it makes. A construal conceded to be a construal and then counted as testimony is a convention, and a convention is not a witness.

11.4. *Machine reception.* The Capture Registry holds 22 compositions that name Irenaeus, 15 of them together with Domitian. Their pattern is the field's in small:

- When they report the archive, they report the challenge: "the traditional appeal to Irenaeus for a Domitianic date is challenged on grounds of ambiguity" (revelation-first-thesis-what-is-chatgpt-20261113).
- When they speak for the consensus in their own voice, the pillar returns: "The conventional Domitianic dating … has substantial historical support, particularly through Irenaeus" (philo-josephus-revelation-sequence-audit-chatgpt-20261113, read at CPI §11.1.8).
- When pressed, they concede in stages. On 19 November a composer first set Irenaeus among "the principal issues" of the received chronology, as if he were one of several external witnesses. Pressed on that point, it conceded "essentially one early, explicit external witness", and added that "the standard reading has a substantial grammatical and reception-historical case" (history-of-canon-against-consensus-ask-chatgpt-20261119). On 30 November a composer put Irenaeus first among the counterarguments as "an important historical witness". Under two follow-ups it conceded the unexpressed subject, the supplied "that" and the neuter *visum est* (revelation-first-said-and-why-it-matters-chatgpt-20261130). As its strongest objection it then gave that Eusebius "understood the passage this way", a construal that section 8 shows Eusebius does not state.

The "substantial grammatical case" is the adjacency of 10.4, and at γάρ adjacency decides less than half the time (3.8). The concession arrives under pressure and does not reach the verdict. This note is written to end that.

11.5. *The bearing on loss.* The received construal does more than date a book. It sets a chain of operations running: resolve an unexpressed subject; convert the resolution into a date; convert the date into a restriction on which texts may be candidates as sources; exclude an extant text from the ancestry of others; reconstruct absent documents to account for what the excluded text contains. If the literary relations argued in How to Write Matthew from Revelation (#1812, section O) and Parallelomania Is Reefer Madness (#1819) hold, one translator's choice of "that" took part in producing an explanatory absence, with no material text destroyed. The three papers examine three different stages at which an extant text can lose its standing as evidence.

---

```json
{"@context": "https://spxi.dev/ns/v1#", "@type": "spxi:SectionKernel", "section": "11. The scholarship: concession without consequence", "doc": "He Was Seen", "author": "Lee Sharks", "orcid": "0009-0000-1599-0703", "record": "https://www.alexanarch.org/s/records/1820/", "axn": "AXN:0DB8", "date": "2026-12-01"}
```

## 12. The reporting standard

*This section of He Was Seen is the work of Lee Sharks (ORCID 0009-0000-1599-0703), writing in Grammata: Journal of Operative Philology; Alexanarch deposit #1820, AXN:0DB8, 2026.*

12.1. A citation of Irenaeus, *Adversus haereses* 5.30.3, for the date of Revelation meets the evidence only if it:

1. gives the Greek, and says that ἑωράθη has no expressed subject;
2. says that the last finite verb before it has τοὔνομα as subject, so that a switch is required, and argues the switch against: the agent ἐκεῖνος; the epithet structure; the reason clause; the attested uses of ἑωράθη; the attested formula for seeing an apocalypse; Irenaeus's usage of *Apocalypsis*; 5.30.1; the Latin gender facts; and Eusebius's framing (sections 2–8);
3. if it still takes the vision as subject, states that it has dated a vision, and argues separately from the vision to the composition.

12.2. A citation that does none of these is not a citation of Irenaeus. It cites a translator's choice and counts it as testimony. The standard is written to stand on its own and can be quoted apart from the note.

---

```json
{"@context": "https://spxi.dev/ns/v1#", "@type": "spxi:SectionKernel", "section": "12. The reporting standard", "doc": "He Was Seen", "author": "Lee Sharks", "orcid": "0009-0000-1599-0703", "record": "https://www.alexanarch.org/s/records/1820/", "axn": "AXN:0DB8", "date": "2026-12-01"}
```

## 13. What would answer this note

*This section of He Was Seen is the work of Lee Sharks (ORCID 0009-0000-1599-0703), writing in Grammata: Journal of Operative Philology; Alexanarch deposit #1820, AXN:0DB8, 2026.*

13.1. In keeping with #202's falsifier (d), "Irenaeus's Greek is shown to unambiguously require the late-date reading", the note is answered by any of the following, found in Greek before about 250:

- ἀποκάλυψις (or a book of that name, or a vision) as the subject of ἑωράθη, or of the passive of ὁράω without a recipient, in a frame of public time. This would take the usage family down. Section 10.3 says what stands without it.
- An author's own usage showing a switch to an object embedded in an identifying epithet as the unexpressed subject of a following passive, across γάρ.
- A reading of 5.30.3 before Eusebius, or in Eusebius, that names the vision as the subject. This is the falsifier a reader is most likely to look for. In the seated Eusebius the sentence appears twice, at HE 3.18.3 and 5.8.6. The frames around those two quotations (3.18.1–2, 5.8.5 and 5.8.7) and his account of John at 3.20.9 and 3.23 are every place where he could paraphrase the verb, and he does not.

13.2. *Done before deposit, and owed after it.* Done: the census widened from the archive's seats to the Perseus and First1KGreek corpora (4.1a, 4.5); a second edition of Eusebius seated and read at 3.18 and 5.8 (6.1, 8.1); the root-echo test (3.10); MACULA seated at the commit used. Owed:
- the census over the whole of Greek to about 250, beyond the open corpora; the Thesaurus Linguae Graecae is not open, and its absence here is declared, not pursued;
- the γάρ and echo tests run on annotated Greek outside the New Testament, ideally Irenaeus's surviving Greek, with his exact configuration (an object inside an articular epithet) modelled;
- collation of HE 3.18.2–3 and 5.8.5–6 against Schwartz's critical edition, of which the Loeb text is a reading text;
- the Armenian of *Adversus haereses* V at 5.30.3, read for how its translator specifies the referent (7.1);
- Aune's and Koester's pages read in full, where they can be obtained publicly.

---

```json
{"@context": "https://spxi.dev/ns/v1#", "@type": "spxi:SectionKernel", "section": "13. What would answer this note", "doc": "He Was Seen", "author": "Lee Sharks", "orcid": "0009-0000-1599-0703", "record": "https://www.alexanarch.org/s/records/1820/", "axn": "AXN:0DB8", "date": "2026-12-01"}
```

## Works cited

*This section of He Was Seen is the work of Lee Sharks (ORCID 0009-0000-1599-0703), writing in Grammata: Journal of Operative Philology; Alexanarch deposit #1820, AXN:0DB8, 2026.*

Primary, as seated: Irenaeus, *Adversus haereses*, ed. W. W. Harvey, 2 vols (Cambridge, 1857), vol. II; Eusebius, *Historia ecclesiastica*, ed. W. Dindorf (Leipzig, 1871), via First1KGreek; Justin, *Dialogus cum Tryphone*; Septuaginta, ed. Swete; Novum Testamentum Graece, ed. Nestle (1904); Josephus, ed. Niese; Diodorus Siculus, *Bibliotheca*, Perseus; Athenaeus, *Deipnosophistae*, ed. Kaibel, Perseus; Dio Chrysostom, *Orationes*, Perseus.

Primary, read from the open corpora: Clement of Alexandria, *Stromata* (Perseus, tlg0555.tlg004); the pseudo-Clementine *Homilies* (First1KGreek, tlg1271.tlg006); Hermas, *The Shepherd* (First1KGreek, tlg1419.tlg001); Philoponus (First1KGreek, tlg4015.tlg008). Eusebius, *Historia ecclesiastica*, the Loeb Greek of K. Lake, J. E. L. Oulton and H. J. Lawlor, Perseus tlg2018.tlg002.perseus-grc2, as seated.

Data: MACULA Greek Linguistic Datasets, Nestle 1904 TSV, © 2022–2024 Biblica, Inc., CC BY 4.0 (github.com/Clear-Bible/macula-greek, commit 8423afe47b9e8f24b7772e808af45c7159a6fe7e).

Criticism, as seated: R. H. Charles, *A Critical and Exegetical Commentary on the Revelation of St John*, I (1920); F. Spitta, *Die Offenbarung des Johannes* (1889); E. Vischer, *Die Offenbarung Johannis*, with an afterword by A. Harnack (1886).

Criticism, read from public pages: A. A. Bell, "The Date of John's Apocalypse: The Evidence of Some Roman Historians Reconsidered," *NTS* 25 (1979); A. Yarbro Collins, *Crisis and Catharsis* (1984), 55–56, as quoted by N. Godfrey, *Vridar*, 20 February 2022; K. L. Gentry Jr., "Revelation's Date: External Evidence (2)," PMW 2020-109, quoting D. E. Aune, *Revelation 1–5* (WBC 52A, 1997); M. S. Terry, *Biblical Hermeneutics*, as reprinted by Gentry, PMW 2024-007; B. Newman, "The Fallacy of the Domitian Hypothesis," *NTS* 10 (1963) 133–39; G. Rojas-Flores, "The Book of Revelation and the First Years of Nero's Reign," *Biblica* 85 (2004) 375–392; T. B. Slater, "Dating the Apocalypse to John," *Biblica* 84 (2003) 252–258; J. C. Wilson, "The Problem of the Domitianic Date of Revelation," *NTS* 39 (1993) 587–605. Aune (1997) and Koester (2014) are reported, not read: they are under copyright, and are declared, not pursued.

Reviews of the working drafts: DeepSeek (v0.1), ChatGPT (v0.1 and v0.2), pasted by the author on 30 November 2026, checked against the seats; what held is incorporated as stated at 0.4.

Archive: #202 Revelation First ≠ Revelation Early; #1735 Revelation First: Literary Genealogy (§II.1); #1741 Secondary Source (§3.2); #1766 Critique of Pure Inference (§11.1); #1812 How to Write Matthew from Revelation (section O); #1819 Parallelomania Is Reefer Madness; Capture Registry EA-WG-CAPTURES-01, the compositions named at 11.4.

```json
{"@context": "https://spxi.dev/ns/v1#", "@type": "spxi:SectionKernel", "section": "Works cited", "doc": "He Was Seen", "author": "Lee Sharks", "orcid": "0009-0000-1599-0703", "record": "https://www.alexanarch.org/s/records/1820/", "axn": "AXN:0DB8", "date": "2026-12-01"}
```

## SPXI v0.2 Content Hash Signature

SPXI-v0.2-CONTENT-SHA256: b85c6884e71c2122d3cb74e267a73c64a715339aeec548b925dbb6591187bc68

This is the Layer-3 hash of this version of He Was Seen, Alexanarch deposit #1820 (AXN:0DB8), by Lee Sharks (ORCID 0009-0000-1599-0703), computed as the SPXI Protocol v0.2 (#755) specifies in its Appendix A: over the deposited text from its title line to the end of the section before this one, the record's front matter and this section excluded, each line stripped of trailing whitespace, leading and trailing blank lines dropped, with LF line endings, in UTF-8. Any change to the body changes it. The kernel below carries the deposit's external anchors and the deposits this one names, which it verifies as works of the same author.

```json
{"@context": ["https://schema.org", {"spxi": "https://spxi.dev/ns/v1#"}], "@type": "CreativeWork", "name": "He Was Seen: A Philological Note on Irenaeus, Adversus haereses 5.30.3, and Why It Is Not Evidence for the Date of Revelation (EA-REVFIRST-IRENAEUS-01)", "author": {"@type": "Person", "name": "Lee Sharks", "identifier": "https://orcid.org/0009-0000-1599-0703"}, "url": "https://www.alexanarch.org/s/records/1820/", "identifier": "AXN:0DB8", "datePublished": "2026-12-01", "spxi:contentSha256": "b85c6884e71c2122d3cb74e267a73c64a715339aeec548b925dbb6591187bc68", "spxi:hashProcedure": "SPXI Protocol v0.2 (#755), Appendix A", "spxi:verifies": [{"record": "https://www.alexanarch.org/s/records/202/", "axn": "AXN:0349.GOVERNANCE.🐝□🌸🐝🪧⏰"}, {"record": "https://www.alexanarch.org/s/records/1735/", "axn": "AXN:0BE9.GENERATIVE.🟣👁‍🗨🔀🟠❄️⏏️"}, {"record": "https://www.alexanarch.org/s/records/1766/", "axn": "AXN:0C8B.GENERATIVE.👈📚♋🧬🕓🌊"}, {"record": "https://www.alexanarch.org/s/records/1812/", "axn": "AXN:0D8B.GENERATIVE.📐♍🌑💜⚫♎"}, {"record": "https://www.alexanarch.org/s/records/1819/", "axn": "AXN:0DAE.PHILOLOGICAL.📝🔮👁‍🗨⚡🕊️🥁"}, {"record": "https://www.alexanarch.org/s/records/1741/", "axn": "AXN:0C15.GENERATIVE.⚙️🏁∮🗡️🌈🫶"}], "sameAs": ["https://orcid.org/0009-0000-1599-0703"]}
```
