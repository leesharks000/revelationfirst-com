# 1 Clement read against Revelation

Working file, 17 December 2026. Not deposited. Every Greek citation is quoted from its seat: 1 Clement from Lake 1912 (clement-of-rome-greek, seated for The Second Custody, EA-CORPORA-46); Revelation and the rest of the New Testament from Nestle 1904 (gnt-nestle1904); the Septuagint from Swete (lxx-swete); Josephus and Philo from their seats.

## 0. Method

0.1. Two instruments, both in this folder. `contacts.py` finds shared runs of two to five content words between each of 1 Clement's 400 sections and Revelation's 405 verses, and checks each run against the Septuagint and the rest of the New Testament. `cooccur.py` finds the 1 Clement section and Revelation verse pairs that share the most uncommon vocabulary, and for each pair names the single verse elsewhere (Septuagint or New Testament) that comes closest. Outputs: `contacts.txt`, `cooccur.txt`.

0.2. The instruments find wording. The letter was then read through, all sixty-five chapters, for contacts they cannot see: shared figures, scenes and frames.

0.3. Three grades. A: a join of two or more scriptural sources that stands joined only in Revelation and 1 Clement. B: a scene retold with furniture its source does not have and Revelation does. C: shared terms and frames, each of which could come from a common source.

## 1. The received reading first

1.1. 1 Clement is a letter from the church at Rome to the church at Corinth, usually dated about 96 and assigned to Clement, Rome's third bishop after Peter. Revelation is usually dated about 95, under Domitian, on Irenaeus's word (Adv. haer. 5.30.3). On that chronology the two are near contemporaries, written at opposite ends of the Aegean. The usual view is that 1 Clement does not know Revelation: the contacts are drawn from scripture and worship the two communities share, and 1 Clement nowhere names John or his book. On that reading, 1 Clement is the earliest outside witness to a letter of Paul (47.1) and to Hebrews (36.2–5), and it has no bearing on Revelation.

## 2. What the letter holds of itself

2.1. Sender and addressee only: "Ἡ ἐκκλησία τοῦ θεοῦ ἡ παροικοῦσα Ῥώμην τῆ ἐκκλησίᾳ τοῦ θεοῦ τῇ παροικούσῃ Κόρινθον" (preface). The text names no author. The name Clement comes from the manuscripts' titles and later report.

2.2. No emperor, no year. The date rests on 1.1, "Διὰ τὰς αἰφνιδίους καὶ ἐπαλλήλους γενομένας ἡμῖν συμφορὰς καὶ περιπτώσεις", read as Domitian's persecution, joined to Eusebius 3.15, which sets Clement's succession under Domitian and says nothing of the letter (#1851).

2.3. Paul: one letter, to the church being written to, "Ἀναλάβετε τὴν ἐπιστολὴν τοῦ μακαρίου Παύλου τοῦ ἀποστόλου" (47.1), recalled through the parties of Paul, Cephas and Apollos (47.3; 1 Cor 1:12); 1 Cor 2:9 quoted at 34.8. Paul's career at 5.5–7 (seven times in chains, exiled, stoned, herald in east and west, to "τὸ τέρμα τῆς δύσεως") is not Acts' account. Galatians is not cited.

2.4. Hebrews: 36.2–5 draws on Heb 1:3–13 (radiance, angels as spirits and flame, Ps 2:7, Ps 110:1).

## 3. Grade A: joins found only in Revelation and 1 Clement

3.1. **The reward and the rendering (34.3; Rev 22:12).**
- 1 Clement: "Ἰδοὺ ὁ κύριος, καὶ ὁ μισθὸς αὐτοῦ πρὸ προσώπου αὐτοῦ, ἀποδοῦναι ἑκάστῳ κατὰ τὸ ἔργον αὐτοῦ."
- Revelation: "Ἰδοὺ ἔρχομαι ταχύ, καὶ ὁ μισθός μου μετ’ ἐμοῦ, ἀποδοῦναι ἑκάστῳ ὡς τὸ ἔργον ἐστὶν αὐτοῦ."
- Sources: Isa 40:10 "ἰδοὺ ὁ μισθὸς αὐτοῦ μετʼ αὐτοῦ, καὶ τὸ ἔργον ἐναντίον αὐτοῦ"; Isa 62:11 "ἔχων τὸν ἑαυτοῦ μισθόν, καὶ τὸ ἔργον"; Prov 24:12 "ὃς ἀποδίδωσιν ἑκάστῳ κατὰ τὰ ἔργα αὐτοῦ".
- The run "ἀποδοῦναι ἑκάστῳ … ἔργον" stands in no Septuagint verse and no other New Testament verse. Isaiah supplies the reward; Proverbs the rendering to each; Revelation and 1 Clement join them. Lake's apparatus at 34.3 lists Rev. 22, 12 beside Isaiah and Proverbs (the seat's OCR reads "Hev."). 1 Clement introduces it as foretold: "προλέγει γὰρ ἡμῖν".

