# The Pauline Priority Ledger — working file v0.4

**Status:** working file, not deposited. Opened 18 December 2026 at Lee Sharks's word. His words, verbatim, spelling kept:
- 14:14: "as dishonest as this response is a pauline priority ledger is still probably in order".
- 14:49: "yup. a total accounting of every item cited as evidence for pauline priority, from then till now."
- 15:37: "what it comes down to is they all want paul to have been first. and no one will come out and say that but they really much prefer it, and i prefer a literary geneaology that makes fucking sense."
- 15:39: "its *because* putting paul first makes it something besides literature. even though it is clearly literature, and should be understood in ways that make sense of literature. for all their source criticism theyre wildly bound to their prejudices."
- 15:39: "they dont even like poems!"
- 15:50: "yes weve found multiple points of evidence of acts following josephus. its a late book and my understanding is that the field holds it as such, but continues to use it as a primary anchor for pauline priority"

**Occasion.** The ChatGPT run seated as `pauline-priority-untouched-chatgpt-20261218` (AXN:0E47; alexanarch.org/captures/pauline-priority-untouched-chatgpt-20261218/). Asked what the programme had left untouched, it returned a verdict, listed treated items as outstanding, then withdrew the whole list, true items included (findings S1–S8 there). This file is the accounting that run did not give.

**Scope.**
- An *item* is an argument made at a locus: one witness, read one way, offered as evidence that Paul's letters were written before Revelation. A general argument appears only through its loci.
- *From then till now* runs from the second-century witnesses to 18 December 2026.
- Authorship enters where an argument needs it: a death date bounds only the letters the dead man wrote (A7), and the radical tradition contests which letters those are (G3, G4). Arguments about which letters are Paul's are otherwise out of scope.
- A row's *object* is named. An event in Paul's narrated career, a letter, a collection, Revelation's composition, its received form and a book's canonical place support different conclusions.

**What a row gives.**
- **Witness:** the locus, and where it is seated in the archive (corpus id, file, line), or *not seated*.
- **Object:** what the item dates.
- **Cited for:** the conventional reading, stated first and in full.
- **On its own:** what the witness says without any step outside it.
- **Steps outside:** what else has to be supplied for it to date the letters before Revelation.
- **Programme:** where Revelation First treats it, by deposit and section or by working file.
- **Same measure:** the programme's test (#1839 §9) is that an external witness is admissible, and "its reliability and independence have to be assessed." The field is given wherever the row's argument comes out differently with its own rule applied to Revelation, or wherever it shares a dependency with another row. Where it is absent, the treating deposit carries the reciprocal test, or there is none at this locus.
- **Status:** one of
  - **TREATED:** argued at the joint in a deposit;
  - **BOUNDED:** treated, with its strength explicitly limited;
  - **PRINCIPLE:** not argued at this locus, but covered by a general finding the row names;
  - **SEATED:** the witness is seated or quoted in the archive, and the argument from it is not taken up;
  - **OPEN:** neither treated nor covered by a principle, whether or not the witness is seated.

  A row with two objects has two statuses.

**Counts.** Mentions were counted by script over every deposit text and every current revelationfirst.com working file, superseded map versions excluded. The script, the patterns and the output are in `counts/` beside this file (`coverage.py`, `rows.json`, `coverage.json`). A mention is not a treatment; each status below was read at the hit.

**The citation history is owed.** "From then till now" needs, for each row, the citing scholar, publication, date and page. That is the next pass. It will be read from public and seated sources only (Swete 1906, Bousset 1906, Lightfoot, Zahn and Harnack are seated). Where a citation cannot be had in the commons, the row will say so.

---

## 0. The hypothesis this ledger works under

**Lee, 14:49 (verbatim, spelling kept):**

> "the expulsion of clement is most likely the end of the first custody, domitian turning on revelarion / the "jewish" elements, clement attemtping to elevate paul as less jewish, and that being how the books are rehabilitated later during the second custody"

**Lee, 15:34, on 1 Clement 40–41:**

> "i mean at that point rome owned the altar and its accoutrements, re: 40-41"

**Standing.** The statuses below do not depend on the hypothesis. It bears on three rows, E1, E2 and B8, and each of them says so. It generates predictions; it supplies no answer in an evidentiary row.

**Reading taken.** "The expulsion of clement" is read as Domitian's action of 95 against the household of Flavius Clemens: Clemens killed in his consular year, and Flavia Domitilla exiled.

