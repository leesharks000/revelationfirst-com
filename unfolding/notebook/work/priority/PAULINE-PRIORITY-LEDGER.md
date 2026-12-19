# The Pauline Priority Ledger — working file v1.1

**Status:** working file. v1.0 was deposited on 18 December 2026 as Alexanarch [#1859](https://www.alexanarch.org/s/records/1859/) (AXN:0E4A), byline Talos Morrow, with its own page at revelationfirst.com/the-pauline-priority-ledger/; this file continues it. Opened 18 December 2026 at Lee Sharks's word. His words, verbatim, spelling kept:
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

**What a row gives** (groups A–G; group R, the programme's own arguments, has its own fields).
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
  - **SEATED:** the witness is seated or quoted in the archive, the argument from it is not taken up, and no further question is owed at the row;
  - **OPEN:** neither treated nor covered by a principle, and a question remains at the row, whether or not the witness is seated (pinned in v0.9: a seated, untreated witness with a question owed is OPEN, not SEATED).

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
- 1 Thessalonians is dated by an itinerary joined from Acts 17–18 and 1 Thess 3:1–6: "1 Thessalonians names neither Gallio nor a date" (#1810 l. 569; #1735 l. 208). The least release set for absolute priority is the Domitianic date together with either the Gallio episode or that correlation (#1810 l. 567).
- Pass (v0.5): argued: #1735 l. 212, 216, 218, 385…; #1747 l. 123, 295, 328, 400…; #1755 l. 532, 693, 820, 822…; #1810 l. 569, 1512; #1839 l. 275 · bounded: #1755 l. 821, 1091, 1170; #1757 l. 459; #1811 l. 348; #1823 l. 225; #1839 l. 553 (`counts/pass/BY-ROW.md`).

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
- #1759 n. 7 (l. 218) marks Suetonius, *Claudius* 25.4 "not seated". It has been seated since 3 December (46/02); the note predates the seating.
- Pass (v0.5): mentioned only: #1759 l. 91 (`counts/pass/BY-ROW.md`).

- Read at the seats (v0.13; Orosius and Dio seated 18 December, not deposited):
  - *Suetonius, Claudius 25.4* (l. 168): "Iudaeos impulsore Chresto assidue tumultuantis Roma expulit". No year.
  - *Acts 18:2:* "προσφάτως", lately. No year.
  - *Orosius, Hist. 7.6.15–16* (`orosius-csel-5`, l. 29552–29558): "Anno eiusdem nono expulsos per Claudium Urbe Iudaeos Iosephus refert, sed me magis Suetonius mouet". He quotes Suetonius as "inpulsore Christo" and ends: whether Christians were expelled too "nequaquam discernitur". The year is given as what Josephus reports, in whom no such notice survives. Orosius himself sets it aside for Suetonius, who has none.
  - *Dio 60.6.6* (`cassius-dio-boissevain-ii`, l. 45511–45514; the Greek OCR is a Latin-letter garble, normalized here): "τούς τε Ἰουδαίους πλεονάσαντας αὖθις … οὐκ ἐξήλασε μέν, … ἐκέλευσε μὴ συναθροίζεσθαι". In Dio's account of the start of Claudius' reign the Jews are not expelled but forbidden to meet.
- What the row returns: an expulsion with no year in its one Roman witness to an expulsion (Suetonius). A year, 49, given four centuries later as from an unextant Josephus, by a writer who prefers the yearless source. A different measure, with no expulsion, in Dio. Acts' "lately" joins the couple to Paul. The date 49 for the Corinthian mission is Orosius' year, carried through Acts.

- Status: **BOUNDED.** Read at the seats in v0.13. The year is Orosius', attributed to Josephus and set aside by Orosius for Suetonius. A2 adds no witness to Paul independent of Acts. Nothing further is owed at the row.

**A3. Aretas, 2 Cor 11:32.**
- Witness: 2 Cor 11:32–33, "ὁ ἐθνάρχης Ἀρέτα τοῦ βασιλέως" (2Cor.txt l. 221); Acts 9:23–25.
- Object: an event in Paul's career, as Paul tells it.
- Cited for: Aretas IV died about 40, so Paul's escape from Damascus, and with it his call, falls before 40.
- On its own: an upper bound on one event.
- Programme: #1839 §9 ("That bounds the career, not the letters."); #1841 (Acts gives the plot to the Jews, Paul to Aretas's ethnarch).
- Pass (v0.5): argued: #1839 l. 263; #1842 l. 298, 1128, 1255; #1843 l. 446, 567, 880 · bounded: #1839 l. 550 (`counts/pass/BY-ROW.md`).

- Status: **BOUNDED.**

**A4. Three and fourteen years, Gal 1:18; 2:1.**
- Witness: Gal 1:18; 2:1, seated.
- Object: intervals in Paul's career.
- Cited for: a relative chronology from the call to the Jerusalem meeting, joined to Acts 15 and to Aretas to place the letters in the 50s.
- On its own: intervals. No date of writing.
- Programme: #1839 §9 (the same sentence).
- Pass (v0.5): bounded: #1839 l. 550 (`counts/pass/BY-ROW.md`).

- Status: **BOUNDED.**

**A5. Felix and Festus, Acts 24:27.**
- Witness: Acts 24:27, "ἔλαβεν διάδοχον ὁ Φῆλιξ Πόρκιον Φῆστον" (Acts.txt l. 869); Josephus on the procurators; the procuratorial coinage.
- Object: an event in Paul's narrated career.
- Cited for: the change of governor, about 59–60 (a contested range), dates Paul's custody at Caesarea and his voyage to Rome, and the major letters before it.
- On its own: Acts' narrative of a custody. No letter is dated by it.
- Programme: not argued at the locus (#1765 mentions Festus in Josephus only).
- Pass (v0.5): bounded: #1759 l. 298 (`counts/pass/BY-ROW.md`).

- Status: **BOUNDED** (#1759 n. at l. 298: the years of Paul's voyage are taken from the received chronology; l. 175 sets Paul's voyage beside Josephus's under Felix, *Life* 13–16). v0.4 had PRINCIPLE.
**A6. Sergius Paulus, Acts 13:7.**
- Witness: Acts 13:7 (Acts.txt l. 445); inscriptions naming a Sergius Paullus (not seated; the identification with the proconsul of Cyprus is contested).
- Object: an event in Paul's narrated career.
- Programme: working files only (CUSTODY-RELATIONS.md).
- Pass (v0.5): no deposit read in the pass treats or names it (`counts/pass/BY-ROW.md`).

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
- Read at the seats (v0.9), witness by witness, for the ruler:
  - *1 Clement 5.5–7:* no place, ruler or year for either death (#1858 §2.3).
  - *Dionysius of Corinth* (Eusebius HE 2.25.8, Lake seat): Peter and Paul planted in Corinth and Italy and were martyred "κατὰ τὸν αὐτὸν … καιρόν". The time is the same for both. No ruler.
  - *Gaius* (HE 2.25.7): "τὰ τρόπαια τῶν ἀποστόλων", on the Vatican and the Ostian Way. A place, no ruler.
  - *Tertullian, De praescriptione 36* (seat l. 4262–4266): "Paulus Ioannis exitu coronatur", a death like the Baptist's, at Rome. No ruler.
  - *Tertullian, Scorpiace 15* (tertullian-csel, tertullian-scorpiace.txt): "uitas Caesarum legimus: orientem fidem Romae primus Nero cruentauit. tunc Petrus ab altero cingitur … tunc Paulus ciuitatis Romanae consequitur natiuitatem". The first extant naming of Nero for Paul's death. Its source is named, "uitas Caesarum", and the join is "tunc".
  - *The Roman sources so named,* both seated: Suetonius, *Nero* 16.2, "afflicti suppliciis Christiani" (suetonius-nero.txt l. 83), and Tacitus, *Annals* 15.44, "quos … vulgus Christianos appellabat" (annales.txt l. 1340). Each names Christians punished under Nero. Neither names Paul or Peter.
  - *Eusebius:* at HE 2.25.4 he quotes Tertullian's *Apology* on Nero as the first persecutor. At 2.25.5 Paul "ἐπ’ αὐτῆς Ῥώμης τὴν κεφαλὴν ἀποτμηθῆναι … κατ’ αὐτὸν ἱστοροῦνται". At 2.22.1–2 he reaches the death from Acts' close, through a report, to 2 Timothy: "λόγος ἔχει … τῷ κατ’ αὐτὸν τελειωθῆναι μαρτυρίῳ".
- What the row returns: the earliest witnesses give a time shared with Peter, a place, and a manner of death, and no ruler. The ruler enters about 200, when Tertullian joins the Roman account of Nero's punishment of the Christians to the apostles' deaths with "tunc". Eusebius carries the join and introduces it as a report.
  - *Same measure:* B4 has the same shape. Eusebius opens John's exile under Domitian with "κατέχει λόγος" (HE 3.18.1) and Paul's death under Nero with "λόγος ἔχει" (2.22.2). In each case an imperial persecution narrative is joined to an apostle's fate by a later narrator.
  - *Bounds:* a join is not an error. Paul may have died under Nero. What the row lacks is a witness that dates the death independently of the join. The terminus it gives the letters is as firm as Tertullian's "tunc", and it covers only the letters that are his (G3, G4).
- Programme: #1839 §9 ("Paul's death under Nero is later tradition"; "The tradition of Paul's death is later and does not date the letters"); #1858 §2.3.
- Same measure: a death date sets the same kind of boundary as Revelation's internal anchor (C3–C5). It bounds; it does not order. That sentence stands, and the assessment owed above is what makes it more than categorical.
- Pass (v0.5): bounded: #1839 l. 553; #1858 l. 167 (`counts/pass/BY-ROW.md`).

- Status: **BOUNDED.** Read at the seats in v0.9: no ruler before Tertullian, *Scorpiace* 15; the ruler is a join ("tunc") to the Roman account of Nero's persecution; Eusebius carries it as a report. The covered letters depend on G3, G4.

**A8. The ending of Acts.**
- Witness: Acts 28:30–31, two years in Rome, the trial unnarrated.
- Object: the composition of Acts, and through it the frame of the letters.
- Cited for: Acts was written before Paul's death, so its sequence, and the letters it frames, belong to the early 60s and before.
- On its own: a narrative that stops.
- Programme: not argued at the locus.
- Same measure: the argument dates Acts from its own silence. Revelation's silences are not read that way (B1–B10).
- Pass (v0.5): no deposit read in the pass treats or names it (`counts/pass/BY-ROW.md`).

- Status: **PRINCIPLE** (G1). The argument is answered by A11: Acts postdates the *Antiquities* (#1843 A.3), so its silence on Paul's death does not date it before that death.

**A9. The collection for Jerusalem.**
- Witness: 1 Cor 16:1–4; 2 Cor 8–9; Rom 15:25–28.
- Object: the relative order of letters.
- Cited for: the internal order of the Corinthian letters and Romans, and their place in the 50s with the journey of Acts 20–21.
- On its own: a relative order among some letters.
- Steps outside: Acts' journey, for any absolute date.
- Programme: not argued at the locus. The many hits for "the collection" are to the canon, and are false positives.
- Pass (v0.5): no deposit read in the pass treats or names it (`counts/pass/BY-ROW.md`).

- Status: **PRINCIPLE** (#1839 §9: a relative chronology bounds the career, not the letters).

**A10. The letters' internal sequence and development.**
- Witness: the letters themselves.
- Object: the relative order of letters.
- Cited for: 1 Thessalonians as the earliest letter, its eschatology developing in 1 Corinthians and Romans. From Knox (1950) on, a "letters first" chronology tries to stand without Acts.
- On its own: a relative sequence, built on a theory of development.
- Steps outside: an absolute anchor, which every chronology takes from A1–A7.
- Programme: #1735 (the missing ancestors; the received sequence anomalous); #1839 §9.
- Same measure: a sequence read as development presupposes its direction, which is the question.
- Pass (v0.5): argued: #1755 l. 887 · bounded: #202 l. 15; #1025 l. 379; #1217 l. 109, 187, 617; #1735 l. 208; #1747 l. 123; #1757 l. 891 (`counts/pass/BY-ROW.md`).

- Status: **BOUNDED** (#202, #1217, #1735 l. 208, #1747 l. 123, #1757: the letters' internal sequencing is inference without finality). v0.4 had PRINCIPLE.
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
- Pass (v0.5): argued: #1759 l. 151; #1842 l. 370, 1126; #1843 l. 444, 982 · bounded: #1842 l. 1148, 1251; #1843 l. 466, 563 (`counts/pass/BY-ROW.md`).

- Status: **TREATED.** v0.2 had the class as PRINCIPLE and the dependence as OPEN, with the note "not treated as a class". That was wrong: the finding is deposited, in several places.


**A12. Paul's first-person witness (new in v0.5).**
- Witness: Gal 1:13, 18–19; 1 Cor 15:8.
- Object: Paul's career, and through it the letters' earliness.
- Cited for: Paul writes in the first person of persecuting, of visiting Cephas and of seeing James, the brother of the Lord. The letters are therefore early, two links from the events. #1217 §11 states it "at its strongest": "By any dating, Paul's letters are early" (l. 255, in the voice of the conventional argument).
- On its own: first-person claims in letters.
- Steps outside: that the "I" is autobiography and not a position in a composed corpus.
- Programme: #1217 §11 sets the argument as one the monograph owes at full strength (l. 250–258). #1217 l. 187 reads the letters' displacements and development as positions within a heteronymic system, not as an authorial sequence. *The Josephus Thesis* (#1759) carries the heteronym line.
- Pass (v0.5): stated in #1217 §11; l. 187 bounds it (`counts/pass/BY-ROW.md`).
- The engagement, at full strength (v0.14). #1217 §11 asks that this section be "the most scrupulously fair to the conventional argument, and the most honest about where the heteronymic reading requires the reader to accept a framework before the evidence can be interpreted within it" (l. 265). This is the ledger's form of it: what the "I" dates, read at the text. The monograph's section remains its own.
  1. *The conventional argument at its strongest.*
     - Paul writes in the first person of persecuting the assembly (Gal 1:13). He went, after three years, to Jerusalem "ἱστορῆσαι Κηφᾶν", and stayed fifteen days (1:18). He saw no other apostle "εἰ μὴ Ἰάκωβον τὸν ἀδελφὸν τοῦ Κυρίου" (1:19). He went up again "διὰ δεκατεσσάρων ἐτῶν" (2:1), and those before him were apostles "πρὸ ἐμοῦ" (1:17).
     - #1217 states the chain: "Paul met James; James knew Jesus. Paul met Cephas; Cephas knew Jesus" (l. 257).
     - For the ledger's question, the strength is this. If the "I" is autobiography, the letters stand within one lifetime of the founders, with no help from Acts, Gallio or Orosius. Of every argument for Paul's earliness in this ledger, it is the only one that does not run through an external anchor. It also holds across the letters (2 Cor 11:32, A3; 1 Cor 15:8).
  2. *What the "I" dates, read at the text.* The passage gives intervals ("μετὰ τρία ἔτη", "διὰ δεκατεσσάρων ἐτῶν") within a career, and no year. Its absolute window comes from attaching that career to the founders' generation. Its one external point, Aretas (2 Cor 11:32), bounds the career, not a letter (A3; #1839, "That bounds the career, not the letters."). At full strength, then, the "I" puts the letters within the founders' generation. It does not put them before Revelation.
  3. *Where it touches Revelation: the same passage.* The sentence before the persecution reads "οὐδὲ γὰρ ἐγὼ παρὰ ἀνθρώπου παρέλαβον αὐτό οὔτε ἐδιδάχθην, ἀλλὰ δι’ ἀποκαλύψεως Ἰησοῦ Χριστοῦ" (Gal 1:12). The programme reads these as the title of Revelation (1:1) in the case the preposition requires (#1823). The citation rests on the convention of naming books by their first words, not on any figure in the book (#1837). The two readings, granted the "I" in full:
     - On the experience reading (R16's received side), the "I" dates Paul's letters to the founders' generation. Revelation's date is then taken from elsewhere (B1).
     - On the citation reading, the same autobiographical "I" says that it received its gospel through the book. Revelation then stands before Paul's gospel, inside the founders' generation.
     - So the autobiographical "I" supports Paul before Revelation only together with the experience reading of 1:12. The order is decided at 1:12, in the passage the conventional argument rests on, and not by whether the "I" is autobiography. A12 and R16 are one decision, as #1839 §9.2 says of the loci: "Together they are one decision, repeated at both ends of the relation".
  4. *Same measure.* Revelation's frame has its own first person, embodied and placed: "Ἐγὼ Ἰωάνης, ὁ ἀδελφὸς ὑμῶν καὶ συνκοινωνὸς ἐν τῇ θλίψει … ἐγενόμην ἐν τῇ νήσῳ τῇ καλουμένῃ Πάτμῳ" (Rev 1:9). The received account takes Paul's "I" as dating his letters to his lifetime. For Revelation's "I" it supplies the date from Irenaeus' ruler (B1, B4). Applied evenly, a first person dates a text to its narrator's lifetime, and the received account itself puts John's lifetime in the first century. The "I" separates the two corpora by nothing.
  5. *The heteronymic reading, and what it asks.* #1217 §11 answers that the "I" of a heteronym "IS a first-person voice with biographical details" (l. 259). Lee's working readings place it: Paul "speaks as the communities he addresses" (2026-12-09); Acts "does to the epistles and gospels what the gospels do to revelation" (2026-12-10). #1217 states the difficulty plainly: the letters were received "as genuine autobiography by communities that staked their lives on them" (l. 263). This reading asks the reader to accept a framework first, as #1217 says (l. 265). The relative order does not need it: point 3 decides the order with the "I" granted in full.
- Status: **BOUNDED.** Engaged at full strength in v0.14. The "I", granted as autobiography, dates the letters to the founders' generation and orders nothing against Revelation. The order is decided at Gal 1:12, one decision with R16. The heteronymic reading is not needed for the order. The monograph's section (#1217 §11) is its own.

---

## B. Revelation's external date (the book in the 90s)

**B1. Irenaeus, *Adv. haer.* 5.30.3.**
- Witness: Eusebius HE 5.8.6; 3.18.3 (EA-CORPORA-34/01), "οὐδὲ γὰρ πρὸ πολλοῦ χρόνου ἑωράθη … πρὸς τῷ τέλει τῆς Δομετιανοῦ ἀρχῆς".
- Object: Revelation's composition, through the time of the vision.
- Cited for: the vision was seen at the end of Domitian's reign, about 95.
- On its own: the subject of ἑωράθη is open between the vision and the seer.
- Programme: #1820 *He Was Seen*; #1766 §11.1.
- Pass (v0.5): argued: #1217 l. 148, 161; #1735 l. 200; #1741 l. 406; #1747 l. 123; #1755 l. 599, 807, 817, 886…; #1757 l. 897; #1820 l. 58, 60, 94, 119…; #1821 l. 143; #1827 l. 144; #1838 l. 454; #1851 l. 194, 302 · bounded: #202 l. 13, 33; #1025 l. 377, 397; #1217 l. 217, 614; #1414 l. 70; #1735 l. 192; #1755 l. 531, 791, 849, 893…; #1757 l. 458, 890; #1759 l. 79; #1810 l. 563; #1820 l. 62, 121, 167, 170…; #1839 l. 551; #1858 l. 140 (`counts/pass/BY-ROW.md`).

- Status: **TREATED.** The ChatGPT run misquoted the word as ἐθεάθη (capture S6).

**B2. Clement of Alexandria, *Quis dives* 42.**
- Witness: Eusebius HE 3.23.6, "τοῦ τυράννου τελευτήσαντος ἀπὸ τῆς Πάτμου τῆς νήσου μετῆλθεν ἐπὶ τὴν Ἔφεσον".
- Object: the end of the exile.
- Cited for: the tyrant is Domitian.
- On its own: the tyrant is unnamed.
- Programme: quoted in #1820's dossier; the identification is not argued.
- Pass (v0.5): bounded: #1741 l. 408 (`counts/pass/BY-ROW.md`).

- Status: **BOUNDED** (#1741 l. 408: Charles concedes that Clement and Origen do not name Domitian; the identification is filled "by presumption"). v0.4 had SEATED.
**B3. Origen, *Commentary on Matthew* 16.6.**
- Witness: John condemned to Patmos by "the king of the Romans", as tradition teaches. Not seated.
- Object: the exile.
- Cited for: a third ante-Nicene witness to the exile.
- On its own: the emperor is unnamed; Origen notes that John does not name him either.
- Pass (v0.5): bounded: #1741 l. 408 (`counts/pass/BY-ROW.md`).

- Status: **BOUNDED** (#1741 l. 408, the same concession); the text itself still to seat.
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
- Where the hedge stands (v0.9, from a review checked at the seat, l. 7622–7624): "uidetur" governs "apocalypsim conscripsisse", the writing there. The condemnation, "in metallo damnatus a Caesare Domitiano", is stated without hedge. The hedge and the *Partha* reading bear on where and whether the book was written on the island. They do not show where the Domitian notice came from.
- The notice taken apart (v0.9). Each element against its earlier extant witnesses at seat:
  - *the island:* Rev 1:9 itself, "ἐν τῇ νήσῳ τῇ καλουμένῃ Πάτμῳ διὰ τὸν λόγον τοῦ Θεοῦ". No penalty, no ruler. Victorinus' own manuscript reads *Partha*.
  - *an exile by a ruler, and release at his death:* Clement of Alexandria, *Quis dives* 42, in Eusebius HE 3.23.6 (Lake seat l. 1159): "τοῦ τυράννου τελευτήσαντος ἀπὸ τῆς Πάτμου τῆς νήσου μετῆλθεν". The ruler is unnamed. Victorinus has the same release: "interfecto Domitiano omnia iudicia eius soluta sunt" (l. 7625–7626).
  - *the penalty:* Tertullian, *De praescriptione* 36: "in insulam relegatur" (seat l. 4265–4266), after Rome and the oil. That is relegation, with no ruler and no island named. Victorinus has "in metallo damnatus", condemnation to the mines, a different and heavier penalty.
  - *the ruler:* Irenaeus names Domitian for the seeing, "πρὸς τῷ τέλει τῆς Δομετιανοῦ ἀρχῆς" (HE 5.8.6; Harvey l. 34627). He gives no exile and no island.
- So Victorinus is the first extant witness to join Irenaeus' ruler to Clement's unnamed tyrant and island, and the first to give the mines. Each element but the penalty has an earlier extant source, and the join is his. That it is a join of these sources is one admissible history. An independent tradition is another. The reading shows where the join first stands, not where it came from.
- Eusebius' authorities for the exile (v0.10), at the Lake seat:
  - the exile itself: "κατέχει λόγος" (HE 3.18.1, l. 1110);
  - the date: Irenaeus, quoted at 3.18.3;
  - the return from the island: "ὁ τῶν παρ’ ἡμῖν ἀρχαίων παραδίδωσι λόγος" (3.20.9, l. 1139).

  He names no earlier authority for the Domitianic exile than Irenaeus' sentence, which gives the seeing and not the exile.
- Origen, *Commentary on Matthew* 16.6, on Matt 20:22–23 (seated 18 December as `origen-migne-pg13`, Migne PG 13 col. 1385, pg13.ocr.txt l. 100020–100030; read in v0.11, OCR normalized):
  - "ὁ δὲ Ῥωμαίων βασιλεύς, ὡς ἡ παράδοσις διδάσκει, κατεδίκασε τὸν Ἰωάννην μαρτυροῦντα διὰ τὸν τῆς ἀληθείας λόγον εἰς Πάτμον τὴν νῆσον". The king is unnamed, and the condemnation is "as tradition teaches".
  - "Διδάσκει δὲ τὰ περὶ τοῦ μαρτυρίου ἑαυτοῦ Ἰωάννης, μὴ λέγων τίς αὐτὸν κατεδίκασε". Origen observes that John does not say who condemned him, and quotes Rev 1:9.
  - "καὶ ἔοικε τὴν Ἀποκάλυψιν ἐν τῇ νήσῳ τεθεωρηκέναι". He *seems* to have seen the Apocalypse on the island. Victorinus' "uidetur … conscripsisse" carries the same hedge, moved from the seeing to the writing.
  - Migne's facing Latin renders the penalty "in Patmon insulam relegavit" (l. 100058): relegation, as in Tertullian.
  - The editor's note (61) (l. 100103 and following) sets out the emperor as the witnesses give it: Domitian (Irenaeus, Eusebius, Jerome), Nero (Arethas), Claudius (Epiphanius, *Haer.* 51).
- What Origen settles for the row. About sixty years after Irenaeus, Origen has the condemnation to Patmos from tradition, with the king unnamed, and he says Revelation does not name him. Irenaeus' Domitian, given for the seeing, is not joined to the condemnation in Origen's sentence. That join was available to Origen and is not made. Victorinus' notice holds Origen's elements (a Roman ruler, condemnation to Patmos, the hedge on the island). It adds Irenaeus' ruler, Clement's release at the ruler's death, and its own penalty (the mines). Among the extant witnesses, the name of the condemner first stands in Victorinus.
- Steps outside: Victorinus' source for "a Caesare Domitiano" is not given. Whether it is Irenaeus' tradition, an independent one, or the count of 17.10 read back into 10.11 is the question at the joint.
- Programme: #1838 reads Victorinus on the seven churches (Paul following John's number). The dating loci are not argued in a deposit.
- Same measure: the conventional reading counts Victorinus as a witness to the date. At seat he hedges the writing ("uidetur"), the manuscript of his own edition names another island, and his count of kings presupposes the date it is cited to confirm. Jerome's recension removes the hedge. C3's ancient Domitianic count is this one.
- #1838 l. 511 names Victorinus' Domitianic setting as a limit on using his seven-church testimony for Revelation First. The notice itself is not argued in a deposit.
- Pass (v0.5): bounded: #1838 l. 511 (`counts/pass/BY-ROW.md`).

- Status: **BOUNDED.** Read at seat in v0.4 and v0.9–v0.11. The writing is hedged, after Origen's hedge on the seeing; the condemnation is not. The notice is the first extant join of a named ruler to the condemnation, assembled from elements each attested earlier (Origen's unnamed king and island, Clement's release, Irenaeus' Domitian for the seeing), with the penalty its own. The count of 17.10 posits the date. Whether Victorinus also had a tradition of his own cannot be tested on the extant witnesses. Nothing further is owed at the row. Not argued in a deposit.

**B5. Eusebius, HE 3.17–20, 3.23.**
- Witness: seated (EA-CORPORA-34/01).
- Object: the exile and return.
- Cited for: the persecution under Domitian, John's exile, his return under Nerva.
- On its own: Eusebius' narrative, on Irenaeus, Hegesippus, Clement and Bruttius. He files Irenaeus' sentence twice.
- Programme: #1766 §11.1.5; #1820.
- Pass (v0.5): argued: #1820 l. 302; #1851 l. 194; #1858 l. 150 · bounded: #1820 l. 304; #1856 l. 338 (`counts/pass/BY-ROW.md`).

- Status: **TREATED.**

**B6. Jerome, *De viris illustribus* 9.**
- Witness: the exile in the fourteenth year of Domitian. Not seated (`jerome-commentarii-migne-pl26` holds the commentaries).
- Object: the exile.
- Cited for: a precise year.
- On its own: a date derived from the Eusebian tradition.
- Pass (v0.5): argued: #1851 l. 212 (`counts/pass/BY-ROW.md`).

- Status: **TREATED** (#1851 l. 212: Jerome and Eusebius are admitted as late witnesses for the date while the Muratorian Fragment is set aside as late). v0.4 had PRINCIPLE.
**B7. Tertullian, *De praescriptione* 36.**
- Witness: seat 46/25 (OCR l. 4266). At Rome John is plunged in oil unharmed, then "in insulam relegatur".
- Object: the exile.
- Cited for: the exile tradition.
- On its own: no emperor. Jerome later sets the oil under Nero (*Adv. Jov.* 1.26; not seated).
- Programme: seated for the second custody (#1826; #1827 n. 28), not argued for the date.
- Pass (v0.5): no deposit read in the pass treats or names it (`counts/pass/BY-ROW.md`).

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
  - The church's own witnesses name Domitian a persecutor.
  - The extent of a general persecution has been doubted in modern study (Thompson 1990 is the usual citation; to verify).
- Programme:
  - 1 Clem 1.1 is treated in #1858, through Lightfoot's note to 1.1 (that the language "accurately describes the persecution … under Domitian").
  - Dio 67.14 and Suetonius 15.1 are narrated in #1827.
  - Pliny 10.96 is seated in #1826 (46/12); Melito, Tertullian *Apol.* 5 and Hegesippus are seated.
  - None is argued as a date for Revelation.
- Hypothesis (§0): the event ends a custody. It does not date the book's composition.
- Pass (v0.5): argued: #1856 l. 302; #1858 l. 151 · bounded: #1217 l. 173; #1759 l. 79; #1856 l. 302; #1858 l. 110 (`counts/pass/BY-ROW.md`).

- Status: **TREATED**: #1858 l. 110, 151 (1 Clem 1.1 names no emperor and is read as Domitianic through a frame whose witnesses include Revelation); #1856 l. 302 (Pliny, Tacitus, Dio 67.14, Tertullian read from the seats: local persecution granted, a persecuted underground as the book's setting not shown); #1759 l. 79 (the persecution rests on the date, the date on a reading of Irenaeus). v0.4 had TREATED in part and SEATED for the rest.
**B9. *Dominus et deus* and the imperial cult in Asia.**
- Witness: Suetonius, *Domitian* 13.2, "dominus et deus noster hoc fieri iubet" (suetonius-domitian.txt l. 96); the temple of the Sebastoi at Ephesus (inscriptions; not seated).
- Object: Revelation's composition.
- Cited for: Rev 13's beast-worship and 4:11's ὁ κύριος καὶ ὁ θεὸς ἡμῶν answer Domitian's style and the Ephesian cult of the late 80s.
- On its own: Domitian's style of address; the cult of the emperors in Asia, which began under Augustus.
- Same measure: the cult in Asia is older than Domitian (the temple of Roma and Augustus at Pergamon, 29 BCE).
- Pass (v0.5): no deposit read in the pass treats or names it (`counts/pass/BY-ROW.md`).

- Read at the seats (v0.13):
  - *Suetonius, Domitian 13.2* (l. 96): a letter dictated in the procurators' name opened "dominus et deus noster hoc fieri iubet", and the style was then required in speech and writing. Suetonius gives no year.
  - *Rev 4:11:* "Ἄξιος εἶ, ὁ Κύριος καὶ ὁ Θεὸς ἡμῶν". The pairing of the two titles stands in the Psalter, "ὁ θεός μου καὶ ὁ κύριός μου" (Ps 34:23 LXX, lxx-swete). "Κύριος ὁ θεὸς ἡμῶν" stands on 24 lines of the Septuagint seat (counted 18 December).
- What the row returns: a parallel in two titles, one in Latin court style with no year, one in the Greek of the Psalter. The cult in Asia is older than Domitian, as the row's same-measure line says.

- Status: **BOUNDED.** Read at the seats in v0.13. Revelation's address has a Septuagint source of its own. Domitian's style has no year in Suetonius. Nothing further is owed at the row (the Ephesian temple inscriptions are not seated).

**B10. Rev 6:6 and the vine edict.**
- Witness: Suetonius, *Domitian* 7.2, "edixit, ne quis in Italia nouellaret" (l. 45), and 14.2, its revocation.
- Object: Revelation's composition.
- Cited for: "τὸ ἔλαιον καὶ τὸν οἶνον μὴ ἀδικήσῃς" alludes to the edict of about 92.
- On its own: an edict on vines in Italy.
- Programme: not argued (one mention, #563).
- Pass (v0.5): no deposit read in the pass treats or names it (`counts/pass/BY-ROW.md`).

- Read at the seats (v0.13):
  - *Suetonius, Domitian 7.2* (l. 45): "ad summam quondam ubertatem uini, frumenti uero inopiam existimans nimio uinearum studio neglegi arua, edixit, ne quis in Italia nouellaret utque in prouinciis uineta succiderentur … nec exequi rem perseuerauit". 14.2: he remitted the edict, "compelled", it is believed, by verses posted against him.
  - *Rev 6:6:* "Χοῖνιξ σίτου δηναρίου, καὶ τρεῖς χοίνικες κριθῶν δηναρίου· καὶ τὸ ἔλαιον καὶ τὸν οἶνον μὴ ἀδικήσῃς".
  - *Same measure:* grain, wine and oil are a scriptural triad of the land's yield and of its failure: Deut 7:13; Joel 1:10, "τεταλαιπώρηκεν σῖτος, ἐξηράνθη οἶνος, ὠλιγώθη ἔλαιον" (lxx-swete).
- What the row returns: a real match in kind, grain dear while wine is not to be harmed. This is the closest of the internal Domitianic parallels read in this ledger. Its limits: the edict concerns vines and wine, not oil. Suetonius gives no year (about 92 is not his). Rev 6:6 holds a triad the prophets already split.

- Status: **BOUNDED.** Read at the seats in v0.13. The match is partial (wine without oil), the edict has no year in Suetonius, and the triad is scriptural. Nothing further is owed at the row.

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
- Pass (v0.5): mentioned only: #1217 l. 173; #1759 l. 127; #1836 l. 423; #1839 l. 348; #1842 l. 864; #1843 l. 236; #1844 l. 406; #1856 l. 266 (`counts/pass/BY-ROW.md`).

- Read at the seats (v0.9):
  - *4 Ezra 3.1* (esra-apokalypse-violet-1910, l. 3868–3871): "Anno tricesimo ruinae civitatis eram in Babilone ego Salathiel qui et Ezras". The frame is the first exile: Salathiel in Babylon thirty years after the first ruin. Babylon is the frame's own city.
  - *4 Ezra 12.11* (Violet, Latin column l. 44441–44448): "Aquilam quam vidisti ascendentem de mari, hoc est regnum quartum, quod visum est in visu Danielo fratri tuo". The book's own name for the ruling empire is the eagle, Daniel's fourth kingdom. Its present oppressor is named as the eagle, not as Babylon. Reading 3.1's Babylon as Rome rests on the frame mirroring the present (thirty years after the first ruin, as about 100 CE is thirty years after 70). The eagle's heads and wings, from which the book's date is read, are read in v0.12:
    - 12.14–15 (Latin column l. 44834–44840): "in eo XII reges, unus post alium. At secundus e regibus amplius tempus tenebit quam XII".
    - 12.22–23 (l. 45374–45382): "Et quod vidisti in ea tria capita tacentia et quiescentia, hoc illud verbum est: In fine eius suscitabit Altissimus tres reges".
    - The book names no emperor. Its date is read by a count of kings: twelve in sequence, the second reigning longest, three heads at the end. Read as the line from Julius or Augustus to the Flavians, that gives Domitian's reign.
    - *Same measure:* this is the operation the received reading applies to Rev 17:10 (C3) and Victorinus applies at 17.10 (B4). Here it is more constrained, because the second king's long reign is a fixed point.
  - *Sibylline Oracles 5* (oracula-sibyllina-geffcken-1902, l. 9081–9101; OCR ϑ and χ given as θ and κ): the matricide "φεύξεται ἐκ Βαβυλῶνος" (5.143). The same figure "ναὸν θεότευκτον ἕλεν" (5.150), and a star burns the sea "αὐτήν τε Βαβυλῶνα" (5.159). Here Babylon is Rome, the city of the Nero figure, and the temple's destroyer is that figure. This is the clearest seated case of the received argument's joint. Its date is the book's, from its own references.
  - *2 Baruch* (Kmosko, patrologia-syriaca-i-2-1907; Latin translation of the Syriac):
    - 11.1 (l. 84099–84108): "Dico autem hoc ego, Baruch, contra te Babylon: Si fuisses tu prospera et Sion habitaret in gloria sua". OCR "Babvlon".
    - 67.7 (l. 90156–90157): "surget rex Babylonis, qui destruxit nunc Sion".
    - Baruch is Jeremiah's scribe, in the first destruction. Babylon is the frame's city, as in 4 Ezra. Its reading as Rome is the same mirror.
  - *Revelation:* Babylon's charges are the blood of the saints and witnesses (17:6) and of prophets and saints (18:24), fornication and trade. "ναός" does not occur in chapters 17–18 (gnt-nestle1904, Rev.txt). The city sits on seven hills (17:9). In 11:1–2 the seer is told to measure "τὸν ναὸν τοῦ Θεοῦ", the court given to the nations (#1735 cites the verse).
- What the row returns (v0.10): the post-70 uses are real, but they are of two kinds.
  - *Babylon as Rome outside a first-destruction frame:* only Sibylline Oracles 5 among the seated texts. There the Nero figure flees "ἐκ Βαβυλῶνος" and takes the temple. 1 Peter 5:13 is the other case, and it is dated by this argument.
  - *Babylon as the frame's own city:* 4 Ezra 3.1, 2 Baruch 11.1 and 67.7, where the city is Rome by the mirror reading. 4 Ezra names its empire as the eagle instead (12.11).

  Two steps stay outside:
  - *"First":* that the earliest extant post-70 use is the first use. That is an argument from silence over a small surviving corpus.
  - *"Motive":* that the name was given because of the temple. Revelation's Babylon carries no temple charge at its own loci, while its 11:1–2 measures a temple.
- Same measure, both ways: on the received order, 4 Ezra, 2 Baruch, the Sibyllines and 1 Peter share a post-70 code, and Revelation follows it. On Revelation First, Revelation's Babylon is the code they take up. #1834's criterion applies: the shared name does not decide which way it ran.
- Status: **BOUNDED.** Read at the seats in v0.9, v0.10 and v0.12: 4 Ezra 3.1, 12.11, 12.14–15 and 12.22–23; 2 Baruch 11.1 and 67.7; Sib. Or. 5.143–159; Rev 17–18 and 11:1–2. The post-70 date of 4 Ezra rests on a constrained count of kings, and its Babylon is the frame's city. Nothing further is owed at the row. Not argued in a deposit.

**C2. Nero redivivus.**
- Witness:
  - Rev 13:3, 12, 14; 17:8, 11;
  - Tacitus, *Hist.* 2.8, "Achaia atque Asia falso exterritae velut Nero adventaret" (`tacitus`, historiae.txt l. 202);
  - Suetonius, *Nero* 57 (suetonius-nero.txt l. 328, 330);
  - *Sibylline Oracles* 4.119–124, 137–139; 5.137–154 (Geffcken).
- Object: Revelation's composition.
- Cited for: the wounded head healed, and the beast that was and is not, presuppose Nero's death in 68 and the growth of the return legend through the false Neros of 69, about 80 and 88. So the book is after 68, and on the developed form of the legend, late.
- On its own: Revelation's figure of a head wounded to death and healed; a rumour in Asia in 69.
- Steps outside: the identification of the beast with Nero; a development of the legend read into the text.
- Programme: Bousset 1906 seated (#1828); not argued.
- Same measure: C2 and C4 are two clues to one identification. They cumulate for the identification, and each has to be weighed for what it contributes. The date follows from the identification and from the legend's development, which is the second step.
- Pass (v0.5): bounded: #1735 l. 202 (`counts/pass/BY-ROW.md`).

- Read at the seats (v1.1, at Lee's question of 21:28: "are there any actual external sources for the legend of nero returning or is that circular bullshit itself made up to support a late revelation dating"):
  1. *The legend is real, and external, from the year of his death.*
     - Suetonius, *Nero* 57.1 (l. 328): after his death some set out his edicts "quasi uiuentis et breui magno inimicorum malo reuersuri", as though he were alive and would soon return, to his enemies' great harm.
     - 57.2 (l. 330): "post uiginti annos … qui se Neronem esse iactaret", a pretender among the Parthians.
     - Tacitus, *Hist.* 2.8 (historiae.txt l. 202), in 69: "Achaia atque Asia falso exterritae velut Nero adventaret, vario super exitu eius rumore eoque pluribus vivere eum fingentibus credentibusque". *Hist.* 1.2 (l. 6): "mota prope etiam Parthorum arma falsi Neronis ludibrio".
     - None of this is made up. It is Roman, and it begins at once.
  2. *In every external witness read at its seat, the returning Nero is alive.* The Roman witnesses believe him "uiuentis", and those who feigned or believed did so "vivere eum".
     - The Sibyl has him flee: "καὶ τότ’ ἀπ’ Ἰταλίης βασιλεὺς μέγας οἷά τε δράστης φεύξετ’ ἄφαντος ἄπυστος ὑπὲρ πόρον Εὐφρήταο, ὁππότε δὴ μητρῷον ἄγος στυγεροῖο φόνοιο" (*Sib. Or.* 4.119–121, geffcken l. 8329–8331, OCR ϑ given as θ).
     - Lactantius, *De mortibus persecutorum* 2.8 (lactantius-mortibus.txt): "unde illum quidam deliri credunt esse translatum ac uiuum reseruatum, Sibylla dicente matricidam profugum a finibus terrae esse uenturum". He was carried off and kept alive; Lactantius calls those who believe it mad and adds "quod nefas est credere".
     - The Ascension of Isaiah 4.2 (Charles 1900, l. 4132–4178, from the Ethiopic): "Beliar … will descend from his firmament in the likeness of a man, a lawless king, the slayer of his mother". That is a demon in Nero's likeness, not Nero raised.
  3. *Nero dead and raised, the form the late date needs, is not in any of them.* The received argument reads Revelation by "the developed form of the legend", a Nero returning from death. In the witnesses read here that form stands only in Revelation as the argument reads it. Rev 13:3 has a head "ὡς ἐσφαγμένην εἰς θάνατον" whose death-stroke "ἐθεραπεύθη"; 17:8 has the beast that "ἦν καὶ οὐκ ἔστιν, καὶ μέλλει ἀναβαίνειν ἐκ τῆς ἀβύσσου". The late date takes Revelation as the witness to the developed form, and then dates Revelation by that form. That is circular. The first extant Nero dead and raised is an exegesis of Revelation. Victorinus at 13:3, in his own edition (`victorinus-pettau-csel-49`, l. 8816–8819): "Unum autem de capitibus occisum in mortem et plaga mortis eius curata est: Neronem dicit. constat enim … ipsum sibi gulam succidisse. hunc ergo deus suscitatum mittere". Jerome's recension keeps it, "hunc ergo suscitatum deus mittere" (l. 8856–8860). Nero cut his own throat, and *therefore* ("ergo") God will send him raised. The raised Nero comes from the verse. Augustine's report (*De civitate Dei* 20.19) is not seated and is not read here.
  - *Who has asked this* (searched 18 December; nothing read beyond the publicly available pages):
    - Malik, *The Nero-Antichrist* (Cambridge 2020), argues that the Nero-Antichrist identification is a product of late antiquity. On that reading, Revelation's commentators, Victorinus first, read Nero back into the book.
    - Bauckham, *The Climax of Prophecy* (1993), ch. 11, holds the legend real and John its user. The beast's death and return are then John's parody of the Lamb, which grants that the dead-and-raised element is the book's own composition.
    - van Henten, "Nero Redivivus Demolished: The Coherence of the Nero Traditions in the Sibylline Oracles", *JSP* 21 (2000) 3–17, and Klauck, "Do They Never Come Back? Nero Redivivus and the Apocalypse of John", *CBQ* 63 (2001): not read (paywalled). The argument of each is not reported here.
    - Not found in the search: the consequence for the date, that a form first attested as Revelation's own, or as an exegesis of it, cannot date Revelation.
  4. *Same measure: Revelation's own source for the figure.* The head "ὡς ἐσφαγμένην" answers the Lamb "ἑστηκὸς ὡς ἐσφαγμένον" (5:6). The beast that "ἦν καὶ οὐκ ἔστιν, καὶ μέλλει" (17:8, 11) answers "ὁ ὢν καὶ ὁ ἦν καὶ ὁ ἐρχόμενος" (1:4, 1:8; at 4:8 "ὁ ἦν καὶ ὁ ὢν καὶ ὁ ἐρχόμενος"). The beast is drawn as the counterfeit of the Lamb and of the one who is coming. The book supplies the death-and-return figure from its own titles, with no legend needed.
- What the row returns, corrected in v1.1:
  - *The legend:* real, Roman, from 68–69, and of a living Nero.
  - *The identification of the beast with Nero:* a reading, which C4 bears on.
  - *The late date:* granting the identification, the legend dates the book after 68 and no later. The step to "late" needs the dead-and-raised form, which the external witnesses read here do not attest. It is supplied by Revelation read as that form. In v0.1–v1.0 this row let "the growth of the return legend through the false Neros of 69, about 80 and 88" stand unread inside the received reading.
- Status: **BOUNDED** (#1735 l. 202: the Nero identification, the returning beast included, does not date the text to Nero's lifetime). Read at the seats in v1.1: the legend's external witnesses give a living Nero from 68–69, and the developed form the late date needs is read out of Revelation itself. Augustine, *De civitate Dei* 20.19.3, seated 18 December (`augustine-civitate-dei-dombart-ii`): the raised Nero is a reading of 2 Thess 2:7 there ("Unde nonnulli ipsum resurrecturum"). The full account is in the philological note *If Nero Came Back As a Zombie...* (Lee Sharks), deposited as #1860 (https://www.alexanarch.org/s/records/1860/; https://www.revelationfirst.com/if-nero-came-back-as-a-zombie/).
**C3. Rev 17:10, the seven kings.**
- Object: Revelation's composition.
- Programme: #1735 ("permissive rather than coercive"); #1839 §9 (the count runs from Nero to Vespasian depending on the first king; Domitianic counts exist).
- The oldest Domitianic count at seat is Victorinus' (B4). It begins at Galba and posits the date before counting.
- Pass (v0.5): argued: #1217 l. 155 · bounded: #1735 l. 202; #1755 l. 892; #1839 l. 549 (`counts/pass/BY-ROW.md`).

- Status: **TREATED.**

**C4. Rev 13:18, 666.**
- Object: Revelation's composition.
- Programme: #1735; #1755; #1217.
- Same measure: see C2.
- Pass (v0.5): argued: #1217 l. 156; #1735 l. 204; #1839 l. 549 · bounded: #1755 l. 892; #1829 l. 606 (`counts/pass/BY-ROW.md`).

- Status: **TREATED.**

**C5. Rev 11:1–2, the temple measured.**
- Object: Revelation's composition.
- Programme: #1735; #1217.
- Pass (v0.5): argued: #1217 l. 154 · bounded: #1735 l. 202; #1755 l. 848 (`counts/pass/BY-ROW.md`).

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
- Pass (v0.5): argued: #1798 l. 153 (`counts/pass/BY-ROW.md`).

- The rest, read at the seats (v0.13):
  - *Laodicea:* Tacitus, *Ann.* 14.27, under the year 60: "Laodicea tremore terrae prolapsa nullo a nobis remedio propriis opibus revaluit" (annales.txt l. 1174). Rev 3:17: "Πλούσιός εἰμι καὶ πεπλούτηκα καὶ οὐδὲν χρείαν ἔχω". Tacitus records the recovery, without help, in the same year's notice. The boast fits the 60s as well as any later decade, and its "οὐδὲν χρείαν ἔχω" answers "nullo a nobis remedio".
  - *Ephesus and Sardis:* "τὴν ἀγάπην σου τὴν πρώτην ἀφῆκες" (2:4); a name of living, and dead (3:1). These are moral states with no time in them. *Same measure:* Paul marks a church's change as fast, "οὕτως ταχέως μετατίθεσθε" (Gal 1:6).
  - *The Nicolaitans:* Irenaeus, *Adv. haer.* 1.26.3 (harvey-i l. 33708–33718), gives them Nicolaus of Acts 6:5 for teacher. He says they are shown "plenissime … per Johannis Apocalypsin", and he quotes Rev 2:6. What is known of the party comes from Revelation.

- Status: **TREATED** for Antipas (#1798 l. 153). **BOUNDED** for the rest, read at the seats in v0.13: Laodicea's boast fits Tacitus' year 60; the moral states carry no time; the Nicolaitans are known from Revelation itself.
**C6a. Polycarp, *Philippians* 11.3 (split from C6 in v0.2).**
- Witness, read at the repaired seat (`polycarp-and-martyrium`, polycarp-philippians.txt, ch. 11 §3; §3 below):

  > "ego autem nihil tale sensi in vobis vel audivi, in quibus laboravit beatus paulus, qui estis in principio epistulae eius. de vobis etenim gloriatur in omnibus ecclesiis, quae dominum solac [solae] tunc cognoverant; nos autem nondum cognoveramus."

  Latin only. Lightfoot–Harmer (1891) and Funk (1901) give the same text, cased. Their margins (as OCR'd) refer "in principio epistulae eius" to 2 Cor 3:2 and the boast to 2 Thess 1:4.
- Object: the existence of a community at Smyrna relative to the time of a Pauline letter; through Rev 2:8–11, Revelation's composition.
- Cited for: when Paul wrote, the Smyrnaeans "had not yet known the Lord". So Smyrna's church postdates Paul's letters, and Revelation's letter to Smyrna is later than Paul. This is the strongest single item in group C.
- Earlier chain (v0.2–v0.7), kept as written; its bullet on Acts is withdrawn below:
  - The chain, link by link; each link needs its own warrant:
    1. *What "tunc" dates.* The time of Paul's boasting of the Philippians "in omnibus ecclesiis". The nearest written boast is 2 Thess 1:4, "ἐν ὑμῖν ἐνκαυχᾶσθαι ἐν ταῖς ἐκκλησίαις τοῦ Θεοῦ" (2Thess.txt), and it is addressed to the Thessalonians, not the Philippians. 2 Cor 8:1–2 boasts of the churches of Macedonia. Phil 1:5 has "ἀπὸ τῆς πρώτης ἡμέρας". Which letter Polycarp means is the first warrant owed, and the authorship of 2 Thessalonians bears on it (A7's condition).
    2. *Who "nos" is.* The letter is from Polycarp "and the presbyters with him". "Nos" can be the church of Smyrna, the writers' generation, or Polycarp himself.
    3. *What "dominum cognoverant" dates.* The churches "which alone then knew the Lord" are Paul's. Whether knowing the Lord dates the founding of an assembly or a conversion of the writers is not given.
    4. *Whether Revelation's Smyrna is a community in that sense.* Rev 2:9 addresses an assembly with pressure and poverty, slandered by "those who say they are Jews and are not".
  - Same measure, both ways:
    - *Against the conventional chronology:* Acts 19:10 makes "all who lived in Asia" hear the word in Paul's two years at Ephesus (Acts.txt). If "nos" is the church of Smyrna, Polycarp and Acts cannot both stand as written.
    - *Against Revelation First, stated plainly:* if "nos" is the church of Smyrna and "tunc" is the time of a Pauline letter, a Smyrnaean assembly addressed before Paul's letters runs against Polycarp's sentence. Revelation First then has to read "nos" as the writers, "cognoverant" as other than an assembly's founding, or "tunc" as other than a letter. Each reading needs its warrant at the text.
    - The sentence bites in both directions, and it is the place the next pass begins.
  - Pass (v0.5): bounded: #1838 l. 738 (`counts/pass/BY-ROW.md`).
- The conventional reading, in full: Paul boasts of the Philippians in all the churches, which alone at that time knew the Lord; we at Smyrna did not yet know him. So there was no church at Smyrna when Paul boasted of Philippi. Revelation writes to an assembly at Smyrna that already has pressure, poverty and slanderers (2:9). So Revelation is later than Paul's letters. Charles takes it further: "most (if not all) of the Pauline Epistles were written before all the Seven Churches in Asia were founded" (C9).
- Read at the seat, link by link (v0.8). Sources:
  - the repaired seat, polycarp-philippians.txt l. 75;
  - Lightfoot, *Apostolic Fathers* II.3 (1889), apostolicfathep2v3clemuoft.ocr.txt;
  - Funk, *Patres Apostolici* (1901), patresapostolic00piongoog.ocr.txt.
  - Quotations from the two OCR files are given with OCR slips corrected: æ for "z" and "ee", θ for ϑ, and words joined across hyphens. Each was checked at its line (`counts/c6a-quotes-check.txt`).
  1. *The text is a translation.* Chapters 10–12 survive in Latin only. The Greek printed facing them is a retroversion: Zahn's, which Funk adopted with emendations, and Lightfoot's own, made independently (Lightfoot l. 23024–23030). The manuscripts split "Dominum"/"deum" (Lightfoot l. 25857; Funk's Greek has "θεὸν ἐπεγνώκεισαν", l. 26811) and "cognoveramus"/"noveramus" (l. 25858). At "in principio epistulae eius", Funk records "ecclesia H. (ecclesiae Regius)" (l. 26761), so one witness reads the Philippians as "in the beginning of the church". Nolte, Lightfoot and Hofmann make "epistulae" a nominative plural: "ye who in the beginning (of the Gospel) were his letters", from 2 Cor 3:2 and Phil 4:15. Lightfoot adds that "estis" is "probably a mistranslation" (l. 25764–25778). Funk rejects that reading and reviews Smith, Zahn, Nestle, Volkmar and Harnack (l. 26778–26852). He ends: "Equidem locum mutare non audeo" (l. 26852). The clause before the boast is unsettled. The boast itself is not.
  2. *What "tunc" dates.* Funk says it is hardly doubtful that Polycarp had 2 Thess 1:3–4 in mind ("ἐν ταῖς ἐκκλησίαις τοῦ θεοῦ"). It also seems to follow that he took the letters to the Thessalonians as letters to the Philippians too (Zahn). Funk allows that the praise may instead be Phil 1:9ff in that letter's words (l. 26838–26846). Lightfoot gives 2 Thess 1:4 (l. 25822 margin and note). Either way, "tunc" is the time of a Pauline letter, and Polycarp knows that time from the letter. The row's earlier way out for Revelation First, "tunc as other than a letter", fails at the text.
  3. *Who "nos" is.* The letter is from "Πολύκαρπος καὶ οἱ σὺν αὐτῷ πρεσβύτεροι" (seat l. 4). Polycarp says "Ὀγδοήκοντα καὶ ἓξ ἔτη δουλεύω αὐτῷ" (*Mart.* 9.3, martyrium-polycarpi.txt l. 56). That makes it unlikely that Polycarp, in his own person, had "not yet known" the Lord at the time of a Pauline letter. It does not fix the age of every presbyter writing with him, and it does not date the letter (corrected in v0.9 from a review). The collective reading, "i.e. 'we Smyrnæans.'" (Lightfoot l. 25879), is the strongest. The sentence does not make a personal or generational reading impossible. The earlier way out, "'nos' as the writers", is weakened at the text, not closed.
  4. *What "cognoverant" dates.* The clause has two parts. "quae solae tunc dominum cognoverant" says the churches of Paul's boast *alone* knew the Lord then. "nos autem nondum cognoveramus" follows as its corollary. "Solae" is a map of the world as the letters show it: only Paul's churches know the Lord. It leaves out every church the letters do not name. The Smyrnaean "nondum" is stated as what follows from that map. Whether Polycarp states it from his church's memory or infers it from Smyrna's absence from the letters, the sentence does not say. A bishop of Smyrna says it of his own church; that is its weight. The sentence derives it from "solae"; that is its bound.
  5. *The founding.* Polycarp gives none. Lightfoot supplies one: "Probably the conversion of Smyrna, as of Colossæ, was an indirect consequence of S. Paul's long sojourn at Ephesus; comp. Acts xix. 10, 26" (l. 25885–25897). The founding comes from Acts, and Lightfoot marks it probable.
  6. *The interval to Revelation.* Lightfoot joins the sentence to Revelation in one line: "A few years later however (Rev. ii. 8) there was an important Church there" (l. 25883). The commentator who reads the link for the field draws no long interval from it. Polycarp's sentence names nothing of Revelation.
- Correction to v0.2–v0.7. The bullet "If 'nos' is the church of Smyrna, Polycarp and Acts cannot both stand as written" holds only if "tunc" falls after Paul's two years at Ephesus. Take the boast as 2 Thess 1:4, as Funk and Lightfoot do. On the received chronology that letter comes before Acts 19, and Polycarp and Acts fit. Lightfoot's founding joins them in exactly that way (link 5). The bullet is withdrawn.
- What the witness returns:
  - *For Charles (C9):* less than he cites it for. He cites "most (if not all) of the Pauline Epistles" before "all the Seven Churches". The sentence gives one letter's time and one church, and no founding date.
  - *For the absolute late date:* nothing. Lightfoot reads "a few years later". *For the relative order:* a claim, conditional on the bridge below and on (a) and (b) (v0.9).
  - *Against Revelation First, stated plainly:* a relative claim, conditional. The church of Smyrna did not know the Lord at the time of a Pauline letter. Rev 2:8–11 writes to "τῆς ἐν Σμύρνῃ ἐκκλησίας". The inference has three steps: a Pauline letter precedes Smyrna's knowing; Revelation addresses Smyrna; so Revelation was composed after that knowing. The third step needs a bridge: that the address dates the composition by the prior existence of its addressee, in its present condition (v0.9, from a review). An earlier text can acquire a receiving community, and R3 argues that the book commissions and constitutes its receiving practice. Calling the address literary does not by itself date the book early, and calling Smyrna "the addressed church" does not by itself date it late. If the bridge holds and (a) and (b) fail, this is the first external item in the ledger, read at seat, whose words order Revelation after a Pauline letter.
  - The three ways out the v0.2 chain listed, each with its result at the text:
    - "'nos' as the writers": weakened, not closed (link 3).
    - "'tunc' as other than a letter": closed (link 2).
    - "'cognoverant' as other than an assembly's founding": not settled; it becomes (b) (link 4).
  - The bridge, read at the text (v0.10):
    - *The addressee.* Rev 2:8 writes "τῷ ἀγγέλῳ τῆς ἐν Σμύρνῃ ἐκκλησίας". Rev 1:20 says what that is: "οἱ ἑπτὰ ἀστέρες ἄγγελοι τῶν ἑπτὰ ἐκκλησιῶν εἰσίν, καὶ αἱ λυχνίαι αἱ ἑπτὰ ἑπτὰ ἐκκλησίαι εἰσίν" (gnt-nestle1904, Rev.txt l. 20). The book's own frame makes the addressee a star and the assembly a lampstand, in one verse. Lee's "either / or is the wrong approach" stands in the text: node and assembly are given together.
    - *The verbs.* The present condition is known ("Οἶδά σου τὴν θλῖψιν καὶ τὴν πτωχείαν … καὶ τὴν βλασφημίαν", 2:9). The trial is foretold ("ἃ μέλλεις πάσχειν … ἕξετε θλῖψιν ἡμερῶν δέκα", 2:10).
    - *What the bridge needs.* The conventional reading takes "οἶδα" as knowledge of a community already existing in that condition at the time of writing. On the reading that the work proceeds outward into history (Lee, 16:42; R3), the same present tense addresses the star's assembly as the work constitutes it. The text supports both. Neither is shown by the address alone.
    - *The test, run in v0.12:* does the Smyrna letter hold any particular that only an existing community's history would supply? Each particular, with its source:
      - the speaker, "ὁ πρῶτος καὶ ὁ ἔσχατος, ὃς ἐγένετο νεκρὸς καὶ ἔζησεν" (2:8): from the frame, "ἐγώ εἰμι ὁ πρῶτος καὶ ὁ ἔσχατος … ἐγενόμην νεκρὸς καὶ ἰδοὺ ζῶν εἰμι" (1:17–18);
      - "μὴ φοβοῦ" (2:10): from the frame, "Μὴ φοβοῦ" (1:17);
      - poverty, "ἀλλὰ πλούσιος εἶ" (2:9): the inverse of Laodicea, "Πλούσιός εἰμι … καὶ πτωχός" (3:17), a pair within the seven;
      - the slander of "τῶν λεγόντων Ἰουδαίους εἶναι ἑαυτούς, καὶ οὐκ εἰσίν" (2:9): the same charge at Philadelphia (3:9), the other letter without reproach (#1758 l. 475);
      - prison, "ἵνα πειρασθῆτε", "θλῖψιν ἡμερῶν δέκα" (2:10): Daniel 1:12, "Πείρασον δὴ τοὺς παῖδάς σου ἡμέρας δέκα", and 1:14 (lxx-swete, Theodotion). Swete's own note: "Δέκα is perhaps suggested by Dan. i. 14 ἐπείρασεν αὐτοὺς δέκα" (swete-apocalypse-1906, l. 18566–18567). He takes the number as "probably chosen because … it points to an approaching end";
      - "τὸν στέφανον τῆς ζωῆς" (2:10): the pair with James 1:12, which Swete quotes at the place (l. 18613 and following; #1735 §VII);
      - "τοῦ θανάτου τοῦ δευτέρου" (2:11): the book's own term, 20:6, 20:14.
    - *Result:* every particular of the letter has its source in the book's frame, its paired letters, or scripture. None requires a local history. Swete's introduction gathers Smyrna's civic record (l. 3634–3700: the Augusteum of A.D. 26, the games, its loyalty to Rome). His notes on 2:10 read the letter's words through Daniel and James, not through that record.
    - *Bounds:* the result shows the letter does not need an assembly already standing in that condition. It does not show there was none. The address does not supply the bridge, and the conventional reading supplies it by taking "οἶδα" as report. A church at Smyrna is attested in the early second century, by Ignatius' letter to it and by Polycarp's own.
  - The bridge stays open, with two ways out:
  - Two ways out remain, and each needs its warrant:
    - Lee's ruling, 18 December 16:42: "revelation's smyrna could be either or both. the argument here is generally that the literary performative prophetic work proceeded outward into history, so i read smyrna as more ofna planetary node but haran gawaita explicitly links the planetary nodes to specific communities, so i think either / or is the wrong approach". On that reading the address is a node of the work and may also name a community. The bridge above is then not granted by the address: a work proceeding outward into history can name a node before a community stands at it, or as one comes to stand there. At Smyrna in particular, #1758 records that "The Gawaita gives Moon and Jupiter no community" (l. 475), and Smyrna is the Moon station. The Gawaita's link from node to community, which the ruling cites, is given for other stations and is not given for this one.
    - (a) Revelation's assembly at Smyrna is not a church that "knew the Lord" in Polycarp's sense. The archive has the seven as stations of a planetary circuit (#1758 l. 478: "Its seven communities are the seven stations of the guards"). But it also calls Smyrna "the addressed church", where the Martyrdom's crown is "the promise-shape of Rev. 2.10 received at Smyrna itself" (#1735 l. 375). The programme has not stated what the assembly at Smyrna is, and it owes that account here.
    - (b) "Nondum" is Polycarp's corollary of a "solae" drawn from the letters, not his church's memory (link 4). If so, it is a reading of the Pauline corpus and reduces with the A group. The sentence's form allows this and does not show it.
- Status: **BOUNDED.** Read at the seat in v0.8 and corrected in v0.9–v0.12: links 1–6. "Tunc" is closed at the text. "Nos" as the writers is weakened. For Charles and for the absolute late date, the witness returns less than cited. For the relative order it returns a claim conditional on the bridge, on (a) and on (b). The bridge is tested in v0.12: Rev 1:20 gives star and assembly together, and every particular of the Smyrna letter has a source in the book, its paired letters or scripture. The address supplies no particular that needs its addressee's prior existence; the conventional reading supplies the bridge by taking "οἶδα" as report. (b), whether "nondum" is memory or corollary, cannot be tested on the extant witnesses (v0.13). Irenaeus has Polycarp "ὑπὸ ἀποστόλων κατασταθεὶς εἰς τὴν Ἀσίαν ἐν τῇ ἐν Σμύρνῃ ἐκκλησίᾳ ἐπίσκοπος" (Eusebius HE 4.14.3, Lake l. 1626), which places a church at Smyrna in the apostles' time and says nothing of its state at the time of Paul's letters. Nothing further is owed at the row.
**C9. Charles against the Muratorian order (new in v0.5).**
- Witness: Charles, ICC *Revelation* (1920), I p. xlviii, on the Muratorian line: "This statement cannot be accepted, since most (if not all) of the Pauline Epistles were written before all the Seven Churches in Asia were founded" (quoted at #1741 l. 452).
- Object: the seven churches' foundation relative to the letters, and through it the order of the corpora.
- Cited for: Paul's letters predate the founding of the seven churches, so the Fragment's "Paul following John" cannot stand.
- On its own: Charles's dates of the letters, and of the churches' founding, Smyrna by Polycarp 11.3 (C6a).
- Steps outside: the received dates of the letters (A1–A11), and the reference of Polycarp's "nondum".
- Programme: #1741 l. 307 and 452 (kernel K3: the answer moves the Fragment's claim from the corpus architecture to the persons' dates); #1755 l. 612; #1747 l. 131; #1838 l. 738 (presence, examination and negative judgment with stated grounds, the grounds testable).
- Pass (v0.5): argued in #1741, #1755, #1747, #1838 (`counts/pass/BY-ROW.md`).
- Status: **TREATED.** Its ground in C6a, read at seat in v0.8, returns one letter's time and one church: less than "most (if not all) of the Pauline Epistles" before "all the Seven Churches".

**C10. Bousset 1896: John in Asia after Paul (new in v0.5).**
- Witness: Bousset, *Die Offenbarung Johannis* (1896), on Rev 1:4, as read at #1838 l. 736. Völter's early date, argued from the definite article (only seven Asian churches), is set aside: Bousset "then discounts the early date because John's activity in Asia must be placed after Paul's" (#1838's words).
- Object: the order of the two missions in Asia, and through it Revelation's composition.
- Cited for: John's Asian activity follows Paul's, so an early Revelation is excluded.
- On its own: a sequence of persons, given as a premise.
- Programme: #1838 l. 736 ("the reason is visible, its independent warrant not established").
- Pass (v0.5): argued in #1838 (`counts/pass/BY-ROW.md`).
- Status: **TREATED.**

**C7. "The synagogue of Satan" (2:9; 3:9).**
- Object: Revelation's composition.
- Cited for: a separation of synagogue and church after 70.
- On its own: a polemic against "those who say they are Jews and are not".
- Programme: glossed (#1854; #1819 sets it beside 1QHᵃ X 24, "the congregation of Belial"), not argued as dating.
- Same measure: #1819's parallel puts the same kind of polemic inside a pre-70 Jewish sect.
- Pass (v0.5): mentioned only: #1217 l. 849; #1415 l. 33; #1758 l. 475; #1819 l. 442; #1836 l. 257; #1842 l. 268; #1843 l. 844; #1844 l. 441; #1851 l. 89; #1853 l. 266 (`counts/pass/BY-ROW.md`).

- Read at the seat (v0.13): 1QHᵃ X 24 (dss, nonbiblical.txt l. 1671): "והמה סוד שוא ועדת בליעל", they are a council of falsehood and a congregation of Belial. #1819 l. 442 sets it beside Rev 2:9. The polemic names opponents within Israel as a counterfeit congregation, in a sectarian text not dated by any post-70 separation.

- Status: **BOUNDED.** Read at the seat in v0.13. The kind of polemic stands in a pre-70 Jewish sectarian text, so the phrase does not require a synagogue–church separation. Nothing further is owed at the row.

**C8. "The twelve apostles of the Lamb" (21:14; 18:20).**
- Object: Revelation's composition.
- Cited for: the apostles looked back on as founders, so a late, post-apostolic writer.
- Programme: mentions (#1812, #1854); not argued.
- Pass (v0.5): bounded: #1812 l. 203 (`counts/pass/BY-ROW.md`).

- Status: **BOUNDED** (#1812 l. 203: Rev 21:14 with Eph 2:20 and Gal 2:9; presupposition "argues both ways"). v0.4 had OPEN.
---

## D. Literary relations read Paul → Revelation

The object of every row in this group is the direction of a relation between texts.

**D1. Revelation's epistolary frame** (1:4–5, χάρις ὑμῖν καὶ εἰρήνη; 22:21).
- Cited for: Revelation adopts Paul's letter form.
- Programme: #1823; #1839 §§5–7; #1844.
- Pass (v0.5): argued: #1217 l. 167, 205; #1735 l. 244; #1821 l. 201; #1823 l. 276, 326, 573; #1838 l. 379, 740; #1839 l. 302, 313, 417, 466; #1842 l. 950; #1843 l. 304; #1851 l. 192, 226, 228 · bounded: #1217 l. 217; #1755 l. 941; #1758 l. 508; #1812 l. 190; #1823 l. 197, 635, 643; #1839 l. 293 (`counts/pass/BY-ROW.md`).

- Status: **TREATED.**

**D2. The seven churches and the seven-church Pauline corpus.**
- Cited for: the Pauline seven precede John's.
- Programme: the Muratorian line, "apostolus paulus sequens prodecessoris sui" (`muratorian-fragment-tregelles`, OCR l. 1826), in #1741, #1735 and #1838; Frankfurter, in #1851.
- Pass (v0.5): argued: #1735 l. 244, 254, 260; #1741 l. 474; #1747 l. 131; #1755 l. 537, 825; #1757 l. 464, 470; #1812 l. 223; #1823 l. 310; #1838 l. 489, 491, 559; #1839 l. 320; #1851 l. 170, 174, 180 · bounded: #1416 l. 40; #1735 l. 276; #1755 l. 152, 516, 521, 523…; #1757 l. 1141, 1498; #1758 l. 508; #1810 l. 380, 1318; #1811 l. 160; #1836 l. 547; #1838 l. 1003; #1839 l. 486, 488; #1842 l. 272, 954; #1843 l. 308, 848; #1851 l. 182 (`counts/pass/BY-ROW.md`).

- Status: **TREATED.**

**D3. Laodicea: Rev 3:14 and Col 1:15–18; 4:16.**
- Programme: #1755 relations table (`letter:laodicea` → Colossians); #1839 (πρωτότοκος τῶν νεκρῶν, "Colossians the one letter that names Laodicea").
- Pass (v0.5): argued: #1416 l. 36; #1741 l. 416; #1755 l. 800; #1757 l. 1140; #1839 l. 381; #1842 l. 164, 176, 800; #1843 l. 184, 704, 722; #1851 l. 178 · bounded: #1735 l. 331; #1755 l. 1222; #1758 l. 508; #1839 l. 381; #1844 l. 441 (`counts/pass/BY-ROW.md`).

- Status: **TREATED.**

**D4. The thief (Rev 3:3; 16:15; 1 Thess 5:2, 4).**
- Programme: working files (the SEVEN-01 and BLIND-01 compositions); mentioned in #1758, #1812 and #1854.
- Pass (v0.5): argued: #1755 l. 799; #1757 l. 1139; #1812 l. 1074; #1839 l. 438 · bounded: #1416 l. 36; #1755 l. 1222; #1812 l. 527; #1839 l. 452 (`counts/pass/BY-ROW.md`).

- Status: **TREATED**: #1416 and #1755 l. 799 (the Sardis thief as source of 1 Thessalonians' thief, graded B); #1839 l. 438, 452 (coded as a turn, the reverse reading allowed, direction at this grain not measured); #1812 l. 527, 1074. v0.4 had SEATED.
**D5. Gal 1:12 and Rev 1:1.**
- Programme: #1823; #1822; #1839; #1851; #1838.
- Pass (v0.5): argued: #1823 l. 174, 196, 410, 497; #1824 l. 238, 467; #1825 l. 683; #1836 l. 295, 643; #1837 l. 40, 60; #1838 l. 442, 446, 448; #1839 l. 156, 177, 238, 502; #1842 l. 284, 970; #1843 l. 318, 866; #1851 l. 135, 139, 141, 146 · bounded: #1823 l. 1269; #1824 l. 155; #1837 l. 58; #1838 l. 444, 688, 692; #1839 l. 244; #1851 l. 148 (`counts/pass/BY-ROW.md`).

- Status: **TREATED.**

**D6. Work, toil, endurance (1 Thess 1:3; Rev 2:2).**
- Programme: #1735; #1747; #1755.
- Pass (v0.5): argued: #1735 l. 290, 301; #1755 l. 352 · bounded: #1735 l. 297; #1747 l. 132, 296; #1755 l. 390, 539, 1173, 1222; #1759 l. 342; #1813 l. 128; #1832 l. 238; #1839 l. 452 (`counts/pass/BY-ROW.md`).

- Status: **TREATED.**

**D7. Revelation as anti-Pauline.**
- Witness: false apostles tested at Ephesus (2:2); idol meat at Pergamon and Thyatira (2:14, 20), set against 1 Cor 8–10.
- Cited for: Revelation answers a Pauline practice in Asia, so it is after Paul's Asian mission. This is the Tübingen reading (Baur), in which Revelation is a Jewish-Christian book against Paul.
- Programme: Baur seated (#1828); working files (PERG-01); not argued in a deposit.
- Same measure: the reading needs the practice to be Paul's before it is Revelation's. In the other direction, 1 Cor 8–10 answers Revelation's prohibition.
- Pass (v0.5): argued: #1416 l. 36; #1755 l. 797; #1757 l. 1137; #1851 l. 131 · bounded: #1755 l. 1222; #1758 l. 508; #1851 l. 156 (`counts/pass/BY-ROW.md`).

- Status: **TREATED**, in the reverse direction: #1416 and #1755 l. 797 (1 Cor 8–10 as an adversarial transform of the Pergamum letter, graded A−; bounded at l. 1222 as suggestive, not probative); #1851 l. 131, 156 (Frankfurter's anti-Pauline polemic names Pauline verses while attributing the errors to oral teaching); #1758 l. 508 (Rev 2:2 with 2 Cor 11:13–14 as a shared feature, direction open). v0.4 had OPEN; that was wrong.
**D9. Goodspeed's rule, and the circle (new in v0.5).**
- Witness: Goodspeed, *An Introduction to the New Testament* (1937), ch. XIII: Revelation is "the earliest book to reflect them", the collected letters (#1851 l. 196), and "We cannot suppose that this artificial corpus of letters preceded the actual gathering-together of Paul's letters": the real collection "must have preceded the artificial one" (#1851 l. 270). Frankfurter (as read in #1851) dates Revelation late because it answers a Pauline collection.
- Object: the order of the Pauline collection and Revelation's seven letters.
- Cited for: literary construction follows gathered occasional correspondence, so Revelation's seven letters come after Paul's collection.
- On its own: a rule.
- Programme: #1851 l. 196, 198, 270 ("Revelation is late because it answers a Pauline collection (p. 97). The Pauline collection is early because Revelation, late, reflects it (Goodspeed)"; "The rule … is stated, not shown").
- Pass (v0.5): argued in #1851 (`counts/pass/BY-ROW.md`).
- Status: **TREATED.**

**D8. "Pre-Pauline" formulae (1 Cor 15:3–5; Phil 2:6–11).**
- Programme: #1735 (the missing ancestors).
- Pass (v0.5): argued: #1735 l. 178, 319, 323; #1741 l. 474; #1755 l. 619, 1156; #1810 l. 488; #1812 l. 182; #1821 l. 199; #1839 l. 530, 557 · bounded: #1812 l. 1303 (`counts/pass/BY-ROW.md`).

- Status: **TREATED.**

---

## E. Reception

**E1. 1 Clement 47.1–3.**
- Witness: "Ἀναλάβετε τὴν ἐπιστολὴν τοῦ μακαρίου Παύλου τοῦ ἀποστόλου" (`clement-of-rome-greek`, 1-clement.txt l. 659).
- Object: one letter, and its reception at Rome.
- Programme: #1858 (one named letter; "not a witness that Paul's letters existed before Revelation").
- Hypothesis (§0): the elevation of Paul.
- Pass (v0.5): argued: #1858 l. 163, 277, 279 · bounded: #1858 l. 123, 165, 171 (`counts/pass/BY-ROW.md`).

- Status: **TREATED.**

**E2. 1 Clement 5.5–7.**
- Witness: Paul's seven bonds, the limit of the west, his witness before the rulers.
- Object: Paul's career and death, as remembered.
- Programme: #1858 §2.3.
- Hypothesis (§0): the same.
- Pass (v0.5): bounded: #1858 l. 112 (`counts/pass/BY-ROW.md`).

- Status: **TREATED.**

**E3. Ignatius, *Ephesians* 12.2.**
- Witness: "Παύλου συμμύσται … ὃς ἐν πάσῃ ἐπιστολῇ μνημονεύει ὑμῶν" (`ignatius-greek`, ignatius-epistulae.txt l. 72; First1K XML l. 391).
- Object: a collection.
- Cited for: about 110, Ignatius knows a collection of Paul's letters.
- On its own: a claim that Paul mentions the Ephesians in every letter, which is not true of the received letters taken literally. Ignatius' date rests on the martyrdom tradition and on Eusebius.
- Programme: not argued (the hits for "in every letter" are false positives).
- Pass (v0.5): bounded: #1851 l. 196 (`counts/pass/BY-ROW.md`).

- Status: **BOUNDED** (#1851 l. 196: Ignatius, among Frankfurter's witnesses to a prior Pauline collection, is later than the collection it is used to place). *Eph.* 12.2 itself is not read at its locus.
**E4. Ignatius' verbal use of 1 Corinthians.**
- Witness: for example *Eph.* 18.1 with 1 Cor 1:20; *Rom.* 9.2, ἔκτρωμα, with 1 Cor 15:8.
- Object: one letter, and its reception.
- Cited for: Ignatius quotes Paul.
- Programme: not argued.
- Pass (v0.5): no deposit read in the pass treats or names it (`counts/pass/BY-ROW.md`).

- Read at the seat (v0.13; ignatius-greek, ignatius-epistulae.txt):
  - *Eph.* 18.1 (l. 105): "ποῦ σοφός; ποῦ συζητητής; ποῦ καύχησις τῶν λεγομένων συνετῶν;". 1 Cor 1:20 has "ποῦ σοφός; ποῦ γραμματεύς; ποῦ συνζητητὴς τοῦ αἰῶνος τούτου;".
  - *Rom.* 9.2 (l. 330): "οὐδὲ γὰρ ἄξιός εἰμι, ὢν ἔσχατος αὐτῶν καὶ ἔκτρωμα". 1 Cor 15:8 has "ἔσχατον δὲ πάντων ὡσπερεὶ τῷ ἐκτρώματι".
- What the row returns: verbal use of 1 Corinthians, the phrases taken over and reworked, Ignatius applying Paul's self-description to himself. That gives 1 Corinthians a latest date at Ignatius' letters. Those letters are dated by Eusebius' placement under Trajan (HE 3.36). It does not order 1 Corinthians against Revelation. *Same measure:* Ignatius writes to Ephesus, Philadelphia and Smyrna, three of Revelation's seven, and on the received reading does not quote Revelation (#1827 l. 100).

- Status: **BOUNDED.** Read at the seat in v0.13: a terminus for 1 Corinthians at Ignatius' date, nothing about Revelation. Nothing further is owed at the row.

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
- Pass (v0.5): mentioned only: #1842 l. 202; #1843 l. 754 (`counts/pass/BY-ROW.md`).

- Read at the repaired seat (v0.13; polycarp-philippians.txt):
  - 3.2 (l. 23): Paul, "ὃς γενόμενος ἐν ὑμῖν … ὃς καὶ ἀπὼν ὑμῖν ἔγραψεν ἐπιστολάς". Letters, plural, named and not quoted (#1841 §5.10).
  - 4.1 (l. 28): "Ἀρχὴ δὲ πάντων χαλεπῶν φιλαργυρία. εἰδότες οὖν ὅτι οὐδὲν εἰσηνέγκαμεν εἰς τὸν κόσμον, ἀλλ’ οὐδὲ ἐξενεγκεῖν τι ἔχομεν". 1 Tim 6:10, 7, unattributed.
  - 5.3 (l. 39): "οὔτε πόρνοι οὔτε μαλακοὶ οὔτε ἀρσενοκοῖται βασιλείαν θεοῦ κληρονομήσουσιν". 1 Cor 6:9–10, unattributed.
  - 11.2 (l. 73, Latin only): "aut nescimus, quia sancti mundum iudicabunt? sicut paulus docet". 1 Cor 6:2, attributed.
  - 12.1 (l. 80, Latin only): "confido enim vos bene exercitatos esse in sacris literis … ut his scripturis dictum est, irascimini et nolite peccare, et sol non occidat super iracundiam vestram". The first clause is Ps 4:5 LXX, "ὀργίζεσθε καὶ μὴ ἁμαρτάνετε" (lxx-swete). The whole is Eph 4:26, which quotes the Psalm and adds the sun.
- What the row returns: Polycarp knows the language of 1 Corinthians, 1 Timothy and Ephesians, attributes one saying to Paul, and names letters he does not quote. The one place Paul's words stand under "scripturis" is a Latin translation. There the scripture's first clause is the Psalm, and the plural "his scripturis" can name the Psalm and Ephesians together, as the received reading takes it, or the Psalm the clause comes from. Polycarp's own date is the received one; it is not read here.

- Status: **BOUNDED.** Read at the seat in v0.13. Knowledge of three letters' language; one attribution; "his scripturis" in Latin, over a clause from the Psalter. Nothing further is owed at the row.

**E6. 2 Pet 3:15–16.**
- Witness: Paul's letters set among "τὰς λοιπὰς γραφάς".
- Object: a collection, and its standing.
- Programme: #1841 §9.6 (the fronts call each other scripture).
- Pass (v0.5): bounded: #1851 l. 196 (`counts/pass/BY-ROW.md`).

- Status: as relation, **TREATED** (#1841 §9.6); as date, **BOUNDED** (#1851 l. 196: the letters of Peter are later and dated by the same chronology). v0.4 had OPEN for the date.
**E7. Marcion's Apostolikon.**
- Witness: ten letters of Paul by about 140 (Tertullian, *Adv. Marc.* 5; Epiphanius, *Pan.* 42; both seated).
- Object: a collection.
- Programme: #1829 *Depart from Me* treats Marcion's *gospel* (Harnack 1921; Klinghardt 2006, 2008). It does not treat the Apostolikon as evidence of an early collection.
- Pass (v0.5): argued: #1851 l. 196 (`counts/pass/BY-ROW.md`).

- Status: **TREATED** (#1851 l. 196: Marcion's ten letters, the workshop model and the letters of Ignatius, Peter and John, offered for a Pauline collection before Revelation, are all later and dated by the received chronology). v0.4 had OPEN; that was wrong.
---

## F. Material and order

**F1. The papyri** (𝔓46 for Paul about 200; 𝔓98, 𝔓18, 𝔓47 and 𝔓115 for Revelation).
- Object: the material transmission.
- Programme: #1755 v1.5, at Lee's ruling of 26 November ("it is not evidence of priority but it *is* evidence that pauline priority is inferential rather than grounded in material witness"); #202; #1735 §II.3.
- The deposits differ in how they weigh the material: #1735 calls the material finding "neutral", #1217 argues Revelation's papyrus is older than Romans' (#1757 l. 461, 892, 898), and #1755 l. 325 limits #1735's "neutral" to dates of composition, leaving the article unedited. The difference is between deposits; it is not a defect.
- Pass (v0.5): argued: #202 l. 17; #1025 l. 381; #1217 l. 229; #1735 l. 224; #1755 l. 412, 414, 888, 894; #1757 l. 892, 898 · bounded: #1217 l. 111, 233; #1755 l. 46, 101, 387, 389…; #1757 l. 461; #1810 l. 814 (`counts/pass/BY-ROW.md`).

- Status: **BOUNDED.** The ChatGPT run reported the withdrawn version (capture S2).

**F2. Revelation placed last.**
- Witness: Athanasius' thirty-ninth Festal Letter; the codices; the eastern doubt.
- Object: canonical placement, read as an order of composition.
- Programme: #1741; #1755 (`rv-1802-order`); #1846 (the received order "with its power to explain the collection withdrawn").
- Pass (v0.5): argued: #1741 l. 488, 512, 577; #1755 l. 617, 626, 804, 805; #1810 l. 805, 817, 904; #1821 l. 162, 489; #1824 l. 468; #1842 l. 107, 274, 714, 994…; #1843 l. 116, 342, 352, 635…; #1847 l. 176 · bounded: #1741 l. 563; #1755 l. 810; #1757 l. 1658; #1810 l. 809, 1147; #1811 l. 288; #1851 l. 154 (`counts/pass/BY-ROW.md`).

- Status: **TREATED.**

---

## G. The frame

**G1. Acts as an independent witness.**
- Programme: #1839 §4 ("Acts is not an independent witness").
- Pass (v0.5): argued: #1735 l. 212, 385; #1747 l. 123; #1755 l. 354, 542, 887; #1810 l. 569; #1823 l. 236, 572; #1839 l. 254, 265; #1842 l. 374, 1000, 1134, 1136…; #1843 l. 348, 452, 454, 471… · bounded: #202 l. 15; #1025 l. 379; #1217 l. 109; #1747 l. 408; #1755 l. 712, 1140; #1757 l. 891; #1810 l. 382; #1836 l. 731; #1839 l. 254; #1842 l. 1132; #1843 l. 450 (`counts/pass/BY-ROW.md`).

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
- Pass (v0.5): argued: #1735 l. 230; #1741 l. 408; #1747 l. 123, 290; #1755 l. 413, 814, 850, 895…; #1812 l. 211; #1820 l. 376; #1821 l. 143; #1823 l. 537; #1825 l. 863; #1829 l. 369; #1834 l. 194, 478; #1838 l. 759, 775; #1839 l. 516, 520; #1851 l. 158, 316 · bounded: #202 l. 39; #1025 l. 109, 403; #1217 l. 144, 148, 614, 667…; #1735 l. 190; #1747 l. 289; #1755 l. 343, 535, 536, 818; #1757 l. 462, 875, 880, 899; #1759 l. 77; #1811 l. 163, 191, 472; #1812 l. 176, 1474, 1646; #1813 l. 350; #1829 l. 274; #1834 l. 268 (`counts/pass/BY-ROW.md`).

- Status: **TREATED** as frame.

**G3. The radical tradition.**
- Witness: Bruno Bauer (1850–52), the Dutch Radical school (Loman, van Manen), Detering (1992). The letters are placed in the second century.
- Object: authorship, and through it the letters' date.
- Cited for: nothing on Paul's side. The row is here because "from then till now" includes it: inside the discipline the early Paul was itself contested, and the contest was set aside rather than answered.
- Programme: seated in part (#1828); not argued.
- Pass (v0.5): no deposit read in the pass treats or names it (`counts/pass/BY-ROW.md`).

- Status: **SEATED.**

**G4. Baur and Tübingen.**
- Witness: Baur held four letters genuine (Romans, 1–2 Corinthians, Galatians), and Revelation an early apostolic book, about 68, against Paul. On that order Revelation precedes most of the Pauline corpus. To verify at the seated Baur (#1828; `baur-1835-1853`).
- Programme: seated; not argued.
- Pass (v0.5): mentioned only: #1851 l. 268 (`counts/pass/BY-ROW.md`).

- Status: **SEATED.**

---

## R. The programme's arguments for Revelation first, each with the comparative argument (new in v0.6)

At Lee's word, 18 December 16:15: "i would also like arguments for revelation first specific to the program seated in the ledger with their comparative pauline priority argument, for example and especially thr several arguments by means of literary genre and comprehensiveness of mutual touch."

Groups A–G are the items cited for Paul first. Group R is the other side of the ledger: the programme's own arguments, as deposited, each set against the received account at the same joint. Each row gives:
- **Received account:** the comparative argument for Paul first, stated first and in full, in its best form as the deposits state it.
- **The programme's argument:** in its own words, at its locus.
- **Rests on:** the data and instruments.
- **Bounds stated:** the limits the programme sets on the argument itself.
- **Where they part:** what each account has to assume at this joint.

Group R is not counted in §1's status table, which counts items cited for Paul. R1–R20 are argued in deposits; R21–R25 are proposed in this file, with tests and falsifiers. The quotations were checked by script against the deposit lines (`counts/r-quotes-check.txt`).

### R.i Literary genre

**R1. The genre of the seven.**
- Received account: the seven messages take "the prophetic edict, the royal proclamation with prophetic speech under τάδε λέγει (Aune 1990), and owe nothing to Paul's letter body". On Frankfurter's version (2024), Revelation writes its seven "in the shadow of Paul", taking "the authority of the Pauline collection, not its form" (#1839 §0.1, §5.4).
- The programme's argument: "Revelation's seven are not letters." A form instrument calibrated on the Septuagint's 44 embedded documents places each of the seven far from the Greek letter, between edict and oracle. Each has the edict's opening, the oracle's body, and "a part of its own that no Septuagint document carries together", gathered from Ezek 3:27, Jer 17:10, Ps 7:10, Zech 1:3–4 and 4 Maccabees. "The seven are built wholly from Septuagint parts, and carry no trace of the Greek letter" (#1839 §5.2).
- Against Frankfurter: "Authority taken from a collection of letters would show in the place where letters carry it": the apostle's self-presentation, the thanksgiving, the closing greetings. "The seven carry none of these" (#1839 §5.4).
- Rests on: LXX-LETTERS.md, LETTERS-03-RESULTS.md, OWN-PART.md (custody/letters, revelationfirst.com).
- Bounds stated: the sealed tests between edict and oracle "did not reach significance" (§5.2). The greeting's absence from the 44 "establishes its absence from this comparison set, not who first used it" (§5.1).
- Where they part: "Paul invents the Christian letter, and Revelation imitates him" requires two things. First, "Revelation took only Paul's greeting and close, and left his letter form wholly untouched in its seven". Second, "the greeting it took has no source but Paul" (§5.4). On Revelation first, "The letters take up the frame, the greeting and the commission. They do not take up the seven's form, because the seven are not letters" (§5.4).
- Status: **ARGUED**, bounded (#1839 §§5.1–5.4; #1823 §2).

**R2. The frame and the greeting.**
- Received account: "The Christian letter is his adaptation of the Hellenistic letter, its greeting χαίρειν turned into χάρις ὑμῖν καὶ εἰρήνη." Revelation's frame "borrows the Pauline greeting and close" (#1839 §0.1).
- The programme's argument: "Revelation is a letter only in its frame". Its model is "the king's vision dispatched as an encyclical", Nebuchadnezzar's dream sent to all peoples (Dan 3:98–100 Theodotion; OG 4:34b–c). "The Pauline χάρις ὑμῖν καὶ εἰρήνη has no document precedent in the Septuagint" (#1839 §5.3). "A book that builds everything else from visible parts carries it in its frame" (§7.2).
- The count: grace, peace and "from" in one verse stand in thirteen verses of the New Testament, the greeting of twelve letters under Paul's name and Rev 1:4. "So the new form's frame stands whole, opening and close, on the one book in the old form, addressed to seven assemblies" (#1812 P.2a).
- Bounds stated: "The count cannot say which way the greeting travelled. The argument ranks two orders by what each has to assume, and shows nothing about any one verse" (#1812 P.2a).
- Where they part: "On the received order, Revelation copied a form whose own origin is unexplained. With Revelation first, the frame of every letter of Paul is the frame of the book that commissions the writing of letters to churches" (#1823 §2.2).
- Status: **ARGUED**, bounded (#1839 §§5.3, 7.2; #1812 P.2a; #1823 §2.2).

**R3. The commission.**
- Received account: on the late account, "the book invents a commission for practices it found in place" (#1839 §7.5a).
- The programme's argument: "Ὃ βλέπεις γράψον εἰς βιβλίον καὶ πέμψον ταῖς ἑπτὰ ἐκκλησίαις (1:11), with γράψον twelve times." "The letters do what that commission describes": they command public reading (1 Th 5:27), pass a letter to Laodicea (Col 4:16), test the sent (2 Cor 11:13 against Rev 2:2), and receive their writer "as a messenger of God" (Gal 4:14) (#1839 §5.3; #1735 VI.3).
- The book also leaves its own realization commanded: 1:19, 10:4, 10:11, 22:10, 22:18–19. "A synthesis made last, from writings already in hand, has no reason to leave its own architecture marked as unfinished and to order its completion. A first book that commissions writing does exactly that" (#1839 §5.3).
- Rests on: #1758 §15 (the commission hypothesis, with the downstream sequence of letter features as the test material); #1823 §2.4, where the commission to write has its scriptural antecedents in Hab 2:2, Isa 30:8 and Jer 37:2 LXX.
- Bounds stated: #1758 sets out the sequence as the material for testing direction and says the direction is not tested (archive pass, #1758 l. 210, 500, 508, 532).
- Where they part: "Read Revelation first, and the letters carry out a commission the book gives. Read Revelation last, and the book invents a commission for practices it found in place" (#1839 §7.5a).
- Status: **ARGUED**, bounded.

**R4. The genealogy of the standalone epistle.**
- Received account: "The Hellenistic letter explains how anyone writes a letter." Behind the letters stands "an early Christian letter custom from which both draw". The Epistle of Jeremiah, with 7Q2, gives scripture a standalone letter (#1823 §§2.3, 2.6).
- The programme's argument: "Revelation explains this corpus: letters to churches, under a commission, with these formulae, addressed to congregations by name." With Revelation first, "each step runs from an extant text to an extant text". The steps run from scripture's embedded letters, among them a prophet's book sent as a letter, to Revelation's seven embedded in a prophecy, and then to letters written in Revelation's frame, "each made a book of its own". With Paul first, "the standalone epistle comes from nowhere, its formulae from no extant text" (#1823 §2.6).
- On the Epistle of Jeremiah: "No witness shows it standing as a book at Paul's time." "Two verses on a scrap do not show a book" (#1823 §2.3).
- Rests on: the Septuagint seated (Swete); Tregelles' Muratorian list (#1823 §2.5).
- Bounds stated: in #1823, the generation of Galatians shows admissibility only, and the tests give no direction (archive pass, #1823 l. 198, 977). The Epistle of Jeremiah row is bounded at l. 1075.
- Where they part: "That custom is not extant, and the account needs it only because Revelation has been excluded as a source. Revelation first needs no text that is not extant, and the oldest list of the letters says Paul followed John" (#1823 §2.6).
- Status: **ARGUED**, bounded.

**R5. The order of forms.**
- Received account: "sayings and stories of a teacher passed on by mouth; Paul's letters, with little of the life in them; then Mark, Matthew and Luke with a sayings source, and John; then Revelation, a late and separate work. The same account holds that the movement was apocalyptic from its first day" (#1812 P.2a).
- The programme's argument, in Lee's words: "an intra nt narrative of beginning with nauve, crufty biography and evolving towards the abstract and visionary simply contradicts *everything* we know about second temple literature." And: "the received account puts *two separate* unexplained genre innovations first, separately. tbe epistolary form; and then as a formally unrelated later innovation, biographical tradition with no surviving text. two. not one. both of which require their own imaginary texts to explain." Put as a burden: the apostle's letter read as scripture, and the told life of a contemporary teacher, are new forms, while "The vision is the period's old and working form". "The received order puts the two inventions first, apart, each resting on its own shelf of texts that do not survive (P.2), and the inherited form last" (#1812 P.2a).
- Bounds stated: the claim about the vision as the period's working form is "stated from general knowledge of the period's literature and not counted here" (#1812 P.2a).
- Where they part: "The author's order derives both from a book that exists: the letter from the book that opens and closes as one and holds seven, and the life from that book and the letters together" (#1812 P.2a).
- Status: **ARGUED**, bounded.

**R6. The ancestry asymmetry.**
- Received account: the letters arrive with "pre-Pauline" formulae, hymns and a "word of the Lord" behind them, and the Gospels with Q, M, L, a pre-Markan passion and a signs source. These are inferred ancestors in an oral tradition. Revelation is late, "a late and separate work" (#1812 P.2, P.2a; row D8).
- The programme's argument: "So the asymmetry. The one book of the New Testament whose literary ancestry is complete in surviving texts is placed last and read as derivative. The books whose ancestry has to be supplied by documents no one has seen are placed first and read as sources" (#1812 P.2). "The received chronology begins with the literature whose immediate Christian ancestry must be reconstructed" (#1735 §I; §VI.1).
- Bounds stated: "That asymmetry does not date the book. Dependence on ancient scripture can occur in any decade, and Paul is himself saturated in scripture" (#1735, archive pass l. 311). It is a directional reason to test, not a date.
- Where they part: "Put Revelation first and the direction of explanation runs through extant texts at each step". "In the reverse order the same steps cannot be taken without intermediaries made up for the purpose" (#1812 P.2).
- Status: **ARGUED**, bounded (#1735 §§I, VI.1; #1812 P.2; #1839 §9.6).

### R.ii The comprehensiveness of mutual touch

**R7. Touch in form.**
- Received account: Revelation is an apocalypse, one genre among the collection's. A book at the centre of the collection's relations could as well be a late synthesis as a source (#1851 §3.12, stated as the bound it grants).
- The programme's argument: "Revelation is a letter (1:4–5; 22:21) that contains letters (2–3), sayings (the Spirit's refrain; ἰδοὺ ἔρχομαι ταχύ; the seven μακάριοι) and narrative (the visions, καὶ εἶδον)." "Revelation is the one book constituted by all three. So it touches the other books in kind before any word is compared". It "shares a constitutive form with 24 of the 26, every book the layer can place; no other book reaches more than 19". In contrast, "the Gospels and Acts share a form with five books, the letters with nineteen" (#1851 §§3.11–3.12).
- "Measurement at the grain of words or clauses starts below the grain at which the relation is first visible" (§3.11).
- Rests on: the instrument's form layer, FORMS v0.3 (`forms.py`, output `forms.json`, revelationfirst.com work/instrument).
- Bounds stated: "Touching every book is a position in the network, not yet an arrow; a source and a late synthesis can both stand at the centre, and the arrow is 3.13" (§3.12). The layer cannot place Hebrews or 1 John.
- Where they part: on Revelation last, the seer "had those books on hand for production, held them as a collection when on the article's own account there was none yet, treated them as scripture to be reworked … and out of them made a Jesus wholly other than theirs" (§3.12).
- Status: **ARGUED**, bounded.

**R8. Touch in reading.**
- Received account: shared wording comes from "common church idiom, the Septuagint, or oral tradition" (#1839 §0.4). In Frankfurter's form the phrase "could conceivably have been received and transmitted apart from actual letters" (#1851 §3.1).
- The programme's argument: "The instrument's reading layer has 25 of the other 26 books read against Revelation, every one in relation, 1,599 records among them: figure 880, close 557, reading 155, verbatim 6, one ungraded." "To set that degree of reworking, across that number of books, down to oral tradition or to what was in the air is either not to have read the operations or to have read them and set them aside" (#1851 §3.9).
- "The relations the programme has drawn reach 22 of the other 26 books". "The received direction would have to give that account 22 times, and as one account: of what one author held, read, chose and transformed. Twenty-two separate appeals to tradition do not add up to an account of one book." "An oral possibility at Gal 1:12 settles none of the network in advance, and it spares the received direction from giving the account. It is needed at Gal 1:12 because it is needed everywhere" (§3.10).
- Rests on: the Open Relations Instrument, trace readings v0.15.0 (`trace-readings.json`, key at EAST-TRACE.md); #1755; the unfolding map 2E.3. Acts is not yet traced.
- Bounds stated: "A relation is not yet a source: each would need an account of its form, its mediation and its direction, and some could run outward from Revelation, some through a common source, some through successive compositions" (§3.10).
- Where they part: "Wherever it ran the relation into Revelation, the seer would hold that book, and the more such relations, the more of the later collection the seer holds before the century's end" (§3.10).
- Status: **ARGUED**, bounded.

**R9. Distributed touch: one or two to a letter.**
- Received account: the rare shared items are common stock. Alternatively, on the late account a late book "takes the letters' configurations and one or two exact items from each" (#1839 §§0.4, 7.4).
- The programme's argument: ten items are "absent from the Septuagint as phrases and unique in the New Testament to Revelation and one letter, or, for the incipit, two". Fifteen more are unique in the New Testament with a Septuagint antecedent (#1839 §6.3). "They fall one or two to a letter across nearly every letter". "Where one passage of Revelation holds several, the letters hold them apart." "Paul's units sit closest to the book's whole spread" (§8.1).
- "With Revelation first, one book gives the frame, the greeting, the commission and the items, and each letter transforms what it takes." "The first picture needs coincidence at every item. The second needs one book, and we have the book" (§6.5).
- Rests on: HUB-INVENTORY.md (custody/paper), every item read in both verses and checked against the Septuagint.
- Bounds stated: "Rarity and exactness alone do not exclude oral or liturgical transmission. They open the question. What decides it is the company the items keep" (§6.3). "Direction at the grain of the shared item is not measurable with these instruments" (§8.4). The one-to-one assignment of letters to churches "fails in every form tried" (§8.2).
- Where they part: "An oral tradition that carried these, each to exactly the text that also carries its configuration, is a tradition posited to fill the gap the chronology makes. So the late-synthesis account has to grant what the standing account withholds: Revelation had the letters, as written texts" (§6.3).
- Status: **ARGUED**, bounded.

**R10. Recomposition read whole.**
- Received account: shared operations are common church practice. Alternatively they are "Revelation compressing a letter" (#1839 §7.3a, stated as the other reading).
- The programme's argument: whole letters read against the whole book. That covers Galatians, all 149 verses (#1823 §§6–7), 1 Thessalonians, all 89 verses ("70 sourced relations and 16 candidates"), and 1 Corinthians 1 (22 sourced). One small set of operations recurs: frame and run, invert, turn, transfer, speaker and position, split, allegorize, interiorize, exclude, words.
- The field rule: "Where Revelation takes one figure of a Septuagint passage, Galatians takes another figure of the same passage". "Every letter read in full opens on Revelation's prescript and closes on its last verse" (#1839 §7.3a).
- Rests on: RECOMPOSITION.md and GALATIANS-TRACE.md (custody/paper).
- Bounds stated: "The operations are named from Revelation's side because that is the hypothesis being read. Each could be read the other way, as Revelation compressing a letter. Direction at this grain is not measured (§8.4). What the readings establish is the relation" (§7.3a).
- Status: **ARGUED** as relation; direction **BOUNDED**.

**R11. The comparison by dependency.**
- Received account: both directions can be stated for every configuration. "Vision can become allegory, and allegory vision" (#1839 §7.5a).
- The programme's argument: "The preference rests where a detail in one text depends on something only the other supplies."
  - The woman: Gal 4:26's "ἡ ἄνω Ἰερουσαλήμ" is a term "The scriptures Galatians cites, Genesis and Isa 54:1, do not supply". "A Jerusalem above or from heaven occurs nowhere in the Septuagint."
  - The frame: the doxology Galatians alone places in an opening stands in the one opening that names Ἀποκάλυψις Ἰησοῦ Χριστοῦ as its source.
  - The commission: the oldest list says Paul wrote by name to seven churches following John's order (#1839 §7.5a).
- Bounds stated: "The curse holds a relation in both directions, and no detail here places it." "None of these is decisive alone, and the argument does not ask it to be. The preference is cumulative" (§7.5a).
- Where they part: "On the late account the book takes that one term from an allegory and builds a vision around it from other scriptures" (§7.5a).
- Status: **ARGUED**, bounded.

**R12. The synthesis exception.**
- Received account: Revelation late is a synthesis of what it had. "That account is possible" (#1839 §7.4).
- The programme's argument: on the late account Revelation "compresses the scriptures so that they stay visible in what it makes, and compresses the letters so that no letter's form, argument or order stays visible". "It needs coincidence at the origin of each form and an exception at the synthesis" (§7.4). On the late account "a synthesizer of uniform method breaks its method for one body of sources" (§9.5).
- Two practices: Revelation reads the scriptures and never names them as scripture, while the letters and gospels name them (γραφή, γέγραπται). On Revelation first these are "two movements within one corpus"; on Revelation late, two separate corpora held apart at every meeting (§6.4).
- Rests on: RECOVER-01. Modern compressions and expansions are traced back to source "21 of 21 in each condition" (§8.3).
- Bounds stated: "This shows what constructed compression and expansion leave. It does not show what an ancient synthesis must leave" (§8.3).
- Where they part: "The first account needs unseen ancestors at one end and a broken method at the other. The second needs one book, and the book is extant" (§9.5).
- Status: **ARGUED**, bounded.

**R13. The figure no late synthesis yields.**
- Received account: "The received reading accounts for Revelation's Jesus by genre: an apocalypse draws its figures from Daniel and Ezekiel and from Jewish visionary tradition" (#1851 §3.13).
- The programme's argument: of the features of the figure in Rev 1:13–18, "the letters and gospels carry two". The rest have their antecedents in Daniel, Zechariah, Isaiah and the book's own seven (#1839 §6.4). "If Revelation was written last, this Jesus comes from outside the Gospels and letters the seer is supposed to have held". Forward, the development "runs one way and can be followed" (#1851 §3.13). The Colossians case: Col 1:15–18 "carries the book's addition to the Psalm and the book's title for Laodicea, gathered in one hymn" (#1839 §6.4).
- Bounds stated: "That is one case, and it establishes relation" (#1839 §6.4). "a reading is not a history, and a source and a late synthesis can both stand at the centre. Granted, and applied both ways" (#1851 §3.14).
- Where they part: "A standard that asks proof of Revelation first and lets Revelation last stand unproven measures the position of a chronology, not its evidence" (#1851 §3.14).
- Status: **ARGUED**, bounded.

### R.iii Overall plausibility and probability

At Lee's word, 18 December 16:25: "and arguments from overall plausibility and probability, including new ones we might want yo develop now with the ledger in front of usm".

No deposit issues a probability for either order. #1810 says so of itself: "This dossier issues neither a price nor a probability". The deposited arguments of this kind compare what each order must assume, price the claim, or bound what a convergence can show. R14–R20 are those, as deposited. R21–R25 are new in this file, built from the ledger's own rows, each with its test and its falsifier. They are proposals, not deposits.

**R14. The price.**
- Received account: the Delphi inscription dates Gallio to 51–52. Through Acts 18 that dates Paul's first stay in Corinth, and 1 Thessalonians about 50 (A1).
- The programme's argument: absolute Revelation priority (the book before every letter) is "a priced hypothesis, and its price can now be stated exactly: the documentary status of the Acts correlation" (#1810 §2.4, from #1735 §II.2). "The Delphi inscription is such an anchor for Gallio’s tenure; it is not such an anchor for 1 Thessalonians, which it reaches only through Acts" (#1735).
- Defeat condition: "Absolute priority is defeated by an external or material anchor – not by the corpus’s self-narrated chronology – placing the composition of any Pauline letter before the earliest plausible date of Revelation’s received form" (#1755).
- Where they part: the received order is priced the same way and does not state its price. Its price is the same correlation (§1a).
- Status: **ARGUED** (#1735 §II; #1755; #1810).

**R15. The least release.**
- Received account: holds all its links at once: the Irenaean date, the Gallio episode, and the joining of 1 Thessalonians to the Corinthian visit.
- The programme's argument: "On the paper's own audit, the least release is C₁ together with one of C₂ or C₃" (#1810). C₁ is the Irenaean Domitianic date, C₂ the Gallio episode, C₃ the correlation of 1 Thessalonians with the Corinthian residence. This is the least the received order must give up for absolute Revelation priority to stand; it is not a condition of Pauline priority. Releasing the date alone does not give absolute Revelation priority: one Pauline link has to go with it.
- Where they part: the release set says exactly how little absolute priority needs, and exactly where it is exposed. The received order rarely states which links it could not lose.
- Status: **ARGUED** (#1810 l. 567).

**R16. The local economy at the citation.**
- Received account: at Gal 1:12 ἀποκάλυψις names an experience, with Acts' scenes, the chronology and the subjective genitive behind it (#1839 §0.3).
- The programme's argument: "At each locus, the citation reading adds one assumption the sentence does not itself supply: the convention that books were named by their first words." The experience reading adds several (#1839 §9.1). Across the loci, "Together they are one decision, repeated at both ends of the relation" (§9.2).
- Bounds stated: "That is what "simplest" means in this paper. It is local first" (§9.1).
- Status: **ARGUED**.

**R17. The razor across the books.**
- Received account: every book that shares with Revelation drew on the common stock, or went to Revelation separately.
- The programme's argument: "The received account now needs Matthew, John, the letters and Thomas each to have gone to Revelation separately, or each to have drawn separately on a common stock that happens to be gathered in Revelation, with Revelation written last. The other account needs one thing, that Revelation stood before them" (#1821 §9.2).
- Bounds stated: "The razor prefers; it does not prove direction" (#1821); "A razor prefers; it does not prove" (#1812 O.7).
- Status: **ARGUED**, bounded.

**R18. Consensus without foreclosing force.**
- Received account: the Domitianic date is the field's default (G2).
- The programme's argument: in the late nineteenth century the critical mainstream placed the book under Nero or Galba. "The twentieth century reversed that distribution", and "The reversal did not occur because a newly discovered first-century object dated the Apocalypse". "the same broad dossier has supported opposite critical majorities", and so "Consensus therefore has adjudicative weight but not foreclosing force" (#1735 §II; #1755, finding a1735-no-foreclosure).
- Where they part: a default reached twice in opposite directions from one dossier is evidence of how the dossier is weighed, not of what it settles.
- Status: **ARGUED**.

**R19. Exposure.**
- Received account: the order is the frame of the field's chronology, introductions and commentaries.
- The programme's argument: "An institution can carry great exposure to a premise without a correspondingly great investigation of its ground, and the asymmetry can be measured" (#1810 §0.6).
- Bounds stated: no probability and no price (#1810 §0.6).
- Status: **ARGUED**.

**R20. Identifiability, both ways.**
- Received account: direction from editorial fatigue, brevity and order, dispersal, convergence, succession.
- The programme's argument: "A direction is identified only when no admissible history realizes the same evidence the other way; the classes of directional argument the field relies on … do not meet that criterion unless their restrictions are warranted on their own" (#1834 F.1).
- Bounds stated: the criterion binds the programme's own directional arguments (R10, R13) as it binds the received ones. "No result here establishes a new chronology" (#1834, archive pass).
- Status: **ARGUED**, and it bounds both sides.

**R21. The rows, two anchors (new; proposed here; corrected in v0.9).**
- Received account: a "substantial cumulative argument", many witnesses converging (the ChatGPT run's phrase; capture S4).
- The argument, from the ledger's 55 rows. Group A reduces as follows:
  - A1, A2, A5, A6, A8 and A11 reach Paul's dates only through Acts;
  - A3 and A4 bound the career and do not date a letter;
  - A7's ruler is a join first made by Tertullian (*Scorpiace* 15, "tunc") and carried by Eusebius as a report (read in v0.9);
  - A9 and A10 are relative.

  Group B reduces as follows:
  - B1, B5 and B6 rest on Irenaeus' sentence;
  - B2, B3 and B7 name no emperor;
  - B4 is the first extant join of a named ruler (Irenaeus' Domitian, given for the seeing) to the condemnation that Origen has from tradition with the king unnamed (read in v0.9–v0.11); its count posits the date;
  - B8 rests on the date, and the date on Irenaeus (#1759, archive pass).

  So the external absolute dating rests on two principal chronological anchors, Acts and Irenaeus, each read through a narrative. They are exposed in different ways. Acts is shown to depend on the letters and on Josephus (A11). That is a dependence. Irenaeus' sentence leaves its subject open (B1). That is an ambiguity of reading, a separate question from dependence (corrected in v0.9 from a review). The number of rows is not the weight.
- One relative counter-witness stands beside the anchors: C6a, Polycarp 11.3. Its relative claim orders Revelation after a Pauline letter if three things hold: the address dates composition by its addressee ("the bridge"), (a) and (b). It gives no absolute date.
- Test: for each row of A–G, name the anchor it reduces to, and count the distinct ones. Only rows that date a letter or the book count.
- Falsifier: a row whose witness is independent of both anchors and dates a letter or the book absolutely, or a relative witness whose conditions hold. Read so far:
  - C6a: a relative witness, conditional (open on the bridge, (a) and (b));
  - C1: real post-70 uses, but "first" and "motive" outside (read in v0.9);
  - A7 and B4: both are joins that reduce to the anchors' narratives.
- Status: **PROPOSED**. The count is done in this paragraph. The falsifier is open at C6a.

**R22. Which conclusions survive which premise (new; proposed here; recast in v0.9).**
- v0.7 argued that the received order is a conjunction, Paul in the 50s *and* Revelation under Domitian, and so no likelier than its weaker leg. A review showed that this does not follow, and it is withdrawn. The conjunction inequality holds for that particular joint dating. It does not hold for the relative order: many date pairs give Paul before Revelation (Paul in the 50s and Revelation under Nero or Galba among them, as Lightfoot's "a few years later" reads, C6a link 6). Likewise, absolute priority is exposed to one earlier letter because its claim is universal (R14). That is a fact about the claim's form. It is not a probability comparison.
- Recast as a sensitivity analysis. For each premise, remove it and ask which conclusions survive:
  - *Remove Acts' chronology* (A1, A2, A5, A6, A8): Paul's absolute dates go. The relative order of letter and book is then decided by C6a's conditional, the literary arguments (R.i, R.ii) and the internal evidence.
  - *Remove Irenaeus* (B1, B5, B6): the Domitianic date goes. The relative order survives on Paul's side only if Paul's dates hold.
  - *Remove both:* "On internal evidence alone, neither corpus is earlier than the other" (#1839 §9.5). The order is decided by R.i and R.ii, and by C6a if its conditions hold.
  - *Remove C6a's bridge:* no external relative witness remains.
- The table (v0.10), from the rows as they stand. Columns:
  - (1) Paul's absolute dates;
  - (2) Revelation's Domitianic date;
  - (3) the relative order, Paul before Revelation;
  - (4) whether absolute Revelation priority is defeated (R14, R15);
  - (5) the literary order (R.i, R.ii).

| Premise removed | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Acts' chronology (A1, A2, A5, A6, A8; C₂ or C₃) | goes; A3–A4 bound the career only; A7's terminus remains, as a join | stands | rests on C6a's conditional, or on (2) with an undated Paul | one release of #1810's set made; needs C₁ too | unaffected |
| Irenaeus (B1, B5, B6; C₁) | stands | goes; B4 is a join to Irenaeus' ruler; internal C1, C2, C6 are bounded | rests on (1) with an internal date for Revelation, or on C6a | C₁ released; needs C₂ or C₃ too | unaffected |
| Both | goes | goes | "On internal evidence alone, neither corpus is earlier than the other" (#1839 §9.5); C6a conditional | #1810's least release made: not defeated by these anchors | decides |
| C6a's bridge | — | — | no external relative witness left | — | — |
| A7's join (Tertullian's "tunc") | loses its latest bound; Acts alone | — | — | — | — |
| B4's join (Victorinus) | — | reduces to Irenaeus | — | — | — |

- What it shows: (5) does not depend on any external premise. (3) depends on (1) and (2) together, or on C6a's conditions. (4) is defeated only while both anchors hold. The received order's weight sits on the two anchors and the one conditional. The literary arguments stand apart from all three.
- Status: **PROPOSED**; tabled in v0.10. Each cell is read from the row it names.

**R23. The read-at-seat record, and a prediction (new; proposed here).**
- The record so far: each external witness read at its seat in the archive has returned less than it is cited for:
  - Irenaeus' sentence: its subject is open (B1, #1820);
  - Clement's and Origen's tyrant: unnamed (B2, B3). Origen read at his seat in v0.11: "ὡς ἡ παράδοσις διδάσκει", and John "μὴ λέγων τίς αὐτὸν κατεδίκασε";
  - Victorinus: "uidetur … conscripsisse" (seat, l. 7624), the manuscript's *Partha*, and a count that posits the date (B4);
  - 1 Clement: one named letter, no ruler (E1, E2, A7);
  - Acts: a reader of Josephus and of the letters (A11).

  None has returned more.
- Lee, 18 December, 12:38: "thats no longer random chance. that is a shape that allows predictions". 12:43: "every time it is, "i bet you 1 Clement shows the same shape" - and then it does". 12:45: "yes, it seems to be a law."
- The prediction, registered here before the link-by-link reading of C6a and before Lightfoot's and Funk's notes on it are read: Polycarp, *Phil.* 11.3, read at its seat, will return less than Charles cites it for. Charles cites it as showing that Smyrna's church was founded after Paul's letters were written. It will date the Smyrnaeans' knowing the Lord relative to Paul's boasting of the Philippians, and fix neither a founding nor anything relative to Revelation.
- Falsifier: a witness that, read at its seat, returns all it is cited for. C6a is the live test, and its result goes in this row either way.
- Result (v0.8, corrected in v0.9 from two reviews). The prediction did not hold as worded. Its parts, taken separately:
  - *Less than Charles cites it for:* held. One letter's time and one church, not "most (if not all)" of the letters before "all the Seven Churches".
  - *No founding:* held. Lightfoot's founding comes from Acts and is marked "Probably".
  - *No absolute date:* held.
  - *"Nothing relative to Revelation":* failed. Joined to Rev 2:8, the witness yields a relative claim ordering Revelation after a Pauline letter, conditional on the bridge, (a) and (b) (C6a).

  So the prediction is partly falsified. The record above stands as "less than cited, but not nothing" for C6a. If the bridge holds and (a) and (b) fail, C6a is a counter-witness.
- A7 and B4, read in v0.9 after the prediction, have the same shape as the record: each returns a join made by a later narrator, and less than it is cited for.
- Status: **PROPOSED**; prediction registered and tested 18 December 2026.

**R24. The base rate of forms (new; proposed here).**
- From R5. The received order puts two new forms first, the apostle's letter read as scripture and the told life of a contemporary, and the period's working form, the vision, last. The question for a base rate: in the literatures of the period whose order of composition is known independently, how often does a body of writing begin in new forms and end in the inherited one?
- Test: a count across the seated Second Temple and early Jewish corpora (`second-temple-pseudepigrapha`, the Scrolls, Philo, Josephus), with the order of composition taken only where it is anchored independently.
- Bounds: #1812 states the premise "from general knowledge of the period's literature and not counted here". Until it is counted, R24 is a question.
- Status: **PROPOSED**, not counted.

**R25. Clustering on each side (new; proposed here).**
- From R9. "Where one passage of Revelation holds several, the letters hold them apart" (#1839 §6.3). If one book fanned out into many letters, one passage of it given to several letters is the ordinary case. If one book gathered from many letters, it had to bring items from several letters into one passage.
- Test: a statistic for clustering on each side, calibrated on known fan-out and fan-in (RECOVER-01's modern compressions and expansions, #1839 §8.3).
- Bounds: a gatherer working by theme also clusters, so the statistic may not discriminate. Calibration decides whether it can see direction. If it cannot, R25 is withdrawn, as four directional instruments were (#1839 §8.4).
- Status: **PROPOSED**, not built.


**What the R group shares.** Each argument is held at the level of the body of letters and the forms they share. At the single shared item or the single letter, the programme's own instruments do not measure direction: "Four directional instruments failed calibration on known directions" (#1839 §8.4; #1834). Each comparison runs both orders under one rule: "Take away the asymmetry and apply one rule throughout: a text that rewrites another is read as reading it" (#1839 §7.1). The received order's direction is taken from the external chain of groups A and B, which "fixes the order only through witnesses outside both corpora" (#1839 §7.5).

## 1. The rows by status

| status | count | rows |
|---|---|---|
| TREATED | 28 | A1, A11, B1, B5, B6, B8, C3, C4, C5, C6 (Antipas), C9, C10, D1, D2, D3, D4, D5, D6, D7, D8, D9, E1, E2, E6 (relation), E7, F2, G1, G2 (frame) |
| BOUNDED | 23 | A2, A3, A4, A5, A7, A10, A12 (engaged in v0.14), B2, B3, B4, B9, B10, C1, C2, C6 (the rest), C6a, C7, C8, E3, E4, E5, E6 (date), F1 |
| PRINCIPLE | 3 | A6, A8, A9 |
| SEATED | 3 | B7, G3, G4 |
| OPEN | 0 | — |

There are fifty-five rows; A12, C9, C10 and D9 are new in v0.5. A row with two statuses is counted under each. The counts are computed from the rows' own status lines, and the statuses rest on the archive pass (§1c). The pass moved twelve rows. Three of them (D7, E7, B6) had been graded too low in v0.2–v0.4, because the deposits that argue them had not been read.

**The open rows, with what has to be read:**

| row | item | what has to be read |
|---|---|---|
| C6a | Polycarp 11.3 | read at seat in v0.8; remaining: what Revelation's assembly at Smyrna is under the programme (#1735 l. 375 against #1758 l. 478), and whether "nondum" is memory or corollary |
| B4 | Victorinus | read at seat in v0.4: the joint is his source for "a Caesare Domitiano" |
| A7 | the death-date chain | 1 Clem 5; Dionysius and Gaius (HE 2.25.7–8); Tertullian; Eusebius 2.22, 2.25 |
| C1 | Babylon | 4 Ezra 3.1–2; 2 Baruch 11.1; Sib. Or. 5; 1 Pet 5:13 |
| C2 | Nero redivivus (bounded in #1735) | the legend's development as a date: Tac. *Hist.* 2.8; Suet. *Nero* 57; Sib. Or. 4–5 |
| A2 | Claudian expulsion | Suet. *Claud.* 25.4 with Acts 18:2; Orosius 7.6.15; Dio 60.6.6 |
| E4, E5 | Ignatius' verbal use; Polycarp's quotations | *Eph.* 18.1; *Rom.* 9.2; Polycarp *Phil.* 3.2, 4.1, 5.3, 11.2, 12.1 (E3 bounded in #1851) |
| A12 | Paul's first-person witness | the engagement #1217 §11 owes |
| B3 | Origen | *Comm. Matt.* 16.6 (to seat) |
| B9, B10 | Domitian's style; the vines | Suet. *Dom.* 13.2, 7.2, 14.2 |
| C6, C7 | the churches (Antipas treated); synagogue of Satan | as in the rows |

**The next pass.** C6a, A7, B4 and C1 were read at the seats in v0.8–v0.9. What remains (v0.14): nothing at the rows. Every row is treated, bounded, covered by a principle or seated, and A12 is engaged at full strength. §4 sets out where the ledger stands.

## 1a. The chain

The received case is a chain, and each link is outside the books:
1. Acts dates Paul (A1–A6). Acts is a book made after 93/94 from Josephus and from the letters, and first securely used about 180 (A11; #1843 A.3–A.4; #1759; G1).
2. A death under Nero closes the letters. The ruler is first joined to Paul's death by Tertullian (*Scorpiace* 15, "tunc"), from the Roman account of Nero's punishment of the Christians (A7, v0.9). The year 49 for the expulsion is Orosius', from a Josephus notice that does not survive (A2, v0.13).
3. Irenaeus, read of the vision and filed twice by Eusebius, dates Revelation (B1, B5). The later witnesses repeat him (B6) or name no emperor (B2, B3, B7). Origen has the condemnation "as tradition teaches", with the king unnamed. The named condemner first stands in Victorinus (B4, v0.11).
4. 1 Clement is called a witness to both orders, and gives "No place, ruler or year" (E2; #1858).
5. The canon's order is read as the order of composition (F2).

The internal evidence on each side bounds and does not order (A3, A4; C3–C5; #1839 §9). The archive states the least release for absolute priority: the Domitianic date together with either the Gallio episode or the correlation of 1 Thessalonians with the Corinthian visit (#1810 l. 567). Link 1 is already broken at the anchor (A11). As of v0.14 no row is open. The one place a link could have been made independent of the others is C6a. It returns a relative claim, conditional on a bridge that the Smyrna letter does not supply (C6a, v0.12).

## 1b. Verification pending (claims held at a lower grade until checked)

- G2: every modern attribution, with publication, date and page.
- G4: Baur's dating of Revelation and his four letters, at the seated Baur.
- A11: the history of the Acts–Josephus argument in the scholarship, who made it, where and when, for the citation pass (the finding itself is deposited: #1843 A.3; #1759).
- B8: Thompson 1990 as the usual citation.
- ~~A7: Tertullian, *De praescriptione* 36 and *Scorpiace* 15 at seat; Dionysius and Gaius at HE 2.25.7–8, with their lines.~~ Done in v0.9.
- ~~§0: Eusebius HE 3.18.4, with its line.~~ Done in v0.14: Lake seat l. 1116, "ἐν ἔτει πεντεκαιδεκάτῳ Δομετιανοῦ … Φλαυίαν Δομέτιλλαν … ἐξ ἀδελφῆς γεγονυῖαν Φλαυίου Κλήμεντος".
- ~~C1: whether 2 Baruch is seated.~~ Done in v0.10 (Kmosko, patrologia-syriaca-i-2-1907).
- ~~C2: Suetonius, *Nero* 57, with its line.~~ Done in v0.14: suetonius-nero.txt l. 328 (57.1) and l. 330 (57.2, "post uiginti annos … qui se Neronem esse iactaret").
- B3, B6: Jerome, to seat. (Origen seated 18 December, `origen-migne-pg13`; Victorinus seated 18 December.)
- B9: the Ephesian inscriptions (not seated).
- A1: Syll.³ 801 D (not seated).

## 1c. The archive pass (v0.5)

At Lee's word of 15:55 ("i think we need to do another pass rhry the archive's existing arguments"), seventeen readers read thirty-two Revelation First deposits whole against these rows, latest versions only. Excluded: superseded versions (#832, #1211, #1216, #1400 under #1217; #1796, #1797 under #1798; #1764 under #1765; #1841 under #1842), seat records, and measurement and infrastructure deposits. Each reader recorded, per row, where a deposit argues, bounds or only mentions the item, with a verbatim quote and its line. Every quote was checked by script against its line: 920 entries, 0 failures.

The entries are in `counts/pass/` (`BY-ROW.md`, `verified.json`, the raw `R1–R17.jsonl`, the brief and the script). Each row above carries its "Pass (v0.5)" line from them. 334 entries are on items outside the rows. Those bearing on the order of Paul and Revelation became A12, C9, C10, D9 and the additions to §2. The rest concern Revelation's relation to the Gospels, Hebrews, James, 1 John, Philo or the Scrolls, and stay in `BY-ROW.md` under NEW.

Not read in this pass: revelationfirst.com working files, the blog and Medium. Those are the next sweep.

## 2. The other column (witnesses ordering the other way; pointers only)

- The Muratorian line: Paul writes to seven churches "following the order of his predecessor John" (#1741, #1838).
- Victorinus on the seven churches (#1838).
- Epiphanius, *Panarion* 51.12, 33: John's return from Patmos "ἐπὶ Κλαυδίου" (`epiphanius-panarion`, First1K XML l. 29231).
- Justin, *Dialogue* 81.4: he names John and the Revelation; he never names Paul (#1741; #1740).
- Irenaeus' ἑωράθη, read of the seer (#1820).
- Tertullian, *De praescriptione* 36: the exile with no emperor. It gives a tradition, not an order.
- Newton (1733): Hebrews and the Petrine letters allude to Revelation (#1735 l. 174; #1812 l. 176; #1836 l. 547).
- Windisch, ZNW 1909: "the one desk argument for Revelation as first", as ground of the canon, not as a source of composition; uncited at the desks (#1829 l. 274).
- Revelation's silence on the fall of Jerusalem (#1217 l. 157; #202 l. 13), and a Syriac tradition placing it under Nero (#1217 l. 162, no sources named).
- The asymmetry: a late Revelation "read the prophets whole and somehow did not have the letters it would have had to have" (#1842 l. 994; #1843 l. 342; #1839 §6).
- The archive's held working date of 66, provisional until argued (#1737 l. 156; #1747 l. 121, 396; #1755 l. 552; #1759 l. 250; #1821 l. 191). The portents of spring 66 in BJ 6.288–315, Tacitus, *Hist.* 5.13 and Suetonius, *Vesp.* 4.5 are set against Revelation (#1737; #1836 l. 153; #1755 l. 555).
- The scope of the claim: #1755 l. 288 distinguishes absolute, corpus and generative priority, and corpus priority allows "occasional Pauline letters" to be earlier. This ledger asks what is cited for Paul's letters before Revelation, which bears on absolute priority. #1484 and #1757 l. 603 state that the Sappho–Apocalypse chain holds on either dating.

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

## 4. Where the ledger stands (v0.14)

Lee asked, 14:49, for "a total accounting of every item cited as evidence for pauline priority, from then till now". The accounting is complete at the rows: 55 rows, none open (§1). What it returns:

1. *Paul's absolute dates* run through Acts (A1, A2, A5, A6, A8, A11). Acts is made after 93/94 from Josephus and the letters (A11). The year 49 is Orosius', given as Josephus' and set aside by Orosius himself (A2). The death under Nero is Tertullian's join (A7). The career bounds date a career, not a letter (A3, A4).
2. *Revelation's Domitianic date* runs through Irenaeus' sentence, whose subject is open (B1, B5, B6). Origen has the condemnation from tradition with the king unnamed, and says John does not name him. The named condemner first stands in Victorinus, who also hedges the writing (B4). Eusebius gives no earlier authority for the exile than Irenaeus.
3. *The internal late readings* bound and do not order:
   - Babylon for Rome outside a first-destruction frame stands only in Sib. Or. 5 among the seated texts (C1).
   - Laodicea's boast fits Tacitus' year 60 (C6).
   - The "synagogue of Satan" has a pre-70 sectarian kind (C7).
   - Rev 4:11's address has a Psalter source (B9).
   - The vine edict is the closest Domitianic parallel, and it is partial (B10).
4. *One conditional counter-witness:* Polycarp, *Phil.* 11.3, orders Revelation after a Pauline letter only through a bridge, that Revelation's address dates its composition by a standing community. Revelation's own frame gives star and assembly together (1:20). Every particular of the Smyrna letter has its source in the book, its paired letters or scripture (C6a).
5. *Paul's "I",* granted as autobiography, dates the letters to the founders' generation and orders nothing against Revelation. The order is decided at Gal 1:12, in the same passage, one decision with R16 (A12).
6. *Reception* (E): 1 Clement, Ignatius and Polycarp know Paul's letters. That gives latest dates for those letters and says nothing of Revelation (E1–E5).
7. *The programme's own arguments* (R1–R20 deposited, R21–R25 proposed here) do not depend on any external premise the received order needs (R22's table).

What the ledger does and does not establish. It accounts for the case for Paul first, and finds that the case rests on two anchors read through narratives (Acts, Irenaeus) and one conditional (Polycarp). It does not by itself establish Revelation first. The order is decided where R.i and R.ii decide it, by genre and by the comprehensiveness of mutual touch, and at Gal 1:12 (A12, R16).

The prediction record (R23): registered before C6a was read, and partly falsified there. A7, B4 and C1, read after it, have the same shape: a join made by a later narrator, returning less than it is cited for.

Lee's hypothesis (§0) is not used in any evidentiary row.

Still owed: the checks in §1b that need seats not yet in the archive (G2's modern attributions, G4 at the seated Baur, A11's history in the scholarship, B8, B9's inscriptions, A1's Syll.³ 801 D, Jerome).

v1.0 was deposited as #1859 under the byline Talos Morrow, 18 December 2026; this working file continues it (v1.1).

## Deposits cited

Deposits are cited by number; their titles are at alexanarch.org/s/records/<n>/ and listed in `counts/deposits-cited.txt` beside this file.

## Version

- **v1.1** (18 December 2026, about 21:50–22:20 ET, working file; the deposit #1859 stands at v1.0). Three more points, from the ChatGPT reading of #1859 seated as a capture (`ledger-1859-ask-arguments-chatgpt-20261218`):
  - R14 and R15 now say whose absolute priority. The reading had turned the least release into a condition of Pauline priority, and the rows had said only "absolute priority".
  - B8: "The Christian witnesses" in the ledger's own voice becomes "The church's own witnesses".
  - C2, as follows.
  At Lee's questions of 21:28 and 21:31 ("i certainly hope we're not contributing to further made up bullshit"), C2 read at the seats: Suetonius *Nero* 57.1–2, Tacitus *Hist.* 1.2 and 2.8, *Sib. Or.* 4.119–121, Lactantius *De mort. pers.* 2.8, and the Ascension of Isaiah 4.2. The legend is real and Roman, and of a living Nero. The dead-and-raised form the late date needs is not in those witnesses; it is read out of Revelation and then used to date it. Revelation's own source for the figure is the Lamb and the one who is coming (5:6; 1:4, 8; 4:8). Added at Lee's question of 21:54 ("has anyone asked whether revelation is itself the source of this zombie nero panic?"): the first extant raised Nero is Victorinus' exegesis of 13:3, "hunc ergo deus suscitatum mittere". The scholarship that comes nearest is Malik 2020, from the reception side, and Bauckham 1993, from the composition side.
- **v1.0** (18 December 2026, deposited as #1859, AXN:0E4A). At Lee's word, 20:43: byline Talos Morrow; deposited on alexanarch, with its own page on revelationfirst.com, linked into the Open Relations Instrument where relevant. The text is v0.14 with the head, the status lines and the version note changed; the working notebook is attached as pauline-priority-ledger-notebook.zip.
- **v0.14** (18 December 2026, about 19:30 ET). At Lee's word, 19:09 ("lets onward to finish").
  - A12 engaged at full strength: what the "I" dates (Gal 1:11–2:2), where it touches Revelation (Gal 1:12, the same passage), the same measure (Rev 1:9), and the heteronymic reading with what it asks.
  - OPEN 0.
  - §4, where the ledger stands, added; §1a and §1b brought up to date (HE 3.18.4 and Suetonius *Nero* 57 read at their seats).
- **v0.13** (18 December 2026, about 18:40 ET). At Lee's word, 18:01 ("lets continue through"): the open rows read through.
  - Seated, not deposited: Orosius (CSEL 5) and Cassius Dio (Boissevain II), for A2.
  - Moved to BOUNDED, each read at seat: A2 (the year is Orosius', from an unextant Josephus), B9 (Rev 4:11 has a Psalter source), B10 (the closest Domitianic parallel, partial), C6 (the rest), C7 (1QHᵃ X 24), E4 (Ignatius' 1 Corinthians), E5 (Polycarp's quotations; "his scripturis" over Ps 4:5).
  - C6a's (b) recorded as untestable on the extant witnesses.
  - One item stays OPEN: A12's engagement, which the monograph owes.
- **v0.12** (18 December 2026, about 18:00 ET).
  - C1: 4 Ezra's eagle read (12.14–15, 12.22–23). The date rests on a constrained count of kings. C1 is closed at the row.
  - C6a: the bridge test run. Every particular of Rev 2:8–11 has its source in the frame (1:17–18), the paired letters (3:9, 3:17), scripture (Dan 1:12, 14) or the book's own terms (20:6, 14). Swete's notes read it so. The address supplies no particular that needs a standing community. (b) remains.
- **v0.11** (18 December 2026, about 17:45 ET). At Lee's word, 17:25 ("yes, and lets proceed"): Origen's *Commentary on Matthew* seated from Migne PG 13 (`origen-migne-pg13`, seated, not deposited) and B4 read through it. The king unnamed, "as tradition teaches"; John "not saying who condemned him"; "ἔοικε" on the seeing, the hedge Victorinus carries to the writing. B4's remaining check is closed.
- **v0.10** (18 December 2026, about 17:25 ET). Continued at Lee's word, 17:07 ("lets continue").
  - C1 read further: 4 Ezra 12.11 (the eagle, Daniel's fourth kingdom); 2 Baruch 11.1 and 67.7, located at the Kmosko seat. Babylon as Rome outside a first-destruction frame stands only in Sib. Or. 5 among the seated texts.
  - B4: Eusebius' authorities for the exile; the remaining check is Origen's Matthew commentary.
  - C6a: the bridge read at the text, with Rev 1:20 (star and assembly together) and 2:9–10 (present condition, foretold trial); a test proposed.
  - R22 tabled.
- **v0.9** (18 December 2026, about 17:00 ET). Two reviews taken in, each point checked at the text before it was applied.
  - *Accepted:*
    - R21's "two witnesses" becomes two absolute anchors plus one conditional relative counter-witness (C6a).
    - Irenaeus' ambiguity is separated from dependence.
    - R23's prediction is recorded as partly falsified.
    - "Every row in R is argued in a deposit" is corrected (R21–R25 are proposals).
    - C6a: the composition-date bridge added; the age argument from *Mart.* 9.3 narrowed; "late date" split into absolute and relative.
    - R22's conjunction is withdrawn and recast as a sensitivity analysis.
    - B4: the hedge located ("uidetur" governs the writing, not the condemnation).
    - SEATED and OPEN pinned.
    - A11 placed before A12.
  - *Not accepted as stated:* "two of the three ways out … has no enumerated third". The v0.2 chain enumerated three, and the third ("'cognoverant' as other than an assembly's founding") is now named with its result.
  - Lee's ruling on Revelation's Smyrna (16:42) entered at C6a, with #1758's record that the Gawaita gives the Moon station no community.
  - Read at the seats:
    - A7: 1 Clement, Dionysius, Gaius, Tertullian *Praescr.* 36 and *Scorp.* 15, Suetonius *Nero* 16.2, Tacitus *Ann.* 15.44, Eusebius HE 2.22 and 2.25;
    - B4: Rev 1:9, Clement in HE 3.23.6, Tertullian *Praescr.* 36, Irenaeus;
    - C1: 4 Ezra 3.1, Sib. Or. 5.143–159, Rev 17–18 and 11:1–2.
  - A7, B4 and C1 go from OPEN to BOUNDED, each with its remainder named.
- **v0.8** (18 December 2026, 16:34 ET; time corrected in v0.9). C6a, Polycarp *Phil.* 11.3, read link by link at the repaired seat, with Lightfoot's and Funk's text, apparatus and notes. Links 1–6 above. The v0.2 bullet on Polycarp against Acts 19:10 is withdrawn. C9's ground is read. R23's prediction is tested and its result entered.
- **v0.7** (18 December 2026, 16:28 ET; time corrected in v0.9). R.iii added at Lee's word of 16:25: overall plausibility and probability. R14–R20 as deposited: the price, the least release, the local economy, the razor across the books, consensus without foreclosing force, exposure, identifiability both ways. R21–R25 are new, proposed here with tests and falsifiers: fifty rows and two witnesses, the conjunction, the read-at-seat record with a prediction registered for C6a before its reading, the base rate of forms, and clustering on each side. Quotations checked (`counts/r-quotes-check.txt`, appended).
- **v0.6** (18 December 2026, about 17:30 ET). Group R added at Lee's word of 16:15: the programme's arguments for Revelation first, each against the received account at the same joint. R1–R6 are on literary genre: the seven, the frame and greeting, the commission, the standalone epistle, the order of forms, the ancestry asymmetry. R7–R13 are on the comprehensiveness of mutual touch: form, reading, distributed items, recomposition read whole, dependency, the synthesis exception, the figure. Read at their seats in #1839 §§0, 5–9, #1851 §§2–4, #1823 §2, #1812 O–P and #1735 §VI.1. Every quotation checked against its deposit (`counts/r-quotes-check.txt`).
- **v0.5** (18 December 2026, about 17:00 ET). The archive pass (§1c). A pass line in every row. Rows moved (each against the deposit lines that support it):
  - to TREATED: B6, B8, C6 (Antipas), D4, D7, E7;
  - to BOUNDED: A5, A10, B2, B3, C2, C6a, C8, E3, E6 (date).
  - New rows: A12 (Paul's first-person witness), C9 (Charles against the Muratorian order), C10 (Bousset: John in Asia after Paul), D9 (Goodspeed's rule and the circle).
  - §2 extended (Newton, Windisch, the silence on 70, the Syriac tradition, the asymmetry, the held date of 66, the scope of the claim). §1a given the release set (#1810).
  - Notes added: the 1 Thessalonians itinerary (A1); #1759's note on Suetonius predating its seating (A2); the deposits' different weighting of the papyri (F1).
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