3.2. **The name blotted out of the book of the living (53.3–4; Rev 3:5).**
- 1 Clement: "ἐξαλείψω τὸ ὄνομα αὐτῶν ὑποκάτωθεν τοῦ οὐρανοῦ" (53.3), then Moses: "ἢ κἀμὲ ἐξάλειψον ἐκ βίβλου ζώντων" (53.4).
- Revelation: "οὐ μὴ ἐξαλείψω τὸ ὄνομα αὐτοῦ ἐκ τῆς βίβλου τῆς ζωῆς".
- Sources: Deut 9:14 "ἐξαλείψω τὸ ὄνομα αὐτῶν ὑποκάτωθεν τοῦ οὐρανοῦ"; Exod 32:32 "ἐξάλειψόν με ἐκ τῆς βίβλου σου ἧς ἔγραψας"; Ps 68:29 "ἐξαλειφθήτωσαν ἐκ βίβλου ζώντων".
- Three verses, three books. The blotting of the name is Deuteronomy's; the book is Exodus's; the book of the living is the Psalm's. 1 Clement sets them in one exchange. Revelation's 3:5 joins the blotting of the name to the book in one clause, as the book of life, with the threat turned to a promise.

3.3. **The throne room (34.6; Rev 4:8 and 5:11).**
- 1 Clement: "λέγει γὰρ ἡ γραφή: Μύριαι μυριάδες παρειστήκεισαν αὐτῷ, καὶ χίλιαι χιλιάδες ἐλειτούργουν αὐτῷ, καὶ ἐκέκραγον, Ἅγιος, ἅγιος, ἅγιος κύριος σαβαώθ, πλήρης πᾶσα ἡ κτίσις τῆς δόξης αὐτοῦ."
- Sources: Dan 7:10 in Theodotion's wording ("χίλιαι χιλιάδες ἐλειτούργουν αὐτῷ, καὶ μύριαι μυριάδες παριστήκεισαν"); Isa 6:3 ("πλήρης πᾶσα ἡ γῆ").
- Revelation: the trisagion of the living creatures at 4:8; "μυριάδες μυριάδων καὶ χιλιάδες χιλιάδων" around the throne at 5:11. Daniel's court and Isaiah's seraphim, set in one throne room.
- 1 Clement quotes them as one scripture, "ἡ γραφή", and changes Isaiah's "earth" to "creation" (κτίσις). Revelation's throne room ends with every creature, "πᾶν κτίσμα", answering (5:13).
- This join is the weakest of the four. Both verses are liturgical, and whether they were already paired in worship before either text is not settled here; the pairing recurs in later liturgy. It is entered because both texts make the angels' worship the model for the assembly's ("ὡς ἐξ ἑνὸς στόματος βοήσωμεν", 34.7).

3.4. **"Great and marvellous" (26.1, 50.1, 53.3; Rev 15:1).**
- Revelation: "ἄλλο σημεῖον ἐν τῷ οὐρανῷ μέγα καὶ θαυμαστόν" (15:1).
- 1 Clement, three times: "Μέγα καὶ θαυμαστὸν οὖν νομίζομεν εἶναι" (26.1, at the end of the phoenix, which 25.1 calls "τὸ παράδοξον σημεῖον"); "πῶς μέγα καὶ θαυμαστόν ἐστιν ἡ ἀγάπη" (50.1); "ποιήσω σε εἰς ἔθνος μέγα καὶ θαυμαστὸν" (53.3).
- The Septuagint never has the singular phrase. At 53.3 1 Clement is quoting Deut 9:14, which reads "εἰς ἔθνος μέγα καὶ ἰσχυρόν". The letter replaced Deuteronomy's "strong" with "marvellous".
- At 26.1 the phrase follows a sign (σημεῖον), as at Rev 15:1.