**Where it stands in the record.**
- *The Second Custody* (#1827) puts the hinge there already: "The first custody ends in a household, and the second begins there." It leaves open whether Clement of Rome is connected with the consul's household ("The narrative claims neither").
- The hypothesis goes further. Domitian's action turned on the book and on what was "Jewish" in it; 1 Clement made Paul a figure less Jewish; and that is the route by which the books were rehabilitated in the second custody.
- The first custody is told in *The Josephus Thesis* (#1759).

**Seated witnesses for the event.**
- Dio 67.14 (`cassius-dio-boissevain-iii`, OCR l. 15402–15404): Clemens "ὑπατεύοντα"; against him and Domitilla "ἔγκλημα ἀθεότητος", the charge on which many others drifting into the ways of the Jews were condemned; Domitilla to Pandateria.
- Suetonius, *Domitian* 15.1 (`suetonius-claudius-to-domitian`, suetonius-domitian.txt l. 110): "Flauium Clementem patruelem suum contemptissimae inertiae", his sons designated as successors.
- Eusebius, HE 3.18.4: Flavia Domitilla, Clemens' niece, exiled to Pontia "for testimony to Christ", after Bruttius. Seated (EA-CORPORA-34/01); the line in the seated text is still to be fixed.

**1 Clement 40–41, as Lee reads it.**
- 1 Clement orders the church by the Levitical service. At 41.2 the sacrifices are offered "ἐν Ἱερουσαλὴμ μόνῃ … ἔμπροσθεν τοῦ ναοῦ πρὸς τὸ θυσιαστήριον", in the present tense (`clement-of-rome-greek`, 1-clement.txt l. 579).
- The conventional reading takes the present tense either as a sign of a date before 70 or as a literary present; Lightfoot held there are "insuperable objections" to the early date (#1858).
- On Lee's reading the letter is written from the city that holds the cult's furniture:
  - The spoils of the temple were carried in the triumph: the golden table, the lampstand, and last "ὅ τε νόμος ὁ τῶν Ἰουδαίων" (Josephus, BJ 7.148–150; `josephus`, BJ.txt l. 3694–3696).
  - Vespasian laid up "τὰ ἐκ τοῦ ἱεροῦ τῶν Ἰουδαίων χρυσᾶ κατασκευάσματα" in his temple of Peace (BJ 7.158–161, l. 3704–3707).
  - He ordered the Law and the purple curtains of the sanctuary kept in the palace (BJ 7.162, l. 3708).
- So 1 Clement's Levitical order is written in the city that holds the altar's accoutrements, and the order is kept as Rome's. In v0.1 the Levitical order was posed as an obstacle to "less Jewish". On this reading it is a custody observation instead: the Jewish order is held, not removed.
- What remains to read in 1 Clement: what it keeps of the order (40–41, 43); what it gives Paul (5, 47); and whether the two are kept apart.
- At seat, the 1 Clement text layer carries its apparatus inside 41.2 ("C reads proseuxw=n."). This is the same reducer defect as in §3, so quotations from that seat are to be read past the apparatus.

---

## A. Paul's external chronology (the letters in the 50s)

**A1. Gallio and Acts 18:12.**
- Witness: Claudius' letter at Delphi naming Gallio proconsul of Achaia (Syll.³ 801 D; not seated); Acts 18:12–17 (`gnt-nestle1904`, Acts.txt).
- Object: an event in Paul's narrated career.
- Cited for: Gallio's year in Achaia, about 51–52, fixes Paul's first stay in Corinth. That puts 1 Thessalonians about 50 and the Corinthian letters after it.
- On its own: the inscription dates Gallio. It does not name Paul.
- Steps outside: Acts' scene of Paul before Gallio, and Acts' sequence placing that scene on the first visit.
- Programme: #1735; #1755; #1839 §4.4 and §9 ("The letters are dated to the 50s only through Acts joined to the Gallio inscription"); #1823; #1747; #1810.
- Same measure:
  - Acts' Gallio notice "is Acts' alone, and it joins Paul to the stone only through Acts' narrative" (#1839 §9).
  - A1 and A2 share that dependency. A shared dependency does not make them one observation: two synchronisms with Roman chronology test Acts' fit to that chronology, and they cumulate for it.
  - What they do not do, separately or together, is date a letter without Acts. A narrative composed with Roman chronology to hand fits it equally well (A11).
- Status: **TREATED.**

**A2. The Claudian expulsion and Acts 18:2.**
- Witnesses:
  - Suetonius, *Claudius* 25.4: "Iudaeos impulsore Chresto assidue tumultuantis Roma expulit" (`suetonius-claudius-to-domitian`, suetonius-claudius.txt l. 168).
  - Acts 18:2: Aquila and Priscilla lately come from Italy "διὰ τὸ διατεταχέναι Κλαύδιον" (Acts.txt l. 634).
  - Orosius 7.6.15, dating the expulsion to Claudius' ninth year, 49, and citing Josephus, in whom no such notice survives (not seated).
  - Dio 60.6.6, under 41: the Jews not expelled but forbidden to meet (not seated; Boissevain III is the later books).
- Object: an event in Paul's narrated career.
- Cited for: an expulsion in 49 brings the couple to Corinth just before Paul. That confirms the Gallio date and puts the Corinthian mission at 49–51.
- On its own:
  - Suetonius gives no year.
  - The year 49 is Orosius', four centuries later, under a source that does not show it.
  - Dio puts a measure against the Jews in 41.
- Steps outside: Acts' joining of the couple's arrival to Paul's; Orosius' year; the identification of Chrestus.
- Programme: seated elsewhere (Suetonius for the second custody, #1826, seat 46/02); not treated at this locus.
- Same measure: as in A1. A2 adds a second point of contact between Acts and Roman history. It does not add a witness to Paul independent of Acts.
- Status: **OPEN.**

**A3. Aretas, 2 Cor 11:32.**
- Witness: 2 Cor 11:32–33, "ὁ ἐθνάρχης Ἀρέτα τοῦ βασιλέως" (2Cor.txt l. 221); Acts 9:23–25.
- Object: an event in Paul's career, as Paul tells it.
- Cited for: Aretas IV died about 40, so Paul's escape from Damascus, and with it his call, falls before 40.
- On its own: an upper bound on one event.
- Programme: #1839 §9 ("That bounds the career, not the letters."); #1841 (Acts gives the plot to the Jews, Paul to Aretas's ethnarch).
- Status: **BOUNDED.**

**A4. Three and fourteen years, Gal 1:18; 2:1.**
- Witness: Gal 1:18; 2:1, seated.
- Object: intervals in Paul's career.
- Cited for: a relative chronology from the call to the Jerusalem meeting, joined to Acts 15 and to Aretas to place the letters in the 50s.
- On its own: intervals. No date of writing.
- Programme: #1839 §9 (the same sentence).
- Status: **BOUNDED.**

**A5. Felix and Festus, Acts 24:27.**
- Witness: Acts 24:27, "ἔλαβεν διάδοχον ὁ Φῆλιξ Πόρκιον Φῆστον" (Acts.txt l. 869); Josephus on the procurators; the procuratorial coinage.
- Object: an event in Paul's narrated career.
- Cited for: the change of governor, about 59–60 (a contested range), dates Paul's custody at Caesarea and his voyage to Rome, and the major letters before it.
- On its own: Acts' narrative of a custody. No letter is dated by it.
- Programme: not argued at the locus (#1765 mentions Festus in Josephus only).
- Status: **PRINCIPLE** (G1; A11).

**A6. Sergius Paulus, Acts 13:7.**
- Witness: Acts 13:7 (Acts.txt l. 445); inscriptions naming a Sergius Paullus (not seated; the identification with the proconsul of Cyprus is contested).
- Object: an event in Paul's narrated career.
- Programme: working files only (CUSTODY-RELATIONS.md).
- Status: **PRINCIPLE** (G1; A11).

**A7. Paul's death under Nero.**
- Witnesses:
  - 1 Clement 5.5–7 (`clement-of-rome-greek`);
  - Dionysius of Corinth and Gaius, in Eusebius HE 2.25.7–8;
  - Eusebius HE 2.22 and 2.25;
  - Tertullian, *De praescriptione* 36 (seat 46/25, OCR; locus to fix);
  - the Martyrdom in the Acts of Paul (not seated).
- Object: a terminus for the letters Paul wrote.
- Cited for: Paul died under Nero, about 64–67, so every letter he wrote is earlier.
- Authorship condition: a reliably established death date gives a latest date for the letters genuinely his, and for those only. Which letters that covers depends on G3 and G4.
- On its own: 1 Clement gives "No place, ruler or year … for either death" (#1858 §2.3). The ruler is supplied later.
- Still to assess, witness by witness: reliability, independence of Acts and of each other, and the identification of the ruler. The row will then state which letters the resulting bound covers.
- Programme: #1839 §9 ("Paul's death under Nero is later tradition"; "The tradition of Paul's death is later and does not date the letters"); #1858 §2.3.
- Same measure: a death date sets the same kind of boundary as Revelation's internal anchor (C3–C5). It bounds; it does not order. That sentence stands, and the assessment owed above is what makes it more than categorical.
- Status: **BOUNDED**; the assessment of the tradition **OPEN**.

**A8. The ending of Acts.**
- Witness: Acts 28:30–31, two years in Rome, the trial unnarrated.
- Object: the composition of Acts, and through it the frame of the letters.
- Cited for: Acts was written before Paul's death, so its sequence, and the letters it frames, belong to the early 60s and before.
- On its own: a narrative that stops.
- Programme: not argued at the locus.
- Same measure: the argument dates Acts from its own silence. Revelation's silences are not read that way (B1–B10).
- Status: **PRINCIPLE** (G1). The argument is answered by A11: Acts postdates the *Antiquities* (#1843 A.3), so its silence on Paul's death does not date it before that death.

**A9. The collection for Jerusalem.**
- Witness: 1 Cor 16:1–4; 2 Cor 8–9; Rom 15:25–28.
- Object: the relative order of letters.
- Cited for: the internal order of the Corinthian letters and Romans, and their place in the 50s with the journey of Acts 20–21.
- On its own: a relative order among some letters.
- Steps outside: Acts' journey, for any absolute date.
- Programme: not argued at the locus. The many hits for "the collection" are to the canon, and are false positives.
- Status: **PRINCIPLE** (#1839 §9: a relative chronology bounds the career, not the letters).

**A10. The letters' internal sequence and development.**
- Witness: the letters themselves.
- Object: the relative order of letters.
- Cited for: 1 Thessalonians as the earliest letter, its eschatology developing in 1 Corinthians and Romans. From Knox (1950) on, a "letters first" chronology tries to stand without Acts.
- On its own: a relative sequence, built on a theory of development.
- Steps outside: an absolute anchor, which every chronology takes from A1–A7.
- Programme: #1735 (the missing ancestors; the received sequence anomalous); #1839 §9.
- Same measure: a sequence read as development presupposes its direction, which is the question.
- Status: **PRINCIPLE**; the development argument itself is not argued at its loci.

**A11. The events of Acts dated by Josephus, and Acts' use of Josephus (new in v0.2; corrected in v0.3).**
- Witnesses, all seated:
  - in Acts (`gnt-nestle1904`, Acts.txt): Theudas, 5:36, and "μετὰ τοῦτον" Judas the Galilean, 5:37; the famine, 11:28; Agrippa's death, 12:20–23; Ananias the high priest, 23:2 and 24:1; the Egyptian and "τῶν σικαρίων", 21:38; Drusilla, 24:24, and Bernice, 25:13;
  - in Josephus (`josephus`, AJ.txt and BJ.txt): *Ant.* 20.97 (Theudas, under Fadus), 20.101 (the great famine), 20.102 (the sons of Judas the Galilean), 19.343–350 (Agrippa), 20.103 and 20.205–213 (Ananias), 20.141–143 and 20.145 (Drusilla, Bernice), 20.169–172 (the Egyptian), 20.267 (the *Antiquities* finished in Domitian's thirteenth year, 93/94); BJ 2.254 (the sicarii introduced) and 2.261–263 (the Egyptian).
- Object: events in Paul's narrated career, and the composition of Acts.
- Cited for: Acts places Paul accurately among datable people and events of the 40s and 50s. That is the ground of confidence in Acts' chronology, and so in A1–A6.
- On its own: Acts and Josephus name the same people and events.
- Steps outside: that the agreement comes from a history Acts knew independently of Josephus.
- Programme: **treated, at several points.**
  - *The Unfinished Original*, Appendix "the provenance of Acts", A.3, "What the book is made from" (#1843; #1841; #1842 A.3, at the seat):
    - Gamaliel names Theudas, then "after him" Judas. Acts has the two men "in the order of that page, not in the order of their years" (*AJ* 20.97–102). Eusebius already set the two passages side by side (HE 2.11.1–3).
    - The tribune's "Egyptian … of the sicarii" (21:38) joins two neighbouring episodes of the *War* (BJ 2.254–263) into one man. σικάριος occurs once in the New Testament.
    - The *Antiquities* was finished in 93/94 (*AJ* 20.267).
    - The same A.3 shows Acts made from the letters too: the Damascus basket (2 Cor 11:33; Acts 9:25), and the revelation "in me" (Gal 1:16) made a light on the road (Acts 9:3; 22:6–11; 26:12–18).
    - A.4: secure use of Acts begins with Irenaeus, about 180.
  - *The Josephus Thesis* (#1759) has Theudas and Judas in the *Antiquities*' order "though Judas rose forty years before Theudas"; σικάριοι, used seven times in Josephus, explained there, and absent from the Septuagint and Philo; Felix with Drusilla and Agrippa with Bernice; and the prologue's "κράτιστε Θεόφιλε" beside *Against Apion*'s "κράτιστε ἀνδρῶν Ἐπαφρόδιτε".
  - #1839 §4: "Acts is not an independent witness."
- Same measure: the anchor is a book composed after 93/94 from Josephus and from the letters, and first securely used about 180. It is used to date the letters it was made from to the 50s. The conventional dating of Acts already places it late. Lee, 15:50: "its a late book and my understanding is that the field holds it as such, but continues to use it as a primary anchor for pauline priority". Under the programme's rule (#1839 §9) its reliability and independence are assessed: on #1843 A.3 it is dependent at both ends, on Josephus for its history and on the letters for Paul.
- Status: **TREATED.** v0.2 had the class as PRINCIPLE and the dependence as OPEN, with the note "not treated as a class". That was wrong: the finding is deposited, in several places.

---

## B. Revelation's external date (the book in the 90s)

**B1. Irenaeus, *Adv. haer.* 5.30.3.**
- Witness: Eusebius HE 5.8.6; 3.18.3 (EA-CORPORA-34/01), "οὐδὲ γὰρ πρὸ πολλοῦ χρόνου ἑωράθη … πρὸς τῷ τέλει τῆς Δομετιανοῦ ἀρχῆς".
- Object: Revelation's composition, through the time of the vision.
- Cited for: the vision was seen at the end of Domitian's reign, about 95.
- On its own: the subject of ἑωράθη is open between the vision and the seer.
- Programme: #1820 *He Was Seen*; #1766 §11.1.
- Status: **TREATED.** The ChatGPT run misquoted the word as ἐθεάθη (capture S6).

**B2. Clement of Alexandria, *Quis dives* 42.**
- Witness: Eusebius HE 3.23.6, "τοῦ τυράννου τελευτήσαντος ἀπὸ τῆς Πάτμου τῆς νήσου μετῆλθεν ἐπὶ τὴν Ἔφεσον".
- Object: the end of the exile.
- Cited for: the tyrant is Domitian.
- On its own: the tyrant is unnamed.
- Programme: quoted in #1820's dossier; the identification is not argued.
- Status: **SEATED** (v0.1 had TREATED; corrected).

**B3. Origen, *Commentary on Matthew* 16.6.**
- Witness: John condemned to Patmos by "the king of the Romans", as tradition teaches. Not seated.
- Object: the exile.
- Cited for: a third ante-Nicene witness to the exile.
- On its own: the emperor is unnamed; Origen notes that John does not name him either.
- Status: **OPEN** (to seat).

**B4. Victorinus of Pettau, *In Apocalypsin* 10.11 and 17.10 (read at seat in v0.4).**
- Witness: Haussleiter, CSEL 49 (1916), seated 18 December as `victorinus-pettau-csel-49` (seated, not deposited), victoriniepiscop49victuoft.ocr.txt. Haussleiter prints Victorinus' own edition and Jerome's recension in parallel, with the apparatus. The quotations below are OCR, spacing normalized, "lohannes" for Iohannes as the OCR reads.
- Object: the exile and, through it, Revelation's composition.
- Cited for: after Irenaeus, the first explicit naming of Domitian as the emperor of the exile. It is often counted as a western witness to the Domitianic date.
- On its own, at 10.11:
  - *Victorinus' own edition* (l. 7622–7624): "quando hoc uidit lohannes, erat in insula Pathmos, in metallo damnatus a Caesare Domitiano. ibi ergo uidetur lohannes apocalypsim conscripsisse". *Uidetur*: there, it seems, John wrote the Apocalypse.
  - *Jerome's recension* (l. 7667–7669): "ibi ergo uidit apocalypsin". The "seems" is gone, and "wrote" has become "saw".
  - *The apparatus* (l. 7637): "Pathmos scripsi, Partha A". The manuscript of Victorinus' own edition reads *Partha*. Haussleiter prints Pathmos, and connects Partha with the inscription of John's letters "ad Parthos" (Zahn, *Forschungen* III 100).
- On its own, at 17.10–11 (l. 8735–8745):
  - The time of writing is posited, not derived: "intellegi igitur oportet tempus, quo scribitur apocalypsis, quoniam tunc erat Caesar Domitianus".
  - The five fallen are then counted back from Domitian: Titus, Vespasian, Otho, Vitellius, Galba. "Unus est", Domitian; "alius nondum uenit", Nerva.
  - Nero is the beast who is "de VII", "quoniam ante istos reges Nero regnauit", and the eighth.
  - So the count begins at Galba, leaves out every emperor from Augustus to Nero, and puts Nero outside the seven while making him one of them. The date is the premise of the count ("oportet … quoniam tunc erat").
- Steps outside: Victorinus' source for "a Caesare Domitiano" is not given. Whether it is Irenaeus' tradition, an independent one, or the count of 17.10 read back into 10.11 is the question at the joint.
- Programme: #1838 reads Victorinus on the seven churches (Paul following John's number). The dating loci are not argued in a deposit.
- Same measure: the conventional reading counts Victorinus as a witness to the date. At seat he hedges the writing ("uidetur"), the manuscript of his own edition names another island, and his count of kings presupposes the date it is cited to confirm. Jerome's recension removes the hedge. C3's ancient Domitianic count is this one.
- Status: **OPEN** in the deposits. Read at seat here, v0.4.

**B5. Eusebius, HE 3.17–20, 3.23.**
- Witness: seated (EA-CORPORA-34/01).
- Object: the exile and return.
- Cited for: the persecution under Domitian, John's exile, his return under Nerva.
- On its own: Eusebius' narrative, on Irenaeus, Hegesippus, Clement and Bruttius. He files Irenaeus' sentence twice.
- Programme: #1766 §11.1.5; #1820.
- Status: **TREATED.**

**B6. Jerome, *De viris illustribus* 9.**
- Witness: the exile in the fourteenth year of Domitian. Not seated (`jerome-commentarii-migne-pl26` holds the commentaries).
- Object: the exile.
- Cited for: a precise year.
- On its own: a date derived from the Eusebian tradition.
- Status: **PRINCIPLE** (derivative of B1/B5); to seat.

**B7. Tertullian, *De praescriptione* 36.**
- Witness: seat 46/25 (OCR l. 4266). At Rome John is plunged in oil unharmed, then "in insulam relegatur".
- Object: the exile.
- Cited for: the exile tradition.
- On its own: no emperor. Jerome later sets the oil under Nero (*Adv. Jov.* 1.26; not seated).
- Programme: seated for the second custody (#1826; #1827 n. 28), not argued for the date.
- Status: **SEATED.**

**B8. A persecution under Domitian.**
- Witnesses:
  - 1 Clement 1.1, the sudden and repeated misfortunes;
  - Melito, in HE 4.26.9;
  - Tertullian, *Apol.* 5.4;
  - Hegesippus, in HE 3.19–20;
  - Pliny, *Ep.* 10.96.6, some who had ceased "ante viginti" (`pliny-epistulae`, l. 4301);
  - Dio 67.14 (§0).
- Object: the occasion of Revelation's composition.
- Cited for: Revelation answers a Domitianic crisis in Asia.
- On its own:
  - Dio and Suetonius record action against a Roman household on a charge of Jewish ways.
  - Pliny gives an interval in Bithynia.
  - The Christian witnesses name Domitian a persecutor.
  - The extent of a general persecution has been doubted in modern study (Thompson 1990 is the usual citation; to verify).
- Programme:
  - 1 Clem 1.1 is treated in #1858, through Lightfoot's note to 1.1 (that the language "accurately describes the persecution … under Domitian").
  - Dio 67.14 and Suetonius 15.1 are narrated in #1827.
  - Pliny 10.96 is seated in #1826 (46/12); Melito, Tertullian *Apol.* 5 and Hegesippus are seated.
  - None is argued as a date for Revelation.
- Hypothesis (§0): the event ends a custody. It does not date the book's composition.
- Status: **TREATED** for 1 Clem 1.1 (#1858); **SEATED** for the rest.

**B9. *Dominus et deus* and the imperial cult in Asia.**
- Witness: Suetonius, *Domitian* 13.2, "dominus et deus noster hoc fieri iubet" (suetonius-domitian.txt l. 96); the temple of the Sebastoi at Ephesus (inscriptions; not seated).
- Object: Revelation's composition.
- Cited for: Rev 13's beast-worship and 4:11's ὁ κύριος καὶ ὁ θεὸς ἡμῶν answer Domitian's style and the Ephesian cult of the late 80s.
- On its own: Domitian's style of address; the cult of the emperors in Asia, which began under Augustus.
- Same measure: the cult in Asia is older than Domitian (the temple of Roma and Augustus at Pergamon, 29 BCE).
- Status: **OPEN.**

**B10. Rev 6:6 and the vine edict.**
- Witness: Suetonius, *Domitian* 7.2, "edixit, ne quis in Italia nouellaret" (l. 45), and 14.2, its revocation.
- Object: Revelation's composition.
- Cited for: "τὸ ἔλαιον καὶ τὸν οἶνον μὴ ἀδικήσῃς" alludes to the edict of about 92.
- On its own: an edict on vines in Italy.
- Programme: not argued (one mention, #563).
- Status: **OPEN.**

---

## C. Revelation's internal evidence read as late

**C1. "Babylon" for Rome.**
- Witness:
  - Rev 14:8; 16:19; 17–18;
  - 4 Ezra 3.1–2 (`second-temple-pseudepigrapha`, esra-apokalypse-violet-1910);
  - 2 Baruch 11.1 (seating to confirm);
  - *Sibylline Oracles* 5.143, 159 (oracula-sibyllina-geffcken-1902);
  - 1 Pet 5:13.
- Object: Revelation's composition.
- Cited for: Rome is called Babylon only after it destroyed the temple as Babylon did, so Revelation is after 70. This is one of the main internal arguments for a post-70 date.
- On its own: the name in Revelation; the name in texts dated after 70.
- Steps outside: the dates of 4 Ezra, 2 Baruch and the Sibyllines, and the inference that their usage was the first.
- Programme: not argued.
- Same measure: the argument makes the earliest surviving post-70 usage the first usage, then dates Revelation by it. 1 Pet 5:13 is itself dated by the same argument.
- Status: **OPEN.** Next after the three.

**C2. Nero redivivus.**
- Witness:
  - Rev 13:3, 12, 14; 17:8, 11;
  - Tacitus, *Hist.* 2.8, "Achaia atque Asia falso exterritae velut Nero adventaret" (`tacitus`, historiae.txt l. 202);
  - Suetonius, *Nero* 57 (seated volume; line to fix);
  - *Sibylline Oracles* 4.119–124, 137–139; 5.137–154 (Geffcken).
- Object: Revelation's composition.
- Cited for: the wounded head healed, and the beast that was and is not, presuppose Nero's death in 68 and the growth of the return legend through the false Neros of 69, about 80 and 88. So the book is after 68, and on the developed form of the legend, late.
- On its own: Revelation's figure of a head wounded to death and healed; a rumour in Asia in 69.
- Steps outside: the identification of the beast with Nero; a development of the legend read into the text.
- Programme: Bousset 1906 seated (#1828); not argued.
- Same measure: C2 and C4 are two clues to one identification. They cumulate for the identification, and each has to be weighed for what it contributes. The date follows from the identification and from the legend's development, which is the second step.
- Status: **OPEN.**

**C3. Rev 17:10, the seven kings.**
- Object: Revelation's composition.
- Programme: #1735 ("permissive rather than coercive"); #1839 §9 (the count runs from Nero to Vespasian depending on the first king; Domitianic counts exist).
- The oldest Domitianic count at seat is Victorinus' (B4). It begins at Galba and posits the date before counting.
- Status: **TREATED.**

**C4. Rev 13:18, 666.**
- Object: Revelation's composition.
- Programme: #1735; #1755; #1217.
- Same measure: see C2.
- Status: **TREATED.**

**C5. Rev 11:1–2, the temple measured.**
- Object: Revelation's composition.
- Programme: #1735; #1217.
- Status: **TREATED.**

**C6. The condition of the seven churches.**
- Witness:
  - Ephesus has left its first love (2:4), read as a second generation;
  - Sardis has a name of living and is dead (3:1);
  - Laodicea says "πλουτῶ" (3:17), after the earthquake of 60, from which the city "propriis opibus revaluit" (Tacitus, *Ann.* 14.27; annales.txt l. 1174);
  - Antipas is already martyred (2:13);
  - the Nicolaitans are a settled party (2:6, 15).
- Object: Revelation's composition.
- Cited for: the churches are long established, so the letters of Rev 2–3 are later than Paul.
- On its own: readings of moral condition as age.
- Programme: the letters read hermeneutically (#165, #410, #642); not argued as dating.
- Status: **OPEN.**

**C6a. Polycarp, *Philippians* 11.3 (split from C6 in v0.2).**
- Witness, read at the repaired seat (`polycarp-and-martyrium`, polycarp-philippians.txt, ch. 11 §3; §3 below):

  > "ego autem nihil tale sensi in vobis vel audivi, in quibus laboravit beatus paulus, qui estis in principio epistulae eius. de vobis etenim gloriatur in omnibus ecclesiis, quae dominum solac [solae] tunc cognoverant; nos autem nondum cognoveramus."

  Latin only. Lightfoot–Harmer (1891) and Funk (1901) give the same text, cased. Their margins (as OCR'd) refer "in principio epistulae eius" to 2 Cor 3:2 and the boast to 2 Thess 1:4.
- Object: the existence of a community at Smyrna relative to the time of a Pauline letter; through Rev 2:8–11, Revelation's composition.
- Cited for: when Paul wrote, the Smyrnaeans "had not yet known the Lord". So Smyrna's church postdates Paul's letters, and Revelation's letter to Smyrna is later than Paul. This is the strongest single item in group C.
- The chain, link by link; each link needs its own warrant:
  1. *What "tunc" dates.* The time of Paul's boasting of the Philippians "in omnibus ecclesiis". The nearest written boast is 2 Thess 1:4, "ἐν ὑμῖν ἐνκαυχᾶσθαι ἐν ταῖς ἐκκλησίαις τοῦ Θεοῦ" (2Thess.txt), and it is addressed to the Thessalonians, not the Philippians. 2 Cor 8:1–2 boasts of the churches of Macedonia. Phil 1:5 has "ἀπὸ τῆς πρώτης ἡμέρας". Which letter Polycarp means is the first warrant owed, and the authorship of 2 Thessalonians bears on it (A7's condition).
  2. *Who "nos" is.* The letter is from Polycarp "and the presbyters with him". "Nos" can be the church of Smyrna, the writers' generation, or Polycarp himself.
  3. *What "dominum cognoverant" dates.* The churches "which alone then knew the Lord" are Paul's. Whether knowing the Lord dates the founding of an assembly or a conversion of the writers is not given.
  4. *Whether Revelation's Smyrna is a community in that sense.* Rev 2:9 addresses an assembly with pressure and poverty, slandered by "those who say they are Jews and are not".
- Same measure, both ways:
  - *Against the conventional chronology:* Acts 19:10 makes "all who lived in Asia" hear the word in Paul's two years at Ephesus (Acts.txt). If "nos" is the church of Smyrna, Polycarp and Acts cannot both stand as written.
  - *Against Revelation First, stated plainly:* if "nos" is the church of Smyrna and "tunc" is the time of a Pauline letter, a Smyrnaean assembly addressed before Paul's letters runs against Polycarp's sentence. Revelation First then has to read "nos" as the writers, "cognoverant" as other than an assembly's founding, or "tunc" as other than a letter. Each reading needs its warrant at the text.
  - The sentence bites in both directions, and it is the place the next pass begins.
- Status: **OPEN.**

**C7. "The synagogue of Satan" (2:9; 3:9).**
- Object: Revelation's composition.
- Cited for: a separation of synagogue and church after 70.
- On its own: a polemic against "those who say they are Jews and are not".
- Programme: glossed (#1854; #1819 sets it beside 1QHᵃ X 24, "the congregation of Belial"), not argued as dating.
- Same measure: #1819's parallel puts the same kind of polemic inside a pre-70 Jewish sect.
- Status: **OPEN** (a counter-datum is seated).

**C8. "The twelve apostles of the Lamb" (21:14; 18:20).**
- Object: Revelation's composition.
- Cited for: the apostles looked back on as founders, so a late, post-apostolic writer.
- Programme: mentions (#1812, #1854); not argued.
- Status: **OPEN.**

---

## D. Literary relations read Paul → Revelation

The object of every row in this group is the direction of a relation between texts.

**D1. Revelation's epistolary frame** (1:4–5, χάρις ὑμῖν καὶ εἰρήνη; 22:21).
- Cited for: Revelation adopts Paul's letter form.
- Programme: #1823; #1839 §§5–7; #1844.
- Status: **TREATED.**

**D2. The seven churches and the seven-church Pauline corpus.**
- Cited for: the Pauline seven precede John's.
- Programme: the Muratorian line, "apostolus paulus sequens prodecessoris sui" (`muratorian-fragment-tregelles`, OCR l. 1826), in #1741, #1735 and #1838; Frankfurter, in #1851.
- Status: **TREATED.**

**D3. Laodicea: Rev 3:14 and Col 1:15–18; 4:16.**
- Programme: #1755 relations table (`letter:laodicea` → Colossians); #1839 (πρωτότοκος τῶν νεκρῶν, "Colossians the one letter that names Laodicea").
- Status: **TREATED.**

**D4. The thief (Rev 3:3; 16:15; 1 Thess 5:2, 4).**
- Programme: working files (the SEVEN-01 and BLIND-01 compositions); mentioned in #1758, #1812 and #1854.
- Status: **SEATED** in working files; not argued in a deposit as a case of direction.

**D5. Gal 1:12 and Rev 1:1.**
- Programme: #1823; #1822; #1839; #1851; #1838.
- Status: **TREATED.**

**D6. Work, toil, endurance (1 Thess 1:3; Rev 2:2).**
- Programme: #1735; #1747; #1755.
- Status: **TREATED.**

**D7. Revelation as anti-Pauline.**
- Witness: false apostles tested at Ephesus (2:2); idol meat at Pergamon and Thyatira (2:14, 20), set against 1 Cor 8–10.
- Cited for: Revelation answers a Pauline practice in Asia, so it is after Paul's Asian mission. This is the Tübingen reading (Baur), in which Revelation is a Jewish-Christian book against Paul.
- Programme: Baur seated (#1828); working files (PERG-01); not argued in a deposit.
- Same measure: the reading needs the practice to be Paul's before it is Revelation's. In the other direction, 1 Cor 8–10 answers Revelation's prohibition.
- Status: **OPEN.**

**D8. "Pre-Pauline" formulae (1 Cor 15:3–5; Phil 2:6–11).**
- Programme: #1735 (the missing ancestors).
- Status: **TREATED.**

---

## E. Reception

**E1. 1 Clement 47.1–3.**
- Witness: "Ἀναλάβετε τὴν ἐπιστολὴν τοῦ μακαρίου Παύλου τοῦ ἀποστόλου" (`clement-of-rome-greek`, 1-clement.txt l. 659).
- Object: one letter, and its reception at Rome.
- Programme: #1858 (one named letter; "not a witness that Paul's letters existed before Revelation").
- Hypothesis (§0): the elevation of Paul.
- Status: **TREATED.**

**E2. 1 Clement 5.5–7.**
- Witness: Paul's seven bonds, the limit of the west, his witness before the rulers.
- Object: Paul's career and death, as remembered.
- Programme: #1858 §2.3.
- Hypothesis (§0): the same.
- Status: **TREATED.**

**E3. Ignatius, *Ephesians* 12.2.**
- Witness: "Παύλου συμμύσται … ὃς ἐν πάσῃ ἐπιστολῇ μνημονεύει ὑμῶν" (`ignatius-greek`, ignatius-epistulae.txt l. 72; First1K XML l. 391).
- Object: a collection.
- Cited for: about 110, Ignatius knows a collection of Paul's letters.
- On its own: a claim that Paul mentions the Ephesians in every letter, which is not true of the received letters taken literally. Ignatius' date rests on the martyrdom tradition and on Eusebius.
- Programme: not argued (the hits for "in every letter" are false positives).
- Status: **OPEN.**

**E4. Ignatius' verbal use of 1 Corinthians.**
- Witness: for example *Eph.* 18.1 with 1 Cor 1:20; *Rom.* 9.2, ἔκτρωμα, with 1 Cor 15:8.
- Object: one letter, and its reception.
- Cited for: Ignatius quotes Paul.
- Programme: not argued.
- Status: **OPEN** (loci to read at seat).

**E5. Polycarp's quotations of Paul.**
- Witness, all at the repaired seat (§3):
  - *Phil.* 3.2, "ὃς καὶ ἀπὼν ὑμῖν ἔγραψεν ἐπιστολάς";
  - 4.1 (1 Tim 6:7, 10);
  - 5.3 (1 Cor 6:9–10);
  - 11.2, "sicut paulus docet" (1 Cor 6:2);
  - 11.3 (C6a);
  - 12.1, "ut his scripturis dictum est, irascimini et nolite peccare" (Eph 4:26).
- Object: letters and a collection, and their standing as scripture.
- Cited for: by Polycarp's time Paul's letters are scripture.
- Programme: #1841 §5.10 for 3.2 only, as a letter named and not held.
- Status: **OPEN.**

**E6. 2 Pet 3:15–16.**
- Witness: Paul's letters set among "τὰς λοιπὰς γραφάς".
- Object: a collection, and its standing.
- Programme: #1841 §9.6 (the fronts call each other scripture).
- Status:
  - as relation, **TREATED**;
  - as date, **OPEN**. Its use as a date is not argued, and 2 Peter's own date is the open term.

**E7. Marcion's Apostolikon.**
- Witness: ten letters of Paul by about 140 (Tertullian, *Adv. Marc.* 5; Epiphanius, *Pan.* 42; both seated).
- Object: a collection.
- Programme: #1829 *Depart from Me* treats Marcion's *gospel* (Harnack 1921; Klinghardt 2006, 2008). It does not treat the Apostolikon as evidence of an early collection.
- Status: **OPEN** (v0.1 had "TREATED in part (to confirm)"; checked and corrected).

---

## F. Material and order

**F1. The papyri** (𝔓46 for Paul about 200; 𝔓98, 𝔓18, 𝔓47 and 𝔓115 for Revelation).
- Object: the material transmission.
- Programme: #1755 v1.5, at Lee's ruling of 26 November ("it is not evidence of priority but it *is* evidence that pauline priority is inferential rather than grounded in material witness"); #202; #1735 §II.3.
- Status: **BOUNDED.** The ChatGPT run reported the withdrawn version (capture S2).

**F2. Revelation placed last.**
- Witness: Athanasius' thirty-ninth Festal Letter; the codices; the eastern doubt.
- Object: canonical placement, read as an order of composition.
- Programme: #1741; #1755 (`rv-1802-order`); #1846 (the received order "with its power to explain the collection withdrawn").
- Status: **TREATED.**

---

## G. The frame

**G1. Acts as an independent witness.**
- Programme: #1839 §4 ("Acts is not an independent witness").
- Status: **TREATED.**
- This principle covers A5, A6 and A8. A11 shows why it holds: Acts is a reader of Josephus and of the letters (#1843 A.3; #1759).

**G2. The consensus itself.**
- Witness: "most scholars" date Revelation under Domitian and Paul in the 50s. Commonly cited:
  - for the Domitianic date: Charles 1920, Swete 1906 and Bousset 1906 (the last two seated), and later Collins 1984, Aune 1997, Koester 2014;
  - for an early date: Hort (published 1908), Robinson 1976, Gentry 1989, Wilson 1993;
  - for a Hadrianic date: Witulski 2007;
  - for Paul: Knox 1950, Jewett 1979, Lüdemann 1980, Riesner 1994, Campbell 2014.
  - These attributions are from general knowledge and are in the verification list.
- Programme: #1755; #1765; #1756; #1757 (consensus as frame).
- Status: **TREATED** as frame.

**G3. The radical tradition.**
- Witness: Bruno Bauer (1850–52), the Dutch Radical school (Loman, van Manen), Detering (1992). The letters are placed in the second century.
- Object: authorship, and through it the letters' date.
- Cited for: nothing on Paul's side. The row is here because "from then till now" includes it: inside the discipline the early Paul was itself contested, and the contest was set aside rather than answered.
- Programme: seated in part (#1828); not argued.
- Status: **SEATED.**

**G4. Baur and Tübingen.**
- Witness: Baur held four letters genuine (Romans, 1–2 Corinthians, Galatians), and Revelation an early apostolic book, about 68, against Paul. On that order Revelation precedes most of the Pauline corpus. To verify at the seated Baur (#1828; `baur-1835-1853`).
- Programme: seated; not argued.
- Status: **SEATED.**

---

## 1. The rows by status

| status | count | rows |
|---|---|---|
| TREATED | 20 | A1, A11, B1, B5, B8 (1 Clem 1.1), C3, C4, C5, D1, D2, D3, D5, D6, D8, E1, E2, E6 (relation), F2, G1, G2 (frame) |
| BOUNDED | 4 | A3, A4, A7, F1 |
| PRINCIPLE | 6 | A5, A6, A8, A9, A10, B6 |
| SEATED | 6 | B2, B7, B8 (the rest), D4, G3, G4 |
| OPEN | 18 | A2, A7 (assessment), B3, B4, B9, B10, C1, C2, C6, C6a, C7, C8, D7, E3, E4, E5, E6 (date), E7 |

There are fifty-one rows. Three of them (A7, B8, E6) carry two statuses, so the counts sum to fifty-four.

**The open rows, with what has to be read:**

| row | item | what has to be read |
|---|---|---|
| C6a | Polycarp 11.3 | the four links; 2 Thess 1:4, 2 Cor 8:1–2, Phil 1:5; Acts 19:10 |
| B4 | Victorinus | read at seat in v0.4: the joint is his source for "a Caesare Domitiano" |
| A7 | the death-date chain | 1 Clem 5; Dionysius and Gaius (HE 2.25.7–8); Tertullian; Eusebius 2.22, 2.25 |
| C1 | Babylon | 4 Ezra 3.1–2; 2 Baruch 11.1; Sib. Or. 5; 1 Pet 5:13 |
| C2 | Nero redivivus | Tac. *Hist.* 2.8; Suet. *Nero* 57; Sib. Or. 4–5 |
| A2 | Claudian expulsion | Suet. *Claud.* 25.4 with Acts 18:2; Orosius 7.6.15; Dio 60.6.6 |
| E3–E5 | Ignatius, Polycarp | *Eph.* 12.2, 18.1; *Rom.* 9.2; Polycarp *Phil.* 3.2, 4.1, 5.3, 11.2, 12.1 |
| E6, E7 | 2 Peter, Marcion | 2 Pet 3:15–16 as date; the Apostolikon |
| B3 | Origen | *Comm. Matt.* 16.6 (to seat) |
| B9, B10 | Domitian's style; the vines | Suet. *Dom.* 13.2, 7.2, 14.2 |
| C6–C8 | the churches; synagogue of Satan; the twelve | as in the rows |
| D7 | anti-Pauline | 2:2, 14, 20 with 1 Cor 8–10; Baur |

**The next pass** begins with C6a, B4 and A7, which are three different routes to priority. C1 follows.

## 1a. The chain

The received case is a chain, and each link is outside the books:
1. Acts dates Paul (A1–A6). Acts is a book made after 93/94 from Josephus and from the letters, and first securely used about 180 (A11; #1843 A.3–A.4; #1759; G1).
2. A death under Nero, supplied later, closes the letters (A7).
3. Irenaeus, read of the vision and filed twice by Eusebius, dates Revelation (B1, B5). The later witnesses repeat him (B6) or name no emperor (B2, B3, B7).
4. 1 Clement is called a witness to both orders, and gives "No place, ruler or year" (E2; #1858).
5. The canon's order is read as the order of composition (F2).

The internal evidence on each side bounds and does not order (A3, A4; C3–C5; #1839 §9). The open rows are the places where a link could be made independent of the others, and C6a is the one where it could also break. Link 1 is already broken at the anchor (A11).

## 1b. Verification pending (claims held at a lower grade until checked)

- G2: every modern attribution, with publication, date and page.
- G4: Baur's dating of Revelation and his four letters, at the seated Baur.
- A11: the history of the Acts–Josephus argument in the scholarship, who made it, where and when, for the citation pass (the finding itself is deposited: #1843 A.3; #1759).
- B8: Thompson 1990 as the usual citation.
- A7: Tertullian, *De praescriptione* 36 and *Scorpiace* 15 at seat; Dionysius and Gaius at HE 2.25.7–8, with their lines.
- §0: Eusebius HE 3.18.4, with its line.
- C1: whether 2 Baruch is seated.
- C2: Suetonius, *Nero* 57, with its line.
- B3, B6: Origen and Jerome, to seat. (B4 Victorinus seated 18 December.)
- B9: the Ephesian inscriptions (not seated).
- A1: Syll.³ 801 D (not seated).

## 2. The other column (witnesses ordering the other way; pointers only)

- The Muratorian line: Paul writes to seven churches "following the order of his predecessor John" (#1741, #1838).
- Victorinus on the seven churches (#1838).
- Epiphanius, *Panarion* 51.12, 33: John's return from Patmos "ἐπὶ Κλαυδίου" (`epiphanius-panarion`, First1K XML l. 29231).
- Justin, *Dialogue* 81.4: he names John and the Revelation; he never names Paul (#1741; #1740).
- Irenaeus' ἑωράθη, read of the seer (#1820).
- Tertullian, *De praescriptione* 36: the exile with no emperor. It gives a tradition, not an order.

**A proposition to test row by row, not yet a finding.** No ancient witness argues the order of composition. Where an order is carried, it is carried by narrative (Eusebius, with Paul under Nero in Book 2 and John under Domitian in Book 3) or by canon placement. Once tested, this belongs in §1a.

## 3. Seat repair made while compiling

**EA-CORPORA-46/05 (`polycarp-and-martyrium`).** Repaired at Lee's word, 18 December 15:30 ("yes, lets repair that"); the alexanarch seat-repair commit of that afternoon.
- *Philippians* 10–12, 14 and the close of 13.2 stood as Latin OCR written letter for letter in Greek ("εγο αυτεμ νιηιλ ταλε σενσι"). They are now decoded by the one-to-one map. Case was lost upstream and is not restored.
- Sixteen OCR residues are listed in the seat's erratum against Funk 1901 and Lightfoot–Harmer 1891, not corrected.
- Lake's footnotes, which the reducer had read into the text of both works, are excluded.
- The seat AXN is re-derived: AXN:0DCD.ORIGINAL.🔵♻️🎺🔝🔙□. The prior, AXN:0DCD.ORIGINAL.🪸🔖🫵🗺️↙️🔒, is kept in `source.json` axn_prior.

**Not repaired: the same note leak in nineteen more seats.** Every TEI seat reduced by `tei_text()` of ea-corpora-27 carries its `<note>` content in the text. Counted from the originals, the affected seats include:
- Lactantius, 3,064 notes, about 1.40M characters;
- Cyprian, CSEL 3, 2,349 notes, 1.05M characters;
- the Aristotle commentators, 2,732 notes;
- Epiphanius, 1,999 notes;
- Tertullian, CSEL, 1,464 notes;
- Hippolytus;
- Irenaeus;
- Hermas;
- 1 Clement, 252 notes, 28,687 characters.

1 Clement is quoted in #1858, and its 41.2 carries "C reads proseuxw=n." inside the text. Whether any quotation in #1858 carries leaked apparatus has not yet been checked.

## Deposits cited

Deposits are cited by number; their titles are at alexanarch.org/s/records/<n>/ and listed in `counts/deposits-cited.txt` beside this file.

## Version

- **v0.4** (18 December 2026, about 16:30 ET). B4 read at the new seat (Haussleiter, CSEL 49): the hedge "uidetur … conscripsisse" in Victorinus' own edition and its removal in Jerome's recension; the apparatus "Partha A"; the count at 17.10 beginning at Galba with the date as its premise. C3 notes it. An archive pass of the Revelation First deposits is running, by readers with provenance (quotes checked against their lines). Its results go in v0.5.
- **v0.3** (18 December 2026, about 16:00 ET). At Lee's word of 15:50, A11 is corrected to TREATED, citing #1843 Appendix A.3–A.4 (also #1841, #1842 A.3) and #1759. v0.2 had said the dependence argument was not treated; that was wrong, and the archive was not searched for it before writing. A8, G1, §1, §1a and §1b follow.
- **v0.2** (18 December 2026, about 16:00 ET). Two reviews taken in, each point checked before it was taken: one pasted at 15:37 (the first), and ChatGPT's (in Lee's message of 15:37).
  - *Taken:*
    - §5 references corrected to §3 (a real error);
    - the Same-measure convention stated, and the field added where it bites;
    - the status taxonomy pinned, with counts;
    - a scope note;
    - the Acts class added as A11. In checking it, the Theudas–Judas–famine sequence of *Ant.* 20.97–102 turned up as an argument of its own;
    - §0's standing stated;
    - the chain (§1a), the status table (§1) and the verification list (§1b);
    - Tertullian added to §2;
    - "spelling kept" noted on Lee's words;
    - B8's partial treatment given its pointer;
    - Polycarp 11.3 made its own row and read link by link, at the seat repaired for it;
    - A3, A4 and A7 moved to BOUNDED, and A7 given the authorship condition and the assessment owed;
    - shared dependency separated from redundancy (A1, A2; C2, C4);
    - the object named in every row;
    - B2 and E7 corrected after reading the deposits (both had been over-graded);
    - E6 given two statuses;
    - the count scripts saved beside the file.
  - *Held, with reasons:*
    - §2's closing claim is kept as a proposition to test, because Eusebius' narrative does carry an order;
    - the citation history is taken as the next pass and not filled from memory;
    - authorship is not excluded from scope, because A7 needs it.
  - *Added from Lee:* 15:34 on 1 Clement 40–41 (Rome held the altar's accoutrements; BJ 7.148–162, at seat), and the words of 15:37 and 15:39 at the head.
- v0.1 (18 December 2026, 14:58 ET): opened.
