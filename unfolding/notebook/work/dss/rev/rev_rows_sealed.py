"""Revelation and the scrolls: a sealed list, and the challenge made executable. Written 2026-11-30 before any row below was
checked. Two rows (EX) were read in the seat before sealing (11Q19 39:11-13 and 4Q164 f1) and are counted apart.

Rule, as for Matthew (../check.py): a row holds when every Greek pattern stands in the named Revelation verses and every Hebrew or
Aramaic pattern stands together within four consecutive lines somewhere in the named scroll. A second reading counts extant letters
only. Final letters are written medial (the check maps them). Kinds: E exact or rare; C configuration; R read.

PREDICTIONS (sealed with the rows):
P1. At least 14 of the 26 sealed rows hold as sealed.
P2. Revelation's held rows fall at least 60 per cent in the scrolls of the city, the war and the liturgy (CITY below); Matthew's held
    rows (../check.json, ../check2.json) fall at least 60 per cent in the scrolls of rule and statute (RULE below).
P3. The scrolls (sigla) drawn on by held rows of both books number at most four, and include 1QSa and 1QHa.
P4. (the sort of #1812 D.5) Under 20 per cent of Matthew's held scroll rows stand at a scroll place (same siglum, within 20 lines)
    that a held Revelation row also names. If so, Revelation is not the conduit of Matthew's scroll material.
P5. The exchanged-scroll control accepts under 15 per cent.

THE CHALLENGE, made executable. The configuration of the transform, fixed here before any competitor is read in its seat:
  F1 a defined company at the table (a quorum, a council, a number)
  F2 evening or night, or a feast of the calendar
  F3 bread and wine together
  F4 one who presides blesses first, the bread first
  F5 a messianic figure at the table
  F6 the hand: who may stretch it out, and when
  F7 seats by rank or glory
  F8 the end: the last days, or drinking new in a coming age
  F9 "the many", or a covenant
Each candidate is read in its seat and scored 0/1 per feature, with the words that carry it. Competitors named now: Josephus,
War 2.128-133 (the Essenes at table); Philo, De vita contemplativa 64-89 (the Therapeutae); Exodus 12 (the Passover); Exodus
24:1-11 (the elders eat and drink before God); Joseph and Aseneth (the bread of life and cup of immortality), as seated; Revelation
3:20-21 and 19:7-9. Tellings of the supper itself (Mark 14, Luke 22, 1 Corinthians 11) are scored and reported apart: they are the
target, not an antecedent of it.
P6. 1QS VI with 1QSa II scores highest among the antecedents, and no other antecedent reaches more than five of the nine.
"""
CITY = {"1QM", "4Q491", "4Q492", "4Q400", "4Q401", "4Q402", "4Q403", "4Q404", "4Q405", "4Q406", "4Q407", "11Q17", "5Q15", "4Q554",
        "4Q554a", "4Q555", "11Q18", "2Q24", "1Q32", "4Q164"}      # and 11Q19 columns 3-47 (the temple and city)
RULE = {"1QS", "1QSa", "1QSb", "CD", "4Q266", "4Q267", "4Q268", "4Q269", "4Q270", "4Q271", "4Q272", "4Q273", "4Q514", "4Q394",
        "4Q395", "4Q396", "4Q397", "4Q398", "4Q399"}               # and 11Q19 columns 48-67 (the laws)