## 4. Grade B: the rods of the twelve tribes (43.1–6)

4.1. 1 Clement retells Numbers 17. Moses has the twelve phylarchs bring rods "ἐπιγεγραμμένας ἑκάστης φυλῆς κατ’ ὄνομα", then:
- "ἔδησεν καὶ ἐσφράγισεν τοῖς δακτυλίοις τῶν φυλάρχων" (43.2): he bound them and sealed them with the phylarchs' rings;
- "κλείσας τὴν σκηνὴν ἐσφράγισεν τὰς κλεῖδας ὡσαύτως καὶ τὰς ῥάβδους" (43.3): he shut the tent and sealed the keys as he had the rods;
- "ἐπεδείξατο τοῖς φυλάρχοις τὰς σφραγῖδας, καὶ ἤνοιξεν τὴν σκηνὴν τοῦ μαρτυρίου" (43.5): in the morning he showed the phylarchs the seals and opened the tent of witness;
- the tribe whose rod buds is chosen "εἰς τὸ ἱερατεύειν καὶ λειτουργεῖν αὐτῷ" (43.4).

4.2. Numbers 17:2–11 has the twelve rods, the names inscribed, the tent of witness, Aaron's rod budding. It has no binding, no seals, no rings, no keys, no shutting and no opening. Josephus's retelling (AJ 4.63–65) and Philo's (Mos. 2.178–180) add none of them either.

4.3. What 1 Clement adds is Revelation's furniture:
- the names of the twelve tribes inscribed: "ὀνόματα ἐπιγεγραμμένα, ἅ ἐστιν τῶν δώδεκα φυλῶν υἱῶν Ἰσραήλ" (Rev 21:12);
- the twelve tribes sealed (7:4–8);
- the book sealed with seven seals (5:1), and the question of who is worthy "ἀνοῖξαι τὸ βιβλίον καὶ λῦσαι τὰς σφραγῖδας" (5:2);
- the key: "ὁ ἔχων τὴν κλεῖν Δαυείδ, ὁ ἀνοίγων καὶ οὐδεὶς κλείσει" (3:7);
- the tent of witness opened: "ἠνοίγη ὁ ναὸς τῆς σκηνῆς τοῦ μαρτυρίου ἐν τῷ οὐρανῷ" (15:5);
- the chosen made priests (1:6; 5:10; 20:6).

4.4. The dispute 1 Clement uses the story for is which tribe's name the priesthood is to bear ("ὁποία αὐτῶν εἴη τῷ ἐνδόξῳ ὀνόματι κεκοσμημένη"). It decides the dispute by a sealed thing opened before all.

## 5. Grade C: shared terms and frames

5.1. *The number of the elect.* "τὸν ἀριθμὸν τῶν ἐκλεκτῶν αὐτοῦ" (2.4); "ἐν τῷ ἀριθμῷ τῶν ὑπομενόντων" (35.4); "εἰς τὸν ἀριθμὸν τῶν σωζομένων" (58.2); "τὸν ἀριθμὸν τὸν κατηριθμημένον τῶν ἐκλεκτῶν αὐτοῦ ἐν ὅλῳ τῷ κόσμῳ διαφυλάξῃ ἄθραυστον" (59.2). Revelation: the number of the sealed (7:4); the slain to rest "ἕως πληρωθῶσιν" (6:11).

5.2. *Endurance.* ὑπομονή and ὑπομένω: Revelation 7 times (1:9; 2:2, 3, 19; 3:10; 13:10; 14:12). 1 Clement makes Paul "ὑπομονῆς βραβεῖον" and "ὑπομονῆς … μέγιστος ὑπογραμμός" (5.5, 7), and asks to be found "ἐν τῷ ἀριθμῷ τῶν ὑπομενόντων" (35.4). The word is common in Paul as well.

