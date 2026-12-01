# DESIGN-JEWISH — Thomas against Philo, the Scrolls, the Septuagint and the rest (sealed 2026-12-01, before any run)

The author, 10:59: "and we need to check thomas against philo, dss, and so on".

## Questions

**Part A, the way out of the bind.** T3.5 found four configurations that Thomas's corrections keep and that, inside the New Testament, only Revelation has (37, 18, 52, 51). T3.7 found Revelation members in three composites (3, 21, 76). If the same configuration stands in the Jewish books, Thomas could have it without Revelation, and the bind loosens at that row. Revelation itself may draw on the same books; that is a separate question and is not decided here.

**Part B, Thomas's own furniture.** The configurations of Thomas that Revelation does not carry: where in the seated Jewish corpora do they stand?

## Seats (alexanarch data/corpora, as on disk 2026-12-01)

- LXX: lxx-swete (verse lines). NT: gnt-nestle1904 (verse lines), Revelation counted separately from the rest.
- Philo: philo (section lines, 31 works). Josephus: josephus (AJ, BJ, CA, Vita; section lines).
- Scrolls: dss/text/nonbiblical.txt (Hebrew, line-tagged).
- Pseudepigrapha, Greek OCR: Charles 1908 Testaments of the Twelve Patriarchs; Geffcken 1902 Oracula Sibyllina (both carry apparatus and modern prose; hits are read before they count). 4 Ezra: Violet 1910 (Latin and German of the versions), read by hand for A3 only.
- Not keyable here, declared: 1 Enoch (Ge'ez seat); the Hermetica (the Greek OCR is unreadable); Tischendorf's and James's apocalypses (Christian-transmitted, left out).

Josephus is in the authorship system the author hypothesizes (14:16, 27 Nov) and is read here as a source, not a control. No received date weighs anything.

## Method

Greek normalized: NFD, combining marks stripped, lower case, ς→σ, ϑ→θ. Co-occurrence of two keys means within the same unit or the next (±1) for line-tagged seats; ±3 lines for the OCR seats; ±1 line for the Scrolls. Counts are loci (unit pairs merged). For each attested configuration the first hits are printed for reading; OCR hits that are in the editors' prose or apparatus are struck by hand and the strike is listed.

### Part A keys

| row | configuration | Greek key (both sides) | Hebrew key |
|---|---|---|---|
| A1 (37) | garment with shame | `ιματι|ενδυμα|στολη|στολα` + `αισχυν|ασχημοσυν` | `בגד` + `בושת|בוש|ערו` |
| A2 (18) | beginning and end | `αρχ\w{0,3} (τε )?και (το |του )?τελ(οσ|ουσ|ει|ευτ)` (one unit) | `ראשית .{0,3}אחרית|ראשון .{0,3}אחרון` |
| A3 (52) | twenty-four | `εικοσι (και )?τεσσαρ|τεσσαρ\w* και εικοσι` | `עשרים וארבע|ארבע\w* ועשרים` |
| A4 (51) | rest with the dead | `αναπαυ` + `νεκρ|θανατ|τεθνη|αποθαν|τελευτ` | `מנוח` + `מת|מות` |
| A5 (21) | sickle in hand | `δρεπαν` + `χειρ` | `מגל` + `יד` |
| A6 (76) | cargo | `\bγομο|\bγομου|\bγομον|φορτι` (any) | — |

**Prediction A (the reader's prior, disclosed).** The reader recalls, from memory and before any run, Josephus AJ 8.280 (God as beginning and end), Sirach 38:23 (the rest of the dead), and 4 Ezra 14:45 (twenty-four books; the locus was seen in the Violet seat while checking the seat's format, before this seal). On that prior: **at least 4 of the 6 configurations stand somewhere outside the New Testament in these seats.** The strong form of the bind would put it at 1 or fewer. Second prediction: **Philo carries at least 3 of the 6.**

**A-close (a call after the count, labelled as a call).** For each attested row, which locus is nearer to the Thomas saying: Revelation's, or the nearest outside one? Scored by how many of the saying's other members each carries. The members:
- 37: appear/see (`φανερ|οφθη|οψεσθ|ιδε|βλεπ`), naked (`γυμν`), child (`παιδ|τεκν|νηπι`), fear (`φοβ`), tread (`πατ`).
- 18: end asked about (`τελ`), the place/stand (`εστ|στη|τοπ`), know (`γνω|γινωσκ`), death not tasted (`θανατ`).
- 52: prophets (`προφητ`), Israel (`ισραηλ`), speak (`λαλ|ελαλ|ειπ`), the living (`ζων|ζω`), the dead (`νεκρ`).
- 51: new world (`καιν`), come (`ερχ|ηλθ|ηκ`), look for (`ζητ|προσδοκ`), the dead (`νεκρ`).
- 21: fruit/ripe (`καρπ|ακμ|ξηρ|θερισ`), at once (`ευθ|ταχ`), harvest (`θερισ`).
- 76: merchant (`εμπορ`), pearl (`μαργαρ`), one (`\bενα\b|\bμιαν\b|\bεν\b`), moth/worm (`σησ|σκωληξ`), treasure (`θησαυρ`).

## Part B keys (Thomas's configurations not carried by Revelation)

| row | Thomas | configuration | Greek key | Hebrew key |
|---|---|---|---|---|
| B1 | 16, 18, 23, 28, 50 | the standing one | `\bο εστωσ|\bτον εστωτα|\bτου εστωτοσ|\bτω εστωτι` | — |
| B2 | 28 | drunk, not thirsty / sober | `μεθ` + `νηφ|διψ` | `שכר` + `צמא` |
| B3 | 22, 106, 114 | neither male nor female; male and female one | `(ουτε|ουδε|μητε) (το )?αρ[σρ]εν.{0,40}θηλ` (one unit) | `זכר ונקבה` + `אחד` |
| B4 | 50, 83, 84 | image with light | `εικον|εικων` + `φωσ|φωτ` | `צלם` + `אור` |
| B5 | 21, 37 | nakedness and the garment put off | `γυμν` + `εκδυ|αποδυ|απεδυ|ιματι|χιτων|ενδυμα` | `ערום|ערו` + `בגד|פשט` |
| B6 | 3, 67, 111 | know yourself | `γνωθι σαυτον|γνωναι εαυτ|γνωσ\w* εαυτ|επιγνω\w* εαυτ|γνωσεσθε εαυτ` | — |
| B7 | 50, 60, 90 | rest with sabbath | `αναπαυ` + `σαββα|εβδομ` | `מנוח` + `שבת` |
| B8 | 27 | sabbatize the sabbath | `σαββατι[σζ]` + `σαββατ` (one unit) | `שבת` + `ישבת|לשבות` |
| B9 | 16, 49, 75 | the solitary, the one | `μοναχ|μοναδ|μονωσι|μοναστηρ` | `יחיד` |
| B10 | 56, 80 | the body or world a corpse | `σωμα` + `νεκρ` (one unit), or `κοσμ` + `πτωμα` | — |
| B11 | 24, 61, 83 | light within | `φωσ|φωτ` + `εντοσ|ενδον|εσω` | `בני אור` |
| B12 | 62 | mysteries to the worthy | `μυστηρι` + `αξι` | `רז` + `ראוי|זכה` |
| B13 | 22 | inside as outside | `(εντοσ|εσω|ενδον)\w*.{0,40}(εκτοσ|εξω)` (one unit) | — |

Revelation and the rest of the New Testament are run on the same keys, so each corpus has a column.

**Prediction B.**
- B-i: **Philo carries at least 8 of the 13.**
- B-ii: **Revelation carries at most 3 of the 13** (these were chosen as what Revelation lacks; this checks the choice).
- B-iii: **the Scrolls carry at most 4 of the 9 with Hebrew keys.**
- B-iv: **Philo carries more of the 13 than any other seated corpus,** and more per 100,000 words than the Septuagint and Josephus.

## What would count

A, held as predicted, means the four Revelation-only configurations of T3.5 are Revelation-only only within the New Testament, and T3.5's third proposition must be restated at that scope, with A-close deciding row by row whether Revelation is still the nearer locus. A failed (≤1) would mean the members are Revelation's alone across the seated Jewish books, which would strengthen T3.5. B places Thomas's own furniture: if it is Philo's, Thomas is the denarrated Revelation set in a Philonic room.

Laws and checks record; they do not prevent. Misses fall as they fall and are reported.