ROWS = [
 ("21:12-13", "11Q19", "39:11-13", ["πυλων", "δωδεκα", "φυλων"], ["שער", "שמעונ", "יהודה"], "EX", "twelve gates named for the tribes, three to a side"),
 ("21:14; 21:19-20", "4Q164", "f1:1-8", ["θεμελι", "σαπφειρ", "δωδεκα"], ["ספי", "יסד", "שנימ עשר"], "EX", "foundations of sapphire; twelve, read of the community's heads"),
 ("21:15-17", "5Q15", "f1i", ["καλαμ", "εμετρησ"], ["קני", "משח"], "E", "the city measured with a reed"),
 ("21:16", "4Q554", "", ["τετραγων", "μηκοσ", "πλατοσ"], ["ארכ", "פותי"], "C", "the city's length and breadth"),
 ("21:19-21", "5Q15", "", ["πλατεια", "λιθ"], ["שוק", "אבנ"], "C", "streets and stones of the city"),
 ("4:6-9; 5:11", "4Q405", "f20ii-22", ["θρον", "ζωα"], ["מרכב", "כרוב"], "E", "the throne-chariot and the living creatures"),
 ("4:8", "4Q403", "", ["αγιοσ αγιοσ αγιοσ"], ["קדוש", "קודש"], "R", "the holy of the heavenly liturgy"),
 ("8:2; 8:6", "1QM", "VII-IX", ["επτα", "σαλπιγγ"], ["שבעה", "חצוצר"], "E", "seven with trumpets"),
 ("12:7", "1QM", "XVII 6-7", ["μιχαηλ", "πολεμ"], ["מיכאל"], "E", "Michael in the war"),
 ("20:8", "1QM", "XI 16", ["γωγ", "πολεμ"], ["גוג"], "E", "Gog, gathered to war"),
 ("19:14; 19:19", "1QM", "XII", ["στρατευματα", "πολεμ"], ["צבא", "קדוש", "מלחמ"], "C", "the armies of heaven in the war"),
 ("7:4-8", "1QM", "II", ["φυλησ", "ισραηλ"], ["שבט", "ישראל", "עשר"], "C", "the tribes of Israel counted"),
 ("12:2; 12:5", "1QHa", "XI 7-12", ["ωδιν", "αρσεν"], ["משבר", "גבר"], "E", "the birth pangs and the male child"),
 ("9:11", "1QHa", "XI 16-19", ["αβαδδων", "αβυσσ"], ["אבדונ", "תהומ"], "E", "Abaddon and the deep"),
 ("2:9; 3:9", "1QHa", "X", ["συναγωγη του σατανα"], ["עדת בליעל"], "E", "the assembly of Satan, the congregation of Belial"),
 ("20:4", "1QpHab", "V 4", ["θρον", "κριμα"], ["משפט", "בחיר", "גוימ"], "E", "judgment given to the chosen"),
 ("21:3", "11Q19", "XXIX 7-8", ["σκηνωσει", "μετ αυτων"], ["שכנ", "לעולמ"], "C", "God dwells with them for ever"),
 ("21:5; 21:22", "11Q19", "XXIX 9-10", ["ναοσ", "καινα"], ["ברא", "מקדש"], "C", "the temple God creates; all things new"),
 ("21:27", "11Q19", "XLV-XLVII", ["ου μη εισελθ", "κοινον"], ["לוא יבוא", "טמא"], "C", "nothing unclean enters the city"),
 ("22:1-2; 2:7", "1QHa", "XVI", ["ποταμ", "ζωησ", "ξυλ"], ["מקור|מימ", "עצי"], "C", "the water of life and the trees"),
 ("3:20-21", "1QSa", "II 11-21", ["δειπνησ", "θρον"], ["משיח", "לחמ", "תירוש"], "C", "dining, the throne: the messiah's table"),
 ("11:3-6", "4Q175", "", ["προφητ", "μαρτυσ"], ["נביא", "כמוכה"], "R", "the prophet like Moses; the two witnesses"),
 ("2:27-28", "CD", "VII 18-20", ["ραβδ", "αστερα"], ["כוכב", "שבט"], "E", "the rod and the star (Numbers 24:17)"),
 ("16:14-16", "1QM", "I", ["πολεμον", "ημερασ"], ["יומ", "מלחמ"], "C", "the war of the great day"),
 ("1:13", "1QM", "VII 9-10", ["ποδηρη", "ζωνην"], ["אבנט", "שש|בד"], "C", "the long robe and the girdle of the priest"),
 ("21:23; 22:5", "4Q405", "", ["φωτιζ|φωσ", "δοξα"], ["אור", "כבוד"], "R", "light and glory in the place of God"),
 ("19:7-9", "1QSa", "II", ["δειπνον", "γαμου"], ["משיח", "לחמ"], "C", "the supper at the end"),
 ("14:1-4", "1QM", "VII 3-5", ["παρθενοι", "εμολυνθησαν"], ["טהור|טהר", "אשה"], "C", "the undefiled who follow, in the war camp"),
]