5.3. *The Almighty.* παντοκράτωρ: Revelation 9 times; the rest of the New Testament once (2 Cor 6:18, in a quotation); 1 Clement 7 times, from the greeting on ("ἀπὸ παντοκράτορος θεοῦ", preface).

5.4. *The doxology with the throne.* "δόξα, τιμή, κράτος καὶ μεγαλωσύνη, θρόνος αἰώνιος, ἀπὸ τῶν αἰώνων εἰς τοὺς αἰῶνας τῶν αἰώνων" (65.2). Revelation: "Τῷ καθημένῳ ἐπὶ τῷ θρόνῳ καὶ τῷ Ἀρνίῳ ἡ εὐλογία καὶ ἡ τιμὴ καὶ ἡ δόξα καὶ τὸ κράτος εἰς τοὺς αἰῶνας τῶν αἰώνων" (5:13). Doxologies are common; the throne inside one is not.

5.5. *He comes quickly; the vine ripe.* "ταχὺ ἥξει καὶ οὐ χρονιεῖ, καὶ ἐξαίφνης ἥξει ὁ κύριος εἰς τὸν ναὸν αὐτοῦ" (23.5; Isa 13:22 with Mal 3:1), after the vine brought in a short time to the ripe grape, "σταφυλὴ παρεστηκυῖα" (23.4). Revelation: "ἔρχομαι ταχύ" (22:7, 12, 20); the vine of the earth harvested "ὅτι ἤκμασαν αἱ σταφυλαὶ αὐτῆς" (14:18).

5.6. *Blessed are those who enter by the gate.* "πύλη γὰρ δικαιοσύνης ἀνεῳγυῖα εἰς ζωὴν … ἐν ᾗ μακάριοι πάντες οἱ εἰσελθόντες" (48.2–4, from Ps 117:19–20). Revelation: "μακάριοι οἱ πλύνοντες τὰς στολὰς αὐτῶν … καὶ τοῖς πυλῶσιν εἰσέλθωσιν εἰς τὴν πόλιν" (22:14).

5.7. *Firstfruits taken from among the peoples.* An unidentified scripture: "Ἰδού, κύριος λαμβάνει ἑαυτῷ ἔθνος ἐκ μέσου ἐθνῶν, ὥσπερ λαμβάνει ἄνθρωπος τὴν ἀπαρχὴν αὐτοῦ τῆς ἅλω" (29.3); the apostles appoint "τὰς ἀπαρχὰς αὐτῶν" (42.4). Revelation: "οὗτοι ἠγοράσθησαν ἀπὸ τῶν ἀνθρώπων ἀπαρχὴ τῷ Θεῷ καὶ τῷ Ἀρνίῳ" (14:4).

5.8. *Faithful, just in judgments, marvellous.* "ὁ πιστὸς ἐν πάσαις ταῖς γενεαῖς, δίκαιος ἐν τοῖς κρίμασιν, θαυμαστὸς ἐν ἰσχύϊ" (60.1); "βασιλεῦ τῶν αἰώνων" (61.2). Revelation's song of Moses and the Lamb: "Μεγάλα καὶ θαυμαστὰ τὰ ἔργα σου … δίκαιαι καὶ ἀληθιναὶ αἱ ὁδοί σου" (15:3); "ἀληθιναὶ καὶ δίκαιαι αἱ κρίσεις σου" (16:7). Both stand on Moses' song, Deut 32:4. "King of the ages" is also 1 Tim 1:17's; Nestle reads "τῶν ἐθνῶν" at Rev 15:3.

5.9. *A great multitude of the elect who suffered.* "συνηθροίσθη πολὺ πλῆθος ἐκλεκτῶν, οἵτινες πολλαῖς αἰκίαις καὶ βασάνοις … παθόντες" (6.1). Revelation: "ὄχλος πολύς … οἱ ἐρχόμενοι ἐκ τῆς θλίψεως τῆς μεγάλης" (7:9, 14).

