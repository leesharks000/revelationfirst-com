# The letters inside the Septuagint, and Revelation's

Custody notebook §5.19bx. Lee, 2026-12-10 08:57: "lets look more carefully at epistled internal to septuagint books and revelation, maybe i am not understanding how revelation itself is adapting the genre".

**Sources.**
- The Septuagint text is the seated cleaned file `ledger/frames/lxx-clean.json`. Verse keys are the file's own; Esther's additions sit at 3:1a–7a (B) and 8:1a–24a (E).
- Revelation is quoted from the BLIND-01 packets, with place names masked.
- The inventory and the counts come from `letters.py`, output `letters.json`. The reading below is done on the texts.

## 1. The conventional reading, first and in full

Rev 2–3 are commonly called letters. Formally, they have nothing of the Greek letter in them: no "A to B, greeting" (χαίρειν), no health wish, no closing. The book as a whole does open and close as a letter: Rev 1:4–5 opens with χάρις ὑμῖν καὶ εἰρήνη, the Pauline greeting, and 22:21 closes with a grace benediction.

**Aune (NTS 1990)** reads the seven as a mixed genre and calls them "prophetic edicts". Their framework is the royal and imperial edict of the eastern Mediterranean, opened by τάδε λέγει. Into that frame goes the speech of the Hebrew prophets, whose messenger formula is the same τάδε λέγει.

**Other proposals:**
- the oracles against the nations (Isa 13–23, Jer 46–51, Ezek 25–32, Amos 1–2);
- the covenant formulary (Shea 1983);
- the local setting of each city (Ramsay 1904; Hemer 1986).

A recent study in the Harvard Theological Review reads the seven letters as fictions written "in the shadow of Paul".

On the conventional account, then, the book's frame is borrowed from Paul's letters, and the seven are edicts. That is the reading to beat.

## 2. The inventory

There are 44 documents quoted inside Septuagint books, in four kinds. They are counted by how each document opens.

