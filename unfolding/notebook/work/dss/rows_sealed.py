"""The sealed list: Matthew against the Dead Sea Scrolls, named from memory before any row is checked.

Each row: (Matthew verses, scroll siglum, named place, Greek patterns, Hebrew patterns, kind, what stands in both).
Greek patterns are matched in the named Matthew verses (Nestle 1904, accents stripped, final sigma folded).
Hebrew patterns are matched anywhere in the named scroll, all within four consecutive lines (Abegg–Bowley–Cook,
the clitic mark ׳ removed, final letters folded to their medial forms). A row holds if both sides hold.
Kind: E = named beforehand as exact or rare; S = scripture stands between (three-way); R = read, common words.
The meal (rows 1-5) is the author's example and was read in the seat before this list was made; it is listed
so that the rule is applied to it like any other row, and it is counted apart from the rest.
"""
ROWS = [
# ── the meal and the seating: read before sealing (the example) ──
("26:26-29", "1QSa", "2:17-21", ["αρτ", "ευλογ", "ποτηρ|πιω|πινω", "βασιλει"], ["לחמ", "תירוש", "ברכ|יברכ|מברכ", "משיח"], "EX", "bread and new wine, the first blessing by the one who presides, the messiah at the table, the end of days"),
("26:26-29", "1QS", "6:4-6", ["αρτ", "ευλογ", "ποτηρ|πιω|πινω"], ["לחמ", "תירוש", "ברכ", "כוה?נ"], "EX", "the table, bread and new wine, the priest's hand first to bless"),
("23:6", "1QS", "6:8-9", ["πρωτοκλισ", "πρωτοκαθεδρ"], ["מושב", "ישבו", "לרשונה|לראשונה", "תכונ"], "EX", "the seats in order of rank: the first seats"),
("20:21-23", "1QSa", "2:11-17", ["καθισ", "δεξι", "βασιλει"], ["ישבו|ישב", "כבוד", "משיח"], "EX", "who sits where beside the messiah, each by his honour"),
("26:23", "1QSa", "2:18-21", ["χειρ", "τρυβλι"], ["ישלח|ושלח", "יד", "לחמ"], "EX", "whose hand goes out to the bread, and in what order"),
# ── sealed ──
("26:28; 20:28", "1QS", "6:1-9", ["πολλων"], ["הרבימ"], "E", "the many: the name of the assembly at the table; the blood for many"),
("26:28-29", "CD", "6:19 (and 8:21)", ["διαθηκ", "καιν"], ["ברית", "החדשה|חדשה"], "E", "the new covenant"),
("26:31", "CD", "19:7-9", ["παταξ", "ποιμεν", "προβατ", "διασκορπ"], ["חרב", "רוע|הרעה", "הצאנ", "תפוצ"], "S", "strike the shepherd and the sheep scatter (Zechariah 13:7), quoted at the end of the supper"),
("18:15-17", "1QS", "5:24-6:1", ["ελεγξ", "μαρτυρ", "εκκλησι"], ["הוכיח|תוכחת", "עדימ", "הרבימ"], "E", "reproof alone, then before witnesses, then before the assembly"),
("18:15-16", "CD", "9:2-8", ["ελεγξ", "αδελφ"], ["הוכיח|תוכחת", "עדימ"], "R", "reproof of the brother before witnesses"),
("18:12-13; 18:18", "CD", "13:7-10", ["προβατ", "πλαν", "δεσ|λυσ"], ["כרועה|רועה", "עדר", "קשר"], "E", "the overseer as shepherd of his flock, who loosens all the bonds that bind them"),
("19:28", "1QS", "8:1", ["δωδεκα", "θρον|καθησ", "κριν"], ["שנימ עשר|שנים עשר", "עצת", "משפט"], "R", "twelve men in the council, for judgment"),
("19:28", "11Q19", "57:11-14", ["δωδεκα", "φυλ", "κριν"], ["שנימ עשר", "נשיא", "משפט"], "E", "twelve princes with the king, to judge"),
("5:43-44", "1QS", "1:9-10", ["αγαπ", "μισ", "εχθρ"], ["לאהוב|ולאהוב", "לשנוא|ולשנוא", "חושכ"], "E", "love the sons of light, hate the sons of darkness"),
("22:39", "CD", "6:20-21", ["αγαπ", "πλησιον", "σεαυτον"], ["לאהוב", "אחיהו", "כמוהו"], "S", "love each his brother as himself (Leviticus 19:18)"),
("19:4-8", "CD", "4:20-5:2", ["αρσεν", "θηλυ", "εποιησεν"], ["זכר", "נקבה", "ברא"], "S", "male and female he created them, against a second wife (Genesis 1:27)"),
("12:11", "CD", "11:13-14", ["προβατ", "βοθυν", "σαββατ"], ["בהמה", "בור|פחת", "השבת|שבת"], "E", "the beast fallen into a pit on the sabbath: lift it out, or do not"),
("12:5", "CD", "11:17-18", ["ιερει|ιερ", "σαββατ"], ["שבת", "מזבח"], "R", "what may be offered in the temple on the sabbath"),
("11:5", "4Q521", "f2ii+4:8-12", ["τυφλ", "νεκρ", "πτωχ", "ευαγγελ"], ["עורימ", "מתימ", "ענוימ", "יבשר"], "E", "the blind see, the dead are raised, the poor have good news"),
("5:3", "1QM", "14:7", ["πτωχοι τω πνευματι"], ["ענוי רוח"], "E", "the poor in spirit"),
("5:5", "4Q171", "on Psalm 37:11", ["πραεισ", "κληρονομ", "γην"], ["ענוימ", "ירשו", "ארצ"], "S", "the meek shall inherit the land, read of the congregation of the poor"),
("5:3-11", "4Q525", "f2ii+3:1-6", ["μακαρι", "καρδι"], ["אשרי", "לב"], "R", "a series of blessings, the pure heart"),
("5:38-44", "1QS", "10:17-18", ["πονηρ", "αντιστ"], ["גמול", "רע", "בטוב"], "E", "I will not repay a man evil; I will pursue him with good"),
("5:22", "1QS", "5:25-26", ["οργιζ", "αδελφ"], ["באפ|אפ", "רעהו|אחיהו"], "R", "anger against the brother, under penalty"),
("5:33-37", "CD", "15:1-5", ["ομοσ|ομνυ", "ουρανω|γη"], ["ישבע", "אלפ"], "R", "against swearing by the name"),
("3:3", "1QS", "8:13-14", ["ερημ", "οδον", "ετοιμ"], ["מדבר", "דרכ", "פנו"], "S", "in the wilderness prepare the way (Isaiah 40:3), said of the community's going out"),
("3:11", "1QS", "4:20-21", ["πνευματι αγιω", "βαπτισ"], ["רוח קודש", "מימ|מי"], "R", "cleansed by a holy spirit, sprinkled as with water"),
("16:18", "1QHa", "14:26-30", ["πετρ", "πυλαι", "οικοδομ"], ["סלע", "שערי", "יסוד"], "E", "a building founded on rock, and the gates of death"),
("16:19; 18:18", "CD", "13:9-10", ["δεσ|δεδεμ", "λυσ|λελυμ"], ["קשר|קשרי", "חרצבות"], "E", "the overseer loosens the bonds that bind"),
("24:15", "4Q174", "f1-2i+21:3", ["δανιηλ", "προφητ"], ["דניאל", "הנביא"], "E", "Daniel named the prophet"),
("2:2", "CD", "7:18-21", ["αστηρ|αστερα", "ανατολ"], ["כוכב", "שבט"], "S", "the star (Numbers 24:17) read of a person who comes"),
("2:23", "1QHa", "14:18", ["ναζωραι"], ["נצר"], "E", "the shoot"),
("1:16-18", "1QSa", "2:11-12", ["εγεννησεν|γεννηθ", "χριστ"], ["יוליד", "המשיח|משיח"], "E", "when God begets the messiah: the same column as the meal"),
("3:17", "4Q174", "f1-2i+21:10-11", ["υιοσ μου"], ["לבנ", "צמח דויד"], "S", "he shall be my son: the branch of David (2 Samuel 7:14)"),
("13:11", "1QS", "3:23", ["μυστηρι"], ["רזי"], "R", "the mysteries"),
("10:35-37", "4Q175", "14-17", ["πατερ", "μητερ"], ["לאביו", "לאמו"], "S", "who said of his father and his mother, I have not seen them (Deuteronomy 33:9)"),
("21:42", "1QS", "8:7", ["λιθον", "γωνι"], ["פנת", "יקר"], "S", "the precious corner (Isaiah 28:16; Matthew has Psalm 118)"),
("27:3-5", "11Q19", "64:6-9", ["παρεδ|παραδ", "απηγξ"], ["עמו", "ותליתמה|יתלו", "העצ"], "E", "the one who gives his people over to a foreign nation is hanged on the tree"),
("26:60", "11Q19", "64:8", ["δυο"], ["שנימ עדימ", "שלושה עדימ"], "S", "two witnesses and three, in the same law (Deuteronomy 17:6)"),
("27:57-58", "11Q19", "64:11", ["οψιασ", "σωμα"], ["קבור", "ביומ ההוא"], "S", "not left on the tree overnight; buried that day (Deuteronomy 21:23)"),
("26:74", "11Q19", "64:9-10", ["καταθεματιζ|ομνυ"], ["ויברח", "ויקלל"], "R", "the one who flees and curses his people (counted apart: a reading, not a prediction)"),
("24:24", "4Q339", "1-9", ["ψευδοπροφητ"], ["נביאי שקר|שקר"], "R", "the false prophets, listed"),
]
