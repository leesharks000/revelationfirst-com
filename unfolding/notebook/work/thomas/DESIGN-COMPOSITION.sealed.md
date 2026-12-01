# DESIGN-COMPOSITION — an account of Thomas from extant sources (sealed 2026-12-01, before any check)

The author, 11:16: "lets build the alternate compositional account of thomas, from the sources".

## What is built

The received compositional accounts of Thomas posit layers no one has seen. DeConick's rolling corpus has an apocalyptic Kernel (30–50) and accretions. The independence school has a sayings tradition apart from the Synoptics. The dependence school (Goodacre, Gathercole) has the Synoptics plus an unaccounted remainder. The account built here admits only extant texts. For every unit of Thomas (the prologue and 114 sayings) it names the extant places that supply it, checks that the words stand there, and leaves what nothing supplies as residue. Residue is held open as unexplained (ruling of 27 Nov, 16:41): a fusion composition can innovate. No hypothetical source is posited.

## Sources (seats in alexanarch data/corpora)

- **S**: Matthew, Mark, Luke (Nestle 1904).
- **J**: John and 1 John (Nestle).
- **E**: the letters (Nestle).
- **R**: Revelation, the 34 rows of 2BK that held (`scripts/bm.py`, checked 27 Nov). They are not rechecked here; the two that failed (21, the thief; 39, the keys) stay failed.
- **L**: the Septuagint (Swete), and the Hebrew Bible (WLC) where Swete lacks the book (Ecclesiastes). 4 Ezra 14:45 for saying 52 is a hand-read row from T5.4.
- **P**: Philo (Cohn–Wendland).
- **K**: Plato.
- **D**: the Qumran texts, where T5 read a row.

## The check

A row holds when every key (regex, Greek normalized as in `jewish.py`; Hebrew with points stripped) stands in the named units taken together. That checks the source side only. The Thomas side is the saying as numbered in the standard editions. The seat's lines are not numbered by saying, so the Thomas side is not keyed here: this is declared, and it is the same limit 2BK named.

## Predictions

- **C1.** At least 100 of the 115 units carry at least one row that holds.
- **C2.** Residue (no row holds) is at most 15 units.
- **C3.** At least 55 units carry a holding S row.
- **C4.** Of units with no holding S row, at least 80% carry a holding row from R, J, E, L, P, K or D.
- **C5.** Order. Over units with a holding S row, take the position of the first Matthew row (or the first Luke row where there is no Matthew). Spearman's rho with Thomas order is below 0.3 for Matthew and below 0.3 for Luke. This is the received "no order", put to a count.
- **C6.** At most 5 units hold only a P row (Philo never stands alone as the supplier).

## Ledger (sealed as written; the script reads this block)

