# DESIGN-FORM — the letter form of Paul's seven churches against Revelation's frame and letters (sealed before any count)

Sealed 2026-12-01, before any count was run. Working file: PAUL-WORKING.md. Script: form.py (written after this file and bound to its hash).

The question (the author, 1 December 22:48): having Revelation whole, with the seven as a spine, how would one write the Pauline epistles? This design counts the first layer only: the letter form itself. It asks whether the formal joints of a letter of Paul to one of the Muratorian seven churches (Corinthians, Ephesians, Philippians, Colossians, Galatians, Thessalonians, Romans; nine letters) stand in Revelation's frame (1:4–6, 22:21) and its seven letters (2:1–3:22), and whether they stand anywhere else in the seated corpora.

## Corpora and normalisation

Nestle 1904 (gnt-nestle1904), by verse; Swete's Septuagint (lxx-swete); Philo; Josephus; the Testaments of the Twelve Patriarchs (Charles 1908, OCR, by line, three-line window); the Sibyllines (Geffcken 1902, OCR, by line, three-line window). Greek normalised: NFD, combining marks stripped, lower case, ς→σ, ϑ→θ. The Scrolls are not searched: the formulae are Greek and no Hebrew form is keyed for them (stated, not counted). Lemma counts in the New Testament use MACULA Greek, Nestle 1904 (the file's rel.py).

"The nine" = Rom, 1 Cor, 2 Cor, Gal, Eph, Phil, Col, 1 Thess, 2 Thess.

## Patterns and predictions

F1. The greeting. Pattern G1 = `χαρισ υμιν και ειρηνη`.
- P1a. Zero loci in the Septuagint, Philo, Josephus, T12P and the Sibyllines.
- P1b. In the New Testament it stands at Rev 1:4 and in each of the nine within its first three verses: 9 of 9.

F2. The close. Pattern G2 = `η χαρισ (του κυριου (ημων )?ιησου (χριστου )?)?(μεθ|μετα)`.
- P2a. Zero loci in the Septuagint, Philo, Josephus, T12P and the Sibyllines.
- P2b. In the New Testament it stands at Rev 22:21 and in each of the nine within its last five verses: 9 of 9.

F3. The prescript run (Rev 1:4–6 with Gal 1:3–5): within a book's first six verses, G1, a form of `αμαρτι`, and `δοξα .{0,40}εισ τουσ αιωνασ των αιωνων,? αμην` all stand.
- P3a. Revelation and Galatians are the only New Testament books where all three stand in the first six verses.
- P3b. The doxology pattern stands at least once in the Septuagint (expected in 4 Maccabees), so the doxology is a three-way member and the greeting is not.

F4. The title. Pattern `πρωτοτοκοσ (εκ )?των νεκρων`.
- P4a. New Testament: Rev 1:5 and Col 1:18 only.
- P4b. Zero loci in the Septuagint, Philo and Josephus.

F5. "I know your works" and the thanksgiving. Lemmas ἔργον, κόπος, ὑπομονή, ἀγάπη, πίστις, διακονία (Rev 2:2 and 2:19 together hold all six). Count New Testament verses holding three or more distinct lemmas of the six.
- P5a. Twelve or fewer such verses in the New Testament.
- P5b. Of those outside Revelation, three quarters or more are in the thirteen letters under Paul's name.
- P5c. At least two of them stand in an opening thanksgiving of one of the nine (chapter 1, verses 2 to 11).

F6. The searcher of hearts. A form of `ερ[ευ]υν` with a form of `καρδι` in one verse.
- P6a. New Testament: Rev 2:23 and Rom 8:27 only.
- P6b. One locus or none in the Septuagint.

## What failure means

Each prediction is reported as it falls. A failed P1b or P2b means the frame is not Paul's form in every church letter. A failed P1a or P2a means the formula has a source outside Revelation and Paul, and the member becomes three-way. Nothing here bears on direction. No received date enters (the rule of 27 November 14:07).
