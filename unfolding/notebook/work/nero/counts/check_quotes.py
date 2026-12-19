"""Check every quotation in THE-RAISED-NERO.md v0.1 against its seat: the OCR string as the seat has it, within the line range cited.
Lines are joined (hyphen at line end removed), whitespace collapsed.  python3 check_quotes.py /home/claude/repos/alexanarch"""
import sys, re, pathlib, unicodedata
C = pathlib.Path(sys.argv[1]) / "data/corpora"
def rng(f, a, b):
    L = (C / f).read_text(encoding="utf-8").split("\n")[a - 1:b]
    t = "\n".join(L); t = re.sub(r"-\s*\n\s*", "", t); return unicodedata.normalize("NFC", re.sub(r"\s+", " ", t))
SW = "swete-apocalypse-1906/text/apocalypseofstj00swet.ocr.txt"; BO = "bousset-offenbarung-1906/text/dieoffenbarungjo0000bous.ocr.txt"
CH = "ascension-of-isaiah-charles-1900/text/ascensionofisaia00unse.ocr.txt"; GE = "second-temple-pseudepigrapha/text/oracula-sibyllina-geffcken-1902.ocr.txt"
VI = "victorinus-pettau-csel-49/text/victoriniepiscop49victuoft.ocr.txt"
K = [("§1.1 Swete date", SW, 6061, 6062, "There are other indications of date which are more definite, and point in the same direction"),
     ("§1.1 Swete legend", SW, 6063, 6064, "the legend of Nero redivivus is in full view of the Apocalyptist in more than one passage"),
     ("§1.1 Swete Dio", SW, 6125, 6127, "yet living was still general (Dio Chrysostom"),
     ("§1.1 Swete dead", SW, 6129, 6130, "Nero is dead, but the stroke of his death"),
     ("§1.1 Swete 13:3 alive", SW, 34842, 34843, "still alive, and in hiding"),
     ("§1.1 Swete 13:3 or", SW, 34847, 34848, "The legend of Nero’s survival or resuscitation took root"),
     ("§1.1 Swete 17:11", SW, 42341, 42344, "redivivus though not in the sense which popular rumour attached to the phrase"),
     ("§1.2 Bousset source", BO, 8330, 8331, "einfach das Wiederfommen Neros von den Parthern erwartet"),
     ("§1.2 Bousset form", BO, 8331, 8334, "und doch wohl jpätere Sorm der Neroſage kennt, derzufolge Nero als das hölliihe Untier aus dem Abgrund erjcheint, aljo aus dem Totenreich wieder"),
     ("§1.2 Bousset Domitian", BO, 8346, 8352, "Damit aber kämen wir wieder an das Ende der Regierungszeit Domitians!"),
     ("§1.2 Bousset generation", BO, 8346, 8352, "jagen wir einmal etwa ein Menjchenalter"),
     ("§1.2 Bousset unmeasured", BO, 8334, 8346, "Wir können mit unſern Mitteln die Geſchichte der Nerojage kaum"),
     ("§1.2 Bousset earlier", BO, 8384, 8385, "Die Sage Tann jchließlich ſchon viel früher entjtanden fein"),
     ("§1.3 Charles decline", CH, 2699, 2700, "In due time the belief that Nero was still alive in the East began to die"),
     ("§1.3 Charles two courses", CH, 2745, 2748, "come in the form of the dead Nero, or Nero must be recalled to life by a Satanic miracle. The first course is adopted by the writer of the Ascension, the second by the author of Rev. xiii, xvii. 8, 11"),
     ("§2.1 Suet 57.1", "suetonius-claudius-to-domitian/text/suetonius-nero.txt", 328, 328, "quasi uiuentis et breui magno inimicorum malo reuersuri"),
     ("§2.1 Suet tomb", "suetonius-claudius-to-domitian/text/suetonius-nero.txt", 328, 328, "non defuerunt qui per longum tempus uernis aestiuisque floribus tumulum eius ornarent"),
     ("§2.1 Suet 57.2", "suetonius-claudius-to-domitian/text/suetonius-nero.txt", 330, 330, "qui se Neronem esse iactaret"),
     ("§2.2 Tac 2.8", "tacitus/text/historiae.txt", 202, 202, "velut Nero adventaret, vario super exitu eius rumore eoque pluribus vivere eum fingentibus credentibusque"),
     ("§2.2 Tac 1.2", "tacitus/text/historiae.txt", 6, 6, "mota prope etiam Parthorum arma falsi Neronis ludibrio"),
     ("§2.3 Dio 21.10", "dio-chrysostom-arnim-ii/text/dio-chrysostom-ii.ocr.txt", 18229, 18233, "νῦν ἔτι πάντες ἐπιϑυμοῦσι ζῆν. οἱ δὲ πλεῖστοι καὶ οἴονται, χαίπερ τρόπον τινὰ οὐχ ἅπαξ αὐτοῦ τεϑνηχότος, ἀλλὰ πολλάχις 80 Ob, μετὰ τῶν σφόδρα οἰηϑέντων αὐτὸν ζῆν."),
     ("§2.3 Dio unclear", "dio-chrysostom-arnim-ii/text/dio-chrysostom-ii.ocr.txt", 18229, 18229, "οὐδέπω γὰρ xol νῦν τοῦτό ys δῆλόν ἐστιν"),
     ("§2.4 Sib 4.120", GE, 8329, 8331, "ἄφαντος ἄπυστος ὑπὲρ πόρον Εὐφρήταο"),
     ("§2.4 Sib 5.33-34", GE, 8751, 8752, "ἀλλ ἔσται καὶ ἄιστος ὀλοίιος\" εἶτ᾽ ἀνακάμψει ἰσάζων ϑεῷ αὐτόν"),
     ("§2.4 Sib 5.363", GE, 9723, 9724, "ἥξει δ᾽ ἐκ περάτων γαίης μητροχτόνος. ἀνήρ φεύγων"),
     ("§2.4 Sib 8.70-71", GE, 11033, 11034, "ὅταν Y ἐπανέλϑῃ &x περάτων γαίης ὃ φυγὰς μητροχτόγνος"),
     ("§2.5 Lact 2.7", "lactantius/text/lactantius-mortibus.txt", 36, 36, "nusquam repente comparuit, ut ne sepulturae quidem locus in terra tam malae bestiae appareret"),
     ("§2.5 Lact 2.8", "lactantius/text/lactantius-mortibus.txt", 38, 38, "unde illum quidam deliri credunt esse translatum acuiuum reseruatum, Sibylla dicente matricidam profugum a finibus <terrae> esse uenturum"),
     ("§2.5 Lact nefas", "lactantius/text/lactantius-mortibus.txt", 38, 38, "< quod n >efas est credere"),
     ("§3.3 Iren 5.30.3", "irenaeus-adversus-haereses/text/harvey-ii.ocr.txt", 34531, 34538, "*EYANOeAZ enim nomen habet numerum de quo quzeritur: sed nihil de eo affirmamus. Sed et 3AATEINOZ"),
     ("§3.3 Iren Teitan", "irenaeus-adversus-haereses/text/harvey-ii.ocr.txt", 34538, 34538, "*TEITAN"),
     ("§4.1 Victorinus editio", VI, 8816, 8819, "Unum autem de capitibus occisum in mortem et plaga mortis eius curata est: Neronem dicit. constat enim, cum eundem insequeretur equitatus missus a senatu, ipsum sibi gulam succidisse. hunc ergo deus suscitatum mittere"),
     ("§4.1 Victorinus Jerome", VI, 8856, 8860, "hunc ergo suscitatum deus mittere"),
     ("§4.2 Commodian Instr", "commodian-csel-15/text/commodian.ocr.txt", 4792, 4792, "Cum fuerit autem Nero de inferno leuatus,"),
     ("§4.2 Commodian Babylon", "commodian-csel-15/text/commodian.ocr.txt", 4802, 4802, "Tunc Babylon meretrix (erit) incinefacta fauilla;"),
     ("§4.2 Commodian Carm", "commodian-csel-15/text/commodian.ocr.txt", 11971, 11979, "Ex infero redit, qui fuerat regno praeceptus Et diu seruatus cum pristino corpore notus. (820) Dicimus hunc autem Neronem esse uetustum, Qui Petrum et Paulum prius puniuit in urbe. Ipse redit iterum sub ipso saeculi fine 830 Ex locis apocryphis, qui fuit reseruatus in ista."),
     ("§4.3 Sulpicius", "sulpicius-severus-csel-1/text/sulpicius.ocr.txt", 5131, 5136, "incertum an 5 ipse sibi mortem consciuerit: certe corpus illius non repertum. 6 unde creditur, etiam si se gladio ipse transfixerit, curato uulnere eius seruatus, secundum illud, quod de eo scriptum est: et plaga mortis eius curata est, sub saeculi fine mittendus, ut mysterium iniquitatis exerceat."),
     ("§4.4 Augustine", "augustine-civitate-dei-dombart-ii/text/civitate-dei-ii.ocr.txt", 20416, 20421, "Neronem voluerit intellegi, cuius iam facta velut Anti20 christi videbantur. Unde nonnuUi ipsum resurrecturum et futurum Antichristum suspicantur; alii vero nec occisum putant, sed subtractum potius, ut putaretur occisus, et vivum occultari"),
     ("§5.1 Asc Isa 4.2", CH, 4132, 4178, "from his firmament in the likeness of a man,"),
     ("§5.1 Asc Isa matricide", CH, 4178, 4178, "a lawless king, the slayer of his mother"),
     ("§3.1 Rev 13:3", "gnt-nestle1904/text/Rev.txt", 215, 215, "μίαν ἐκ τῶν κεφαλῶν αὐτοῦ ὡς ἐσφαγμένην εἰς θάνατον, καὶ ἡ πληγὴ τοῦ θανάτου αὐτοῦ ἐθεραπεύθη"),
     ("§3.1 Rev 17:8", "gnt-nestle1904/text/Rev.txt", 287, 287, "τὸ θηρίον ὃ εἶδες ἦν καὶ οὐκ ἔστιν, καὶ μέλλει ἀναβαίνειν ἐκ τῆς ἀβύσσου"),
     ("§3.1 Rev 17:11", "gnt-nestle1904/text/Rev.txt", 290, 290, "ὃ ἦν καὶ οὐκ ἔστιν, καὶ αὐτὸς ὄγδοός ἐστιν καὶ ἐκ τῶν ἑπτά ἐστιν"),
     ("§5.3 Charles Rev 16:14", CH, 4252, 4253, "A closer parallel is to be found in Rev. xvi. 14"),
     ("§5.3 Charles signs", CH, 4288, 4289, "and perform signs and lying wonders (Rev. xiii. 14, xix."),
     ("§5.3 Charles worship", CH, 4300, 4330, "Of. Rev. xiii. 4, 8, 12"),
     ("§5.3 Asc 4.11 image", CH, 4332, 4333, "And he will set up his image before him in"),
     ("§5.3 Charles image note", CH, 4344, 4347, "In Rev. xiii. 14 the false prophet commanded those ‘that dwell on the earth, that they should make an image to the beast, who hath the stroke of the sword and lived,’ i.e. Nero redivivus"),
     ("§5.3 Charles Matt", CH, 4212, 4212, "dependent on Matt. xv. 13"),
     ("§5.3 Charles 2 Cor", CH, 4217, 4217, "is certainly derived from 2 Cor. v"),
     ("§5.3 Charles date", CH, 2716, 2717, "all events not later than go-100 4.D."),
     ("§5.4 Sib 5.158-159", GE, 9100, 9101, "ἥξει δ᾽ οὐρανόϑεν ἀστὴρ μέγας εἰς ἅλα ὅϊαν καὶ φλέξει πόντον βαϑὺν αὐτήν τε Βαβυλῶνα"),
     ("§5.4 Rev 8:10", "gnt-nestle1904/text/Rev.txt", 1, 99999, "ἔπεσεν ἐκ τοῦ οὐρανοῦ ἀστὴρ μέγας καιόμενος"),
     ("§5.4 Rev 8:8", "gnt-nestle1904/text/Rev.txt", 1, 99999, "ὡς ὄρος μέγα πυρὶ καιόμενον ἐβλήθη εἰς τὴν θάλασσαν"),
     ("§3.2 Rev 5:6", "gnt-nestle1904/text/Rev.txt", 88, 88, "Ἀρνίον ἑστηκὸς ὡς ἐσφαγμένον")]
bad = 0
for lab, f, a, b, s in K:
    t = rng(f, a, b); ok = unicodedata.normalize("NFC", re.sub(r"\s+", " ", s)) in t
    print(("OK  " if ok else "MISS"), lab, f.split("/")[0], f"l. {a}-{b}"); bad += not ok
for v, w in (("1:4", "ὁ ὢν καὶ ὁ ἦν καὶ ὁ ἐρχόμενος"), ("1:8", "ὁ ὢν καὶ ὁ ἦν καὶ ὁ ἐρχόμενος"), ("4:8", "ὁ ἦν καὶ ὁ ὢν καὶ ὁ ἐρχόμενος")):
    ok = w in (C / "gnt-nestle1904/text/Rev.txt").read_text(encoding="utf-8").split(f"Rev {v}\t")[1].split("\n")[0]
    print(("OK  " if ok else "MISS"), f"§3.2 Rev {v} {w}"); bad += not ok
print("misses:", bad); sys.exit(1 if bad else 0)
