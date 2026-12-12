FRAME = r'''
## 7. The frame

The plan (MELCHIZEDEK-WORKING §6) reconstructs the frame as Philip's was reconstructed: by the operations the eastern letters perform on their churches (PHILIP-FRAME §2, T1–T8), against the seat the reading settles. Two things on the letters change how that plan applies here.

**First, the opening survives.**
- Page 1 has the title in its upper margin (l. 5), and the text begins on its first line: "Jesus Christ, the Son of God…" (l. 6).
- Philip's Coptic opens in the middle of an argument, so its prescript had to be posited as lost before the Coptic. Melchizedek's first lines are on the page.
- The opening the letters give has no sender's name, no address to a city and no greeting word. What it does have, all within ten lines:
  - the Son as its first words;
  - a first person who will tell (l. 9, 11);
  - a garment of friendship and goodness (ll. 13–15);
  - a single reader called "brother" (l. 15).

**Second, both candidate seats are held, in the vision, by eastern letters with no sender.**
- At the shaft, Thyatira's letter is Hebrews. It opens on the Son with no name: ἐλάλησεν ἡμῖν ἐν Υἱῷ (Heb 1:2), from Τάδε λέγει ὁ Υἱὸς τοῦ Θεοῦ (Rev 2:18).
- At Laodicea the vision's letter is Barnabas (with its question mark). It opens on a greeting with no name: Χαίρετε, υἱοὶ καὶ θυγατέρες, ἐν ὀνόματι κυρίου τοῦ ἀγαπήσαντος ἡμᾶς, ἐν εἰρήνῃ (Barn. 1.1), from ὅσους ἐὰν φιλῶ (Rev 3:19).

So the opening operation (T1 with no sender, T2 with the address turned to people) is already performed on the letters, whichever of the two seats the text sits at. Nothing is added before l. 6 (§7.3). Only the closing depends on the seat, and the closing is where OPS-01 found the operations lean to their church (P3, mean rank 2.9 of 7).

### 7.1 The seat: what the reading gives each

Lee Sharks, 10:07: "a potential member of one of the open/undetermined Eastern seats". In the vision's table (PHILIP-FRAME §1), the two lower seats were open: Philadelphia (Philip?) and Laodicea (Barnabas?). Philip now holds Philadelphia (#1844). The reading points to two seats: Laodicea, the open one, and Thyatira, where Hebrews, the canon's book of Melchizedek, stands at the shaft.

**What can count.** Only what stands on the letters can count toward the seat: the Coptic's own Greek words (witnessed), and Greek that the Coptic admits in one way only (read). Words chosen by rule R cannot count, because the rule put Laodicea and Thyatira first, and their counts would be circular.

**The lookup (SEAT-01).**
- *What it does.* `melchizedek_seat_lookup.py` takes every Greek word the Coptic carries as its own (81 lemmas, from the bold of §3) and looks each up in the seven church letters. It is a lookup and not a test: every lemma is listed in `SEAT-01-results.json`, and nothing is weighted or chosen.
- *The counts.* The counts are flat:
  - Exact lemma: Thyatira 8, Philadelphia 7, Laodicea and Pergamum 6, the other three 5.
  - Same root: Laodicea 13, Thyatira and Philadelphia 11, the rest 7–9.
- *Words in one letter only.* Each of the two seats has one word in its sense, and one that shares only the root. ChatGPT's report (v0.6) weakens the first of them: the text's ἀμήν is the liturgical response of a litany, and Laodicea's is a title, ὁ Ἀμήν. The word is the same and the function differs:
  - **Laodicea: ἀμήν.** It stands thirteen times, and it is the text's last word. Laodicea's speaker is ὁ Ἀμήν (3:14), and no other church letter has it. ἀρχή is in Laodicea only, but in another sense: the text's "principalities" against Laodicea's "beginning".
  - **Thyatira: πλανάω** (ⲣ̄ⲡⲗⲁⲛⲁ, four times: ll. 325, 327, 434, 461). Jezebel διδάσκει καὶ πλανᾷ (2:20), and no other church letter has the verb. ἐξουσία is in Thyatira only, but in another sense: the text's "authorities" against Thyatira's "authority over the nations".
  - **Single words elsewhere:** τόπος (Ephesus), λόγος (Philadelphia), ὁμολογέω (Sardis).
- *A false link.* ROOT2's false link οὐσία/οὖς puts οὐσία in all seven letters.

**What else stands.**

| Reads toward | On the letters | Kind | Where in the text |
|---|---|---|---|
| Thyatira | "the Son of God" as the first words, and again at ll. 120–121, 391. Revelation's only ὁ υἱὸς τοῦ θεοῦ is 2:18. | read (ⲡϣⲏⲣⲉ ⲙ̄ⲡⲛⲟⲩⲧⲉ admits nothing else) | the opening |
| Thyatira | πλανάω, Σατανᾶς and θυσία together at ll. 450–461; 2:20–24 | witnessed | the body |
| Thyatira | Hebrews' Melchizedek (5:6–7:28): the high priest, the offering, the likeness | relation | throughout |
| Laodicea | ἀμήν thirteen times, and the text's last word | witnessed | the litany and the close |
| Laodicea | "you overcame them, and they did not overcome you" (ll. 500–501), said to the high priest by the brothers. Only Laodicea's promise has the speaker overcome himself: ὡς κἀγὼ ἐνίκησα (3:21). | read (ϫⲣⲟ) | the close |
| Laodicea | Barnabas, the vision's letter at Laodicea, greets ἐν εἰρήνῃ and closes on ἀγάπης τέκνα καὶ εἰρήνης. Melchizedek is βασιλεὺς Σαλήμ, ὅ ἐστιν βασιλεὺς εἰρήνης (Heb 7:2). | relation | the frame |
| Either | ⲙⲛ̄ⲧϣⲃⲏⲣ at l. 13, "friendship" (stage 1's φιλία). It admits κοινωνία as well. Revelation has both families: φιλῶ (Laodicea, 3:19) and συγκοινωνός with ἀδελφός (1:9, the seer to his brothers). | read, two ways | the opening |

**What the reading gives.** The witnessed words split one each. The read words give Thyatira the opening and Laodicea the close, and the frame positions are split the same way. The reading does not settle the seat by itself. §7.4 and §7.5 build the closing for each seat, by that seat's operations, and the choice between them is Lee Sharks's ruling (§11).

**The ruling, and which is the cart** (v0.6, at DeepSeek's report). Lee Sharks ruled Laodicea, lightly (11:50).
- *The closing is the cart.* It was built from Laodicea's letter by the operations: the Amen, the faithful and true witness, the throne, the meal at the door. It cannot weigh for the seat.
- *The horse.* What carries the seat is lighter: the brothers' 'you overcame', said to the high priest (read), and ἀμήν (witnessed, in another function).
- *The rest of the reading.* It points as much to Revelation 11 and the wider book as to any one letter (ChatGPT). The Son-of-God opening, the priestly material and the deception–sacrifice cluster keep Thyatira and Hebrews in contention.

The two closings show what each placement generates. Neither is evidence for its placement.

### 7.2 The sender and the title

The eastern letters at both seats have no named sender, so the frame names none. The name §5.1 of the working file said would be argued is not needed. The read-through (stage 5) finds the writer is Melchizedek. The first person of the opening is the writer, shown through the angel (A1, as revised). The first person of the second half names himself, "I, Melchizedek" (ll. 290, 311). The closing's "I" is the same writer, who brings out his own bread and wine.

The title in the upper margin, ⟨Μελχισέδεκ⟩, names the letter by its subject, as Πρὸς Ἑβραίους names Hebrews by its addressees. It is kept as transmitted.

### 7.3 The opening: nothing added

Nothing is reconstructed before l. 6.
- *T1, the sender.* Its result is on the letters: no sender, and the Son as the opening's subject (Hebrews' way), or the one who sends (Rev 1:1's way, A1).
- *T2, the address.* Its result is on the letters too: the single reader, "O brother" (l. 15). Thyatira is addressed in the singular, Οἶδά σου τὰ ἔργα (2:19), and so is Laodicea (3:15).
- *T3, the greeting.* There is none on the letters. A χαῖρε in Barnabas's form could be posited, but the page leaves no place for it, and the reconstruction does not posit a loss the page does not show.

### 7.4 The closing, if the seat is Thyatira, beside Hebrews at the shaft

It stands after the last line of the Coptic (l. 520, "Amen").

> ⟦Σὺ οὖν, ἀδελφέ, ὃ ἔχεις κράτησον ἄχρι οὗ ἂν ἔλθω πρὸς σέ. ἀνέχου δὲ τοῦ λόγου τῆς παρακλήσεως. ἀσπάζονταί σε οἱ ἀδελφοὶ οἱ ἐν Σαλήμ. ὁ δὲ θεὸς τῆς εἰρήνης, ὁ ἀναγαγὼν ἐκ νεκρῶν τὸν ποιμένα τῶν προβάτων τὸν μέγαν, καταρτίσαι σε ἐν παντὶ ἀγαθῷ εἰς τὸ ποιῆσαι τὸ θέλημα αὐτοῦ, καὶ δῴη σοι τὸν ἀστέρα τὸν πρωϊνόν· ᾧ ἡ δόξα εἰς τοὺς αἰῶνας τῶν αἰώνων· ἀμήν. ἡ χάρις μετὰ τοῦ πνεύματός σου.⟧

> ⟦You then, brother, hold fast what you have until I come to you. Bear with the word of exhortation. The brothers in Salem greet you. And may the God of peace, who brought up from the dead the great shepherd of the sheep, equip you in every good thing to do his will, and give you the morning star; to whom be the glory for ever and ever. Amen. Grace be with your spirit.⟧

How each piece is filled:
- *ὃ ἔχεις κράτησον ἄχρι οὗ ἂν ἔλθω* — T5 and T6 on πλὴν ὃ ἔχετε κρατήσατε ἄχρι οὗ ἂν ἥξω (Rev 2:25). It is turned to the singular of the address, and the coming is the sender's, as in Heb 13:23.
- *ἀνέχου δὲ τοῦ λόγου τῆς παρακλήσεως* — Heb 13:22, Hebrews' own last charge (T8 in PHILIP-FRAME §2).
- *ἀσπάζονταί σε οἱ ἀδελφοὶ οἱ ἐν Σαλήμ* — T7. Thyatira names no faithful one and no place, so, as with Philip's Hierapolis, the place comes from outside the transform. It is Melchizedek's own city: βασιλεὺς Σαλήμ (Gen 14:18 LXX; Heb 7:1–2). The form is Heb 13:24's, Ἀσπάζονται ὑμᾶς οἱ ἀπὸ τῆς Ἰταλίας. The greeters are the text's own brothers, and ἀσπάζομαι is the Coptic's own verb in the close (l. 495).
- *ὁ δὲ θεὸς τῆς εἰρήνης… καταρτίσαι σε ἐν παντὶ ἀγαθῷ… ᾧ ἡ δόξα… ἀμήν* — T4 on Thyatira's promise, in the form Hebrews gives it (Heb 13:20–21). The shepherd answers ποιμανεῖ αὐτούς (2:27), the link OPS-01 found. The God "of peace" is the king of Salem's (Heb 7:2).
  - The Coptic's last lines already run toward this benediction: "in the offering, working at what is good" (ll. 511–512, ⲉϥⲣ̄ ϩⲱⲃ ⲉⲡⲉⲧⲛⲁⲛⲟⲩϥ) is Heb 13:21's ἐν παντὶ ἀγαθῷ εἰς τὸ ποιῆσαι.
- *δῴη σοι τὸν ἀστέρα τὸν πρωϊνόν* — T4 on δώσω αὐτῷ τὸν ἀστέρα τὸν πρωϊνόν (2:28).
- *ἡ χάρις μετὰ τοῦ πνεύματός σου* — T8 on Ὁ ἔχων οὖς ἀκουσάτω τί τὸ Πνεῦμα λέγει (2:29), in the form of Heb 13:25 and Barn. 21.9, in the singular.

### 7.5 The closing, if the seat is Laodicea, the open seat

It stands after the last line of the Coptic (l. 520, "Amen").

> ⟦Σὺ οὖν, ἀδελφέ, ζήλευε καὶ μετανόει· οὓς γὰρ φιλεῖ ὁ κύριος, ἐλέγχει καὶ παιδεύει. ἐλπίζω δὲ ταχέως ἐλθεῖν πρὸς σέ, καὶ ἐξοίσω ἄρτους καὶ οἶνον, καὶ δειπνήσομεν μετ’ ἀλλήλων. ἀσπάζονταί σε οἱ ἀδελφοὶ οἱ ἐν Σαλήμ. ὁ δὲ Ἀμήν, ὁ μάρτυς ὁ πιστὸς καὶ ἀληθινός, ὁ νικήσας καὶ καθίσας μετὰ τοῦ πατρὸς αὐτοῦ ἐν τῷ θρόνῳ αὐτοῦ, δῴη σοι καθίσαι μετ’ αὐτοῦ ἐν τῷ θρόνῳ αὐτοῦ· ᾧ ἡ δόξα εἰς τοὺς αἰῶνας τῶν αἰώνων· ἀμήν. σῴζου, ἀγάπης τέκνον καὶ εἰρήνης. ὁ κύριος τῆς δόξης καὶ πάσης χάριτος μετὰ τοῦ πνεύματός σου.⟧

> ⟦You then, brother, be zealous and repent; for those whom the Lord loves, he reproves and disciplines. I hope to come to you soon, and I will bring out bread and wine, and we will dine with one another. The brothers in Salem greet you. And may the Amen, the faithful and true witness, who overcame and sat down with his Father on his throne, grant you to sit with him on his throne; to whom be the glory for ever and ever. Amen. Farewell, child of love and of peace. The Lord of glory and of all grace be with your spirit.⟧

How each piece is filled:
- *ζήλευε καὶ μετανόει· οὓς γὰρ φιλεῖ ὁ κύριος, ἐλέγχει καὶ παιδεύει* — T5. Laodicea has no "hold fast". Its charge is ἐγὼ ὅσους ἐὰν φιλῶ ἐλέγχω καὶ παιδεύω· ζήλευε οὖν καὶ μετανόησον (3:19), turned to the third person of the Lord, as the eastern letters turn Christ's first person.
- *ἐλπίζω δὲ ταχέως ἐλθεῖν πρὸς σέ, καὶ ἐξοίσω ἄρτους καὶ οἶνον, καὶ δειπνήσομεν μετ’ ἀλλήλων* — T6.
  - The source is Laodicea's coming, which is a meal: εἰσελεύσομαι πρὸς αὐτὸν καὶ δειπνήσω μετ’ αὐτοῦ καὶ αὐτὸς μετ’ ἐμοῦ (3:20). The sender's visit is put in the words of 2 John 12 and 3 John 14.
  - The meal is Melchizedek's own: ἐξήνεγκεν ἄρτους καὶ οἶνον (Gen 14:18 LXX; the seat prints ἐξήνεγκεω).
- *ἀσπάζονταί σε οἱ ἀδελφοὶ οἱ ἐν Σαλήμ* — T7, as in §7.4.
- *ὁ δὲ Ἀμήν, ὁ μάρτυς ὁ πιστὸς καὶ ἀληθινός… δῴη σοι καθίσαι μετ’ αὐτοῦ ἐν τῷ θρόνῳ αὐτοῦ* — T4 on the promise Ὁ νικῶν δώσω αὐτῷ καθίσαι μετ’ ἐμοῦ ἐν τῷ θρόνῳ μου, ὡς κἀγὼ ἐνίκησα καὶ ἐκάθισα μετὰ τοῦ πατρός μου ἐν τῷ θρόνῳ αὐτοῦ (3:21).
  - Its subject carries the speaker's titles from 3:14, as Philip's benediction carries 3:7's.
  - The Coptic's own close already has the overcoming said to Melchizedek (ll. 500–501), and the brothers going up "above all the heavens" (ll. 517–520).
- *σῴζου, ἀγάπης τέκνον καὶ εἰρήνης. ὁ κύριος τῆς δόξης καὶ πάσης χάριτος μετὰ τοῦ πνεύματός σου* — T8 on the ear and the Spirit (3:22), in the form of Barnabas's close, Laodicea's eastern letter (Barn. 21.9), turned to the singular.

### 7.6 What is attested and what is not

- **Attested:**
  - the Coptic of NHC IX,1 (seat EA-CORPORA-02/15, Konvicka's transcription, GPL-2.0 on that layer), with its title and its first and last lines;
  - Revelation's seven letters, Hebrews and the other eastern letters (Nestle 1904);
  - Barnabas (Lake 1912);
  - Genesis (Swete).
- **Reconstructed:** everything inside ⟦ ⟧.
- **From outside the transform:** every piece of either closing comes from an operation of PHILIP-FRAME §2 except one, the greeting from Salem, whose place comes from Gen 14:18 and Heb 7:1–2.
- **Not reconstructed:** the opening, which is on the letters.
'''

RELATIONS4 = r'''
**The king of righteousness and peace** (stage 4, with §4.6). Hebrews interprets Melchizedek's name and city: πρῶτον μὲν ἑρμηνευόμενος βασιλεὺς δικαιοσύνης, ἔπειτα δὲ καὶ βασιλεὺς Σαλήμ, ὅ ἐστιν βασιλεὺς εἰρήνης (Heb 7:2).
- *Righteousness.* §4.6 decided the -σύνη "which you do" as δικαιοσύνη, by Rev 22:11 and 1 John 3. Hebrews 7:2 makes it the righteousness of the one addressed, whose name means "king of righteousness".
- *Peace.* Both closings greet from Salem and bless by peace: Hebrews' God of peace, and Barnabas's children of peace.
- *Confession.* Hebrews calls its readers ἀδελφοὶ ἅγιοι and Jesus τὸν Ἀρχιερέα τῆς ὁμολογίας ἡμῶν (Heb 3:1). The text's own words have the brothers, the high priest and the confession (ὁμολογία, ll. 394–395).
'''
