# PHR-01, sealed before the run (5 December 2026)

Instrument: phr.py, the phrase-grain finder. The New Testament's 27 books against every book of the New Testament,
Swete's Septuagint, Philo and Josephus. Content words in order, common words kept (function words dropped as in lem.py).
A phrase link: at least 3 distinct content positions on each side matched in local order, inside a span of 8 content
words on each side, each slot SAME (one root) or OPP (opposed roots, rel.py's list and the privative rule); at least
2 slots SAME; summed idf at or above S = 16; at least one matched root in 200 units or fewer. Skip-bigrams of distance
1-3 seed the match; bigrams in more than 300 units are not seeds. Null: each book's roots permuted within frequency bins,
6 times. Undirected.

Calibration (known declared citations, G1):
R1. Of Matthew's twelve formula citations, at least 8 are found as a phrase link at the named Septuagint place (within
    2 verses): 1:23 Isa 7:14; 2:6 Mic 5:1; 2:15 Hos 11:1; 2:18 Jer 38:15; 3:3 Isa 40:3; 4:15-16 Isa 8:23-9:1;
    8:17 Isa 53:4; 12:18-21 Isa 42:1-4; 13:14-15 Isa 6:9-10; 13:35 Ps 77:2; 21:5 Zech 9:9; 27:9-10 Zech 11:13.
R2. Matthew's Septuagint partners by excess: Isaiah and Psalms both in the top five (the configuration grain failed this, CFG-02 Q4).
R3. Revelation's Septuagint partners by excess: at least two of Ezekiel, Daniel (either version), Isaiah in the top five (CFG-02 Q5 failed).
R4. Phrase links with an OPP slot occur above null by a ratio at least 1.5 times the ratio of phrase links without one.
R5. Over all NT-NT pairs, the five largest ratios (pairs of at least 100 verses each, 2 Peter-Jude admitted) include at least four of
    Matthew-Mark, Matthew-Luke, Mark-Luke, Ephesians-Colossians, 2 Peter-Jude.
