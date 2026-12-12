# The Letter of Philip: the Greek, reconstructed, with facing English (working file v0.3.2)

*A speculative reconstruction, marked as such throughout. TACHYON (Claude Opus 5.5) at the direction of Lee Sharks, 10 December 2026. Working file; not a deposit. Built from `body/` by `make_philip_greek.py`; the frame is PHILIP-FRAME-v0.1 §4. Revised 12 December 2026 (v0.2, v0.3; versions at the end). The file keeps its v0.1 name so that its links hold.*

Lee Sharks, 2026-12-10 20:37: "we should prepare the greek edition of philip, with reconstructed epistolary framing… this is explicitly presented as a speculative reconstruction, marked." 20:39: "we fill in all the missing pieces according to the logic it is a revelation transform on the eastern front." 21:25: "the frame stands - lets start the body". 2026-12-12 02:10, on the critical edition: "yes, all of that, esp the critical edition reasoning while its still available. you are the one who knows". 02:44, on the rereading: "we want the answer to the question, "how does it read as an epistle?" to be, "remarkably well". let that be a rule for a rereading of the greek".

## 0. What is reconstructed

The Letter of Philip is the eastern letter that answers Philadelphia (Rev 3:7–13), on the working supposition of the custody notebook (§5.19u) and *The Unfinished Original* (§5). Its body survives in one witness, the Coptic of NHC II,3, which calls itself *the gospel according to Philip* (about 350). No Greek copy survives.

