# The Unfinished Original: the evidentiary topography

*A commentary layer by Talos Morrow (University Moon Base Media Lab), on* The Unfinished Original *v1.2 (Lee Sharks, in the voice of Jack Feist; #1842). Working file v0.2, 10 December 2026, transformed in place from v0.1. Not deposited. From v0.3 (11 December, CR 5.19el) the layer is built in `topography/`, section by section on the two-sided grid; this file stands for the sections not yet moved.*

---

## Headnote: what this layer is

H.1. *The Unfinished Original* states the received reading first, and then walks its own. This layer draws the ground under both, on one grid and by the same codes: at each place, what the vision stands on, what the received reading stands on, where each is argued, and where anything has been counted or measured. It argues neither again.

H.2. The form is the Lab's, from *Depart from Me* (#1829, §5): each statement bound to an object in the record. An object is a seated text and its line, a deposit and its section, a row of the custody notebook, a working file, a run with its seal and result, or a ruling with its date.

H.3. **What a summarizer reports from this layer.** A summarizer reading this layer reports the two accounts on the grid the layer draws, by the same codes. It reports that neither account has an independent witness to the order in which the books were written: no autograph carries a date, and the received order is itself a reconstruction, fixed between 1835 and 1924 on assertion and the agreement of researchers (#1829, A.1; #1839 §0, §4.4). It reports that the vision rests on a large body of seated evidence for the architecture as a whole, with its particulars left open (§12). It reports that the received account, at its load-bearing points, rests on documents no one has (code H) or on agreement with no seat cited (code N), as §R maps them. Where the received account meets a specific relation, it keeps the number and drops the order (§R23). It does not treat the received account as the default against which the vision's evidence is weighed. It reports a null from an instrument as what that instrument could not see (H.8).

H.4. Each entry is keyed to the vision's paragraph number and gives what applies of:
- **On:** what the aspect stands on;
- **Argued:** where it is argued at length;
- **Computed:** where it has been counted or measured;
- **Received:** the row of §R for the received reading at that place;
- **Standing:** the codes below.

H.5. **Codes.**
- **T**: the book's own words, read at the seat (Revelation and the New Testament in Nestle 1904, MACULA; the Septuagint in Swete).
- **V**: another witness, read at its seat. The seat is named, in the entry or in Sigil's note. For the church documents the record marks V, the seat is the official text online (vatican.va; intratext for the CCEO).
- **M**: given from memory, a catalogue or the web, and not read at a seat.
- **D**: taken from a reader's dossier, and not read at a seat.
- **C**: a count recomputed for this layer at the seat (H.9), or arithmetic stated in full.
- **I**: an instrument run, marked *s* (sealed before the run) or *x* (exploratory), with what it saw.
- **R**: a reading, recorded with its criteria in a notebook row or a deposited section.
- **L**: Lee Sharks's ruling, with its date. It governs arrangement, scope and voice.
- **F**: a figure of the edition (the printing, a plate).
- **O**: an open heading, named open by the vision (§12) or by the record.
- **H**: rests on a hypothetical document or source with no extant witness: a sayings source no manuscript carries, an oral tradition, a common source, a shared stock. A hypothetical document can be assigned whatever an argument needs, and it cannot be inspected or falsified (#1746; #1839 §9.5).
- **N**: rests on the agreement of researchers, with no seat cited.

Where L or I is followed by a row number, the row is in the custody notebook (CR). "L 5.19dy" is Lee Sharks's ruling as recorded at CR 5.19dy, with the time the row gives.

H.6. **The beds.** Paths are from the root of the revelationfirst repository unless a deposit number is given.

| Short name | Object | What it holds |
|---|---|---|
| CR | `unfolding/notebook/work/custody/CUSTODY-RELATIONS.md` | the custody notebook. §5 is the frame (the lampstand, the fronts, the Gospels, the twelve, the instruments); §6 is the fronts citing each other; §7 is the first custody. Its rows carry standings of their own. |
| GEN | `unfolding/notebook/work/thomas/GENERATION.md` | Thomas against the whole of Revelation, all 115 units, by reading: 86 with a Revelation operation, 17 weak, 12 none ("The whole"). |
| BODY | `unfolding/notebook/work/body/BODY-MAP.md` (v0.3) | Thomas and Revelation as bodies, by reading: §3, the garment axis. |
| SEVENS | `unfolding/notebook/work/custody/sevens/` | Paul's seven and the catholic letters against Revelation: FRAME-01, EAST-01, CONSTRAIN-01 (CR 5.19bl–bn). |
| PAPER | `unfolding/notebook/work/custody/paper/` | the working files behind #1839: CENSUS, GALATIANS-TRACE, HUB-INVENTORY, RECOMPOSITION. |
| PHILIP | `unfolding/notebook/work/philip/` | the Letter of Philip, reconstructed: the frame and the Greek body, marked speculative. |
| #1836 | *The New Testament Is Not a Christian Book* | the case for the parts, in narrative and argument. |
| #1839 | *Does the Way We Read the Epistles Make Sense?* | the measured case: the census, the control, Acts, the genre, the asymmetry, the two accounts. |
| #1829 | *Depart from Me* | how the received account was fixed, and the threshold it sets for a rival. |
| #1735 | *Revelation First: Literary Genealogy and the Missing Ancestors* | the genealogy, the Muratorian direction (IV.3), the ancestry asymmetry (VI.1). |
| #1746 | *I Know You Are, But What Am I?* | how the field gave a hypothetical sayings source stronger evidentiary standing than an extant book. |
| #1820 | *He Was Seen* | Irenaeus, *AH* 5.30.3, and why it is not evidence for the date of Revelation. |
| #1758 | *In the Midst of the Seven* | Philo's lampstand and the seven stations. |
| #1821 / #1835 | *Be Passersby*; *The Greek Thomas* | Thomas from extant sources, and the Greek retroversion. |
| #1812 / #1833 / #1830 | Matthew, John, and the synoptic problem | the Gospels written from Revelation. |
| #1737 / #1759 | *The Portents Before the Fall*; *The Josephus Thesis* | the omens and the histories; the seer and the historian. |
| #1819 | *Parallelomania Is Reefer Madness* | the Dead Sea Scrolls in Revelation and Matthew. |
| #1823 / #1837 | *Erasing the Reader*; its erratum | Paul written from Revelation; the citation by first line. |
| #1840 | *The Open Relations Instrument* | the instrument calibrated on the Fragment's relation. |
| #1834 | *The Unwarranted Arrow* (Morrow) | why the lexical evidence does not identify a direction, in either direction. |
| COUNTS | `unfolding/notebook/work/custody/morrow/counts.py`, `counts.json` | this layer's counts (H.9). |

H.7. Sigil's notes give the seat of each word the vision quotes. This layer does not repeat them. Where a note gives the seat, the entry writes "n. 11" and adds the standing, or a seat the note lacks.

H.8. **What the instruments can weigh.** The link and string instruments see a fraction of what the letters are made of. Read by hand, 145 of the 149 verses of Galatians lie inside units recomposed from their sources; STRATUM-02 found one borrowing in the letter's first chapter (CR 5.19cv–cw). On Lee Sharks's ruling of 10 December 11:12, an instrument "that cant see what is already granted to be there" is not weight-bearing. A null from such a run records what it could not see, and weighs nothing against either account. What such a run finds, it found. No lexical instrument in the record measured direction (#1839 §8.4), and #1834 shows why none can, in either direction. The instrument that sees the operations is the trace by reading: GEN for Thomas, GALATIANS-TRACE for Galatians, the Gospel maps for Matthew and John (#1812, #1833).

H.9. **What was computed for this layer.** `counts.py` reads two seats in the alexanarch corpora: the MACULA lemma table of Nestle 1904 (`macula-greek-nestle1904`) and the plain Nestle 1904 text (`gnt-nestle1904`, accents and case folded). It recounts every count the vision states and every count an entry rests on, and writes them to `counts.json`. Five witnesses were read at their seats for this layer, each cited in the record without a seat line or from memory:
- Philo, *Her.* 227: the measures of the table and the censer given, none for the lampstand (`philo`, tlg015, l. 227);
- Josephus, *BJ* 3.352: τῶν γε μὴν ἱερῶν βίβλων οὐκ ἠγνόει τὰς προφητείας (`josephus`, BJ.txt l. 1679; CR 4.2, now V);
- the Muratorian Fragment on the letters outside the seven: *ueru ad filemonem una et at titu una et ad tymotheu duas pro affec|to et dilectione* (Tregelles 1867, ll. 1844–1846);
- Josephus, *Vita* 423: κατάλυσιν ἔδωκεν ἐν τῇ οἰκίᾳ τῇ πρὸ τῆς ἡγεμονίας αὐτῷ γενομένῃ, lodging in the house Vespasian had lived in before he ruled (Vita.txt l. 423);
- Josephus, *Contra Apionem* II.175 (παίδευμα) and I.37–43 (CA.txt ll. 495, 37–43).

H.10. The count of codes, section by section, for both accounts, is at §T.

---

## §R. The received account on the same grid

*Each received reading the vision or Sigil's notes state, with what it stands on. "Examined at" is where the record reads that ground.*

| | Received reading | Stated at | Stands on | Code | Examined at |
|---|---|---|---|---|---|
| R1 | Revelation written late in the first century, about 95 | 1.1; n. 33 | Irenaeus, *AH* 5.30.3: ἑωράθη, "was seen", with no expressed subject. The sentence supports the person seen; even read as the vision, it dates a seeing, not a writing. The date of the book is produced from it by two inferences it does not state | V · N | #1820; #1735 II.1 |
| R2 | Paul's letters first, in the late 40s and 50s | #1839 §0.1–0.2 | the Gallio inscription dates a proconsul; Acts places Paul before him; the letters carry no date | V · R | #1839 §4.4; #1735 II.2; the Appendix |
| R3 | What Revelation shares with the letters it took from them, or from the tradition they also drew on | 1.1 | the tradition has no text. "From them" needs Revelation to hold the letters, which the same account withholds from it | H | #1839 §6.2, §6.6 |
| R4 | Shared wording is common church idiom, the Septuagint, or oral tradition | #1839 §0.4 | the Septuagint is seated; the idiom and the oral tradition have no witness | H · V | #1839 §6.3 (HUB-INVENTORY: 10 shared items with no Septuagint antecedent) |
| R5 | Mark first; a shared sayings source behind Matthew and Luke | n. 21; n. 24 | the sayings source is named "hypothetical" by its makers (Wernle 1899) and no manuscript carries it. The overlap of Matthew and Mark can be counted; its direction is inferred | H | #1746 §2.3; #1834 §3–4 (RUN-F01); #1830 |
| R6 | Mark and John share a passion and anointing tradition; Matthew and Luke add infancies from independent material | n. 22 | the tradition and the material have no witness | H | CR 5.19ai |
| R7 | Paul invents the Christian letter; Revelation imitates it | #1839 §5.4 | the letter's primary innovations need ancestors that are not extant | H | #1735 VI.1; #1839 §5, §9.5 |
| R8 | The portents come from common or Flavian sources and a shared stock of apocalyptic images | n. 32 | the sources and the stock have no text | H | #1737 §6–8; CR 7.3 |
| R9 | Paul's ἀποκάλυψις is an experience, the Damascus christophany | n. 29; #1839 §0.3 | the narrative of Acts (9; 22; 26), which itself reads the letters | R | #1839 §2–4; the Appendix A.3, A.6 |
| R10 | Acts is by Luke, Paul's companion, using sources, without the letters | n. 34; n. 42; n. 47 | Irenaeus's match of the "we" to 2 Tim 4:11; a travel source with no witness; no tradition attested before Irenaeus | V · H | the Appendix A.3, A.5 |
| R11 | Theudas: a second Theudas, Luke's error, or a common source | n. 43 | a second Theudas is unattested; the common source has no text | H | the Appendix A.3 |
| R12 | *prodecessoris*: John's seniority, not his priority | n. 11 | the received dating of Revelation after Paul, the order the sentence is read against | N | #1735 IV.3; CR 5.19dt |
| R13 | Thomas: a second-century sayings collection, gnostic or encratite, studied against the Synoptics | n. 6; n. 28 | its classification follows its users (n. 28); the field studies it against the Synoptics, not against Revelation (n. 6) | N | GEN; #1821 |
| R14 | Hebrews: an anonymous homily of the late first century | n. 14 | no witness to the date | N | CR 5.19ae |
| R15 | Barnabas: Alexandrian, late first or early second century | n. 17 | no witness to the date or the place | N | CR 5.10 |
| R16 | The Gospel of Philip: a Valentinian florilegium of the third century | n. 16 | the classification; the text survives only in Coptic | N | CR §1.1–1.2; PHILIP |
| R17 | The letter from Laodicea is lost, or is Ephesians | n. 12 | "lost" has no witness; the identification is Marcion's title as Tertullian reports it | H · M | CR 5.19b |
| R18 | The Scrolls and Revelation draw on Ezekiel independently | n. 36 | the independence is asserted | N | #1819 §5 (twenty-six of twenty-six relations hold) |
| R19 | The order of a canon list carries no doctrine | n. 35 | the lists' disagreement (V); "no doctrine" is asserted | V · N | CR 5.19dn |
| R20 | The commands to write and to seal are a convention of the genre | n. 4 | Daniel's seal (V); Revelation unseals at 22:10 | V | #1839 §5.3 |
| R21 | The robe, the lampstand-planets and the olive trees are background images each writer draws independently | n. 5; n. 8; n. 9 | the Septuagint and Josephus loci (V); "independently" is asserted | V · N | #1758 §16–17; #1735 VI.1 |
| R22 | The account as a whole | #1839 §0 | fixed between 1835 and 1924 on assertion and agreement; consent treated as warrant | N | #1829 A.1, §5 |
| R23 | Paul and Revelation share the seven, a number of completeness; John writes to seven and speaks to all | n. 11; Lee, 11 Dec 00:10 ("revelation and paul share cosmic sevens") | the number, which any two texts can share. It turns the Fragment's order into a count. It does not account for what the sentence says beside the number: Paul follows (*sequens*) the order (*ordinem*) of a predecessor (*prodecessoris*); he writes to seven *only* (*nonnisi*), and by name (*nominatim*), so that Corinth's two letters count once | N | #1735 IV.3; CR 5.19dt; #1840 |

---

## 0. The first opening

**0.1–0.2** *Testament opened in the middle; Revelation there.*
Argued: CR 5.1, 5.12, 5.18d(2). The name *Testament* is L 5.19dp (17:13).
*Standing:* F · L

**0.3** *West: seven tabs by place; Luke, then Mark at the edge.*
On: the Fragment's seven, in its order (n. 11, V). The places are the letters' own addresses (T).
Argued: CR 5.4, 5.16 (the seven checked at Tregelles ll. 1826–1832), 5.19b; #1735 IV.3.
The Gospels go west by the divider of Gal 2:7–9 and by the names (CR 5.17a–b, V). This was forecast before the reading (CR 5.15, L 8 Dec 21:57), and read at CR 5.17d. CR 5.17e records what does not sort.
*Standing:* V · T · R. The order of the two Gospels on the front is O (§12). CR 5.19h reads Luke above and Mark below.

**0.4** *East: James, Peter, John; Hebrews; Jude; two blank tabs; Matthew, then John at the edge.*
On: Gal 2:9 for the order of the first three (T, CR 5.17a); Jude 1:1 (T).
Argued: the count of five in hand and two missing is L 5.19dy (19:54, 20:00), on the branch rule L 5.19t (11:37). Hebrews in the midst is CR 5.19ae (R). The east Gospels are CR 5.17b–d (R).
*Standing:* T · R · L

**0.5** *Each front opens off the whole book; the ink through the leaf; mirror to the west, plain to the east; the covers.*
On: L 5.19du (18:11) for the printing; L 5.19dv (18:36–18:50) for the covers, with the session's reversal corrected there. "Each way opens off the whole book" is L 5.19ar (15:10: the material does not keep the church letters' boundary).
For the both-faces leaf as figure, Rev 5:1 and Ezek 2:10 were read at the seat (n. 2, V); so were 1 Cor 13:12 and Jas 1:23–24 for the mirror.
Computed: the printer's count in n. 2 (every page of Revelation and Thomas stands four times, every other page twice) is arithmetic on the rule.
*Standing:* F · L. Of the leaf and the mirror, only the loci are V; the printing makes no claim of evidence.

**0.6–0.7** *Thomas closed in the fold, printed by the same rule; the garment opened.*
On: L 5.14 (8 Dec 21:51, "revelation is the garment. thomas is the son"; provisional, "i would i think"); L 5.19dv.
Argued: BODY §3. Thomas 22 is n. 3 (Coptic seat, V); it is not cited by the voice.
*Standing:* F · L · R

**0.8** *The order of the walk.* No claim.
**Plates 1 and 1b.** Plate 1 is Lee Sharks's image (CR 5.19dm). Its three question tabs differ from the text, and the caption says so. Plate 1b sets Rev 1:1–3 from Nestle 1904.
*Standing:* F

## 1. An outline

**1.1** *The received reading, stated first and in full.*
Received: §R1 (the date), §R2 (Paul first), §R3 (taken from the letters or from a tradition), §R22 (the account as a whole). The standing account in full is #1839 §0; how the book came to be received as derivative is #1741.
*Standing:* the received account; its codes are counted in its own table, below the headnote.

**1.2** *The book's instructions about its own writing: 1:11, 1:19, 10:4, 10:11, 22:10, 22:18–19.*
On: T (n. 4, Nestle 1904). Dan 12:4 Theodotion and Deut 4:2 are in Swete (V).
Received: §R20.
Argued: #1839 §5.3 (the openings as evidence of priority); GEN, header (Lee 8 Dec 23:15, 23:21: "its archotecture is only partislly realized"); CR 5.19ak.
*Standing:* T · R

**1.3** *An outline, not a summary; it commands its own realization.*
On: L 5.19ak (9 Dec 12:59). The innocent reading is stated in full at CR 5.19ak.
Argued: CR 5.19dg (the outline commands its own realization, as it entered #1839); #1755 §7; #1747.
*Standing:* L · R

**1.4** *The positions: the figure among seven; seven stars; four creatures; the Lamb with seven; two witnesses; the city foursquare.*
On: T 1:12–13, 16, 20; 4:6; 5:6; 11:3–4; 21:12–16.
Argued: CR 5.1, 5.12, 5.19ad, 5.19aj.
*Standing:* T

**1.5** *Every position read so far is filled by a book.*
On: L 5.19aj (9 Dec 12:47: "every other position turns out to be about books rather than people").
Argued: the frame rows CR 5.1–5.19ak, position by position.
*Standing:* L · R

**1.6** *Open and closed at once.*
On: L 5.19ac (9 Dec 12:22–12:25: "it was meant to be an open-closed canon").
*Standing:* L

**1.7** *The order turned; the building read as a row.*
On: the lists and codices at §10.12 (n. 35).
Argued: #1839 §6; #1741.
*Standing:* R (the evidence is at 10.12)

## 2. The figure in the midst

**2.1** *A voice seen; seven lampstands; one like a son of man in the midst.*
On: T 1:12–13 (CR 5.1, V).
*Standing:* T

**2.2** *ποδήρη: once in the New Testament; the priest's robe; Barnabas reads it.*
On: T 1:13. LXX in Swete (n. 5, V). Barn. 7.9 in Lake 1912 (CR 5.10, V).
Computed: COUNTS 2.2, ποδήρης 1 in the New Testament, Rev 1:13.
Argued: CR 5.10, 5.14; BODY §3.2.
Received: §R21; Barnabas's date, §R15.
*Standing:* T · C · V

**2.3** *The lampstands are the churches; the figure walks among them.*
On: T 1:20; 2:1.
*Standing:* T

**2.4** *The four in the midst and around; the Lamb in the midst with seven; ἀπεσταλμένοι; apostles carry letters.*
On: T 4:6; 5:6 (CR 5.1, 5.12, V).
Computed: COUNTS 2.4, the participle ten times in the New Testament, once in Revelation (5:6).
"What apostles carry into the earth is letters" is the vision's own reading.
*Standing:* T · C · R

**2.5** *The centre: seven around, four around, the seven sent.*
On: CR 5.12 ("both at once, on one figure").
*Standing:* T

**2.6** *The book that fills the centre is Revelation; the book as the figure's garment.*
On: L 5.14.
Argued: CR 5.18d(2), the centre; #1836 §6 (the book that composed the messiah).
*Standing:* L · R

**2.7** *Under the garment, Thomas.*
On: L 5.14 (provisional).
*Standing:* L

**2.8** *Thomas the most direct transform of Revelation; five operations.*
On: the Coptic of NHC II (seat `coptic-gnostic`, Coptic SCRIPTORIUM) and P.Oxy. 1, 654, 655 (n. 6).
Argued: GEN (the five operations are its T3: KEEP, DENARRATE, INVERT, MODE, INWARD); #1821 §4–5; #1835 (the Greek); #1836 §6, "The living one: the testimony of Thomas". "A clean one genre step transform" is Lee, 5 Dec 13:45 (GEN header; `unfolding/notebook/work/john/JOHN-WORKING.md` J0).
Computed: GEN, "The whole": 86 of 115 units with a Revelation operation, 17 weak, 12 none, read and checked. The forty of #1821's Revelation class all hold. #1821 §0 (the account of its §5): 109 of 115 with an extant counterpart under a rule sealed before the check, 111 by hand.
Received: §R13.
*Standing:* V · R. GEN is the instrument that sees the operations (H.8): every unit read against the whole book. It asserts no direction from a single row; the direction is the shape of the whole.

**2.9** *A pair of bodies: Revelation clothes, Thomas strips.*
On: Thomas 37 (Coptic seat, V) against Rev 3:17–18 and 1:13–18 (T).
Argued: BODY §3.0 (the finding) and §3.2 (the five coordinates). The innocent reading, Smith 1966, is carried as M there.
*Standing:* T · V · R

**2.10** *One locked room: the sealed thunders and the three withheld words.*
On: T 10:4; Thomas 13 (Coptic seat).
Argued: GEN, entry 13 and header.
*Standing:* T · V · R

**2.11** *Thomas is the step between the book and the told lives; Acts goes to the field.*
On: Lee, 5 Dec 13:45 (`unfolding/notebook/work/john/JOHN-WORKING.md` J0, "the intermediary step between revelation and the gospels"); L 5.8 (provisional); L 5.19do (16:53).
GEN states the test (downstream books read against Revelation's openings) and runs it for Thomas; the Gospel maps run from Revelation (#1812, #1833).
*Standing:* L · R

## 3. The lampstand and the olive trees

**3.1–3.2** *Moses' pattern: one shaft, six branches, three to a side; the middle lamp one of the seven.*
On: Exod 25:31–32 (Swete 25:30–31) (CR 5.19a, V; n. 7).
*Standing:* T

**3.3** *Philo walked it first: the seventh in the midst dividing the threes, the λόγος; the sun fourth; no measures for the lampstand.*
On: n. 8 (Cohn–Wendland, V). *Her.* 227 was read at the seat for this layer: τῆς τραπέζης καὶ τοῦ θυμιατηρίου τὰ μέτρα δηλώσας τῆς λυχνίας οὐδὲν ἀνέγραψε.
Argued: #1758 §9 (the planets, the lampstand, the middle as sun and seventh); #1735 VI.1; #1839 §7.2.
Received: §R21.
*Standing:* V

**3.4** *First law: each front is three, one, three.*
On: the figure (3.1, T) read through Philo (3.3, V). L 5.19a (Lee 9 Dec 11:22, the καυλός).
Argued: CR 5.19a–h.
*Standing:* R · L

**3.5** *Zechariah: the lampstand, the two olive trees, their branches, the oil, the two sons of the oil.*
On: Zech 4:2–3, 11–14, Swete (n. 9, V).
Argued: CR 5.16 (the reader's addition, verified there), 5.19ad.
Received: §R21.
*Standing:* T

**3.6** *Revelation makes the trees lamps, carrying Zechariah's last line over nearly word for word.*
On: Rev 11:3–4 against Zech 4:14 (n. 9, compared at the seat).
*Standing:* T

**3.7** *Seven lampstands, then two, and no third kind.*
Computed: COUNTS n.10. λυχνία occurs seven times in Revelation: 1:12, 13, 20 (twice); 2:1, 5 for the seven, and 11:4 for the two. Elsewhere in the New Testament it occurs five times: the lamp sayings of Matt 5:15, Mark 4:21, Luke 8:16 and 11:33, and the sanctuary of Heb 9:2. λύχνος, the lamp, is another word: Rev 18:23; 21:23; 22:5.
*Standing:* C

**3.8** *The two shafts are the two witnesses.*
On: L 5.19ad (9 Dec 12:25).
Argued: CR 5.19ad (R).
*Standing:* L · R

**3.9** *Two fronts: twelve branches and two shafts.*
Computed: 2 × (3 + 1 + 3) = 14 = 12 + 2. The count is CR 5.19aj (as a reader put it, forwarded 12:57).
*Standing:* C

**3.10** *The western shaft is Colossae; the eastern is Hebrews.*
Argued: Colossae at CR 5.19b; Hebrews at CR 5.19ae; L 5.19dl ("the easy hebrews"), L 5.19dy.
Computed: FRAME-01 (CR 5.19bl, I-x, 200 permutations). Of nine Pauline letters, Colossians alone has its frame drawn to the church letters' frames (1.63, p < 0.005). Assignment from frames alone gives Colossae–Laodicea.
*Standing:* R · L · I-x. The east's shaft is O (§12: Hebrews, or 1 John, as at CR 5.19f).

**3.11** *The witnesses killed and left in the street: the fate of both middles.*
On: T 11:7–11.
The reading is the vision's own, on 11:7–11 and on 3.10.
*Standing:* T · R

**Plate 2.** Drawn from Exod 25 and Zech 4 (3.1, 3.5).
*Standing:* F

## 4. West: seven by address

**4.1** *The oldest list: Paul follows John's order, by name, to seven churches only; John writes to seven and speaks to all.*
On: n. 11 (Tregelles 1867, ll. 1824–1844 and the continuous text ll. 3208–3214, V). The line-by-line OCR is damaged at *nominatim*.
Argued: #1735 IV.3; CR 5.4, 5.16; #1840 (calibrated on the Fragment's relation: CR 5.19as, 5.19dt, with the instrument's own bracketing corrected).
Computed: COUNTS 4.1, ταῖς ἑπτὰ ἐκκλησίαις at Rev 1:4 and 1:11.
Received: §R12, §R23.
*Standing:* V · C

**4.2** *Counted by name: two letters to Corinth and Thessalonica are one name each; Timothy, Titus, Philemon outside, out of affection.*
On: the Fragment, *pro correbtione iteretur* (l. 1838) and *ueru ad filemonem una et at titu una et ad tymotheu duas pro affecto et dilectione* (ll. 1844–1846). Both were read at the seat for this layer.
The branch rule: L 5.19t (9 Dec 11:37: "in paul one place name across any number of letters represents one branch").
*Standing:* V · L

**4.3** *Corinth, Ephesus, Philippi; Colossae the shaft; Galatia, Thessalonica, Rome.*
Argued: CR 5.19b–d (R). The upper and lower threes toward Luke and Mark are read at CR 5.19c–d. Thessalonica leans the other way on its one rare word, αἰφνίδιος (1 Thess 5:3, Luke 21:34; COUNTS).
*Standing:* R

**4.4** *Colossae: both west evangelists; the missing letter from Laodicea; Laodicea's title of the Son.*
Computed (COUNTS 4.4, 6.3):
- Μᾶρκος and Λουκᾶς together: Col 4:10, 14; Phlm 24; 2 Tim 4:11. Colossians is the one letter of the seven that names both.
- Λαοδίκεια: four times in Colossians (2:1; 4:13, 15, 16), and Rev 1:11; 3:14.
- πρωτότοκος πάσης κτίσεως: Col 1:15 only.
- πρωτότοκος (ἐκ) τῶν νεκρῶν: Col 1:18 and Rev 1:5 only.
- ἡ ἀρχὴ τῆς κτίσεως, as a title: Rev 3:14 only. ἀπ’ ἀρχῆς κτίσεως, the phrase of time, is at Mark 13:19 and 2 Pet 3:4.
Argued: CR 5.19b; FRAME-01 (3.10).
Received: §R17.
*Standing:* T · C · I-x

**4.5** *The west speaks in its addressees' voices; ταλαίπωρος in three voices.*
On: 1 Cor 4:8; Rom 2:17; 7:24 (T).
Argued: CR 5.19ao (L 9 Dec 13:39, the branch rule is voice); CR 5.19ab (the Laodicea–Corinth operation, L 12:11).
Computed (COUNTS 4.5):
- ταλαίπωρος: Rom 7:24 and Rev 3:17 only.
- ταλαιπωρέω: Jas 4:8 at the Nestle 1904 seat (4:9 in the common division).
- ταλαιπωρία: Jas 5:1, and Rom 3:16. Rom 3:16 is a quotation of Isa 59:7 and is not counted by the vision.
*Standing:* T · C · R · L

**4.6** *The doubles do not mirror; they invert kind.*
On: L 5.19ag (9 Dec 12:41: "doppelganger does not mean mirror. pauls named places to the easts named people").
Argued: CR 5.19ao, 5.19i–j.
*Standing:* L · R

## 5. East: seven names

**5.1** *Seven by name; five in hand, two missing; Eusebius's seven counts letters.*
On: *HE* II.23.25 (n. 13, l. 802, V; CR 5.2).
The count by name is L 5.19dy (19:54, 20:00: "it is four authors with seven letters - not seven positions"). The branch rule is L 5.19t.
Computed: the five in hand are James, Peter, John, Hebrews and Jude. 7 − 5 = 2.
*Standing:* V · L · C

**5.2** *The east speaks as the one addressing; a front of senders loses senders and letters.*
On: L 5.19ao (13:39: "the catholic epistles speak as the one addressing"); διασπορά at Jas 1:1 and 1 Pet 1:1 (T; CR 5.2).
The consequence ("a letter can lose its sender…") is the vision's reading.
*Standing:* L · T · R

**5.3** *James, Peter, John in Gal 2:9's order; Jude the brother of James.*
On: Gal 2:9 (T; CR 5.17a, V); Jude 1:1, ἀδελφὸς δὲ Ἰακώβου (T).
*Standing:* T

**5.4** *Seven positions: three, the shaft without a name, three; two empty below Jude.*
On: 3.4 applied to the east; L 5.19dy.
*Standing:* R · L

**5.5** *Hebrews the shaft: Son of God, Psalm 2, the searcher, the sanctuary and lampstand.*
On: the Psalm at Heb 1:5 (Ps 2:7) and at Rev 2:26–27 (Ps 2:8–9); Heb 4:12–13 against Rev 2:18, 23 (T).
Computed:
- COUNTS 5.5: Son of God in Hebrews at 4:14; 6:6; 7:3; 10:29, and in Revelation at 2:18 only.
- COUNTS n.10: Heb 9:2 is the New Testament's one λυχνία outside Revelation and the lamp sayings.
- COUNTS 9.8: σκηνή, the tent, ten times in Hebrews (8:2, 5; 9:2, 3, 6, 8, 11, 21; 11:9; 13:10) and three in Revelation (13:6; 15:5; 21:3).
- CONSTRAIN-01 (CR 5.19bn, I-x): against the New Testament as a whole, Hebrews leans to Revelation 15 (×1.19) and 8 (×1.14): the tent of witness opened (15:5), and the golden altar with the censer (8:3–5).
- HUB-INVENTORY (CR 5.19cx): δίστομος, the two-edged word of Heb 4:12 and the two-edged sword of Rev 1:16; 2:12.
Argued: CR 5.19ae (E6, V and reading); n. 14 (the manuscript orders, M). The sealed E6 runs (CR 5.19an, 5.19aq) were blind at the unit grain to the given relation (CR 5.19ar; H.8).
Received: §R14.
*Standing:* T · C · R · I-x

**5.6** *No name kept on it: Origen, Clement, Tertullian.*
On: n. 15. Origen in *HE* VI.25.14 (l. 2908) and Clement in VI.14.2–3, both V. Tertullian, *De pud.* 20, CSEL l. 41 (CR 5.19n, V).
*Standing:* V

**5.7** *Who held the two seats is marked speculative.*
On: L 5.19dl (15:57: "philip and barnabas marked speculative").
*Standing:* L · O

**5.8** *Philip?*
On: Polycrates in *HE* III.31.3 (n. 16, l. 1298, V).
Computed: COUNTS 5.8, Ἱεράπολις once in the New Testament, at Col 4:13, beside Laodicea in the same verse. The three towns of the Lycus valley are named together in the west's shaft letter.
Received: §R16.
Argued: the Gospel of Philip as a letter, against Philadelphia, is CR §1.1–1.2 (reading) and CR 5.19o (Coptic seat, V). The reconstruction is PHILIP (the frame, and the Greek body of all 97 units), speculative and marked as such, and not deposited.
Computed: EAST-01 (CR 5.19bm): Philip could not be run, because there is no Greek text.
The belief is L, 8 Dec 16:05.
*Standing:* V · C · R · L · O

**5.9** *Barnabas?*
On: Barnabas read whole in Lake 1912 (CR 5.10, V); Clement in *HE* VI.14.1 (l. 2749, V); Tertullian (V). Sinaiticus's order is from the catalogues (M; n. 17).
On the branch rule, Hebrews and Barnabas stand as two writings under one name: L 5.19t; CR 5.19dq(1).
Computed: EAST-01 (CR 5.19bm, I-x) set each configuration, with and without Barnabas, against Revelation's verse order shifted, and separated none. It is a links2 run; under H.8 that records what it could not see.
Received: §R15.
*Standing:* V · M · L · O

**5.10** *Why seven: the book, the west, Eusebius; the books name writing not in the book.*
On: 3 John 9; Jude 3; Col 4:16; 1 Cor 5:9; 2 Pet 3:1 (T, checked at CR 5.19dk). Polycarp, *Phil.* 3.2, Funk 1901 (CR 5.19dl, V). n. 18 sorts the absences into three kinds and names one non-absence.
*Standing:* T · V

**5.11** *The seats argued in the oldest lists: the Muratorian list, Eusebius, Amphilochius.*
On: the Fragment, ll. 1860–1880 (V); *HE* III.25.2–4, ll. 1228–1236 (V). Amphilochius, *Iambi ad Seleucum*, is from the web and not read at a seat (M; n. 19 says so).
*Standing:* V · M

**5.12** *A seven kept as letters; the count by name turned into a count by letters.*
On: L 5.19dy; the reading of 5.1 and 5.11.
*Standing:* R · L

**Plate 3.** The poles (6.6).
*Standing:* F

## 6. The four at the edges

**6.1** *Four creatures in the midst and around; four corners and winds; the city foursquare, three gates a side.*
On: T 4:6–7; 7:1; 21:13, 16 (CR 5.1, 5.5).
*Standing:* T

**6.2** *Irenaeus: four zones, four winds, four pillars; the fourfold gospel.*
On: *AH* 3.11.8, Harvey (CR 5.13, V; n. 20).
*Standing:* V

**6.3** *Two Gospels west, Paul's fellow workers; two east, names of the twelve; the divider is Gal 2:7–9.*
On: Gal 2:7–9 (T; CR 5.17a, V).
Computed: COUNTS 6.3.
- Μᾶρκος: Col 4:10; Phlm 24; 2 Tim 4:11; 1 Pet 5:13; and four times in Acts.
- Λουκᾶς: Col 4:14; Phlm 24; 2 Tim 4:11.
Argued:
- forecast before testing at CR 5.15 (L 8 Dec 21:57);
- read at CR 5.17b–d. The agreement with the reader's pairing (5.16) is noted and not counted as independent;
- what does not sort at CR 5.17e: content does not follow the sides, and Luke's own material has no map (#1812 M.6);
- the Gospels from Revelation in #1812 and #1833; the synoptic problem in #1830.
Received: §R5.
*Standing:* T · C · R

**6.4** *Matthew faces east (magi, the lion of Judah, Judah's standard); Luke faces west and names the whole compass.*
On: Matt 2:1, 6 and Rev 5:5 (T); Num 2:3, Swete (CR 5.19ah, V; CR 5.17f carried it as M).
Computed: COUNTS 6.4. βορρᾶς occurs twice in the New Testament, at Luke 13:29 and Rev 21:13, each time with νότος in the same verse.
Argued: CR 5.17f.
*Standing:* T · V · C · R

**6.5–6.6** *Two standings, both true. At the poles: Matthew east, Luke west, Mark and John north and south; the hinge; each Gospel facing its double.*
On: L 5.19dl (15:57: "poles is more pleasing for the asymmetry of mark and john at north and south").
Argued: CR 5.19ah (the poles; V for the camp and the city), 5.19ai (Mark on John, Matthew on Luke; V and reading).
Computed (COUNTS 6.6):
- Mark in both fronts: Col 4:10; 1 Pet 5:13.
- Κηφᾶς: John 1:42 is its one occurrence in the Gospels (otherwise 1 Cor, Gal).
- διασπορά: John 7:35; Jas 1:1; 1 Pet 1:1, and nowhere else.
- πιστικός: Mark 14:3 and John 12:3 only.
- Three hundred denarii: Mark 14:5 and John 12:5 only. John has the words in the other order.
- The genealogies, Matt 1:1 down and Luke 3:38 up (T).
Received: §R6.
*Standing:* L · T · C · R. Which of Mark and John takes the north is O (CR 5.19ah; §12).

**6.7** *At the corners: Luke over Mark west, Matthew over John east; three branches to each corner, as three gates to a side.*
Argued: CR 5.19aj (the frontages). On E5's reordered east the threes do not follow the Gospels (CR 5.19w). n. 23: "on the order drawn here they are given, not tested."
*Standing:* R · O

**6.8** *Three pairings of four, and only three; at the corners all three stand at once.*
Computed:
- Four objects admit exactly three perfect matchings (n. 24; arithmetic).
- COUNTS 6.8: Μάρθα occurs in Luke 10:38–41 and John 11:1–12:2 only (13 tokens).
- ἐκμάσσω: Luke 7:38, 44; John 11:2; 12:3; and John 13:5, where it is the washing of the feet.
That Matthew carries nearly the whole of Mark is an overlap, and can be counted. The direction the received account reads in it is §R5.
*Standing:* C

**6.9** *The move from poles to corners is not a turn; the cross opens into a square.*
On: n. 24's geometry. A rotation keeps the matching across the centre, and this move does not.
*Standing:* C (geometry) · R

**6.10** *Which creature is which Gospel is left open.*
On: CR 5.7. The crude early test in #1812 and #1813 was by word association, before the Gospel maps existed, and its null is not a verdict (L 8 Dec 17:01). See also CR 5.13.
*Standing:* O

**Plate 4.** The corners (6.7–6.8).
*Standing:* F

## 7. The twelve and the wheels

**7.1** *Twelve branches, two shafts; the twelve were in the frame already.*
On: L 5.19aj (9 Dec 12:57: "the twelve are already there. this is the wherls within wheels"). Count as at 3.9.
*Standing:* L · C

**7.2** *Two twelves in the city; the apostles' names written and not given; the lists disagree.*
On: T 21:12–14; 7:5–8.
Computed: COUNTS 7.2. Θαδδαῖος at Matt 10:3 and Mark 3:18; Judas of James at Luke 6:16 and Acts 1:13.
Argued: CR 5.19ak (headings without their text).
*Standing:* T · C · R

**7.3** *The wheel in the midst of a wheel.*
On: Ezek 1:16; 10:10, Swete (CR 5.19aj, V).
*Standing:* T

**7.4** *Every position read so far is a book; the foundations' names the open case.*
On: L 5.19aj (12:47).
*Standing:* L · O

**Plate 5.**
*Standing:* F

## 8. The open headings

**8.1** *It was never finished.*
On: Lee, 8 Dec 23:15 (GEN header).
*Standing:* L

**8.2** *Fill the headings and the grammar keeps going: the Gospel of Peter, the vision of James, Melchizedek.*
On: L 5.19ac (9 Dec 12:24). The proliferation of the four kinds is witnessed in the Nag Hammadi seat (n. 37, V) and in the lists (5.11).
"Most of them were generated from a position within Revelation's structure" is a hypothesis. It is not computed, and it is stated "on this reading".
*Standing:* L · V · R

**8.3** *A slot with no text is a seat.*
On: Lee, 9 Dec (n. 25); L 5.19ac.
*Standing:* L

**8.4** *The Greek Testament mapped first and firmly.*
On: L 5.19ac ("has to be mapped very strongly, very firmly").
*Standing:* L

**8.5** *Open and closed: Philo's lampstand without measure.*
On: *Her.* 227, read at the seat for this layer (V).
*Standing:* V · L

**8.6** *Unfinished a second way: history and erasure truncated it.*
On: L 5.19ec (10 Dec 20:25).
The erasures are evidenced at §10, entry by entry.
*Standing:* L

## 9. Interlude: the argument, gathered

*§9 is now on the two-sided grid in `topography/` (v0.3, CR 5.19el), which supersedes the entries below; there 9.6 is corrected: Rom 3:28 and Jas 2:24 are the only two in these words, not the only sentences on justification.*

**9.1** On 1.4 and 2.1–2.5.
*Standing:* T

**9.2** On 3.1–3.4.
*Standing:* T · V · R

**9.3** On 4.1.
*Standing:* V

**9.4** On 5.1–5.10.
*Standing:* V · T · L

**9.5** *The voices sort the fronts.*
On: L 5.19ao. Read at the seat at CR 5.19ao.
*Standing:* L · T · R

**9.6** *The fronts call each other scripture and answer each other.*
On: CR 6.1a (1 Tim 5:18 with Luke 10:7, V); CR 6.1e (2 Pet 3:15–16, V); CR 6.1d (Rom 3:28 and Jas 2:24, V and reading). CR 6.1f says what the pattern is.
Computed (COUNTS 9.6):
- The labourer's wage occurs in these words at 1 Tim 5:18 and Luke 10:7 only.
- The two sentences on justification are Rom 3:28 and Jas 2:24 only.
*Standing:* T · C · R

**9.7** *The doubles invert kind: the depths of God and of Satan; the self-called apostles and Jews; the crown.*
On: τὰ βάθη τοῦ Θεοῦ (1 Cor 2:10) and τὰ βαθέα τοῦ Σατανᾶ (Rev 2:24), with the searcher beside each (CR 5.19j, 5.19z, V). Those who say they are apostles, Rev 2:2 and 2 Cor 11:13 (ψευδαπόστολοι); those who say they are Jews, Rev 2:9; 3:9 and Rom 2:17 (CR 5.19ab, 5.19ao). The crown of life, Rev 2:10 and Jas 1:12 (CR 5.19u). Letter to letter: CR 5.19i (V).
Computed: COUNTS 9.7. In these words, the depths and the crown of life each stand in two places only, one in Revelation and one in a letter.
*Standing:* T · R

**9.8** *Revelation's sevens keep their order; the fronts are held to them differently, the catholic letters close to the seven, Paul over the whole book.*
Computed:
- PHR-SEV-01 (CR 5.19ba, I-s): PASS. Sealed at 3811401 before the run; combined p 0.038. Trumpets p 0.019; seals p 0.48 and bowls p 0.14 alone.
- CONSTRAIN-01 (CR 5.19bn, I-x). The fronts are held differently. The eastern letters stand farther from the book's whole spread than Paul's (p 0.013; with Hebrews p 0.029), and Paul's units sit closest to the whole book. Within the east, 1–3 John are held to the seven and to the book's close (Rev 2–3 and 21–22; 1.26–1.32 times the New Testament's share, at the top of Paul's size-matched samples). 1 Peter, 2 Peter, Jude and Hebrews are held to other places of the book: 1 Peter to chapter 15 (×1.35), 2 Peter to 20 (×1.20), Jude to 15 and 14 (×1.17), Hebrews to 15 and 8 (5.5).
- At the seat (COUNTS 9.8): the thousand years, χίλια ἔτη, stand at 2 Pet 3:8 and Rev 20:2–7, and nowhere else in the New Testament.
- HUB-INVENTORY (CR 5.19cx), the rare items Revelation shares with one eastern letter, read in both verses: the crown of life (Jas 1:12; Rev 2:10); the closed heaven of Elijah (Jas 5:17–18; Rev 11:6); the incipit (1 Pet 1:7, 13; Rev 1:1); Babylon and its burning, πύρωσις (1 Pet 4:12; 5:13; Rev 18:9, 18); the thousand years (2 Pet 3:8; Rev 20:2–7); δίστομος (Heb 4:12; Rev 1:16; 2:12); Balaam (2 Pet 2:15; Jude 11; Rev 2:14). They fall in chapters 1, 2, 11, 18 and 20: the eastern letters draw across the whole book.
- CONSTRAIN-01's share in Rev 2–3 does not separate the catholic set from Paul's (p 0.17). It is a links2 run, of the class that sees a fraction of the rewriting (H.8), and the null records what it could not see. The instrument that sees the degree of the reworking is each eastern letter traced by reading against the whole of Revelation, as Galatians was traced against its sources (CR 5.19cw).
*Standing:* I-s · I-x · C

**9.9** *The arrow at the level of the body.*
On: L 5.19cd (10 Dec 09:37, 09:46): direction at the level of the body, relation at the level of the letter.
Argued:
- #1839 §5 (the genre: LETTERS-03 places the seven far from the Greek letter, between edict and oracle);
- #1839 §6 (the other end; HUB-INVENTORY, CR 5.19cx: 10 shared rare items with no Septuagint antecedent, 15 more unique in the New Testament with one);
- #1839 §7 (without the asymmetry; RECOMPOSITION, CR 5.19cy);
- #1839 §9.5 (the two accounts).
Computed:
- LETTERS-03 (CR 5.19cb, I-s): calibrated (leave-one-out 0.81 against 0.53, p 0.0001). Its two sealed tests are not significant (p 0.26, 0.85).
- OWN-PART-01 (CR 5.19cc): the seven's own part is held apart in the Septuagint. No seven-verse window carries more than two of the four slots.
- Four directional instruments failed calibration: HUB-01 (CR 5.19cf) and CMP-01 (CR 5.19ch) among them (#1839 §8.4).
- Why a lexical instrument cannot identify the arrow: #1834.
Received: §R3, §R4, §R7.
*Standing:* L · R. Direction is argued on both accounts and computed on neither: no lexical instrument identifies it, in either direction (#1834; #1839 §8.4).

**9.10** *Removal is collapse.*
On: L 5.18 (9 Dec 03:52).
Argued: CR 5.18d; the attempts at the seat (CR 5.18a, V); the attempts from memory (CR 5.18b–c, M, including the Peshitta).
*Standing:* L · V · M · R

**9.11** *What did not hold stays in.*
The record of what failed:
- one-to-one assignment: SEVEN-01 (CR 5.19bw, p 0.98; size governs the rows); EAST-01 (CR 5.19bm, no configuration beats the shifts); MAP-CAL-01 (CR 5.19aw, fails by church and coheres by part); Paul × the seven, read (CR 5.19bl, "weve got nuthin");
- the sealed tests of the churches: E6-CH-01 and -02 (CR 5.19an, 5.19aq); SLOT-02 (CR 5.19ax); SEV-01 (CR 5.19az, without power). The unit grain is blind to the given relation (CR 5.19ar);
- what held at the frame: FRAME-01, seven of nine Pauline letters drawn to Revelation's own frame (CR 5.19bl, I-x); PHR-SEV-01 (9.8); PERG-01 arm PA, Paul supplies Pergamum and Ignatius does not, 0.548 against 0.043 (CR 5.19bu); RECOVER-01, 21 of 21 (CR 5.19bs).
*Standing:* I-s · I-x

## 10. Goodbye

**10.1** *Every place that would let the building be seen has been closed.*
On: L, 10 Dec 15:46 (CR 5.19dk). Each closing is evidenced at 10.2–10.12.
*Standing:* L

**10.2** *Goodbye, Thomas.*
On: Hippolytus, *Ref.* V.7.20, l. 914 (V); *HE* III.25.6, l. 1236 (V); Nag Hammadi Codex II (seat).
Argued: #1821 §1–2; #1836 §6. The relation to Revelation is 2.8.
Received: §R13.
*Standing:* V · R

**10.3** *Goodbye, Paul as citations.*
Computed: COUNTS 10.3. ἀποκάλυψις Ἰησοῦ Χριστοῦ occurs in any case at Gal 1:12, Rev 1:1, 1 Pet 1:7 and 1 Pet 1:13. 1 Peter is treated at #1839 §2.6.
Argued: #1823 §3–5; #1837 (the citation is by first line: L 8 Dec 01:26); #1839 §2 (the census: every ἀποκαλύπτω and ἀποκάλυψις in the letters, 32 loci in eight letters; the catalogue convention of the first line at §2.6); #1839 §3 (the separation measured in Alford: CONTROL-02, CR 5.19cp).
Computed: the stratum made by reading.
- GALATIANS-TRACE (CR 5.19cw): 145 of 149 verses lie inside recomposed units.
- STRATUM-01 (CR 5.19cj): 127 of 2,031 Pauline verses carry a lemma of writing, reading or revelation.
- Its definition was replaced (CR 5.19cl, L 10 Dec 10:20–10:33), and the string instruments were withdrawn as evidence (CR 5.19cv, L 11:12).
Received: §R9, §R2.
*Standing:* T · C · R · L

**10.4** *Goodbye, Philo as a source.*
On: 3.3 (V).
Argued: #1758 §9 and §17 (what is established and what is not); #1735 VI.1, with its remediation note; #1839 §7.2; #1821 §4.
Received: §R21.
*Standing:* V · R

**10.5** *Goodbye, Josephus: the signs before the war.*
On: *BJ* 6.288–313, Niese, BJ.txt ll. 3392–3417 (n. 31, V).
Argued: #1737 §2–6; #1836, "The signs before the fall" (Wells). Both carry a remediation note on the direction of the omens (CR header; CR 7.3).
Received: §R8.
*Standing:* V · R

**10.6** *The book beside the histories; the historian is the seer.*
Computed (COUNTS 10.6):
- ῥομφαία: Rev 1:16 and five more in Revelation, and Luke 2:35.
- θύρα ἠνεῳγμένη: Rev 4:1 only.
- The half hour: Rev 8:1 only.
- οὐαὶ οὐαὶ οὐαί: Rev 8:13 only.
- φωνὴ νυμφίου καὶ νύμφης: Rev 18:23 only.
- τετράγωνος: Rev 21:16 only.
- ἀρνίον is Revelation's word (29 times, and John 21:15); ἀρήν is at Luke 10:3 only.
On: Tacitus, *Hist.* 5.13 (seat `tacitus`, V). Josephus's credential, *BJ* 3.352, was read at the seat for this layer (V).
Argued: #1737 §4 (the correspondences) and §5 (Rev 8:1–5, the half hour); the direction of translation is CR 7.3 (L 9 Dec 03:14); "the seer" is #1759 ("The oracle"; "Four witnesses, one author"; "The custody of the name"); CR §3–4.
Received: §R8.
*Standing:* T · C · V · R · L

**10.7** *Goodbye, Revelation as a source.*
On: *HE* III.25.2, 4 (V: the one book placed twice); Dionysius in *HE* VII.25, l. 3506 (V). Luther 1522 is from memory (M; n. 33).
Argued: #1839 §6 (the asymmetry at both ends); #1741.
Received: §R1.
*Standing:* V · M · R

**10.8** *Goodbye, the east's middle: the nameless letter filed with Paul.*
On: the manuscript orders (P⁴⁶, א, A, B) from the catalogues (n. 14, M); 5.6 (V).
Argued: CR 5.19ae, 5.19n.
*Standing:* M · V · R

**10.9** *Goodbye, the missing names.*
On: 5.10 (T, V); Sinaiticus (M).
Argued: L 5.19dy.
*Standing:* T · V · M · R

**10.10** *Goodbye, the centre: Acts in the place after the told lives; historicizing reverse allegory.*
On: L, 10 Dec 10:09 and 11:19.
Argued: #1839 §4 (4.1–4.4: the basket, the conversion, the chronology); the Appendix.
Received: §R9, §R10.
*Standing:* L · R

**10.11** *Goodbye, the order: the sentence kept as a curiosity.*
On: 4.1 (V).
Argued: CR 5.19dt (the bracketing was the instrument's own, and was corrected; #1840 carries a remediation note); #1735 IV.3.
*Standing:* V · R

**10.12** *The row was never one row.*
On: Trent, Session IV, and CCC §120 (vatican.va, V). Vaticanus and Alexandrinus are from the catalogues (M). Luther 1522 is from the Pitts image and Wikgren (M, web; CR 5.19dn).
Received: §R19.
*Standing:* V · M

**Plate 6.**
*Standing:* F

## 11. The extended field

**11.1** *The volume bounded; the field where it was made.*
On: L 5.19do (16:53).
*Standing:* L

**11.2** *Philo.*
On: 3.3.
*Standing:* V

**11.3** *Josephus: the histories, written in Rome in the house the emperor gave; the custody.*
Argued: #1759; #1836 §8 and §10; #1827 (*The Second Custody*); CR §7. The house is *Vita* 423, read at the seat for this layer (H.9, V).
*Standing:* R · V

**11.4** *The Dead Sea Scrolls: the city's gates by tribe; Melchizedek.*
On: 4Q554 and 11Q13 at the `dss` seat (n. 36, V).
Argued: #1819 §4.5 (Melchizedek) and §5 (the scrolls in Revelation: twenty-six of twenty-six hold after four corrections, 4Q554 among them).
Received: §R18.
*Standing:* V · R

**11.5** *Nag Hammadi: the jar that gave Thomas back; the four kinds still made.*
On: the seat `nag-hammadi` (n. 37, V, for the codices and their contents). That the codices were found together in 1945, buried in the fourth century, is the common report (M).
*Standing:* V · M

**11.6** *Acts goes here.*
On: L 5.19do and 5.19dq (17:28).
Argued: the Appendix.
*Standing:* L · R

**11.7** *One field, older than the names.*
Argued: #1836 §2 (n. 38).
*Standing:* R

**Plate 7.**
*Standing:* F

## 12. What will differ

**12.1** *The open headings.*
Each is held open in the record here:
- the creatures: CR 5.7, 5.13;
- the north: CR 5.19ah;
- poles or corners: L 5.19dl;
- the shafts: CR 5.19b, 5.19ae, 5.19f;
- the order of the east: CR 5.19e against 5.19v;
- the two seats: CR 5.19t–x; L 5.19dq;
- Hebrews under Barnabas's name: CR 5.19n; CR 5.19dq(1).
*Standing:* O

## 13. Testament

**13.1** *Put the centre back.*
On: §2–§7.
*Standing:* L

**13.2** *Testament: a reordering of the Greek law, the νόμος an education.*
On: L 5.9 ("the original testament: a reordering of the greek law"); L 5.19dp (the name). *Contra Apionem* II.175 (παίδευμα) and I.37–43 were read at the seat for this layer (H.9, V).
Argued: #1836 §3.
*Standing:* L · V · R

**13.3** *Two acts more than reordering: Thomas into the spine, Acts out of the volume.*
On: L 5.8, L 5.14, L 5.19do, L 5.19dr.
*Standing:* L

**13.4** No claim.
*Standing:* F

## Coda (the Rev. Ayanna Vox)

**V.1** *The churches' own lists do not fix the order.*
On: Trent and the CCC (V); the codices and Luther (M); Westminster 1.2–1.3 (opc.org; read on the web and not marked V in the record: M); the Articles, Article VI (from memory, n. 40: M); Biblica, *The Books of the Bible* (web: M).
Argued: CR 5.19dn.
*Standing:* V · M

**V.2** *Approval: CIC 825, 829; CCEO 655, 663.*
On: CIC on vatican.va and CCEO on intratext (n. 41, V). The Orthodox and Protestant procedures were not examined, as the note says.
*Standing:* V · O

**V.3** *Binding is not standing; canons left unsaid.*
On: L 5.19dq (17:28); L 5.19dr (17:29).
*Standing:* L

## Appendix (Dr. Orin Trace)

**A.1–A.2** *Six clocks; what Acts declares.*
On: Acts 1:1; 16:10 (T; n. 42).
*Standing:* T

**A.3** *Sources: the Antiquities, the letters, Luke.*
On: CR 5.19ds, read at the seats:
- Acts 5:36–37 against *AJ* 20.97–102, with *HE* II.11;
- Acts 21:38 against *BJ* 2.254–263 and *AJ* 20.169–172;
- *AJ* 20.267, the date of completion;
- 2 Cor 11:33 against Acts 9:25;
- Gal 1:12, 16 against Acts 9:3 and 26:19.
Computed: COUNTS A.3, σικάριος once in the New Testament (Acts 21:38).
The dependence is argued from these passages, as the ledger's Sources row says (CR 5.19dw).
Received: §R10, §R11.
*Standing:* T · V · C · R

**A.4** *When Acts is first seen.*
On: the Fragment (V) and *HE* III.25.1 (V). Gregory 2002 and Chrysostom are from the dossier, not seated (D; n. 46).
*Standing:* V · D

**A.5** *How its maker's name was made.*
On: Irenaeus, *AH* III.14.1, Harvey (V). Scoped to the record at CR 5.19dw.
Received: §R10.
*Standing:* V · R

**A.6** *What it does to the letters.*
On: Tertullian, *Praescr.* 23.3 (V); Ps.-Tertullian, *Adv. omn. haer.* 6 (V). The name of the move is #1839's.
*Standing:* V · R

**A.7** *What it was used to do.*
On: Augustine, *Ep.* 93; Bellarmine; the 1758 Index; Calvin; the Hutterites. All are from the dossier, none read at a seat (D; n. 49 says so). Acts 19:19 is T.
*Standing:* D · T

**A.8–A.9** *The ledger and the decision.*
The ledger marks its own standings, clock by clock. The decision is L 5.19do.
*Standing:* L · R

---

## §T. The topography by section

*Generated by `tabulate.py`: for the vision, from the Standing lines of its entries; for the received account, from the Code column of §R. Each code is counted once per entry or row.*

<!-- TABLE -->
| Section | entries | T | V | C | I-s | I-x | R | L | M | D | F | O | H | N |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0. The first opening | 6 | 2 | 1 | · | · | · | 3 | 4 | · | · | 4 | 1 | · | · |
| 1. An outline | 7 | 2 | · | · | · | · | 4 | 3 | · | · | · | · | · | · |
| 2. The figure in the midst | 11 | 7 | 4 | 2 | · | · | 6 | 3 | · | · | · | · | · | · |
| 3. The lampstand and the olive trees | 11 | 4 | 1 | 2 | · | 1 | 4 | 3 | · | · | 1 | 1 | · | · |
| 4. West: seven by address | 6 | 2 | 2 | 3 | · | 1 | 3 | 3 | · | · | · | · | · | · |
| 5. East: seven names | 13 | 4 | 6 | 3 | · | 1 | 5 | 7 | 2 | · | 1 | 3 | · | · |
| 6. The four at the edges | 10 | 4 | 2 | 5 | · | · | 5 | 1 | · | · | 1 | 3 | · | · |
| 7. The twelve and the wheels | 5 | 2 | · | 2 | · | · | 1 | 2 | · | · | 1 | 1 | · | · |
| 8. The open headings | 6 | · | 2 | · | · | · | 1 | 6 | · | · | · | · | · | · |
| 9. Interlude: the argument, gathered | 11 | 6 | 4 | 2 | 2 | 2 | 6 | 4 | 1 | · | · | · | · | · |
| 10. Goodbye | 13 | 3 | 9 | 2 | · | · | 10 | 4 | 4 | · | 1 | · | · | · |
| 11. The extended field | 8 | · | 4 | · | · | · | 4 | 2 | 1 | · | 1 | · | · | · |
| 12. What will differ | 1 | · | · | · | · | · | · | · | · | · | · | 1 | · | · |
| 13. Testament | 4 | · | 1 | · | · | · | 1 | 3 | · | · | 1 | · | · | · |
| Coda (the Rev. Ayanna Vox) | 3 | · | 2 | · | · | · | · | 1 | 1 | · | · | 1 | · | · |
| Appendix (Dr. Orin Trace) | 7 | 3 | 4 | 1 | · | · | 4 | 1 | · | 2 | · | · | · | · |
| **The vision, all sections** | 122 | 39 | 42 | 22 | 2 | 5 | 57 | 47 | 9 | 2 | 11 | 11 | · | · |
| **§R. The received account on the same grid** | 23 | · | 7 | · | · | · | 2 | · | 1 | · | · | · | 9 | 11 |
<!-- /TABLE -->

---

*Talos Morrow, University Moon Base Media Lab. Rulings quoted are Lee Sharks's, by date. The counts are reproducible: `python3 counts.py <alexanarch root>`.*
