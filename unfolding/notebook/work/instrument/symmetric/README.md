# Symmetric contact, through the Open Relations Instrument

14 December 2026. Lee (15:37): "every instrumentation proceeds thru the open relations instruments. if those instruments arent good, they need to change there."

Earlier the same afternoon this session ran three ad hoc instruments (a five-letter-stem link count, an exact-frame count, and two-book lemmas) outside the Open Relations Instrument. They were blind in exactly the ways the instrument had already been built to surpass, and they are withdrawn: their scripts and outputs are removed, and their numbers are not to be cited.

## What is here

- `READING-SEVEN.md`: 1 and 2 Thessalonians, 1 Timothy, Titus, Philemon, 2 and 3 John read against Revelation (15:29). Each has contact. The instrument's own trace readings (`relations/api/v1/trace-readings.json`) already hold all 27 books against Revelation: Philemon 5 borrowings, 2 John 8, 3 John 10, Titus 20, 2 Thessalonians 27, 1 Thessalonians 37, 1 Timothy 50.
- `CALIBRATION.txt`: the 24 relations of that reading, as calibration targets. `cal_ranks.txt`: where links2 v0.3.1 (the instrument's measurement engine) ranks each against Revelation's 405 verses. 13 of 24 in its top ten; six at rank 1.
- `links2_sym.py`: the engine run with each of the 27 books in turn as the column set (v0.3.1 run kept as `links2_sym_v031*`; v0.4 run as `links2_sym.json`, `links2_sym_table.txt`). `forms.json`: the form layer's output.

## What the symmetric run gives

The rule sealed in `links2_sym.py` before the run: two books are in contact if any verse pair reaches tau, the weakest calibration relation that links2 ranks in its top ten (D/scale 5.525, Phm 1:1 / Rev 1:9). The result is that every book is in contact with every other, 26 of 26 each. At this threshold the binary test does not discriminate: the direct score is positive for almost every verse pair, so contact at the grain of verse relations is universal. The sealed test is uninformative, not a finding either way.

Observed, not sealed: by the count of verse pairs at or above tau, against what the two books' lengths predict, Revelation stands at 1.40, third of 27, behind 1 John (1.43) and 2 John (1.41), above every Gospel and every Pauline letter.

## What the instrument needs, from this run and the reading

1. **Symmetry.** The measurement layer scores each verse against Revelation only; the trace readings are readings against Revelation only. Neither can test a lateral claim. `links2_sym.py` is the engine made symmetric; the published reader (`relations/measure/`) is not yet.
2. **Form.** links2 states that it does not see "sequence and order". The contact Lee names first (15:28) is at the grain of form: Revelation a letter containing letters, sayings and narrative. The instrument has no layer for form, and 3 John 9 against Rev 2:2 (a letter to a church: rank 46) is the calibration it fails for that reason.
3. **Synonymy beyond one subdomain.** 2 Thess 2:4 against Rev 13:4 (σέβασμα and προσκυνέω, the one worshipped): rank 230.
4. **Negation beyond a four-token window.** Not writing, 2 John 12 and 3 John 13 against Rev 10:4: ranks 56 and 119.
5. **A contact rule that discriminates.** Binary contact at a fixed score is universal at verse grain. Lee's claim (15:28) is graded by grain: generic contact first, then finer arrangements, "the same relation at different grains". The rule has to be stated per grain, form first, and sealed before it is run.

Lee's claim stands on the reading and on the form, not on these runs.

## The fixes, made in the engine (16:00–16:20)

Lee (16:00): "lets make those fixes - the living instrument is or is supposed to be on revfirst, with the deposit a frozen snapshot. and lets run it across one or two things like jude."

1. **Symmetry.** `links2.py` is v0.4: `raw(cols)` scores every NT verse against any column set, with the kind weights and per-kind normalizers fitted on the Revelation run (`NORM`) held fixed, so a link's size means the same whatever stands in the columns. The Revelation run is reproduced exactly (asserted in `links2_sym.py`).
2. **Negation.** `relations.py` v0.4: an infinitive takes the negation of a negated finite verb in its own clause, on either side (2 John 12 γράφειν οὐκ ἐβουλήθην). New kind NEGV: the same act negated in both. Not writing: rank 56 → 34 (2 John 12), 119 → 54 (3 John 13).
3. **Synonymy carried by a relation.** New kind F_FIELD: a frame held with the verb replaced by one of its Louw–Nida subdomain, role and argument kept. 3 John 10 / Rev 2:5 (if I come, the works): rank 2 → 1. 2 Thess 2:4 / Rev 13:4 stays at 228: that relation is self-deification against worship, not a shared frame, and no kind here sees it.
4. **Form.** `forms.py` (FORMS v0.3): LETTER (an opening with addressee and greeting; letters inside a book), SAYINGS (reported speech and its run), NARRATIVE (sustained past-tense telling). Calibration sealed before Revelation's line: the thresholds separate the Gospels and Acts from the thirteen letters under Paul's name, and fail the layer if they cannot. v0.1 failed (Galatians above John); v0.2 and v0.3 changed only how runs, openings and reported speech are read, the same for every book, with Revelation's line already seen (recorded in the docstring).
5. **Contact rule per grain.** At verse grain, rule 2 (sealed: the median strength of the reading-confirmed relations links2 ranks in its top ten, 7.669) again puts every book in contact with every other: the direct score at that level is not specific to a relation. Verse grain gives density, not contact. At form grain, contact = a form constitutive of both books.

## Results

Form (`forms.json`): Revelation is the only book in which all three forms are constitutive (narrative 0.34, sayings 0.29, a letter frame at 1:4 and 22:21, ten letters inside it). It shares a constitutive form with 24 of the other 26 books. Every letter reaches 19 (the letters and Revelation); the Gospels and Acts reach 5 (one another and Revelation). Hebrews and 1 John have no constitutive form in this layer (Hebrews has a letter close, 13:22–25, without an opening; 1 John has no frame); they are what the layer cannot place, and a fourth form for them is owed.

Jude: form, LETTER (opening 1–2); 19 of 26, not the Gospels, Acts, Hebrews or 1 John. Verse grain: in contact with every book, as every book is; density against length 1.17, fifth of 27 (`links2_sym_table.txt`, with its strongest link and count against each book).

Revelation, verse grain: density against length 1.38, third of 27, behind 1 John and 2 John (1.47 each).

Trace readings (the instrument's reading layer, `relations/api/v1/trace-readings.json` v0.15.0): 25 of the 26 other books read against Revelation, every one in relation; 1,599 graded records among them (figure 880, close 557, reading 155, verbatim 6). Acts has not been traced.

## Owed: controls for the shape of a relation (16:29)

Lee: "we dont have a control measuring spreading out from one or any way to differentiate the arrow, to know if fusion names something distinct to reception." Fusion (many into one: Daniel's three beasts into Rev 13:2) and distribution (one into many) are the same graph read in opposite directions. Before either shape can carry an arrow, the instrument needs relations of known direction in both shapes, and has to show that the shapes differ by direction rather than by reading. Candidates already seated: the Gospel of Antioch (#71), made from Thomas, of known provenance; Septuagint texts taken into several New Testament books, of agreed direction; Revelation's own use of Daniel and Ezekiel. Until that is run, the shape of a relation is not evidence of its direction.