5.10. *The harlot and the scarlet, inverted.* Rahab "ἡ πόρνη" is saved by a sign, the scarlet hung from her house, "κόκκινον, πρόδηλον ποιοῦντες, ὅτι διὰ τοῦ αἵματος τοῦ κυρίου λύτρωσις ἔσται", and "οὐ μόνον πίστις, ἀλλὰ καὶ προφητεία ἐν τῇ γυναικὶ γέγονεν" (12.7–8). Revelation's harlot is dressed in scarlet (17:3–4) and drunk with the blood of the saints (17:6). Same three terms, opposite valuation.

## 6. Authority given to rulers (60.4–61.2)

6.1. The prayer asks God, "Σύ, δέσποτα, ἔδωκας τὴν ἐξουσίαν τῆς βασιλείας αὐτοῖς", that the assembly may know "τὴν ὑπὸ σοῦ αὐτοῖς δεδομένην δόξαν καὶ τιμὴν" and be subject, "ὑποτάσσεσθαι αὐτοῖς" (61.1). God gives "τοῖς υἱοῖς τῶν ἀνθρώπων δόξαν καὶ τιμὴν καὶ ἐξουσίαν τῶν ἐπὶ τῆς γῆς ὑπαρχόντων" (61.2). Peace is asked "πᾶσιν τοῖς κατοικοῦσιν τὴν γῆν" (60.4).

6.2. Revelation uses the same vocabulary the other way.
- The dragon gives the beast "τὴν δύναμιν αὐτοῦ καὶ τὸν θρόνον αὐτοῦ καὶ ἐξουσίαν μεγάλην" (13:2).
- The ten kings "ἐξουσίαν ὡς βασιλεῖς μίαν ὥραν λαμβάνουσιν μετὰ τοῦ θηρίου" (17:12), and God puts it in their hearts "δοῦναι τὴν βασιλείαν αὐτῶν τῷ θηρίῳ" (17:17).
- Glory and honour are the throne's and the Lamb's (4:11; 5:12–13).
- "Those who dwell on the earth" are the ones who worship the beast (13:8).

6.3. Both texts hold that rulers' authority is given. 1 Clement makes the gift the ground of submission. Revelation traces it to the dragon and sets worth (ἄξιος, 4:11; 5:2, 9, 12) against it. This is the grant #1846 §3.5c names: standing conferred from below or from the side, set over what is worthy.

## 7. What 1 Clement does not have

7.1. The Lamb (only Isaiah 53's ἀμνός, 16.7); Babylon; the beast; Satan or the dragon; the seven churches; John; any reference to Revelation by name. Of the New Testament it names only "the letter of the blessed Paul". It uses Hebrews without naming it.

## 8. Bearing on order

8.1. The relations in §§3–6 are textual facts, checked at the seats. Their direction is argued, not established.

8.2. On the received chronology, 1 Clement and Revelation draw on a shared store of scripture and worship, and none of the joins in §3 is a borrowing. Applied with one measure, that account has to explain four joins that the store does not show joined anywhere else, the seals and keys added to Numbers 17, and a quotation of Deuteronomy altered to Revelation's phrase.

8.3. The received account counts 1 Clement as setting a latest date for 1 Corinthians, because it names the letter. 1 Clement does not name Revelation. But it carries four of Revelation's joins, and one of them is marked by its own editor. By the same measure it sets a latest date for Revelation as well. Its own date rests on 1.1 and Eusebius 3.15.

8.4. On Revelation first, 1 Clement reads Revelation as scripture without naming it, as it reads Hebrews:
- §3: its joins are cited as "ἡ γραφή" and "προλέγει";
- §4: the rods are told with Revelation's seals, keys and opened tent;
- §6: its political theology answers Revelation 13 and 17 by reversing them.

## 9. Instrument record

9.1. `contacts.py`: 400 sections of 1 Clement against 405 verses of Revelation; 96 shared runs kept; 35 listed in `contacts.txt` after common two-word runs are dropped. `cooccur.py`: 58 section–verse pairs above threshold, in `cooccur.txt`. Most high scores are shared doxology ("εἰς τοὺς αἰῶνας τῶν αἰώνων, ἀμήν"). The rods (43.2 / 21:12; 43.5 / 6:1–8:1) and the blotted name (53.4 / 3:5) came up in the instrument. The join of §3.2, the alteration in §3.4 and the scenes of §§5–6 came from reading the letter through.