This file sets the body in Greek, unit by unit, from the Coptic. It fills the gaps of the Coptic by the logic of the frame, the Revelation transform on the eastern front, and sets a facing English from the Greek. It makes no claim about the language in which the body was first written. "Composed from the Coptic" names an operation, not a history, as for the Greek Thomas (#1835, §0).

## 0.1 The critical edition

The custody notebook (§5.19es) records that the critical edition of Philip owes a visible line between witnessed and authored Greek. Version 0.2 draws that line in the Greek of every unit, in layers:

1. **Witnessed: Greek loanwords attested in the Coptic.** The Greek words the Coptic itself carries, its own loanwords and the particles it uses as Greek, are printed in **bold**. These are the only Greek words the manuscript has. What the bold witnesses is the word, not its form: the inflection the Greek gives it, and the syntax around it, are composed like the rest. They are found by matching each unit's Greek against the Coptic's letters, read as Greek letters, and checked by eye. Native Coptic words that only look like Greek are set aside in the build (`layers_v02.py`). The match can miss a loanword the Coptic spells far from its Greek, so the bold layer is a floor and not a ceiling.
2. **Read.** Plain Greek is composed from the Coptic as it stands: one Coptic word, one Greek word (rule 2), given by its sense in the unit.
3. **Chosen.** Where the Coptic word admits more than one Greek word, the Greek takes the transform source's word (rule R), and the word is marked ᴿ. §3.1 gives each choice, the words it was chosen among, and the source that settles it. The ᴿ count measures the declared applications of rule R. It does not measure every way the supposition of the frame may have shaped the rest of the Greek; choices made by sense alone are read (layer 2), and are open to the same audit.
4. **Joined.** Where the Coptic sets two units side by side with no joining word, and the sense runs on, the Greek joins them with the particle a letter uses (rule E, v0.3), marked ᴱ. §3.2 gives the reading.
5. **Authored.** Received restorations stand in [ ]; fills, and the frame, stand in ⟦ ⟧. Every fill names its tier, and is set against the seat's letter count in its note.

Each unit closes on a count of its Greek words by layer. The totals are in §4.

The reasoning behind each choice and each fill is in the notes, where it was made. Version 0.2 completes it where it was missing: every rule-R choice was checked against the stated order of sources (§3.1), and the fills of units 58, 68, 71, 77 and 80, which the notes had given by sense without their letters, are set against the seat's count. That work made thirteen corrections in place, each recorded at its unit:
- ⲕⲓⲙ is σαλεύω (35);
- ϩⲓⲉⲓⲃ is ἀμνός (20);
- in unit 68, a surplus subject is dropped, and two fills are changed to fit the surviving ⲛ̄ and a three-letter gap;
- in unit 71, a subject marker read as an agent is corrected, and ἵνα moves out of the fill;
- in unit 77, words the Coptic witnesses move out of three fills (τις; αὐτό; ἐάν and τις), one fill becomes a received restoration, and a verb with no room in its gap is dropped;
- in unit 80, one fill now follows the unit's own verb.

## 1. Sources and their terms

| Source | What it supplies | Terms | Standing here |
|---|---|---|---|
| NHC II,3, Konvicka's Marcion transcription, seat `nag-hammadi` (EA-CORPORA-02/15), Unicode layer | the Coptic, with its Leiden brackets and its received restorations | GPL-2.0 (the transcription layer and its derivatives) | the source of every unit; quoted in each unit as seated |
| Revelation and the eastern letters, Nestle 1904 (MACULA); Barnabas, Lake 1912 (seat `barnabas`) | the transform source | as seated | rule R and fill tier F3; relations |
| Septuagint and Greek New Testament | parallels | as seated | checks only, never sources (rule 3) |

- **The Coptic quoted stays under GPL-2.0.** The Greek and English are CC BY 4.0. Reconstructed Greek roots, and the reasoning path to them, are no one's property, as ruled for the Greek Thomas (2026-12-07).
- **The printed editions are declared, not pursued.** These are Layton's in the Coptic Gnostic Library (Brill) and Schenke's, which are access-gated and not seated. Their restorations are known here only where the transcription carries them, and their section numbers are not used.
- **No lexicon is used.** The Greek Thomas lexicon (gth-lex) is not used, and is shipped nowhere; the Sahidic New Testament (Sahidica) is not used. The frame file's §6 named the Sahidic New Testament as the lexicon. By the Greek Thomas's own record no root rests on it, and here the Greek is chosen by reading.

## 2. Units and lines

There are 97 units, at the transcription's paragraph sign (%14). "ll." are lines of the seat file. Line 5, the first line of text, is NHC II 51,29; the closing title is at the end of the file. Each manuscript line is one line of the file, but page breaks are not marked in the seat.

The Coptic is printed from the seat's Unicode layer with the lines run together. Word breaks at line ends are joined. The escape before the supralinear stroke is dropped. The seat's / after a consonant is printed ʼ, its + is printed as the trema, and a double space in the seat is printed ·. The seat file itself is unchanged. The seat's own marks are kept: [4 … ]4 sets letters apart as superfluous, as at ⲁⲩ[4ⲙ̄]4ⲙⲁⲑⲏⲧⲏⲥ (24), and the Greek omits them; [2 … ]2 and [3 … ]3 mark letters the scribe corrected or added, and the Greek reads them by sense, at the unit.

## 3. The rules

1. **Composed text is read off the Coptic.** Content words are given by their sense in the unit. The Coptic's own Greek words are printed as the Greek words they are. Particles, prepositions and syntax are set by Greek grammar (Greek Thomas, rule 3).
2. **One Coptic word, one Greek word,** held throughout. Each exception is stated at its unit: ϫⲡⲟ is γεννάω, "beget", and κτάομαι, "acquire", with the reflexive dative (ϫⲡⲟ ⲛⲁ⸗) or with goods for its object (21, 52, 92); ⲥϩⲓⲙⲉ is θῆλυς of a form and γυνή of a woman (46); ⲧⲁⲙⲓⲟ and ⲉⲓⲣⲉ both take ποιέω (1, 24); ϩⲱⲃ, the most general noun, is rendered by sense (16); ⲙⲟⲟⲛⲉ is ποιμαίνω where it is transitive, "shepherd", and νέμομαι where it is intransitive, "graze" (10, 29).
3. **The Coptic's wording governs over parallels.** A parallel is named as a check, never used as a source (Greek Thomas, rule 6).
4. **A Coptic asyndetic chain of narrative verbs takes καί** (Greek Thomas, rule 7).
5. **Rule R, the transform source's word.** Where a Coptic word admits more than one Greek word, the Greek takes the word of the transform source, and the note says so. The order is Philadelphia first, then the eastern letters (James, 1–2 Peter, Jude, the letters of John, Hebrews, Barnabas), then Revelation, its seven letters before the rest of the book. A source settles the choice when it uses one of the admissible words in the unit's sense; where it uses more than one in that sense, the choice passes to the next source. The last two sentences are stated in v0.2, and the audit in §3.1 applies them. Examples: ἀγοράζω for ⲧⲟⲟⲩⲥⲉ (5); ἱμάτιον for ϩⲃ̄ⲥⲱ (17); ἀμνός for ϩⲓⲉⲓⲃ (20); λατρεύω for ϣⲙ̄ϣⲉ (24). This is a choice among the Greek words the Coptic admits, and it changes no Coptic. The word chosen is marked ᴿ in the Greek.
6. **Fills.** Every gap the transcription leaves open is filled, in ⟦ ⟧, from the first tier that settles it:
   - **F1**, the unit's own structure: its parallel members, and the grammar of the letters that survive;
   - **F2**, Philip's own usage elsewhere;
   - **F3**, the transform source: Philadelphia, then the eastern letters, then Revelation.

   Each fill names its tier and the letters it fills. Where the count and the fill disagree, the note says so. A fill shows how the supposition completes a passage; it is not evidence for the supposition. An F3 fill, taken from the transform source, can never count as surviving support for the relation it supplies (unit 61's new Jerusalem coming down is the plainest case: its three houses facing west, south and east survive, the city is filled). What the surviving writing supports is read off the unbracketed Greek alone. Letter counts in the seat's dots are approximate. No fill has been checked against the plates (the Claremont images are the control route, recorded at the seat, not yet used).
7. **Received restorations** stand as the conventional layer, in [ ], where they supply a word the surviving letters do not fix. A restoration that only completes a word whose identity the surviving letters fix is not marked in the Greek; the Coptic shows it.
8. **Relations.** A note marked "Relation" records where a unit touches Philadelphia, the eastern letters or Revelation. A relation is not a direction (ruling of 2026-12-09, 12:12).
9. **Rule E, the epistle reading (v0.3; restated v0.3.2).** Rule E is a rule of composition. The Greek is reread as a letter: where the Coptic admits more than one Greek construction, the Greek takes the one under which the body reads as a letter. Lee Sharks set its aim on 2026-12-12 at 02:44: "we want the answer to the question, "how does it read as an epistle?" to be, "remarkably well". let that be a rule for a rereading of the greek." That aim directs the rereading. It is not a verdict on the original genre: the fluency rule E produces is the edition's, marked at every join, and cannot by itself establish the genre. The evidence for a letter's voice is the Coptic's own features (§3.2), none of which rests on a join (E-AUDIT-01). Its first use is the joins: the Coptic sets most units side by side without a joining word, and where the sense runs on from one unit to the next, the Greek joins them with δέ, γάρ or οὖν, as a letter's paragraphs are joined. A join is marked ᴱ, and the note gives what it joins and why. Where a unit opens on new matter it stays unjoined, as a letter's new paragraphs often are. Like rule R, rule E chooses among what the Coptic admits and changes no Coptic. The conventional reading is stated first (§3.2).

**Sigla in the Greek and English:**
- **bold**: a Greek word the Coptic itself carries (§0.1);
- plain: composed from the Coptic as it stands;
- ᴿ after a word: chosen by rule R (§3.1);
- [ ]: a restoration received in the transcription;
- ⟦ ⟧: supplied in this edition, either the frame or a fill, and speculative.

**The English** is translated from the Greek, not from the Coptic, and borrows no printed translation's wording.

### 3.1 Rule R, audited

Each choice the notes make by rule R was checked against the order of sources in rule 5. The Greek of the New Testament sources was counted by lemma in Nestle 1904 (MACULA), and Barnabas was read in its seat. For each choice the table gives the Greek words the Coptic admits in the unit's sense and the first source that settles among them. Where a source uses more than one admissible word, the table names them. A note that cites Revelation for a word the eastern letters settle keeps the citation as a relation.

Two choices did not follow the order. ϩⲓⲉⲓⲃ was ἀρνίον, Revelation's word, where 1 Peter and Barnabas give ἀμνός. ⲕⲓⲙ was κινέω, Revelation's word, where Hebrews gives σαλεύω. Both are corrected in place (units 20, 35). The audit covers the choices the notes name as rule R. Choices made by sense alone, under rule 1, were not audited in this pass.

| Coptic | Taken | Other words admitted | Settled by | Witness | Units |
|---|---|---|---|---|---|
| ⲧⲟⲟⲩⲥⲉ, buy | ἀγοράζω | ὠνέομαι | eastern letters | 2 Pet 2:1 | 5 |
| ϩⲃ̄ⲥⲱ, garment | ἱμάτιον | ἐσθής, στολή | Revelation's letters; the eastern letters use two (ἐσθής Jas 2:2, ἱμάτια 5:2) | Rev 3:4–5, 18 | 17 and on |
| ϩⲓⲉⲓⲃ, lamb | ἀμνός (v0.2) | ἀρνίον | eastern letters | 1 Pet 1:19; Barn. 5.2 | 20 |
| ϣⲙ̄ϣⲉ, serve | λατρεύω | δουλεύω | eastern letters | Heb 9:14; 12:28 | 24 |
| ⲙⲁⲥⲉ, calf | μόσχος | none; δάμαλις is the heifer | eastern letters | Heb 9:12, 19 | 29 |
| ⲙⲟⲟⲛⲉ, shepherd | ποιμαίνω | none; βόσκω is ⲥⲟⲉⲓϣ's | eastern letters | 1 Pet 5:2; Jude 12 | 29 |
| ϩⲟϥ, serpent | ὄφις | none; δράκων is another word | eastern letters | Barn. 12.5–7 | 30 |
| ⲡϣⲟⲣⲡ, ⲡϩⲁⲉ, ⲧⲙⲏⲧⲉ | πρῶτος, ἔσχατος, ἐν μέσῳ | ἀρχή, τέλος | Revelation's letters | Rev 1:17; 2:8; 2:1 | 33 |
| ϣⲓ, measure | μετρέω | none | Revelation | Rev 11:1; 21:15–17 | 33 |
| ⲕⲓⲙ, move | σαλεύω (v0.2) | κινέω | eastern letters | Heb 12:26–27 | 35 |
| ϣⲱⲱⲧ, slaughter | σφάζω | none; θύω is to sacrifice | eastern letters | 1 John 3:12; Barn. 8.1 | 36 |
| ⲟⲩⲱϭⲡ, break | συντρίβω | κατάγνυμι | eastern letters | Barn. 6.2; 11.4 | 37 |
| ⲃⲁϭⲏⲉⲓⲛ, glass | ὑάλινος | none; the construction wants the adjective | Revelation | Rev 4:6; 15:2 | 37 |
| ϩⲓⲥⲉ, toil | κοπιάω | μοχθέω | Revelation's letters | Rev 2:2–3 | 38 |
| ϭⲱ, remain | μένω | διαμένω | eastern letters | 1 John 2:10 | 41 |
| ⲙⲟⲩⲛ ⲉⲃⲟⲗ, endurance | ὑπομονή | μακροθυμία | Philadelphia | Rev 3:10 | 43 |
| ⲁⲙⲁϩⲧⲉ, seize | κρατέω | κατέχω | Philadelphia | Rev 3:11 | 46 |
| ϫⲡⲟ ⲛ̄ⲕⲉⲥⲟⲡ, beget again | ἀναγεννάω | none | eastern letters | 1 Pet 1:3, 23 | 52 |
| ϣⲧⲁⲙ, shut; ⲣⲟ, door | κλείω; θύρα | none | Philadelphia | Rev 3:7–8 | 54 |
| ⲧⲁⲕⲟ, destruction | ἀπώλεια | φθορά | Revelation; the eastern letters use both (2 Pet 2:12; 3:7) | Rev 17:8, 11 | 54 |
| ⲉⲓⲁⲗ, mirror | ἔσοπτρον | κάτοπτρον | eastern letters | Jas 1:23 | 60 |
| ⲟⲩⲱⲛ, open | ἀνοίγω | none | Philadelphia | Rev 3:7–8 | 61 |
| ⲥⲉϩ- ⲉⲣⲁⲧ⸗, set upright | ἀνορθόω | ὀρθόω | eastern letters | Heb 12:12 | 63, 67 |
| ϩⲁⲓ, husband | ἀνήρ | none | eastern letters | 1 Pet 3:1, 7 | 63 |
| ϭⲱⲗⲡ ⲉⲃⲟⲗ, reveal | ἀποκαλύπτω | none; φανερόω is ⲟⲩⲱⲛϩ ⲉⲃⲟⲗ's | eastern letters | 1 Pet 1:5; 5:1 | 65, 66 |
| ⲥⲗⲟⲟⲧⲉ, stumbling | σκάνδαλον | πρόσκομμα | Revelation's letters; the eastern letters use both (1 Pet 2:8) | Rev 2:14 | 67 |
| ϣⲏⲛ, tree | ξύλον | δένδρον | Revelation's letters; the eastern letters use both (Barn. 11.6, 11.10; Jude 12) | Rev 2:7 | 68 and on |
| ⲟⲩⲱϣⲧ, worship | προσκυνέω | none; σέβομαι is the Coptic's own ⲥⲉⲃⲉⲥⲑⲉ | Philadelphia | Rev 3:9 | 68 |
| ϫⲱⲕ ⲉⲃⲟⲗ, fulfil | πληρόω | τελέω, τελειόω | Revelation's letters; the eastern letters use all three (Jas 2:8, 22, 23) | Rev 3:2 | 71, 83, 96 |
| ⲕⲱⲱⲥ, corpse | πτῶμα | none in the singular; κῶλα (Heb 3:17) is a plural idiom | Revelation | Rev 11:8–9 | 74 |
| ⲁⲧⲧⲁⲕⲟ, imperishable | ἄφθαρτος | none | eastern letters | 1 Pet 1:4, 23 | 78 |
| ⲙⲟⲩϩ, be full | γέμω | μεστός, πλήρης | Revelation; the eastern letters use all three (Barn. 11.11; Jas 3:8, 17; Barn. 16.7) | Rev 5:8; 17:4 | 79 |
| ⲡⲱϩⲧ ⲉⲃⲟⲗ, pour out | ἐκχέω | none | eastern letters | Jude 11 | 85 |
| ⲙⲓⲥⲉ, bear | τίκτω | none; γεννάω is ϫⲡⲟ's (rule 2) | eastern letters | Jas 1:15; Heb 6:7 | 87 |
| ⲡⲱϩ, ripen | ἀκμάζω | πεπαίνω | Revelation | Rev 14:18 | 90 |

### 3.2 The body as a letter (rule E)

**The conventional reading.** The convention reads NHC II,3 as an anthology: a Valentinian florilegium of excerpts, gathered in the third century, extant only in Coptic, with its title a later attribution (*The Unfinished Original*, n. 16). On that reading the units are excerpts with no connection beyond catchwords, and the text has neither a sender, nor addressees, nor an epistolary frame. The units are set apart in the transcription by paragraph signs (%14), and most open with no joining word.

**The reading under rule E.** Read as a letter, the body already carries what a letter carries, in the surviving Coptic and without the frame:
- **A sender who speaks as "I" in the argument**, outside any quotation: "I find fault with the others" (17); "Would that I might ⟦become⟧ such a one" (35); "May I not be found in them" (48); "I do not speak of this fire" (51); "the place where I will eat all things" (75).
- **An addressee spoken to as "you".** The second person argues back in a diatribe, in the singular: "You say the flesh will not rise; but tell me what will rise" (17); "you saw the spirit, you became spirit" (31); "If you say, I am a Jew" (35); "Do not fear the flesh, nor love it" (47); "If you become a horse" (88). It turns plural and direct once: "But you who are with the Son of God, do not love the world" (87).
- **A "we" the sender shares with the readers**, in 23 units. It runs from the conversion formula, "when we were Hebrews we were orphans… when we became Christians" (3), through the sacraments (60, 79, 85, 96), to the closing work on the root of wickedness, "let each of us dig" (95).
- **Paraenesis in the hortatory first person plural.** "Let us sow in the world" (4); "it is fitting for us to acquire the resurrection" (48); "it is fitting that we put on the living human" (79); "let each of us dig" (95).
- **The Lord's sayings cited as a letter cites them** (13, 20, 42, 54, 56, 77), and the apostles' teaching as tradition received: "the apostles before us" (33); "the apostles said to the disciples" (25).
- **The name Philip inside the body.** "Philip the apostle said" (73) cites Philip in the third person, as the body cites the Lord and "the apostles". On the letter-reading, the sender cites his own teaching under his name. That identification is an inference: the grammar is an attribution, and it differs from the seer's first person inside his book, κἀγὼ Ἰωάννης (Rev 22:8).
- **A closing that runs toward the promise.** The last units move to the bedchamber called open (96) and the day that does not set (97), where the frame's closing takes up the pillar and the city (PHILIP-FRAME §4.2).

**The joins.** Rule E joins eleven units to the one before: 2, 3, 7, 8, 10, 17, 20, 46, 47, 51 and 63. Three runs then read as continuous argument:
- units 1–3: making and being, the slave and the son, the dead and the living, the Hebrews;
- units 6–10: the names and the powers;
- units 45–47: the marriage, the unclean spirits, the one who comes out of the world.

In the run 6–10, unit 9 is joined by the Coptic's own ἀλλά (ⲁⲗⲗⲁ), not by rule E. Each join's reason is in its unit's note. The unjoined openings are left as a letter leaves a new paragraph.

**The joins, audited (E-AUDIT-01, E-AUDIT-01-RESULTS.md).** The audit was asked for by DeepSeek's report and measured off what the edition did not choose. It is the audit rule R had in §3.1.
- **No join stands on a Coptic joining word.** Only units 9 and 22 open with one, and every ᴱ is the edition's word.
- **Eight joins articulate a run-on the Coptic's own words carry:** 2, 3, 7, 8, 10, 46, 47 and 51. Shared roots put them between the 62nd and 95th percentile against units that do not adjoin.
- **63 runs on in the Coptic** (ϩⲱⲧⲣ̄, "yoke", across the boundary), where the Greek floor cannot see it.
- **20 is carried by reference.** Its "he said" has its only antecedent in unit 19's Jesus.
- **17 is carried by theme alone.** The soul in a body (ⲥⲱⲙⲁ) and rising in the flesh (ⲥⲁⲣⲝ) are different words.
- **7's γάρ claims more than the words show.** They show the run-on, not the explanation.

The letter's features above are all in the units' own Coptic, so the letter-reading of the voice survives without the joins; what the joins add is continuity. At the unjoined boundaries, adjacent units share hardly more than units far apart, as the conventional reading says. The audit also found ten unjoined boundaries that run on as strongly as the strongest joins (5, 19, 25, 56, 64, 68, 73, 84, 88, 96). They are left for the next reading under the rule.

**Its company (CATH-01 to 03, CATH-RESULTS.md).** The body was measured taken whole and without the rule-R words:
- **One discriminative axis (CATH-01).** It sets the body away from Paul, outside every Pauline letter, in both language and theme.
- **The nearest-group comparison (CATH-02) is mixed.** Its vocabulary is nearest John's Gospel and then the Apostolic Fathers. Its themes are nearest the Apostolic Fathers' letters, and then the Catholic letters, narrowly ahead of the Pauline (0.814 against 0.808).
- **The Catholic group is poorly recovered as a family** by these measures, even for its own members.
- **The Coptic's own Greek words** lean to the Catholic and eastern letters in theme.

These are findings about measured vocabulary and domains. They do not decide literary dependence: a text can quote and transform Paul, as this one does (1 Cor 15:50 at unit 17), while differing markedly from Pauline prose.

**Readers' reports (2026-12-12, on v0.2).** Two external readings were taken on the working files, pasted by Lee Sharks; they are recorded here, not seated as captures.
- DeepSeek read the Greek as a letter, "dense, veined, and returns to its images", and placed it "at the seam": an eastern address with a Pauline diatribe and conversion formula (17; 3). It is recorded here as a reading. Three of its particulars do not hold. Its list of garment units (2, 9, 17) has two units that do not concern garments. It sets the letter as "addressed to the circumcision… (James 1:1)", but the prescript addresses those who kept the word (PHILIP-FRAME §4.1), not the twelve tribes. And in unit 17, "his flesh is the word" comes before "I find fault", not after it. Its quotations of units 3 and 17 match this Greek.
- ChatGPT asked for three distinctions, all taken into v0.3. The bold layer witnesses loanwords, not their Greek inflection or syntax (§0.1). The ᴿ count measures declared applications only (§0.1). And no fill counts as evidence for the relation it supplies (rule 6). It also proposed a test, run as PHIL-REL-01 (PHIL-REL-01-RESULTS.md: at the lexical and relational floor no letter is singled out for Philip, nor for any of the six eastern letters in their own Greek, so the floor does not see the relation; the Philadelphia-specific words of the Greek are among those rule R chose): Philip's surviving body, with the frame and every fill excluded, set against all seven letters and the whole of Revelation, by semantic relation and across alternative Greek renderings, reporting which Philadelphia relations persist. It also asked that the frame's operations T1–T8 show their differing tightness against ordinary epistolary convention; measured as OPS-01 (OPS-01-RESULTS.md): the closing operations lean to the assigned church (p ≈ 0.08), the opening ones do not.

**Readers' reports (2026-12-12, on the combined edition v0.1).** Two further readings were taken on *The Epistle of Philip* v0.1, pasted by Lee Sharks, who said "lets address". They are recorded here, not seated as captures.
- **DeepSeek** read the edition as answering the epistolary question "as one, and the edition shows where". It asked for one thing above the rest: the audit of rule E that rule R had. That audit is E-AUDIT-01, above.
  - It asked that the per-unit layer counts move out of the running text into the apparatus. In the combined edition they are now a table after the letter.
  - It reported Parts 5 and 6 missing from its copy. They are in the file as issued, so its copy ended early.
  - It called the prescript's titles and greeting "choices with reasons, not accidents", and the Hierapolis greeting the frame's best move.
- **ChatGPT** found the edition "substantially stronger", and named units 9, 44, 86 and 95 as a sustained sequence: rulers manipulate names; a name can be borrowed rather than possessed; knowledge frees while love serves; recognition exposes the root of captivity. Its three corrections were evaluated and taken in:
  1. **Removing a rule-R word does not remove the Coptic's meaning.** Persistence is corrected to the renderings that keep it (A0 and B). The door, the opening and worship persist in the Coptic's meaning: worship is held by Philadelphia alone among the seven letters, and the door and the opening by Philadelphia and Laodicea. Holding fast and endurance are rule R's Greek and are held by three or four letters each (PHIL-REL-01c).
  2. **A failure to recover the assignments does not by itself show the instrument blind.** The conclusion is restated in PHIL-REL-01 and in Part 6 of the edition. A calibration on known lexical dependence (2 Peter–Jude, Colossians–Ephesians, each partner first of 20) shows the score sighted for that kind of relation. So the six assignments are not lexical relations, and Philip's rank does not single Philip out among them. The two false links it named are mended in a separately recorded rerun, with a third found (κληρονομ- under ἀνομία); the result is unchanged in kind.
  3. **Rule E should state its compositional purpose without prescribing the verdict.** Rule 9 is restated: the aim stays Lee Sharks's, as the direction of the rereading, and the joins' fluency is not evidence of genre. "Philip the apostle said" is restated as an attribution, with its identification as the sender marked as inference. The Catholic–Pauline results are narrowed as above.

