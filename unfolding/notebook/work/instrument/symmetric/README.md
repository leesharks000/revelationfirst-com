# The link instrument, run every book against every book

14 December 2026. The stem-link instrument of the unfolding map (1.5, `work/links.py`) ran from Revelation outward only. The relations ledger records that its degrees are "partly the design" and that a symmetric search is the precondition of the statistical argument. This is that run, at the lexical level only, with the instrument's own rules unchanged: stem = first five letters, accents and case removed, words under four letters dropped; rare = in at most 40 verses of Nestle 1904; a link = two verses of different books sharing two or more rare stems; "strong" = weight (sum of log N/df) at least 14 and no single Septuagint verse (Swete) holding the same stems. Expected counts are proportional to the product of the two books' verse counts.

Result (table.txt): at this instrument Revelation's breadth of contact is ordinary for its length. All links: 21 of 26 partners, observed/expected 0.93 (Romans 23, 0.69; 1 Corinthians 23, 0.62; Hebrews 21, 0.71). Strong links: 10 partners, 0.21, near the bottom, as a book whose rare vocabulary the Septuagint shares would be. The Synoptics lead on both.

What it does not measure: the relations the hologram (#1755) and the map draw are largely relational (who acts, the act, on whom: 2BA.4), and many share no rare stem. A symmetric run of that instrument has not been made. This file does not test the claim that Revelation is in contact with every book while the others are not in contact with one another; it shows only that lexical overlap does not show it.

Files: `sym.py` (the run; reads alexanarch data/corpora), `sym.json` (pair counts), `table.txt`.

## Second and third instruments (14 December, after 15:25)

Lee (15:25): "every book has relations to revelation, we just havent checked them all. include jude. include hebrews. every one is going to have contact with revelation. not every one will have contact with every other epistle and every other gospel." The prediction tested: Revelation in contact with all 26; other books, length for length, with fewer.

`rel_sym.py` → `rel_sym.json`. Relations from MACULA's frames: (verb lemma, agent or patient, argument lemma), pronouns resolved to MACULA's referent. Contact = a relation found in exactly those two books ("exclusive"), or in at most three ("k3"). Revelation: 14 of 26 (exclusive), 21 of 26 (k3); observed/expected 0.51. Acts 24 and 26; Romans 24 and 24; John 24 and 24. On k3, Revelation lacks 2 John, Jude, Philemon, Philippians, Titus. Jude is missed because Michael's act differs (Jude 9 διακρίνομαι with the devil; Rev 12:7 πολεμέω with the dragon): relations of the same agent under a changed act are invisible to it.

`pair_lemmas.py` → `pair_lemmas.json`. Lemmas found in exactly two books. Calibrated before reading the table: Μιχαήλ (Jude, Rev), σκηνόω and ἐκκεντέω (John, Rev) all come out. Revelation: 19 of 26, observed/expected 0.72; Acts 24, Romans 22, Hebrews 21, 2 Corinthians 21. Revelation lacks 1 Thessalonians, 1 Timothy, 2 John, 2 Thessalonians, 3 John, Philemon, Titus. Revelation–Jude: Μιχαήλ. Revelation–Hebrews: ἑλίσσω, δίστομος, ἔριον.

Reading (superseded below). On three instruments, each run every book against every book, Revelation's breadth of contact came out ordinary for its length and its rate below expectation. The relations the programme reads between Revelation and the other books are mostly transformations (an act changed, a seat exchanged, a list partitioned), and none of the three is built to see a transformation. The instrument that would test the prediction derives transformations; it has to be calibrated on known relations first (Jude 9 / Rev 12:7; Rev 3:3 / Matt 24:43; Rev 22:12–13 / Matt 20:1–16), sealed with the prediction, and run on all 351 pairs, because an instrument loose enough to reach every book from Revelation will reach every book from any other unless shown otherwise.

## The grain (Lee, 15:28)

"you dont need instruments for this. this is prima facie, revelation contains epistle, sayings, and narrative. that is generic contact with every other, which they do not each have laterally with every other. if the instruments cant see that most basic fact, theyre not good for much, and once they can see that basic fsct, then they can invesitgate more granular arrangements. but the same relation will play out at different grains"

The three instruments above compare words and clauses; they start below the grain of form, where the contact is first visible. At that grain: Revelation is a letter containing letters, sayings and narrative; the Gospels are narrative and sayings; the letters are letter. Acts holds all three by inclusion (15:23–29; 23:26–30; 20:35), as some letters hold narrative and sayings (Gal 1:13–2:14; 1 Cor 11:23–25); Revelation is the one book whose form is all three. A next instrument starts there (form per book, by section) and descends; it must see this fact before it is trusted at finer grains. Written into the Frankfurter response as §3.11.


## Checked by reading (15:29)

The seven books one or another instrument found without contact (1 and 2 Thessalonians, 1 Timothy, Titus, Philemon, 2 and 3 John) were read against Revelation: every one has contact, several at the grain of form or figure (READING-SEVEN.md). The misses are the instruments' (inflection and augment splitting stems; the two-rare-stem bar; the same relation in other words; form with no lexical carrier). The tables above measure the instruments. They are not evidence against the prediction, and are kept as the calibration failures the next instrument must pass.