```python
LEDGER = [
# (unit, gist, class, refs, keys)
("0","the living Jesus; Didymus Judas Thomas wrote","J",["John 20:24"],["διδυμοσ","θωμασ"]),
("1","will not taste death","J",["John 8:52"],["γευσ","θανατου"]),
("1","will not taste death","S",["Mark 9:1"],["γευσωνται","θανατου"]),
("2","seek until finding; reign","S",["Matt 7:7","Luke 11:9"],["ζητειτε","ευρησετε"]),
("2","seeking wisdom leads to a kingdom","L",["Σοφία_Σαλομῶντος 6:17","Σοφία_Σαλομῶντος 6:20"],["βασιλει","επιθυμια"]),
("3","not in the sky, not in the sea; within you","S",["Luke 17:21"],["εντοσ υμων"]),
("3","not in heaven, not beyond the sea","L",["Δευτερονόμιον 30:12","Δευτερονόμιον 30:13"],["ουρανω","θαλασσησ"]),
("3","who will go up to heaven","E",["Rom 10:6","Rom 10:7"],["ουρανον","αβυσσον"]),
("3","know yourselves","P",["De_fuga_et_inventione 46"],["γνωθι σαυτον"]),
("4","the first last","S",["Mark 10:31","Matt 19:30"],["πρωτοι","εσχατοι"]),
("4","revealed to infants","S",["Matt 11:25"],["νηπιοισ"]),
("5","nothing hidden will not be revealed","S",["Mark 4:22","Luke 8:17"],["κρυπτον","φανερ"]),
("6","alms, prayer, fasting","S",["Matt 6:2","Matt 6:5","Matt 6:16"],["ελεημοσυνην","προσευχ","νηστευ"]),
("6","what you hate, do to no one","L",["Τωβίτ 4:15"],["μισεισ","μηδενι ποιησησ"]),
("7","the lion and the human within","K",["Πολιτεία 588d","Πολιτεία 588e","Πολιτεία 589b"],["λεοντ","ανθρωπ"]),
("8","the net and the fish","S",["Matt 13:47","Matt 13:48"],["σαγηνη","θαλασσαν"]),
("9","the sower","S",["Mark 4:3","Mark 4:4","Mark 4:8"],["σπειρ","καρπον"]),
("10","fire cast on the world","S",["Luke 12:49"],["πυρ","βαλειν"]),
("11","heaven will pass away","S",["Mark 13:31"],["ουρανοσ","παρελευσ"]),
("12","who is the greatest","S",["Mark 9:34"],["μειζων"]),
("12","James, a pillar","E",["Gal 2:9"],["ιακωβοσ","στυλοι"]),
("13","who do you say I am","S",["Mark 8:27","Mark 8:29"],["τινα με","λεγουσιν"]),
("13","sober drunkenness, divine wine","P",["De_opificio_mundi 71"],["μεθη νηφαλιω"]),
("14","eat what is set before you","S",["Luke 10:8"],["εσθιετε","παρατιθεμενα"]),
("14","what goes into the mouth","S",["Matt 15:11"],["εισερχομενον","στομα"]),
("15","born of women","S",["Matt 11:11"],["γεννητοισ γυναικων"]),
("16","not peace but division; five in a house","S",["Luke 12:51","Luke 12:52"],["ειρηνην","διαμερισμον","πεντε"]),
("16","father against son","L",["Μιχαίας 7:6"],["πατερα","θυγατηρ"]),
("17","what eye has not seen nor ear heard","E",["1Cor 2:9"],["οφθαλμοσ ουκ ειδεν","ουσ ουκ ηκουσεν"]),
("17","eye has not seen","L",["Ἠσαΐας 64:3"],["οφθαλμοι","ηκουσαμεν"]),
("17","what our hands have touched","J",["1John 1:1"],["χειρεσ","εψηλαφησαν"]),
("18","the beginning, the end, knowing","L",["Σοφία_Σαλομῶντος 7:17","Σοφία_Σαλομῶντος 7:18"],["αρχην και τελοσ","ειδεναι"]),
("19","the tree of life in the garden","L",["Γένεσις 2:9"],["ξυλον τησ ζωησ","παραδεισω"]),
("20","the mustard seed","S",["Mark 4:31","Mark 4:32"],["κοκκω σιναπεωσ","πετεινα"]),
("21","the thief","S",["Matt 24:43"],["κλεπτησ","διορυχθηναι"]),
("21","at once the sickle","S",["Mark 4:29"],["δρεπανον","ευθυσ"]),
("21","a sickle in his hand","D",["1Q20 15:10"],["מגלא בידה"]),
("22","receiving the kingdom as a child","S",["Mark 10:15"],["παιδιον","βασιλειαν"]),
("22","not male and female","E",["Gal 3:28"],["αρσεν και θηλυ"]),
("22","making the two one","E",["Eph 2:14","Eph 2:15"],["αμφοτερα εν","ενα καινον ανθρωπον"]),
("22","neither male nor female, after the image","P",["De_opificio_mundi 134"],["ουτ’ αρρεν ουτε θηλυ"]),
("23","one shall chase a thousand, two ten thousand","L",["Δευτερονόμιον 32:30"],["χιλιουσ","μυριαδασ"]),
("23","many called, few chosen","S",["Matt 22:14"],["κλητοι","εκλεκτοι"]),
("24","the lamp of the body; if the light in you is dark","S",["Matt 6:22","Matt 6:23"],["λυχνοσ","φωσ το εν σοι"]),
("24","show us the way","J",["John 14:5"],["οδον"]),
("24","the sons of light","D",["1QS 3:13"],["בני אור"]),
("25","love your neighbour as yourself","L",["Λευϊτικόν 19:18"],["αγαπησεισ","ωσ σεαυτον"]),
("25","the apple of the eye","L",["Δευτερονόμιον 32:10"],["κοραν οφθαλμου"]),
("26","the speck and the beam","S",["Matt 7:3"],["καρφοσ","δοκον"]),
("27","you shall sabbatize your sabbaths","L",["Λευϊτικόν 23:32"],["σαββατιειτε","σαββατα"]),
("28","wisdom appeared on earth","L",["Βαρούχ 3:38"],["επι τησ γησ ωφθη"]),
("28","naked I came, naked I go","L",["Ἰώβ 1:21"],["γυμνοσ εξηλθον"]),
("28","manifested in flesh","E",["1Tim 3:16"],["εφανερωθη εν σαρκι"]),
("28","the word became flesh","J",["John 1:14"],["σαρξ εγενετο"]),
("28","sober and drunk","P",["Legum_allegoriarum_libri_i_iii 82"],["μεθη","νηψεωσ"]),
("29","flesh from flesh, spirit from spirit","J",["John 3:6"],["σαρξ εστιν","πνευμα εστιν"]),
("30","where two or three are gathered","S",["Matt 18:20"],["δυο η τρεισ"]),
("31","no prophet in his homeland; physician","S",["Luke 4:23","Luke 4:24"],["ιατρε","πατριδι"]),
("32","a city on a mountain","S",["Matt 5:14"],["πολισ","ορουσ"]),
("33","preach from the housetops; the lamp","S",["Matt 10:27","Matt 5:15"],["δωματων","λυχνον"]),
("34","the blind leading the blind","S",["Matt 15:14"],["τυφλοσ","τυφλον"]),
("35","binding the strong man","S",["Mark 3:27"],["ισχυρου","δηση"]),
("36","do not be anxious what you will wear","S",["Matt 6:25"],["μεριμνατε","ενδυσησθε"]),
("37","naked and not ashamed","L",["Γένεσις 2:25"],["γυμνοι","ησχυνοντο"]),
("37","the naked soul","P",["Legum_allegoriarum_libri_i_iii 61"],["γυμνωσιν"]),
("38","desired to hear","S",["Matt 13:17"],["επεθυμησαν","ακουσαι"]),
("38","you will seek me and not find","J",["John 7:34"],["ζητησετε με","ουχ ευρησετε"]),
("38","they will seek me and not find","L",["Παροιμίαι 1:28"],["ζητησουσιν με","ουχ ευρησουσιν"]),
("39","took the key of knowledge","S",["Luke 11:52"],["κλειδα τησ γνωσεωσ"]),
("39","wise as serpents","S",["Matt 10:16"],["οφεισ","ακεραιοι"]),
("40","every plant not planted will be uprooted","S",["Matt 15:13"],["φυτεια","εκριζωθησεται"]),
("40","the vine","J",["John 15:1","John 15:6"],["αμπελοσ","εβληθη"]),
("41","to whoever has, it will be given","S",["Mark 4:25"],["εχει","δοθησεται"]),
("42","strangers and sojourners","E",["Heb 11:13"],["ξενοι","παρεπιδημοι"]),
("43","who are you","J",["John 8:25"],["συ τισ ει"]),
("43","the tree known by its fruit","S",["Matt 12:33"],["δενδρον","καρπου"]),
("44","blasphemy against the spirit","S",["Mark 3:28","Mark 3:29"],["βλασφημ","πνευμα το αγιον"]),
("45","grapes from thorns; good treasure","S",["Luke 6:44","Luke 6:45"],["ακανθων","σταφυλην","θησαυρου"]),
("46","none greater than John","S",["Matt 11:11"],["μειζων","ιωαννου"]),
("47","two masters; new wine, old skins","S",["Matt 6:24","Mark 2:22"],["δυσι κυριοισ","ασκουσ"]),
("47","the old is good","S",["Luke 5:39"],["παλαιον","χρηστοσ"]),
("48","say to the mountain, move","S",["Matt 18:19","Matt 17:20"],["συμφωνησωσιν","μεταβηθι"]),
("49","the solitary (μοναχοί)","P",["De_vita_contemplativa 25"],["μοναστηριον"]),
("50","whence I came","J",["John 8:14"],["ποθεν ηλθον"]),
("50","the image and the light","P",["De_opificio_mundi 31"],["εικων","φωσ"]),
("51","the hour is coming and now is","J",["John 5:25"],["ερχεται ωρα και νυν εστιν"]),
("51","the kingdom does not come with observation","S",["Luke 17:20"],["παρατηρησεωσ"]),
("51","in the rest of the dead","L",["Ἐκκλησιαστικός 38:23"],["αναπαυσει νεκρου"]),
("52","the scriptures testify of me; you will not come to me","J",["John 5:39","John 5:40"],["γραφασ","μαρτυρουσαι"]),
("52","all the prophets, concerning himself","S",["Luke 24:27"],["προφητων","περι εαυτου"]),
("53","circumcision of the heart, in the spirit","E",["Rom 2:28","Rom 2:29"],["περιτομη καρδιασ","πνευματι"]),
("53","circumcise your hearts","L",["Ἱερεμίας 4:4"],["περιτμηθητε","καρδιασ"]),
("53","circumcision allegorized","P",["De_specialibus_legibus_lib_i_iv_ 8"],["περιτομ|περιτεμν"]),
("54","blessed the poor","S",["Luke 6:20"],["μακαριοι οι πτωχοι"]),
("55","hate father and mother; the cross","S",["Luke 14:26","Luke 14:27"],["μισει","σταυρον"]),
("56","the body a corpse","P",["De_gigantibus 15"],["νεκρον","σωμα"]),
("57","the weeds","S",["Matt 13:25","Matt 13:30"],["ζιζανια"]),
("58","blessed who endures; finds life","E",["Jas 1:12"],["μακαριοσ","ζωησ"]),
("58","blessed the persecuted","S",["Matt 5:10"],["δεδιωγμενοι"]),
("59","you will seek me and not find; where I go","J",["John 13:33"],["ζητησετε με"]),
("60","the lamb of God","J",["John 1:29"],["αμνοσ"]),
("61","two on one bed; one taken","S",["Luke 17:34"],["κλινησ","παραλημφθησεται"]),
("61","all things given me by my Father","S",["Matt 11:27"],["παρεδοθη","πατροσ"]),
("62","the mystery given to you","S",["Mark 4:11"],["μυστηριον"]),
("62","left hand, right hand","S",["Matt 6:3"],["αριστερα","δεξια"]),
("62","mysteries for the initiated","P",["De_Cherubim 48"],["μυστηρια","αμυητων"]),
("63","the rich fool and his barns","S",["Luke 12:16","Luke 12:18","Luke 12:20"],["αποθηκασ","αφρων"]),
("64","the great supper; excuses","S",["Luke 14:16","Luke 14:18"],["δειπνον","παραιτεισθαι"]),
("65","the tenants","S",["Mark 12:1","Mark 12:7"],["αμπελωνα","κληρονομοσ"]),
("65","the vineyard of the beloved","L",["Ἠσαΐας 5:1"],["αμπελων"]),
("66","the rejected stone","S",["Mark 12:10"],["λιθον","απεδοκιμασαν"]),
("66","the rejected stone","L",["Ψαλμοί 117:22"],["λιθον","απεδοκιμασαν"]),
("67","gain the world, lose oneself","S",["Luke 9:25"],["κοσμον","εαυτον"]),
("67","know yourself","P",["De_somniis_lib_i_ii_ 57"],["γνωθι σαυτον"]),
("68","blessed when they persecute you","S",["Matt 5:11"],["διωξωσιν"]),
("69","blessed the hungry, they will be filled","S",["Luke 6:21"],["πεινωντεσ","χορτασθησεσθε"]),
("71","destroy this temple","J",["John 2:19"],["λυσατε","ναον"]),
("71","I will destroy this temple","S",["Mark 14:58"],["καταλυσω","ναον"]),
("72","who made me a divider","S",["Luke 12:13","Luke 12:14"],["κληρονομιαν","μεριστην"]),
("73","the harvest great, the labourers few","S",["Matt 9:37","Matt 9:38"],["θερισμοσ","εργαται"]),
("75","the bridegroom and the door","S",["Matt 25:10"],["νυμφιοσ","θυρα"]),
("76","the merchant and the pearl","S",["Matt 13:45","Matt 13:46"],["εμπορω","μαργαριτ"]),
("76","where moth does not consume","S",["Matt 6:20"],["σησ","θησαυριζετε"]),
("77","I am the light of the world","J",["John 8:12"],["φωσ του κοσμου"]),
("77","wisdom pervades all things","L",["Σοφία_Σαλομῶντος 7:24","Σοφία_Σαλομῶντος 7:26"],["διηκει","φωτοσ"]),
("77","the one who splits wood","L",["Eccl 10:9"],["בוקע עצים"]),
("78","why did you go out to the desert; a reed; soft clothes","S",["Matt 11:7","Matt 11:8"],["ερημον","καλαμον","μαλακοισ"]),
("79","blessed the womb; blessed who hear","S",["Luke 11:27","Luke 11:28"],["κοιλια","μαστοι"]),
("79","blessed the barren","S",["Luke 23:29"],["στειραι"]),
("80","the body a corpse","P",["Legum_allegoriarum_libri_i_iii 108"],["νεκρου","σωματι"]),
("81","already rich, already reigning","E",["1Cor 4:8"],["επλουτησατε","εβασιλευσατε"]),
("82","not far from the kingdom","S",["Mark 12:34"],["ου μακραν"]),
("83","the image of God","L",["Γένεσις 1:27"],["κατ’ εικονα"]),
("83","the image and the light","P",["De_opificio_mundi 31"],["εικων","φωσ"]),
("84","after our image and likeness","L",["Γένεσις 1:26"],["εικονα","ομοιωσιν"]),
("85","Adam from the earth, the breath of life","L",["Γένεσις 2:7"],["πνοην ζωησ"]),
("85","the moulded man and the man after the image","P",["De_opificio_mundi 134"],["πλασθεντοσ","εικονα"]),
("85","the first Adam","E",["1Cor 15:45"],["αδαμ","ψυχην ζωσαν"]),
("86","foxes have holes","S",["Matt 8:20"],["αλωπεκεσ","φωλεουσ"]),
("87","the body a corpse","P",["Legum_allegoriarum_libri_i_iii 69"],["σωμα","νεκρον"]),
("89","washing the outside of the cup","S",["Luke 11:39","Luke 11:40"],["εξωθεν","ποτηριου"]),
("90","my yoke easy; rest","S",["Matt 11:29","Matt 11:30"],["ζυγον","αναπαυσιν"]),
("90","put your neck under the yoke; I found rest","L",["Ἐκκλησιαστικός 51:26","Ἐκκλησιαστικός 51:27"],["ζυγον","αναπαυσιν"]),
("91","the face of the sky","S",["Luke 12:56"],["προσωπον","ουρανου"]),
("92","seek and you will find","S",["Matt 7:7"],["ζητειτε"]),
("92","what I did not tell you before","J",["John 16:4","John 16:5"],["εξ αρχησ ουκ ειπον"]),
("93","do not give what is holy to dogs","S",["Matt 7:6"],["αγιον","κυσιν","μαργαριτ"]),
("94","knock and it will be opened","S",["Matt 7:8"],["κρουοντι","ανοιγ"]),
("95","lend, expecting nothing","S",["Luke 6:34","Luke 6:35"],["δανιζετε|δανειζετε","απελπιζοντεσ"]),
("95","no interest","L",["Ἔξοδος 22:24"],["τοκον"]),
("96","the leaven a woman hid","S",["Matt 13:33"],["ζυμη","γυνη"]),
("99","your brothers and mother outside","S",["Mark 3:31","Mark 3:32","Mark 3:35"],["μητηρ","αδελφοι","εξω"]),
("100","Caesar's coin","S",["Mark 12:16","Mark 12:17"],["καισαροσ","αποδοτε"]),
("101","hate father and mother","S",["Luke 14:26"],["μισει","μητερα"]),
("103","where the thief comes","S",["Matt 24:43"],["κλεπτησ"]),
("104","the bridegroom taken; then they will fast","S",["Mark 2:19","Mark 2:20"],["νυμφιοσ","νηστευσουσιν"]),
("105","we were not born of fornication","J",["John 8:41"],["πορνειασ"]),
("106","the two one; the sons of man","E",["Eph 2:15"],["δυο","ενα καινον ανθρωπον"]),
("106","move, mountain","S",["Matt 17:20"],["μεταβηθι"]),
("107","the shepherd and the hundred sheep","S",["Matt 18:12","Matt 18:13"],["εκατον","προβατα"]),
("107","I will seek the lost","L",["Ἰεζεκιήλ 34:16"],["απολωλοσ","ζητησω"]),
("108","whoever drinks of the water I give","J",["John 4:14"],["πιη","υδατοσ"]),
("108","those who drink me will thirst again","L",["Ἐκκλησιαστικός 24:21"],["πινοντεσ με","διψησουσιν"]),
("109","treasure hidden in a field","S",["Matt 13:44"],["θησαυρω κεκρυμμενω","αγρω"]),
("110","sell what you have","S",["Mark 10:21"],["πωλησον"]),
("110","already rich","E",["1Cor 4:8"],["επλουτησατε"]),
("111","the heaven rolled up like a scroll","L",["Ἠσαΐας 34:4"],["ειλιγησεται","βιβλιον"]),
("111","of whom the world was not worthy","E",["Heb 11:38"],["ουκ ην αξιοσ ο κοσμοσ"]),
("112","flesh and soul","P",["Legum_allegoriarum_libri_i_iii 108"],["σωματι","ψυχησ"]),
("113","the kingdom does not come with observation; here, there","S",["Luke 17:20","Luke 17:21"],["ιδου ωδε","εκει"]),
]
# 70, 74, 97, 98, 102 and 114 are entered with no row: no extant supplier named before the check, except Revelation's rows for 98 and 114 (2BK).
```

The 2BK rows (R) for: Prol., 2, 3, 4, the ear (8, 21, 24, 63, 65, 96), 10, 11, 13, 16, 18, 19, 21 (sickle), 23, 28, 32, 37, 51, 52, 56/80, 60, 61, 62, 64, 75, 76, 77, 83/84, 88, 93, 98, 104, 108, 111, 114.

Disclosed: the ledger was written from the reader's knowledge of the standard parallels (Aland's synopsis, the commentaries' lists as remembered) and of T5. Several L and P rows (Sir 38:23, Wis 7:18, Opif 134, Gig 15, Cher 48, Fug 46, Somn 1.57, LA 108, Gen 2:25, 1QS 3:13, 1Q20 15:10) were seen in T5's run, and their holding is not news.