| Kind | Documents | Opens with |
|---|---|---|
| PROPHETIC (a written oracle) | Elijah to Jehoram (2 Chr 21:12–15); Jeremiah to the exiles (Jer 36:1–23 LXX, MT 29); Jeremiah against Samaias and his letters (36:24–32); the Epistle of Jeremiah; Baruch's book sent to Jerusalem (Bar 1:1–14) | τάδε λέγει κύριος / οὕτως εἶπεν κύριος |
| EDICT (a king's word, sent or proclaimed) | Cyrus three times (2 Chr 36:23; 1 Esd 2:3–7; 2 Esd 1:2–4); the great king of Assyria by Rabshakeh (4 Kgdms 18:19–35, Isa 36); Sennacherib's letter (4 Kgdms 19:9–14); Nebuchadnezzar's commission (Jdt 2:5–13) | τάδε λέγει + the king's titles |
| HELLENIC (the Greek letter) | 1 Esdras (five); Esther B and E; Nebuchadnezzar's encyclical (Dan OG 4:34b–c; Theod 3:98–100); 1 Maccabees (eleven); 2 Maccabees (seven); 3 Maccabees (two) | A to B χαίρειν, closing ἔρρωσθε, often introduced as ἀντίγραφον, "a copy" |
| DISPATCH (reported in the narrative) | Hezekiah's letters, city to city (2 Chr 30:6–9); Jezebel's letters in Ahab's name (3 Kgdms 20:8–10); Jehu's (4 Kgdms 10:1–7); the Syrian king's for Naaman (4 Kgdms 5:5–7) | — |

**The forms divide cleanly.**
- No Greek letter in the Septuagint opens with τάδε λέγει.
- No τάδε λέγει document uses χαίρειν or ἔρρωσθε.
- The one partial exception is Esther B: Βασιλεὺς μέγας Ἀρταξέρξης … τάδε γράφει (3:1a). There the royal "thus says" has become "thus writes", inside a Greek copy.

**Revelation's seven fall entirely on the τάδε λέγει side.** All seven open τάδε λέγει ὁ + a title. None has χαίρειν, a health wish or a closing.

**The title after τάδε λέγει.** In the Septuagint, the formula followed by a title in the article is royal or divine:
- ὁ βασιλεὺς ὁ μέγας, ὁ κύριος πάσης τῆς γῆς (Jdt 2:5);
- ὁ βασιλεὺς ὁ μέγας βασιλεὺς Ἀσσυρίων (4 Kgdms 18:19, Isa 36:4);
- ὁ βασιλεὺς Περσῶν (1 Esd 2:3);
- ὁ ἅγιος τοῦ Ἰσραήλ (Isa 30:12), which Philadelphia's τάδε λέγει ὁ ἅγιος takes up;
- ὁ ὕψιστος … κατοικῶν τὸν αἰῶνα (Isa 57:15), a participle in the title, as in all seven of Revelation's (ὁ κρατῶν, ὁ ἔχων, ὁ περιπατῶν).

## 3. Readings

**1. Revelation keeps the two Septuagint forms apart, as the Septuagint does.**
- The book's frame is a greeting letter (1:4–5; 22:21).
- The seven inside it are τάδε λέγει documents.
- No Septuagint document combines the two, and neither does any of the seven.

So the seven are not letters set inside a letter. They are edicts and written oracles, quoted inside a dispatched book. This is the Septuagint's own habit: Esther, Ezra and the Maccabees carry their decrees and letters as documents inside the narrative.

**2. The book's frame has a Septuagint model: the king's vision sent as an encyclical (Daniel 4).**
- Theodotion: Ναβουχοδονοσὸρ ὁ βασιλεὺς πᾶσι τοῖς λαοῖς, φυλαῖς, καὶ γλώσσαις τοῖς οἰκοῦσιν ἐν πάσῃ τῇ γῇ· Εἰρήνη ὑμῖν πληθυνθείη (3:98).
- Old Greek: Ἔγραψε δὲ ὁ βασιλεὺς Ναβουχοδονοσὸρ ἐπιστολὴν ἐγκύκλιον πᾶσι τοῖς κατὰ τόπον ἔθνεσι (4:34b), and then the letter, εἰρήνη ὑμῖν πληθυνθείη ἐν παντὶ καιρῷ (4:34c).

What the king sends is the account of his vision and its outcome: a vision written up and dispatched as a letter to all the peoples. Revelation is a vision written up and dispatched to the seven churches (1:11: ὃ βλέπεις γράψον εἰς βιβλίον καὶ πέμψον ταῖς ἑπτὰ ἐκκλησίαις).

The New Testament letters that use Daniel's own greeting, εἰρήνη … πληθυνθείη, are three: 1 Pet 1:2, 2 Pet 1:2 and Jude 2. These are the eastern letters that §5.19bn found held to the seven. Paul's greeting, χάρις ὑμῖν καὶ εἰρήνη, is Revelation's (1:4). The Greek χαίρειν prescript occurs in the New Testament only at Jas 1:1 and in two letters quoted in Acts (15:23, 23:26).

**3. The great king's proclamation to a besieged city (4 Kgdms 18) has the slots of the seven.** Rabshakeh stands before Jerusalem's wall and speaks the Assyrian king's word to the city in its own language:

| Rabshakeh (4 Kgdms 18:28–32) | Revelation's seven |
|---|---|
| Ἀκούσατε τοὺς λόγους τοῦ μεγάλου βασιλέως (18:28) | ὁ ἔχων οὖς ἀκουσάτω |
| Τάδε λέγει ὁ βασιλεύς (18:29, 31) | τάδε λέγει ὁ … |
| a warning against the deceiver within: μὴ ἀκούετε Ἑζεκίου, ὅτι ἀπατᾷ ὑμᾶς (18:32) | Jezebel ἡ λέγουσα ἑαυτὴν προφῆτιν … πλανᾷ τοὺς ἐμοὺς δούλους (2:20); those who say they are Jews and are not (2:9; 3:9) |
| a promise to those who come out to him: καὶ φάγεται … καὶ πίεται … καὶ ζήσετε καὶ οὐ μὴ ἀποθάνητε (18:31–32) | τῷ νικῶντι δώσω αὐτῷ φαγεῖν ἐκ τοῦ ξύλου τῆς ζωῆς (2:7); οὐ μὴ ἀδικηθῇ ἐκ τοῦ θανάτου τοῦ δευτέρου (2:11); τοῦ μάννα τοῦ κεκρυμμένου (2:17) |
| a threat (18:33–35) | ἔρχομαί σοι … (2:5, 16); ἥξω (3:3) |

The Assyrian edict calls the city out to surrender and promises life under the great king. Revelation's seven call the churches to hold out and conquer, and promise life under the other king. The form is the same; the speaker and the direction are reversed. On the conventional account this is Aune's royal edict. The Septuagint supplies an instance of it with every slot, addressed to a city under siege.

**4. The one written prophetic letter in the Septuagint is Elijah's, and it is Thyatira's matter.** At 2 Chr 21:12–15, Elijah's word comes to King Jehoram ἐν γραφῇ:
- Τάδε λέγει Κύριος … Ἀνθʼ ὧν οὐκ ἐπορεύθης … καὶ ἐξεπόρνευσας τὸν Ἰούδαν … ὡς ἐξεπόρνευσεν οἶκος Ἀχαάβ;
- ἰδοὺ Κύριος πατάξει σε πληγὴν μεγάλην … ἐν τοῖς υἱοῖς σου;
- καὶ σὺ ἐν μαλακίᾳ πονηρᾷ, ἐν νόσῳ κοιλίας.

Thyatira (2:20–23) has every element:
- the house of Ahab in person, Jezebel;
- πορνεῦσαι;
- ἰδοὺ βάλλω αὐτὴν εἰς κλίνην, the bed of sickness;
- τὰ τέκνα αὐτῆς ἀποκτενῶ ἐν θανάτῳ, the stroke on the children.

The Septuagint's only prophet's letter is a charge of Ahab's fornication carried to a king, with sickness and death on the house. Revelation's longest letter is the charge of Jezebel's fornication, with the bed and the death of the children.

**5. Jezebel is the Septuagint's writer of sealed letters in another's name.** At 3 Kgdms 20:8: καὶ ἔγραψεν βιβλίον ἐπὶ τῷ ὀνόματι Ἀχαὰβ καὶ ἐσφραγίσατο τῇ σφραγῖδι αὐτοῦ. In Revelation:
- the woman who "calls herself a prophetess" teaches in Thyatira;
- the true king's letters go out under his own name;
- the book's seals are opened by the one who alone is worthy (5:1–9).

This is an observation of the figures held in common, not a claimed dependence.

**6. A king's letters carried city to city with a call to return (2 Chr 30:6–10).**
- Hezekiah's runners carry his letters through the cities: πόλιν ἐκ πόλεως.
- The message is Οἱ υἱοὶ Ἰσραήλ, ἐπιστρέψατε, four times in four verses, with "do not harden your hearts" and the promise of return.
- The cities laugh at them (30:10).

This is the Septuagint's circuit of letters to cities calling for repentance. Revelation's seven are a circuit (1:11). Repentance stands in five of them (Ephesus, Pergamum, Thyatira, Sardis, Laodicea), with the imperative μετανόησον in four.

**7. What this does to the custody question.**
- The mapping work (§5.19bd–5.19bw) set Paul's letters, which are Greek-Jewish letters, against seven documents of another kind: edicts and written oracles.
- Where Revelation *is* a letter is its frame, and that is where Paul matches it (FRAME-01, §5.19bm). This agrees with your working model of 18:27.
- The frame has its own Septuagint model in Daniel's encyclical.
- The seven have their models in the Septuagint's τάδε λέγει documents: the king's proclamation to a city, the prophet's written oracle, the king's letters of return. These are not Paul's.

On this reading, a seven-to-seven mapping between Paul and the seven compared two genres. Its failure is what the genres predict, whichever came first.

## 4. Open, as data

- The counts in `letters.json` are counts of markers. The four kinds are drawn from the openings, and the slot comparisons above are read from the texts, not computed.
- The Septuagint text carries OCR damage (for example ἀποστρέμμκι at 2 Chr 30:8). Every passage quoted above was read in the seated file.
- Not yet read:
  - the Aramaic letters of 2 Esdras (Ezra 4–7) as against 1 Esdras;
  - the Letter of Aristeas, the Septuagint's own founding letter, which is not in the seated file;
  - the Greek letter-collections around Revelation that are not in the Septuagint (the Elephantine and Bar Kokhba letters).
