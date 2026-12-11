# The Letter of Philip: the Greek, reconstructed, with facing English (working file v0.1)

*A speculative reconstruction, marked as such throughout. TACHYON (Claude Opus 5.5) at the direction of Lee Sharks, 10 December 2026. Working file; not a deposit. Built from `body/` by `make_philip_greek.py`; the frame is PHILIP-FRAME-v0.1 §4.*

Lee Sharks, 2026-12-10 20:37: "we should prepare the greek edition of philip, with reconstructed epistolary framing… this is explicitly presented as a speculative reconstruction, marked." 20:39: "we fill in all the missing pieces according to the logic it is a revelation transform on the eastern front." 21:25: "the frame stands - lets start the body".

## 0. What is reconstructed

The Letter of Philip is the eastern letter that answers Philadelphia (Rev 3:7–13), on the working supposition of the custody notebook (§5.19u) and *The Unfinished Original* (§5). Its body survives in one witness, the Coptic of NHC II,3, which calls itself *the gospel according to Philip* (about 350). No Greek copy survives.

This file sets the body in Greek, unit by unit, from the Coptic. It fills the gaps of the Coptic by the logic of the frame, the Revelation transform on the eastern front, and sets a facing English from the Greek. It makes no claim about the language in which the body was first written. "Composed from the Coptic" names an operation, not a history, as for the Greek Thomas (#1835, §0).

## 1. Sources and their terms

| Source | What it supplies | Terms | Standing here |
|---|---|---|---|
| NHC II,3, Konvicka's Marcion transcription, seat `nag-hammadi` (EA-CORPORA-02/15), Unicode layer | the Coptic, with its Leiden brackets and its received restorations | GPL-2.0 (the transcription layer and its derivatives) | the source of every unit; quoted in each unit as seated |
| Revelation and the eastern letters, Nestle 1904 (MACULA); Barnabas, Lake 1912 (seat `barnabas`) | the transform source | as seated | rule R and fill tier F3; relations |
| Septuagint and Greek New Testament | parallels | as seated | checks only, never sources (rule 3) |

- **The Coptic quoted stays under GPL-2.0.** The Greek and English are CC BY 4.0. Reconstructed Greek roots, and the reasoning path to them, are no one's property, as ruled for the Greek Thomas (2026-12-07).
- **The printed editions are declared, not pursued.** These are Layton's in the Coptic Gnostic Library (Brill) and Schenke's, which are access-gated and not seated. Their restorations are known here only where the transcription carries them, and their section numbers are not used.
- **No lexicon is used.** The Greek Thomas lexicon (gth-lex) is not used, and is shipped nowhere; the Sahidic New Testament (Sahidica) is not used. The frame file's §6 named the Sahidic New Testament as the lexicon. By the Greek Thomas's own record no root rests on it, and here the Greek is chosen by reading.

## 2. Units and lines

There are 97 units, at the transcription's paragraph sign (%14). "ll." are lines of the seat file. Line 5, the first line of text, is NHC II 51,29; the closing title is at the end of the file. Each manuscript line is one line of the file, but page breaks are not marked in the seat.

The Coptic is printed from the seat's Unicode layer with the lines run together. Word breaks at line ends are joined. The escape before the supralinear stroke is dropped. The seat's / after a consonant is printed ʼ, its + is printed as the trema, and a double space in the seat is printed ·. The seat file itself is unchanged.

## 3. The rules

1. **Composed text is read off the Coptic.** Content words are given by their sense in the unit. The Coptic's own Greek words are printed as the Greek words they are. Particles, prepositions and syntax are set by Greek grammar (Greek Thomas, rule 3).
2. **One Coptic word, one Greek word,** held throughout. Each exception is stated at its unit: ϫⲡⲟ is γεννάω for "beget" and κτάομαι for "acquire" (15); ⲧⲁⲙⲓⲟ and ⲉⲓⲣⲉ both take ποιέω (1, 24); ϩⲱⲃ, the most general noun, is rendered by sense (16).
3. **The Coptic's wording governs over parallels.** A parallel is named as a check, never used as a source (Greek Thomas, rule 6).
4. **A Coptic asyndetic chain of narrative verbs takes καί** (Greek Thomas, rule 7).
5. **Rule R, the transform source's word.** Where a Coptic word admits more than one Greek word, the Greek takes the word of the transform source, and the note says so. The order is Philadelphia first, then the eastern letters, then Revelation. Examples: ἀγοράζω for ⲧⲟⲟⲩⲥⲉ (5); ἱμάτιον for ϩⲃ̄ⲥⲱ (17); ἀρνίον for ϩⲓⲉⲓⲃ (20); λατρεύω for ϣⲙ̄ϣⲉ (24). This is a choice among the Greek words the Coptic admits, and it changes no Coptic.
6. **Fills.** Every gap the transcription leaves open is filled, in ⟦ ⟧, from the first tier that settles it:
   - **F1**, the unit's own structure: its parallel members, and the grammar of the letters that survive;
   - **F2**, Philip's own usage elsewhere;
   - **F3**, the transform source: Philadelphia, then the eastern letters, then Revelation.

   Each fill names its tier and the letters it fills. Letter counts in the seat's dots are approximate. No fill has been checked against the plates (the Claremont images are the control route, recorded at the seat, not yet used).
7. **Received restorations** stand as the conventional layer, in [ ], where they supply a word the surviving letters do not fix. A restoration that only completes a word whose identity the surviving letters fix is not marked in the Greek; the Coptic shows it.
8. **Relations.** A note marked "Relation" records where a unit touches Philadelphia, the eastern letters or Revelation. A relation is not a direction (ruling of 2026-12-09, 12:12).

**Sigla in the Greek and English:**
- plain: composed from the Coptic as it stands;
- [ ]: a restoration received in the transcription;
- ⟦ ⟧: supplied in this edition, either the frame or a fill, and speculative.

**The English** is translated from the Greek, not from the Coptic, and borrows no printed translation's wording.

## 4. Stage

Units composed: 26 of 97 (1–26).
Units not yet composed are not printed. The closing (frame §4.2) follows unit 97 when the body is complete.

## 5. The letter

### The prescript (frame §4.1)

> ⟦Φίλιππος, δοῦλος τοῦ ἁγίου καὶ ἀληθινοῦ Ἰησοῦ Χριστοῦ, τοῖς ἀδελφοῖς τοῖς τηρήσασιν τὸν λόγον καὶ μὴ ἀρνησαμένοις τὸ ὄνομα· χάρις ὑμῖν καὶ εἰρήνη καὶ ἀγάπη πληθυνθείη.⟧
> ⟦Philip, slave of the holy and true one, Jesus Christ, to the brothers and sisters who have kept the word and not denied the name: grace to you and peace and love be multiplied.⟧

### 1 · ll. 5–12

**Coptic.** ⲟⲩϩⲉⲃⲣⲁⲓⲟⲥ ⲣ̅ⲣⲱⲙⲉ [ϣ]ⲁ̣ϥⲧⲁⲙⲓⲉ ϩⲉⲃⲣⲁⲓⲟⲥ · ⲁⲩⲱ ϣⲁⲩⲙⲟⲩⲧⲉ [ⲉⲛⲁ]ⲉⲓ ⲛ̅ⲧⲉⲉⲓⲙⲓⲛⲉ ϫⲉ ⲡⲣⲟⲥⲏⲗⲩⲧⲟⲥ · ⲟⲩⲡ[ⲣⲟⲥⲏ]ⲗ̣ⲩⲧⲟⲥ ⲇⲉ ⲙⲁϥⲧⲁⲙⲓⲉ ⲡⲣⲟⲥⲏⲗⲩⲧⲟⲥ̣ · [......].ⲉ ⲙⲉ̣ⲛ ⲥⲉϣⲟⲟⲡ ⲛ̅ⲑⲉ ⲉⲧⲟⲩϣ[.........] ⲁⲩⲱ ⲥⲉⲧⲁⲙⲉⲓⲟ ⲛ̅ϩⲛ̅ⲕⲟⲟ̣[ⲩⲉ .......] [ⲇⲉ] ⲙⲟⲛ̣ⲟ̣[ⲛ ⲉⲥ]ⲣ̣ⲱϣⲉ ⲉⲣⲟⲟⲩ ϣⲓⲛⲁ ⲉⲩⲛⲁϣⲱⲡⲉʼ

**Greek.** Ἑβραῖος ἄνθρωπος ποιεῖ Ἑβραῖον, καὶ καλοῦσι τὸν τοιοῦτον προσήλυτον. προσήλυτος δὲ οὐ ποιεῖ προσήλυτον. ⟦οἱ⟧ μέν εἰσιν ὡς ⟦ἦσαν ἀπ’ ἀρχῆς⟧, καὶ ποιοῦσιν ἄλλους· ⟦ἄλλοις⟧ [δὲ] μόνον ἀρκεῖ ἵνα γένωνται.

**English.** A Hebrew makes a Hebrew, and such a one is called a proselyte. But a proselyte does not make a proselyte. ⟦Some⟧ are as ⟦they were from the beginning⟧, and they make others; for ⟦others⟧ [it is] enough only that they come to be.

- ⲧⲁⲙⲓⲟ is ποιέω throughout, the verb of Gen 1:27 LXX, where the Sahidic has ⲧⲁⲙⲓⲟ; the same verb carries God's making and the human's (unit 68, to be checked when it is reached).
- ⟦οἱ μέν … ἄλλοις δέ⟧, F1: the unit's own ⲙⲉⲛ and [ⲇⲉ] want two subjects; the second fits the seven-letter gap closing the line (ϩⲛ̄ⲕⲟⲟⲩⲉ), as at unit 5 (ϩⲟⲉⲓⲛⲉ ⲙⲉⲛ … ϩⲛ̄ⲕⲟⲟⲩⲉ ⲇⲉ).
- ⟦ἦσαν ἀπ’ ἀρχῆς⟧, F2: ⲉⲧⲟⲩϣ[…], read ϣ[ⲟⲟⲡ] with Philip's ϫⲓⲛ ϣⲟⲣⲡ (units 6, 11). Those who are from the beginning make; the rest only come to be.
- Relation: those who say they are Jews and are not (Rev 3:9); the Coptic's first words stand where the eastern letters set their first charge (frame §4.1).

### 2 · ll. 12–25

**Coptic.** ⲡ[ϩⲙ]<ϩ̣ⲁⲗ> ⲙⲟⲛⲟⲛ ⲉϥϣⲓⲛⲉ ⲁⲣ̅ⲉⲗⲉⲩⲑⲉⲣ̣ⲟ[ⲥ] · ⲙ̣ⲁϥϣⲓⲛⲉ ⲇⲉ ⲛ̅ⲥⲁ ⲧⲟⲩⲥⲓⲁ ⲙ̅ⲡⲉϥϫⲟ[ⲉⲓ]ⲥ · ⲡϣⲏⲣⲉ ⲇⲉ ⲟⲩ ⲙⲟⲛⲟⲛ ϫⲉ ϥⲟ ⲛ̅ϣⲏⲣⲉ · ⲁⲗⲗⲁ ⲧⲕⲗⲏⲣⲟⲛⲟⲙⲉⲓⲁ ⲙ̅ⲡⲉⲓⲱⲧʼ ϣⲁϥⲥⲁϩⲥ̅ ⲛ̅ⲥⲱϥʼ · ⲛⲉⲧⲣ̅ⲕⲗⲏⲣⲟⲛⲟⲙⲉⲓ ⲛ̅ⲛⲉⲧʼⲙⲟⲟⲩⲧʼ ⲛ̅ⲧⲟⲟⲩ ϩⲱⲟⲩ ⲥⲉⲙⲟⲟⲩⲧʼ ⲁⲩⲱ ⲉⲩⲕⲗⲏⲣⲟⲛⲟⲙⲉⲓ ⲛ̅ⲛⲉⲧʼⲙⲟⲟⲩⲧʼ · ⲛⲉⲧⲣ̅ⲕⲗⲏⲣⲟⲛⲟⲙⲉⲓ ⲙ̅ⲡⲉⲧⲟⲛϩ ⲛ̅ⲧⲟⲟⲩ ⲥⲉⲟⲛϩ ⲁⲩⲱ ⲥⲉⲣ̅ⲕⲗⲏⲣⲟⲛⲟⲙⲉⲓ ⲙ̅ⲡⲉⲧⲟⲛϩ ⲙⲛ̅ ⲛⲉⲧʼⲙⲟⲟⲩⲧʼ · ⲛⲉⲧⲙⲟⲟⲩⲧʼ ⲙⲁⲩⲣ̅ⲕⲗⲏⲣⲟⲛⲟⲙⲉⲓ ⲗ̅ⲗⲁⲁⲩ · ⲡ̣ⲱⲥ ⲅⲁⲣ ⲡⲉⲧⲙⲟⲟⲩⲧʼ ϥⲛⲁⲕⲗⲏⲣⲟⲛⲟⲙⲉⲓ · ⲡⲉⲧⲙⲟⲟⲩⲧʼ ⲉϥϣⲁⲕⲗⲏⲣⲟⲛⲟⲙⲉⲓ ⲙ̅ⲡⲉⲧⲟⲛϩ ϥⲛⲁⲙⲟⲩ ⲁⲛ · ⲁⲗⲗⲁ ⲡⲉⲧⲙⲟⲟⲩⲧʼ ⲉϥⲛⲁⲱⲛϩ ⲛ̅ϩⲟⲩⲟ

**Greek.** ὁ δοῦλος μόνον ζητεῖ ἐλεύθερος γενέσθαι· οὐ ζητεῖ δὲ τὴν οὐσίαν τοῦ κυρίου αὐτοῦ. ὁ δὲ υἱὸς οὐ μόνον υἱός ἐστιν, ἀλλὰ τὴν κληρονομίαν τοῦ πατρὸς ἑαυτῷ ἐγγράφει. οἱ κληρονομοῦντες τοὺς νεκροὺς καὶ αὐτοὶ νεκροί εἰσιν, καὶ κληρονομοῦσι τοὺς νεκρούς. οἱ κληρονομοῦντες τὸν ζῶντα ζῶσιν, καὶ κληρονομοῦσι τὸν ζῶντα καὶ τοὺς νεκρούς. οἱ νεκροὶ οὐδὲν κληρονομοῦσιν· πῶς γὰρ ὁ νεκρὸς κληρονομήσει; ὁ νεκρὸς ἐὰν κληρονομήσῃ τὸν ζῶντα, οὐκ ἀποθανεῖται, ἀλλ’ ὁ νεκρὸς ζήσεται μᾶλλον.

**English.** The slave seeks only to become free; the slave does not seek the master's estate. But the son is not only a son: he writes the father's inheritance over to himself. Those who inherit the dead are themselves dead, and the dead are what they inherit. Those who inherit the living one live, and they inherit the living one and the dead. The dead inherit nothing; for how will the dead inherit? If the dead one inherits the living one, it will not die; the dead one will live the more.

- ⲥⲁϩⲥ̄ ⲛ̄ⲥⲱϥ, "writes it to himself", the term of a written assignment: ἐγγράφει ἑαυτῷ. Relation, not source: γράψω ἐπ’ αὐτόν (Rev 3:12), the writing on the one who conquers.
- ⲟⲩⲥⲓⲁ, ⲉⲗⲉⲩⲑⲉⲣⲟⲥ, ⲕⲗⲏⲣⲟⲛⲟⲙⲉⲓ, ⲕⲗⲏⲣⲟⲛⲟⲙⲓⲁ are the Coptic's own Greek words.

### 3 · ll. 25–35

**Coptic.** ⲟⲩϩⲉⲑⲛⲓⲕⲟⲥ ⲣ̅ⲣⲱⲙⲉ ⲙⲁϥⲙⲟⲩ · ⲙ̅ⲡⲉϥⲱⲛϩ ⲅⲁⲣ ⲉⲛⲉϩ ϩⲓⲛⲁ ⲉϥⲛⲁⲙⲟⲩʼ · ⲡⲉⲛⲧⲁϩⲡⲓⲥⲧⲉⲩⲉ ⲉⲧⲙⲉ ⲁϥʼⲱⲛϩ · ⲁⲩⲱ ⲡⲁⲓ̈ ϥϭⲛ̅ⲇⲩⲛⲉⲩⲉ ⲉⲙⲟⲩ · ϥⲟⲛϩ ⲅⲁⲣ · ϫⲓⲙ̅ ⲡϩⲟⲟⲩ ⲛ̅ⲧⲁ ⲡ<ⲭⲥ> ⲉⲓ ⲥⲉⲥⲱⲛⲧʼ ⲙ̅ⲡⲕⲟⲥⲙⲟⲥ · ⲥⲉⲣ̅ⲕⲟⲥⲙⲉⲓ ⲛⲙ̅ⲡⲟⲗⲉⲓⲥ · ⲥⲉϥⲓ ⲙ̅ⲡⲉⲧⲙⲟⲟⲩⲧʼ ⲉⲃⲟⲗʼ · ⲛ̅ϩⲟⲟⲩ ⲛⲉⲛʼϣⲟⲟⲡʼ ⲛ̅ϩⲉⲃⲣⲁⲓⲟⲥʼ ⲛⲉⲛⲟ ⲛ̅ⲟⲣⲫⲁⲛⲟⲥ · ⲛⲉⲩⲛ̅ⲧⲁⲛ ⲛ̅ⲧⲙ̅ⲙⲁⲁⲩ · ⲛ̅ⲧⲁⲣⲛ̅ϣⲱⲡⲉ ⲇⲉ ⲛ̅ⲭⲣⲏⲥⲧⲓⲁⲛⲟⲥ ⲁⲉⲓⲱⲧʼ ϩⲓ ⲙⲁⲁⲩ ϣⲱⲡⲉ ⲛⲁⲛ

**Greek.** ἐθνικὸς ἄνθρωπος οὐκ ἀποθνῄσκει· οὐδέποτε γὰρ ἔζησεν ἵνα ἀποθάνῃ. ὁ πιστεύσας τῇ ἀληθείᾳ ἔζησεν, καὶ οὗτος κινδυνεύει ἀποθανεῖν· ζῇ γάρ. ἀφ’ ἧς ἡμέρας ἦλθεν ὁ Χριστός, κτίζεται ὁ κόσμος, κοσμοῦνται αἱ πόλεις, ἐκκομίζεται ὁ νεκρός. ὅτε ἦμεν Ἑβραῖοι, ὀρφανοὶ ἦμεν· εἴχομεν τὴν μητέρα. ὅτε δὲ ἐγενόμεθα Χριστιανοί, πατὴρ καὶ μήτηρ ἐγένοντο ἡμῖν.

**English.** A Gentile does not die, having never lived so as to die. Whoever has believed the truth has lived, and that one is in danger of dying, for that one lives. Since the day the Christ came, the world is created, the cities are adorned, the dead one is carried out. When we were Hebrews we were orphans: we had the mother. But when we became Christians, father and mother came to be for us.

- κόσμος and κοσμοῦνται: the Coptic keeps both Greek words (ⲕⲟⲥⲙⲟⲥ, ⲣ̄ⲕⲟⲥⲙⲉⲓ). ⲥⲱⲛⲧ "create" is κτίζω.
- ϥⲓ ⲉⲃⲟⲗ of the dead is ἐκκομίζω, the word for the dead carried out at Nain (Luke 7:12), named as a check.
- ϭⲛ̄ⲇⲩⲛⲉⲩⲉ is κινδυνεύω with ϭ for κ, as the Sahidic writes it.

### 4 · ll. 35–45

**Coptic.** ⲛⲉⲧⲥⲓⲧⲉ ϩⲛ̅ ⲧⲡⲣⲱ ϣⲁⲩⲱⲥϩ ϩⲙ̅ ⲡϣⲱⲙʼ ⲧⲡⲣⲱ ⲡⲉ ⲡⲕⲟⲥⲙⲟⲥ · ⲡϣⲱⲙʼ ⲡⲉ ⲡⲕⲉⲁⲓⲱⲛʼ · ⲙⲁⲣⲛ̅ⲥⲓⲧⲉ ϩⲙ̅ ⲡⲕⲟⲥⲙⲟⲥ ϫⲉⲕⲁⲁⲥ ⲉⲛⲛⲁⲱϩⲥ ϩⲙ̅ ⲡϣⲱⲙʼ · ⲇⲓⲁ ⲧⲟⲩⲧⲟ ϣϣⲉ ⲉⲣⲟⲛʼ ⲉⲧⲙ̅ⲧⲣⲛ̅ϣⲗⲏⲗʼ ϩⲛ̅ ⲧⲡⲣⲱ · ⲡⲓⲉⲃⲟⲗ ϩⲛ̅ ⲧⲡⲣⲱʼ ⲡⲉ ⲡϣⲱⲙʼ · ⲉⲣϣⲁ ⲟⲩⲁ ⲇⲉ ⲱⲥϩ ϩⲛ̅ ⲧⲉⲡⲣⲱʼ ⲉϥⲛⲁⲱⲥϩ ⲁⲛ ⲁⲗⲗⲁ ⲉϥⲛⲁϩⲱⲗⲉ ϩⲱⲥ ⲡⲁⲉ̣[ⲓ ⲛ̅]ⲧⲉⲉⲓⲙⲉⲓⲛⲉ ⲉϥⲛⲁⲧⲉⲩⲉ ⲕⲁⲣⲡⲟⲥ̣ [ⲛⲁϥʼ] ⲁⲛʼ · ⲟⲩ ⲙⲟⲛⲟⲛ ⲉϥⲛ̅ⲛⲏⲩ ⲉⲃⲟ̣[ⲗ ......] ⲁⲗⲗⲁ ϩⲙ̅ ⲡⲕⲉⲥⲁⲃⲃⲁⲧⲟⲛ [....... ⲟ]ⲩ̣ⲁⲧⲕⲁⲣⲡⲟⲥ ⲧⲉ

**Greek.** οἱ σπείροντες ἐν τῷ χειμῶνι θερίζουσιν ἐν τῷ θέρει. ὁ χειμὼν ὁ κόσμος ἐστίν, τὸ θέρος ὁ ἄλλος αἰών ἐστιν. σπείρωμεν ἐν τῷ κόσμῳ, ἵνα θερίσωμεν ἐν τῷ θέρει. διὰ τοῦτο πρέπει ἡμῖν μὴ προσεύχεσθαι ἐν τῷ χειμῶνι. τὸ ἐκ τοῦ χειμῶνος τὸ θέρος ἐστίν. ἐὰν δέ τις θερίσῃ ἐν τῷ χειμῶνι, οὐ θερίσει ἀλλὰ τιλεῖ. ὡς ὁ τοιοῦτος οὐκ ἐξοίσει καρπὸν [ἑαυτῷ]· οὐ μόνον ἐξέρχεται ⟦ἐξηραμμένος⟧, ἀλλὰ καὶ ἐν τῷ ἄλλῳ σαββάτῳ ⟦ὁ ἀγρὸς αὐτοῦ⟧ ἄκαρπός ἐστιν.

**English.** Those who sow in winter reap in summer. The winter is the world; the summer is the other aeon. Let us sow in the world, so that we may reap in the summer. For this reason it is fitting for us not to pray in the winter. What comes out of the winter is the summer. But if anyone reaps in the winter, that one will not reap but pluck. Such a one will bring forth no fruit [for itself]: not only does it come out ⟦withered⟧, but on the other sabbath too ⟦that one's field⟧ is fruitless.

- In the Greek, θερίζουσιν stands beside θέρει, reap beside summer. The Coptic (ⲱⲥϩ, ϣⲱⲙ) has no such pair. This is recorded, not argued.
- ϩⲱⲗⲉ is τίλλω, the plucking of grain; the sabbath that follows recalls the plucking on the sabbath (Mark 2:23), named as a check.
- ⲡⲕⲉⲥⲁⲃⲃⲁⲧⲟⲛ, "the other sabbath", as ⲡⲕⲉⲁⲓⲱⲛ above is "the other aeon" (F1, a rendering).
- ⟦ἐξηραμμένος⟧, F3: ⲉⲃⲟ[ⲗ …] leaves the state of the crop open; the harvest of the earth is withered, ἐξηράνθη ὁ θερισμός (Rev 14:15), the book's reaping.
- ⟦ὁ ἀγρὸς αὐτοῦ⟧, F1: the feminine copula ⲧⲉ wants a feminine subject before ⲟⲩⲁⲧⲕⲁⲣⲡⲟⲥ; ⲧⲉϥⲥⲱϣⲉ, "his field", fills the seven letters.

### 5 · ll. 45–59

**Coptic.** ⲁⲡⲉⲭ<ⲣⲥ> ⲉⲓ ϩⲟⲉⲓⲛⲉ ⲙⲉⲛ ⲉⲧⲣⲉϥⲧⲟⲟⲩⲥ[ⲉ ϩ]ⲛ̅ⲕⲟⲟⲩⲉ ⲇⲉ ⲉⲧⲣⲉϥʼⲛⲁϩⲙⲟⲩ ϩⲛ̅ⲕⲟⲟⲩ̣ⲉ ⲉⲧⲣⲉϥⲥⲟⲧⲟⲩ · ⲛⲉⲧⲟ ⲛ̅ϣⲙ̅ⲙⲟ ⲛ̅ⲧⲁϥⲧⲟⲟⲩⲥⲉ ⲁϥⲁⲁⲩ ⲛ̅ⲛⲉⲧⲉ ⲛⲟⲩϥ ⲛⲉ · ⲁⲩⲱ ⲁϥⲛⲟⲩϩʼ % ⲛ̅ⲛ̅ⲉⲧⲉ ⲛⲟⲩϥ ⲛⲁⲉⲓ ⲛ̅ⲧⲁϥⲕⲁⲁⲩ ⲛ̅ⲛⲉⲟⲩⲱ ϩⲙ̅ ⲡⲉϥʼⲟⲩⲱϣʼ · ⲟⲩ ⲙⲟⲛⲟⲛ ϫⲉ ⲛ̅ⲧⲁⲣⲉϥʼⲟⲩⲱⲛϩ ⲉⲃⲟⲗ ⲁϥⲕⲱ ⲛ̅ⲧⲯⲩⲭⲏ ⲛ̅ⲧⲁⲣⲉϥʼⲟⲩⲱϣ · ⲁⲗⲗⲁ ϫⲓⲙ ⲫⲟⲟⲩ ⲉⲡⲕⲟⲥⲙⲟⲥ ϣⲟⲟⲡʼ ⲁϥⲕⲱ ⲛ̅ⲧⲯⲩⲭⲏ ⲙ̅ⲡⲥⲟⲡʼ ⲉⲧⲉϥʼⲟⲩⲱϣʼ · ⲧⲟⲧⲉ ⲁϥⲉⲓ ⲛ̅ϣⲟⲣⲡʼ ⲉϥⲛⲁϥⲓⲧⲥ̅ ⲉⲡⲉⲓ ⲛ̅ⲧⲁⲩⲕⲁⲁⲥ ⲛ̅ⲛⲉⲟⲩⲱʼ · ⲁⲥϣⲱⲡⲉ ϩⲁ ⲛⲗⲏⲥⲧⲏⲥ · ⲁⲩⲱ ⲁⲩϥⲓⲧⲥ̅ ⲛ̅ⲁⲓⲭⲙⲁⲗⲱⲧⲟⲥ · ⲁϥⲛⲟϩⲙⲉⲥ ⲇⲉ · ⲁⲩⲱ ⲛⲉⲧⲛⲁⲛⲟⲩⲟⲩ ϩⲙ̅ ⲡⲕⲟⲥⲙⲟⲥ ⲁϥⲥⲟⲧⲟⲩ ⲁⲩⲱ ⲛⲉⲑⲟⲟⲩ

**Greek.** ἦλθεν ὁ Χριστός, τινὰς μὲν ἀγοράσαι, ἄλλους δὲ σῶσαι, ἄλλους δὲ λυτρώσασθαι. τοὺς ἀλλοτρίους ἠγόρασεν, ἐποίησεν αὐτοὺς ἰδίους. καὶ ἀφώρισε τοὺς ἰδίους, οὓς ἔθηκεν ἐνέχυρα ἐν τῷ θελήματι αὐτοῦ. οὐ μόνον ὅτε ἐφανερώθη ἔθηκε τὴν ψυχὴν ὅτε ἠθέλησεν, ἀλλ’ ἀφ’ ἧς ἡμέρας ἐστὶν ὁ κόσμος ἔθηκε τὴν ψυχὴν ἐν τῷ καιρῷ ᾧ ἠθέλησεν. τότε ἦλθε πρῶτον ἵνα λάβῃ αὐτήν, ἐπεὶ ἐτέθη ἐνέχυρον. ἐγένετο ὑπὸ λῃστάς, καὶ ἔλαβον αὐτὴν αἰχμάλωτον· ἔσωσε δὲ αὐτήν. καὶ τοὺς ἀγαθοὺς ἐν τῷ κόσμῳ ἐλυτρώσατο καὶ τοὺς πονηρούς.

**English.** The Christ came: some to buy, others to save, others to redeem. Those who were strangers he bought, and made them his own. And he set his own apart, those he had laid down as pledges in his will. Not only when he appeared did he lay down the soul when he willed; from the day the world is, he laid down the soul at the time he willed. Then he came first to take it, since it had been laid down as a pledge. It fell among robbers, and they took it captive; but he saved it. And he redeemed the good in the world, and the evil.

- ⲧⲟⲟⲩⲥⲉ "buy" is ἀγοράζω, Revelation's verb for those bought for God (5:9; 14:3–4), named as relation.
- ⲁϥⲛⲟⲩϩ read as ⲛⲟⲩϩⲉ, "set apart": ἀφώρισε. The sign after it in the seat (%) is passed through.
- ⲉⲟⲩⲱ "pledge" is ἐνέχυρον; ⲕⲱ "lay down" is τίθημι throughout (τίθημι τὴν ψυχήν, John 10:17–18, a check).
- ⲯⲩⲭⲏ, ⲉⲡⲉⲓ, ⲗⲏⲥⲧⲏⲥ, ⲁⲓⲭⲙⲁⲗⲱⲧⲟⲥ are the Coptic's own Greek words.

### 6 · ll. 59–68

**Coptic.** ⲡⲟⲩⲟⲉⲓⲛ ⲙⲛ̅ ⲡⲕⲁⲕⲉ · ⲡⲱⲛϩ ⲙⲛ̅ ⲡⲙⲟⲩ ⲛ̅ⲟⲩⲛⲁⲙʼ ⲙⲛ̅ ⲛ̅ϩⲃⲟⲩⲣ ⲛ̅ⲥⲛⲏⲩ ⲛⲉ ⲛ̅ⲛⲟⲩⲉⲣⲏⲩ · ⲙⲛ̅ ϭⲟⲙʼ ⲛ̅ⲥⲉⲡⲱⲣϫ ⲁⲛⲟⲩⲉⲣⲏⲩʼ · ⲉⲧⲃⲉ ⲡⲁⲉⲓ ⲟⲩⲧⲉ ⲛⲉⲧⲛⲁⲛⲟⲩⲟⲩ ⲛⲁⲛⲟⲩⲟⲩ ⲟⲩⲧⲉ ⲛⲉⲑⲟⲟⲩ ⲥⲉϩⲟⲟⲩ ⲟⲩⲧⲉ ⲡⲱⲛϩ ⲟⲩⲱⲛϩ ⲡⲉ ⲟⲩⲧⲉ ⲡⲙⲟⲩ ⲟⲩⲙⲟⲩ ⲡⲉ · ⲇⲓⲁ ⲧⲟⲩⲧⲟ ⲡⲟⲩⲁ ⲡⲟⲩⲁ ⲛⲁⲃⲱⲗ ⲉⲃⲟⲗʼ ⲁⲧⲉϥⲁⲣⲭⲏ ϫⲓⲛ ϣⲟⲣⲡʼ · ⲛⲉⲧϫⲟⲥⲉ ⲇⲉ ⲁⲡⲕⲟⲥⲙⲟⲥ ϩⲛ̅ⲛⲁⲧⲃⲱⲗ ⲉⲃⲟⲗ ⲛⲉ ϩⲛ̅ϣⲁ ⲉⲛⲉϩ ⲛⲉ

**Greek.** τὸ φῶς καὶ τὸ σκότος, ἡ ζωὴ καὶ ὁ θάνατος, τὰ δεξιὰ καὶ τὰ ἀριστερά, ἀδελφοὶ ἀλλήλων εἰσίν· οὐ δύνανται χωρισθῆναι ἀπ’ ἀλλήλων. διὰ τοῦτο οὔτε οἱ ἀγαθοὶ ἀγαθοί, οὔτε οἱ πονηροὶ πονηροί, οὔτε ἡ ζωὴ ζωή ἐστιν, οὔτε ὁ θάνατος θάνατος. διὰ τοῦτο ἕκαστος λυθήσεται εἰς τὴν ἀρχὴν αὐτοῦ τὴν ἀπ’ ἀρχῆς. οἱ δὲ ὑψωμένοι ὑπὲρ τὸν κόσμον ἄλυτοί εἰσιν, αἰώνιοί εἰσιν.

**English.** Light and darkness, life and death, right and left are brothers of one another; they cannot be parted from one another. For this reason the good are not good, nor the evil evil, nor is life life, nor death death. For this reason each will be dissolved into its origin, the one from the beginning. But those exalted above the world are not dissolved: they are eternal.

- ⲃⲱⲗ ⲉⲃⲟⲗ is λύω, and ⲁⲧⲃⲱⲗ ⲉⲃⲟⲗ ἄλυτος; ϫⲟⲥⲉ "exalt" is ὑψόω throughout (unit 8).
- ϫⲓⲛ ϣⲟⲣⲡ is ἀπ’ ἀρχῆς throughout, beside the Coptic's own loan ⲁⲣⲭⲏ; the Greek keeps both.

### 7 · ll. 68–86

**Coptic.** ⲛ̅ⲣⲁⲛ ⲉⲧⲟⲩϯ ⲙ̅ⲙⲟⲟⲩ ⲁⲛⲕⲟⲥⲙⲓⲕⲟⲥ ⲟⲩⲛ̅ⲧⲉⲩ ⲙ̅ⲙⲁⲩ ⲛ̅ⲟⲩⲛⲟϭ ⲙ̅ⲡⲗⲁⲛⲏ · ⲥⲉⲡⲱϣⲥ̅ ⲅⲁⲣ ⲙ̅ⲡⲟⲩϩⲏⲧʼ ⲉⲃⲟⲗ ϩⲛ̅ ⲛⲉⲧⲥⲙⲟⲛⲧʼ ⲉϩⲟⲩⲛ ⲉⲛⲉⲧⲥⲙⲟⲛⲧʼ ⲁⲛ · ⲁⲩⲱ ⲡⲉⲧⲥⲱⲧⲙ̅ ⲉⲡⲛⲟⲩⲧⲉ ⲉϥⲛⲟⲉⲓ ⲁⲛ ⲙ̅ⲡⲉⲧⲥⲙⲟⲛⲧʼ · ⲁⲗⲗⲁ ⲁϥⲣ̅ⲛⲟⲉⲓ ⲙ̅ⲡⲉⲧʼⲥⲙⲟⲛⲧ ⲁⲛ · ⲧⲉⲉⲓϩⲉ ⲟⲛ ⲙ̅ⲡⲉⲓⲱⲧʼ ⲙⲛ̅ ⲡϣⲏⲣⲉ ⲙⲛ̅ ⲡⲡ<ⲛ̣ⲁ> ⲉⲧⲟⲩⲁⲁⲃ ⲙⲛ̅ ⲡⲱⲛϩ ⲙⲛ̅ ⲡⲟⲩⲟⲉⲓⲛ ⲁⲩⲱ ⲧⲁⲛⲁⲥⲧⲁⲥⲓⲥ ⲙⲛ̅ ⲧⲉⲕⲕⲗⲏⲥⲓⲁ̣ [ⲙ]ⲛ̣̅ ⲛ̅ⲕⲟⲟⲩⲉ ⲧⲏⲣⲟⲩ ⲉⲩⲣ̅ⲛⲟⲉⲓ ⲁⲛ ⲛ̅ⲛⲉⲧ̣[ⲥⲙⲟ]ⲛ̣ⲧʼ · ⲁⲗⲗⲁ ⲉⲩⲣ̅ⲛⲟⲉⲓ ⲛ̅ⲛⲉⲧʼⲥⲙⲟⲛ[ⲧʼ ⲁⲛ ⲡⲗ]ⲏⲛʼ ⲁⲩⲥⲉⲃⲟ ⲁⲛⲉⲧⲥⲙⲟⲛⲧʼ · ⲣ̅ⲣ̣ⲁ̣[ⲛ ⲛ̅ⲧⲁⲩⲥ]ⲁ̣ⲧⲙⲟⲩ ⲥⲉϣⲟⲟⲡʼ ϩⲙ̅ ⲡⲕⲟⲥⲙⲟ[ⲥ .......] [ⲁⲡ]ⲁ̣ⲧ̣ⲁ · [ⲉ]ⲛ̣[ⲉⲩ]ϣ[ⲟ]ⲟⲡʼ ϩⲙ̅ ⲡⲁⲓⲱⲛ ⲛⲉⲩⲛⲁⲣ̣̅ⲟⲛⲟⲙⲁⲍ̣[ⲉ] ⲁⲛ ϩⲙ̅ ⲡⲕⲟⲥⲙⲟⲥ ⲗ̅ⲗⲁⲁⲩ ⲛ̅ϩⲟⲟⲩ · ⲟⲩⲧⲉ ⲙ̅ⲡⲟⲩⲕⲁⲁⲩ ϩⲛ̅ ⲛ̅ϩⲃⲏⲩⲉ ⲛ̅ⲕⲟⲥⲙⲓⲕⲟⲛ · ⲟⲩⲛ̅ⲧⲁⲩ ⲙ̅ⲙⲁⲩ ⲛ̅ⲛⲟⲩϩⲁⲏ ϩⲙ̅ ⲡⲁⲓⲱⲛ

**Greek.** τὰ ὀνόματα ἃ δίδονται τοῖς κοσμικοῖς ἔχουσι μεγάλην πλάνην· ἀποστρέφουσι γὰρ τὴν καρδίαν αὐτῶν ἀπὸ τῶν ὀρθῶν εἰς τὰ οὐκ ὀρθά. καὶ ὁ ἀκούων "θεὸς" οὐ νοεῖ τὸ ὀρθόν, ἀλλ’ ἐνόησε τὸ οὐκ ὀρθόν. οὕτως καὶ "ὁ πατὴρ" καὶ "ὁ υἱὸς" καὶ "τὸ πνεῦμα τὸ ἅγιον" καὶ "ἡ ζωὴ" καὶ "τὸ φῶς" καὶ "ἡ ἀνάστασις" καὶ "ἡ ἐκκλησία" καὶ τὰ ἄλλα πάντα· οὐ νοοῦσι τὰ ὀρθά, ἀλλὰ νοοῦσι τὰ [οὐκ] ὀρθά, πλὴν εἰ ἔμαθον τὰ ὀρθά. τὰ ὀνόματα [ἃ ἤκουσαν] ἐν τῷ κόσμῳ εἰσὶν ⟦εἰς τὸ⟧ ἀπατᾶν. εἰ ἦσαν ἐν τῷ αἰῶνι, οὐκ ἂν ὠνομάζοντό ποτε ἐν τῷ κόσμῳ, οὐδὲ ἐτέθησαν ἐν τοῖς ἔργοις τοῖς κοσμικοῖς. ἔχουσι τέλος ἐν τῷ αἰῶνι.

**English.** The names given to the worldly hold a great error, for they turn the heart from what is correct to what is not correct. Whoever hears "God" does not perceive what is correct, but has perceived what is not correct. So too "the Father" and "the Son" and "the Holy Spirit" and "life" and "light" and "resurrection" and "the church", and all the rest: they do not perceive what is correct, but perceive what is [not] correct, unless they have learned what is correct. The names [they have heard] are in the world ⟦to⟧ deceive. Were they in the aeon, they would never be named in the world, nor were they set among the works of the world. They have an end in the aeon.

- ⲥⲙⲟⲛⲧ, the qualitative of ⲥⲙⲓⲛⲉ "establish", is ὀρθός throughout: "correct", what stands as it was set.
- ⟦εἰς τὸ⟧, F2: the gap before [ⲁⲡ]ⲁⲧⲁ takes the purpose of unit 9, where the archons give the names "so that through the names they might deceive".
- ϩⲃⲏⲩⲉ is ἔργα throughout: οἶδά σου τὰ ἔργα (Rev 3:8), relation.
- Relation: the name (Rev 3:8, 12). Units 7–9 are the unit's long argument on names.

### 8 · ll. 86–94

**Coptic.** ⲟⲩⲣⲁⲛʼ ⲟⲩⲱⲧʼ ⲙⲁⲩⲧⲉⲩⲟⲩⲁϥʼ ϩⲙ̅ ⲡⲕⲟⲥⲙⲟⲥ ⲡⲣⲁⲛʼ ⲛ̅ⲧⲁ ⲡⲉⲓⲱⲧʼ ⲧⲁⲁϥʼ ⲙ̅ⲡϣⲏⲣⲉ · ϥϫⲟⲥⲉ ⲉⲟⲩⲟⲛ ⲛⲓⲙʼ ⲉⲧⲉ ⲡⲁⲉⲓ ⲡⲉ ⲡⲣⲁⲛʼ ⲙ̅ⲡⲉⲓⲱⲧʼ · ⲛⲉⲣⲉ ⲡϣⲏⲣⲉ ⲅⲁⲣʼ ⲛⲁϣⲱⲡⲉ ⲁⲛʼ ⲉⲓⲱⲧʼ ⲥⲁⲃⲏⲗ ϫⲉ ⲁϥϯ ϩⲓⲱⲱϥʼ ⲙ̅ⲡⲣⲁⲛ ⲙ̅ⲡⲉⲓⲱⲧʼ · ⲡⲉⲉⲓⲣⲁⲛ ⲛⲉⲧⲉⲩⲛ̅ⲧⲁⲩϥ ⲥⲉⲣ̅ⲛⲟⲉⲓ ⲙⲉⲛʼ ⲙ̅ⲙⲟϥ · ⲥⲉϣⲁϫⲉ ⲇⲉ ⲉⲣⲟϥ ⲁⲛ · ⲛⲉⲧⲉ ⲙⲛ̅ⲧⲁⲩϥ ⲇⲉ ⲥⲉⲣ̅ⲛⲟⲉⲓ ⲙ̅ⲙⲟϥ ⲁⲛ

**Greek.** ἓν ὄνομα μόνον οὐκ ἐκφέρουσιν ἐν τῷ κόσμῳ, τὸ ὄνομα ὃ ἔδωκεν ὁ πατὴρ τῷ υἱῷ· ὑψοῦται ὑπὲρ πάντα· τοῦτό ἐστι τὸ ὄνομα τοῦ πατρός. οὐ γὰρ ἂν ἐγένετο ὁ υἱὸς πατήρ, εἰ μὴ ἐνεδύσατο τὸ ὄνομα τοῦ πατρός. οἱ ἔχοντες τὸ ὄνομα τοῦτο νοοῦσι μὲν αὐτό, οὐ λαλοῦσι δὲ αὐτό· οἱ δὲ μὴ ἔχοντες αὐτὸ οὐ νοοῦσιν αὐτό.

**English.** One name alone is not uttered in the world, the name the Father gave to the Son. It is exalted above all; it is the name of the Father. For the Son would not have become Father had he not put on the name of the Father. Those who have this name perceive it, but they do not speak it; and those who do not have it do not perceive it.

- ⲧⲉⲩⲟ is ἐκφέρω throughout: a name uttered here, fruit brought forth at unit 4.
- ϯ ϩⲓⲱⲱϥ "put on" is ἐνδύομαι throughout.
- ϫⲟⲥⲉ ⲉⲟⲩⲟⲛ ⲛⲓⲙ: τὸ ὄνομα τὸ ὑπὲρ πᾶν ὄνομα (Phil 2:9), a check only; the Coptic says "exalted above all".
- Relation: the name of my God, written on the one who conquers (Rev 3:12); the new name no one knows but the one who receives it (2:17).

### 9 · ll. 94–112

**Coptic.** ⲁⲗⲗⲁ ⲁⲧⲙⲉ ϫⲡⲉ ϩⲉⲛⲣⲁⲛ ϩⲙ̅ ⲡⲕⲟⲥⲙⲟⲥ ⲉⲧⲃⲏⲧⲛ̅ % ⲛⲁⲉⲓ ⲉⲙⲛ̅ ϭⲟⲙʼ ⲁⲥⲉⲃⲟ ⲉⲣⲟⲥ ⲭⲱⲣⲓⲥ ⲣ̅ⲣⲁⲛ · ⲟⲩⲉⲓ ⲟⲩⲱⲧʼ ⲧⲉ ⲧⲙⲉ % ⲥⲟ ⲛ̅ϩⲁϩ ⲁⲩⲱ ⲉⲧⲃⲏⲧⲛ̅ ⲉⲧⲥⲉⲃⲟ ⲉⲡⲁⲉⲓ ⲟⲩⲁⲁϥ % ϩⲛ̅ ⲟⲩⲁⲅⲁⲡⲏ ϩⲓⲧⲛ̅ ϩⲁϩ · ⲁⲛⲁⲣⲭⲱⲛ ⲟⲩⲱϣ ⲁⲣ̅ⲁⲡⲁⲧⲁ ⲙ̅ⲡⲣⲱⲙⲉ ⲉⲡⲉⲓⲇⲏ ⲁⲩⲛⲁⲩ ⲉⲣⲟϥʼ ⲉⲩⲛ̅ⲧⲁϥʼ ⲙ̅ⲙⲁⲩ ⲛ̅ⲛⲟⲩⲥⲩⲅʼⲅⲉⲛⲉⲓⲁ ϣⲁ ⲛⲉⲧⲛⲁⲛⲟⲩⲟⲩ ⲛⲁⲙⲉ · ⲁⲩϥⲓ ⲡⲣⲁⲛ ⲛ̅ⲛⲉⲧⲛⲁʼⲛⲟⲩⲟⲩ ⲁⲩⲧⲁⲁϥʼ ⲁⲛⲉⲧⲛⲁⲛⲟⲩⲟⲩ ⲁⲛʼ ϫⲉⲕⲁⲁⲥ ϩⲓⲧⲛ̅ ⲣ̅ⲣⲁⲛ ⲉⲩⲛⲁⲣ̅ʼⲁⲡⲁⲧⲁ ⲙ̅ⲙⲟϥʼ ⲁⲩⲱ ⲛ̅ⲥⲉⲙⲟⲣⲟⲩ ⲉϩⲟⲩⲛʼ ⲁⲛⲉⲧⲛⲁⲛⲟⲩⲟⲩ ⲁⲛ · ⲁⲩⲱ ⲙ̅ⲙⲛ̅ⲛ̅ⲥⲱⲥ ⲉϣϫⲉ ⲉⲩⲉⲓⲣⲉ ⲛⲁⲩ ⲛ̅ⲟⲩϩⲙⲟⲧʼ ⲛ̅ⲥⲉⲧⲣⲟⲩⲥⲉϩⲱⲟⲩ ⲉⲃⲟⲗ ⲛ̅ⲛⲉⲧⲛⲁⲛⲟⲩⲟⲩ ⲁⲛ ⲁⲩⲱ ⲛ̅ⲥⲉⲕⲁⲁⲩ ϩⲛ̅ ⲛⲉⲧⲛⲁⲛⲟⲩⲟⲩ · ⲛⲁⲉⲓ ⲛⲉⲩⲥⲟⲟⲩⲛ ⲙ̅ⲙⲟⲟⲩ · ⲛⲉⲩⲟⲩⲱϣ ⲅⲁⲣ ⲉⲧⲣⲟⲩϥⲓ ⲡⲉⲗⲉⲩⲑⲉⲣ[ⲟ]ⲥ ⲛ̅ⲥⲉⲕⲁⲁϥʼ ⲛⲁⲩ ⲛ̅ϩⲙ<ϩⲁⲗʼ> ϣⲁ ⲉⲛⲉ̣ϩ

**Greek.** ἀλλ’ ἡ ἀλήθεια ἐγέννησεν ὀνόματα ἐν τῷ κόσμῳ δι’ ἡμᾶς, ἣν οὐ δυνατὸν μαθεῖν χωρὶς ὀνομάτων. μία μόνη ἐστὶν ἡ ἀλήθεια· πολλή ἐστιν, καὶ δι’ ἡμᾶς, ἵνα διδάξῃ τοῦτο τὸ ἓν μόνον ἐν ἀγάπῃ διὰ πολλῶν. οἱ ἄρχοντες ἠθέλησαν ἀπατῆσαι τὸν ἄνθρωπον, ἐπειδὴ εἶδον αὐτὸν ἔχοντα συγγένειαν πρὸς τοὺς ἀληθῶς ἀγαθούς. ἔλαβον τὸ ὄνομα τῶν ἀγαθῶν καὶ ἔδωκαν αὐτὸ τοῖς οὐκ ἀγαθοῖς, ἵνα διὰ τῶν ὀνομάτων ἀπατήσωσιν αὐτὸν καὶ δήσωσιν αὐτοὺς τοῖς οὐκ ἀγαθοῖς. καὶ μετὰ ταῦτα, ἐὰν χάριν ποιῶσιν αὐτοῖς, ποιοῦσιν αὐτοὺς ἀφίστασθαι τῶν οὐκ ἀγαθῶν καὶ τιθέασιν αὐτοὺς ἐν τοῖς ἀγαθοῖς. ταῦτα ᾔδεισαν· ἤθελον γὰρ λαβεῖν τὸν ἐλεύθερον καὶ ποιῆσαι αὐτὸν ἑαυτοῖς δοῦλον εἰς τὸν αἰῶνα.

**English.** But the truth begot names in the world for our sake, since it cannot be learned without names. The truth is one alone; it is many, and that for our sake, to teach this one thing alone in love through many. The archons wanted to deceive the human, since they saw the human had a kinship with those that are truly good. They took the name of the good and gave it to those not good, so that through the names they might deceive the human and bind them to those not good. And afterward, if they do them a favour, they have them removed from those not good and set among the good. These things they knew: they wanted to take the free one and make the free one their slave for ever.

- ⲥⲩⲅⲅⲉⲛⲉⲓⲁ, ⲁⲣⲭⲱⲛ, ⲁⲡⲁⲧⲁ, ⲁⲅⲁⲡⲏ, ⲭⲱⲣⲓⲥ are the Coptic's own Greek words; ⲙⲟⲩⲣ "bind" is δέω; ϩⲙⲟⲧ "favour" is χάρις.
- The two signs (%) inside the unit in the seat are passed through.

### 10 · ll. 112–123

**Coptic.** ⲟⲩⲛ ϩⲛ̅ⲇⲩⲛⲁⲙⲓⲥ ϣⲟⲟⲡʼ ⲉⲩϯϩ̣[...] ⲡⲣⲱⲙⲉ ⲉⲥⲉⲟⲩⲱϣ ⲁⲛʼ ⲁⲧⲣⲉϥʼⲟ̣ⲩ̣[ϫⲁⲉⲓ] ϫⲉⲕⲁⲁⲥ ⲉⲩⲛⲁϣⲱⲡⲉ ⲉⲩ̣ⲙ[.....]ⲗ̣ · ⲉⲣϣⲁ ⲡⲣⲱⲙⲉ ⲅⲁⲣ ⲟⲩϫ̣[ⲁⲉⲓ ⲛ̅ⲛⲟⲩ]ϣⲱⲡⲉ ⲛ̅ϭⲓ ϩⲛ̅ⲑⲩⲥⲓⲁ [........]ⲁⲩⲱ ⲛⲉⲩⲧⲁⲗⲉ ⲑⲏⲣⲓⲟⲛʼ ⲉϩⲣⲁⲓ̈ ⲛ̅ⲛ̅ⲇⲩⲛⲁⲙⲓⲥ ⲛⲉ · [ϩ]ⲛ̣̅[ⲑ]ⲏ̣ⲣ̣ⲓ̣ⲟⲛ ⲅ̣ⲁ̣ⲣ̣ ⲛⲉ ⲛⲉⲧⲟⲩⲧⲉⲗⲟ ⲉϩⲣⲁⲓ̈ ⲛⲁ[ⲩ] · ⲛⲉⲩⲧⲉⲗⲟ ⲙⲉⲛ ⲙ̅ⲙⲟⲟⲩ ⲉϩⲣⲁⲓ̈ ⲉⲩⲟⲛϩ̣ · ⲛ̅ⲧⲁⲣⲟⲩⲧⲉⲗⲟⲟⲩ ⲇⲉ ⲉϩⲣⲁⲓ̈ ⲁⲩⲙⲟⲩ · ⲡⲣⲱⲙⲉ ⲁⲩⲧⲉⲗⲟϥ ⲉϩⲣⲁⲓ̈ ⲙ̅ⲡⲛⲟⲩⲧⲉ ⲉϥⲙⲟⲟⲩⲧʼ · ⲁⲩⲱ ⲁϥⲱⲛϩ

**Greek.** εἰσὶ δυνάμεις αἳ ⟦θλίβουσι⟧ τὸν ἄνθρωπον, μὴ θέλουσαι αὐτὸν [σωθῆναι], ἵνα ⟦ὦσι τρεφόμεναι ἐξ αὐτοῦ⟧. ἐὰν γὰρ ὁ ἄνθρωπος σωθῇ, [οὐ] γενήσονται θυσίαι ⟦ἐν τῷ ναῷ⟧· καὶ ἀνέφερον θηρία ταῖς δυνάμεσιν. θηρία γὰρ ἦσαν ἃ ἀνέφερον αὐταῖς· ἀνέφερον μὲν αὐτὰ ζῶντα, ὅτε δὲ ἀνήνεγκαν αὐτά, ἀπέθανον. ὁ ἄνθρωπος ἀνηνέχθη τῷ θεῷ νεκρός, καὶ ἔζησεν.

**English.** There are powers that ⟦afflict⟧ the human, not wanting the human [saved], so that they may ⟦be fed from the human⟧. For if the human is saved, there will [not] be sacrifices ⟦in the temple⟧; and they used to offer up beasts to the powers. For what they offered up to them were beasts: they offered them up alive, and when they had offered them up, they died. The human was offered up to God dead, and lived.

- ⟦θλίβουσι⟧, F3: ⲉⲩϯ ϩ[…] admits ϯ ϩⲓⲥⲉ, "afflict"; the hour of trial that comes on the whole world (Rev 3:10) and the eastern θλῖψις (Smyrna, 2:9–10) give the sense.
- ⟦ὦσι τρεφόμεναι ἐξ αὐτοῦ⟧, F1: ⲉⲩⲙ[…]ⲗ, read ⲉⲩⲙ[ⲟⲟⲛⲉ ⲉⲃⲟ]ⲗ; the unit's own reason, the powers living on what is offered to them.
- ⟦ἐν τῷ ναῷ⟧, F3: the eight letters fill as ϩⲙ̄ ⲡⲣ̄ⲡⲉ, "in the temple"; the pillar in the temple of my God (Rev 3:12); the temple at Jerusalem in Philip's own sequence (F2, below).
- ⲧⲁⲗⲉ ⲉϩⲣⲁⲓ "offer up" is ἀναφέρω, the eastern verb of offering (Heb 7:27; Jas 2:21; 1 Pet 2:5), a check. ⲑⲏⲣⲓⲟⲛ is the Coptic's own Greek word: the beasts are θηρία.

### 11 · ll. 123–140

**Coptic.** ϩⲁ ⲧⲉϩⲏ ⲉⲙʼⲡⲁⲧⲉ ⲡⲉ<ⲭⲥ> ⲉⲓ ⲛⲉ ⲙⲛ̅ ⲟⲉⲓⲕʼ ϩⲙ̅ ⲡⲕⲟⲥⲙⲟⲥ ⲛ̅ⲑⲉ ⲙ̅ⲡⲡⲁⲣⲁⲇⲓⲥⲟⲥ ⲡⲙⲁ ⲛⲉⲣⲉ ⲁⲇⲁⲙ ⲙ̅ⲙⲁⲩ ⲛⲉⲩⲛ̅ⲧⲁϥ ϩⲁϩ ⲛ̅ϣⲏⲛ ⲛ̅ⲛ̅ⲧⲣⲟⲫⲏ ⲛ̅ⲛ̅ⲑⲏⲣⲓⲟⲛ ⲛⲉ ⲙⲛ̅ⲧⲁϥ ⲥⲟⲩⲟ ⲛ̅ⲧⲧⲣⲟⲫⲏ ⲙ̅ⲡⲣⲱⲙⲉ · ⲛⲉⲣⲉ ⲡⲣⲱⲙⲉ ⲥⲟⲉⲓϣ ⲛ̅ⲑⲉ ⲛ̅ⲛ̅ⲑⲏⲣⲓⲟⲛʼ · ⲁⲗⲗⲁ ⲛ̅ⲧⲁⲣⲉ ⲡⲉⲭⲥ̅ ⲉⲓʼ ⲡⲧⲉⲗⲓⲟⲥ ⲣ̅ⲣⲱⲙⲉ ⲁϥⲉⲓⲛⲉ ⲛ̅ⲟⲩⲟⲉⲓⲕʼ ⲉⲃⲟⲗ ϩⲛ̅ ⲧⲡⲉ ϣⲓⲛⲁ ⲉⲣⲉ ⲡⲣⲱⲙⲉ ⲛⲁⲣ̅ⲧⲣⲉⲫⲉⲥⲑⲁⲓ ϩⲛ̅ ⲧⲧⲣⲟⲫⲏ ⲙ̅ⲡⲣⲱⲙⲉ · ⲛⲉⲣⲉ ⲛ̅ⲁⲣⲭⲱⲛʼ ⲙⲉⲉⲩⲉ ϫⲉ ϩⲛ̅ ⲧⲟⲩϭⲟⲙʼ ⲙⲛ̅ ⲡⲟⲩⲱϣ ⲉⲩⲉⲓⲣⲉ ⲛ̅ⲛⲉⲧⲟⲩⲉⲓⲣⲉ ⲙ̅ⲙⲟⲟⲩ · ⲛⲉⲣⲉ ⲡⲡ<ⲛⲁ> ⲇⲉ ⲉⲧⲟⲩⲁⲁⲃ ϩⲛ̅ ⲟⲩⲡⲉⲑⲏⲡʼ ⲛⲉϥʼⲉⲛⲉⲣⲅⲉⲓ ⲙ̅ⲡⲧⲏⲣϥ ⲉⲃⲟⲗ ϩⲓⲧⲟⲟⲧⲟⲩ ⲛ̅ⲑⲉ ⲉⲧϥʼⲟⲩⲱϣʼ · ⲧⲁⲗⲏⲑⲉⲓⲁ ⲥⲉⲥⲓⲧⲉ ⲙ̅ⲙⲟⲥ ⲙ̅ⲙⲁ ⲛⲓⲙ ⲧⲉⲧϣⲟⲟⲡʼ ϫⲓⲛ ⲛ̅ϣⲟⲣⲡ · ⲁⲩⲱ ⲟⲩⲛ ϩⲁϩ ⲛⲁⲩ ⲉⲣⲟⲥ ⲉⲩⲥⲓⲧⲉ ⲙ̅ⲙⲟⲥ ϩⲛ̅ⲕⲟⲩⲉⲓ ⲇⲉ % ⲉⲧⲟⲩⲛⲁⲩ ⲉⲣⲟⲥ ⲉⲩⲱⲥϩ ⲙ̅ⲙⲟⲥ

**Greek.** πρὸ τοῦ ἐλθεῖν τὸν Χριστὸν οὐκ ἦν ἄρτος ἐν τῷ κόσμῳ, ὡς ἐν τῷ παραδείσῳ, τῷ τόπῳ ὅπου ἦν Ἀδάμ· εἶχε πολλὰ δένδρα, τροφὴν τῶν θηρίων· οὐκ εἶχε σῖτον, τὴν τροφὴν τοῦ ἀνθρώπου. ὁ ἄνθρωπος ἐβόσκετο ὡς τὰ θηρία. ὅτε δὲ ἦλθεν ὁ Χριστός, ὁ τέλειος ἄνθρωπος, ἤνεγκεν ἄρτον ἐκ τοῦ οὐρανοῦ, ἵνα ὁ ἄνθρωπος τρέφηται τῇ τροφῇ τοῦ ἀνθρώπου. οἱ ἄρχοντες ἐνόμιζον ὅτι τῇ δυνάμει καὶ τῷ θελήματι αὐτῶν ἐποίουν ἃ ἐποίουν· τὸ δὲ πνεῦμα τὸ ἅγιον ἐν κρυπτῷ ἐνήργει τὸ πᾶν δι’ αὐτῶν ὡς ἤθελεν. ἡ ἀλήθεια, ἡ οὖσα ἀπ’ ἀρχῆς, σπείρεται πανταχοῦ· καὶ πολλοὶ ὁρῶσιν αὐτὴν σπειρομένην, ὀλίγοι δὲ ὁρῶσιν αὐτὴν θεριζομένην.

**English.** Before the Christ came there was no bread in the world. So it was in paradise, the place where Adam was: it had many trees, food for the beasts; it had no wheat, the food of the human. The human grazed like the beasts. But when the Christ came, the perfect human, he brought bread from heaven, so that the human might be fed with the food of the human. The archons thought it was by their own power and will that they did what they did; but the Holy Spirit in secret was working the whole through them, as it willed. The truth, which is from the beginning, is sown everywhere; and many see it sown, but few see it reaped.

- ⲥⲟⲉⲓϣ, of the human feeding like the beasts, is βόσκω; ⲧⲣⲉⲫⲉⲥⲑⲁⲓ and ⲧⲣⲟⲫⲏ are the Coptic's own Greek words, so τρέφω stays the loan's.
- ἄρτον ἐκ τοῦ οὐρανοῦ (John 6:31–32), a check. The sowing and reaping return from unit 4.

### 12 · ll. 140–154

**Coptic.** ⲡⲉϫⲉ ϩⲟⲉⲓⲛⲉ ϫⲉ ⲁⲙⲁⲣⲓⲁ ⲱ= ⲉⲃⲟⲗ ϩⲙ̅ ⲡⲡ<ⲛⲁ> ⲉⲧⲟⲩⲁⲁⲃʼ · ⲥⲉⲣ̅ⲡⲗⲁⲛⲁⲥⲑⲉ · ⲟⲩ ⲡⲉⲧⲟⲩϫⲱ ⲙ̅ⲙⲟϥ · ⲥⲉⲥⲟⲟⲩⲛ ⲁⲛ · ⲁϣ ⲛ̅ϩⲟⲟⲩ ⲉⲛⲉϩ ⲡⲉⲛⲧⲁ ⲥϩⲓⲙⲉ ⲱ= ⲉⲃⲟⲗʼ ϩⲛ̅ ⲥϩⲓⲙⲉ · ⲙⲁⲣⲓⲁ ⲧⲉ ⲧⲡⲁⲣⲑⲉⲛⲟⲥ ⲉⲧⲉ ⲙ̅ⲡⲉ ⲇⲩⲛⲁⲙⲓⲥ ϫⲁϩⲙⲉⲥ · ⲉⲥϣⲟⲟⲡʼ ⲛ̅ⲛⲟⲩⲛⲟϭ ⲛ̅ⲛⲁⲛⲟϣ ⲛ̅ⲛ̅ϩⲉⲃⲣⲁⲓⲟⲥ ⲉⲧⲉ ⲛⲁⲡⲟⲥⲧⲟⲗⲟⲥ ⲛⲉ ⲁⲩⲱ [ⲛ̅]ⲁⲡⲟⲥⲧⲟⲗⲓⲕⲟⲥ ⲧⲉⲉⲓⲡⲁⲣⲑⲉⲛⲟⲥ ⲉⲧ[ⲉ] ⲙ̅ⲡⲉ ⲇⲩⲛⲁⲙⲓⲥ ϫⲟϩⲙⲉⲥ ⲟⲩ[......ⲁ]ⲛⲇⲩⲛⲁⲙⲓⲥ ϫⲟϩⲙⲟⲩ · ⲁⲩⲱ ⲛ̣[ⲉϥⲛⲁϫ]ⲟ̣ⲟⲥ ⲁⲛ ⲛ̅ϭⲓ ⲡϫⲟⲉⲓⲥ ϫⲉ ⲡⲁⲉ̣[ⲓⲱⲧ ⲉⲧϩ]ⲛ̣̅ ⲙ̅ⲡⲏⲩⲉ ⲉⲓ ⲙⲏⲧⲓ ϫⲉ ⲛⲉⲩ<ⲛⲧ>ⲁ[ϥ ⲙ̅ⲙⲁⲩ] ⲛ̣̅[ⲕ]ⲉⲉⲓⲱⲧ̣ ⲁⲗⲗⲁ ϩⲁⲡⲗⲱⲥ ⲁϥϫⲟⲟ̣[ⲥ ϫⲉ ⲡⲁⲉⲓⲱⲧ]

**Greek.** ἔλεγόν τινες ὅτι Μαρία συνέλαβεν ἐκ πνεύματος ἁγίου. πλανῶνται· οὐκ οἴδασι τί λέγουσιν. πότε συνέλαβε γυνὴ ἐκ γυναικός; Μαρία ἐστὶν ἡ παρθένος ἣν οὐδεμία δύναμις ἐμίανεν. ἔστι μέγα ἀνάθεμα τοῖς Ἑβραίοις, οἵ εἰσιν οἱ ἀπόστολοι καὶ οἱ ἀποστολικοί. αὕτη ἡ παρθένος, ἣν οὐδεμία δύναμις ἐμίανεν, ⟦ἀμίαντός ἐστιν⟧· αἱ δυνάμεις ἑαυτὰς ἐμίαναν. καὶ οὐκ ἂν εἶπεν ὁ κύριος· ὁ πατήρ μου [ὁ ἐν] τοῖς οὐρανοῖς, εἰ μὴ εἶχεν ἄλλον πατέρα· ἀλλ’ ἁπλῶς ἂν εἶπεν· [ὁ πατήρ μου].

**English.** Some said, "Mary conceived by the Holy Spirit." They are in error; they do not know what they say. When did a woman ever conceive by a woman? Mary is the virgin whom no power defiled. She is a great anathema to the Hebrews, who are the apostles and the apostolic. This virgin whom no power defiled is ⟦undefiled⟧: the powers defiled themselves. And the Lord would not have said "My Father [who is in] heaven" had he not had another father; he would simply have said ["My Father"].

- The argument counts the spirit a woman. Neither the Greek neuter πνεῦμα nor the Coptic's masculine article gives that. The Greek renders it and records it.
- ⲛⲁⲛⲟϣ is rendered ἀνάθεμα, the sense the printed translations give it. Those translations are not seated here, and the rendering is from memory and unchecked.
- ϫⲱϩⲙ̄ is μιαίνω, as in the Greek Thomas.
- ⟦ἀμίαντός ἐστιν⟧, F3: ⲟⲩ[…] before the powers, read as ⲟⲩⲁⲧϫⲱϩⲙ̄ "an undefiled one". The eastern letters' word is ἀμίαντος (Heb 7:26; 13:4; Jas 1:27; 1 Pet 1:4), with the virgins who were not defiled (Rev 14:4). The letter count is approximate.
- ὁ πατήρ μου ὁ ἐν τοῖς οὐρανοῖς (Matt 7:21 and elsewhere), a check.

### 13 · ll. 154–157

**Coptic.** ⲡⲉϫⲉ ⲡϫⲟⲉⲓⲥ ⲛⲙ̅ⲙⲁⲑ̣[ⲏⲧⲏⲥ ϫⲉ....] [ⲉⲃ]ⲟ̣ⲗ̣ ϩ̣ⲛ̣̅ [ⲏ]ⲉⲓ ⲛⲓⲙʼ̣ · ⲉⲛⲓ ⲉϩⲟⲩⲛʼ ⲉⲡⲏⲉⲓ ⲙ̅ⲡⲉⲓⲱⲧ · ⲙ̣̅ⲡⲣ̅ϫⲓⲟⲩ[2ⲉ]2 ⲇⲉ ⲛ̅ⲧⲟϥʼ ϩⲛ̅ ⲡⲏⲉⲓ ⲙ̅ⲡⲉⲓⲱⲧ ⲛ̅ⲧⲉⲧⲛ̅ϥⲓ ⲉⲃⲟⲗʼ

**Greek.** εἶπεν ὁ κύριος τοῖς μαθηταῖς· ⟦ἐνέγκατε⟧ ἐκ πάσης οἰκίας· εἰσενέγκατε εἰς τὸν οἶκον τοῦ πατρός· μὴ κλέπτετε δὲ ἐν τῷ οἴκῳ τοῦ πατρὸς καὶ ἐκκομίζετε.

**English.** The Lord said to the disciples: "⟦Bring⟧ out of every house; bring into the house of the Father. But do not steal in the house of the Father and carry it out."

- ⟦ἐνέγκατε⟧, F1: the gap after ϫⲉ takes the verb of the next clause, ⲉⲛⲓ "bring".
- ϥⲓ ⲉⲃⲟⲗ is ἐκκομίζω, as at unit 3; ϫⲓⲟⲩⲉ is κλέπτω throughout (unit 19).
- Relation: the temple of my God, from which the one who conquers goes out no more (ἔξω οὐ μὴ ἐξέλθῃ ἔτι, Rev 3:12).

### 14 · ll. 157–169

**Coptic.** ⲓⲥ̅ ⲟⲩⲣⲁⲛ ⲡⲉ ⲉϥϩⲏⲡʼ · ⲡⲉⲭ<ⲣⲥ> ⲟⲩⲣⲁⲛ ⲡⲉ ⲉϥⲟⲩⲟⲛϩ ⲉⲃⲟⲗʼ · ⲇⲓⲁ ⲧⲟⲩⲧⲟ <ⲓⲥ> ⲙⲉⲛ ϥϣⲟⲟⲡ ⲁⲛ ϩⲛ̅ ⲗⲁⲁⲩ ⲛ̅ⲛⲁⲥⲡⲉ · ⲁⲗⲗⲁ ⲡⲉϥⲣⲁⲛʼ ⲡⲉ <ⲓⲏ>ⲥ ⲛ̅ⲑⲉ ⲉⲧⲟⲩⲙⲟⲩⲧⲉ ⲉⲣⲟϥʼ ⲙ̅ⲙⲟⲥ · ⲡⲉⲭ<ⲣⲥ> ⲇⲉ ⲡⲉϥʼⲣⲁⲛʼ [3ⲡⲉ]3 ⲙ̅<ⲙⲛⲧ>ⲥⲩⲣⲟⲥ ⲡⲉ ⲙⲉⲥⲥⲓⲁⲥ ⲙ̅ⲙ<ⲛⲧ>ⲟⲩⲁⲉⲓⲁⲛⲓⲛ ⲇⲉ ⲡⲉ ⲡ<ⲭⲥ> · ⲡⲁⲛⲧⲱⲥ ⲛ̅ⲕⲟⲟⲩⲉ ⲧⲏⲣⲟⲩ ⲟⲩⲛ̅ⲧⲁⲩϥʼ ⲙ̅ⲙⲁⲩ ⲕⲁⲧⲁ ⲧⲁⲥⲡⲉ ⲙ̅ⲡⲟⲩⲁ ⲡⲟⲩⲁ ⲛ̅ϩⲏⲧⲟⲩʼ ⲡⲛⲁⲍⲁⲣⲏⲛⲟⲥ ⲡⲉⲧⲟⲩⲟⲛϩ ⲉⲃⲟⲗ ⲡⲉ ⲙ̅ⲡⲡⲉⲑⲏⲡʼ · ⲡⲉ<ⲭⲥ> ⲟⲩⲛ̅ⲧⲁϥʼ ⲟⲩⲟⲛ ⲛⲓⲙʼ ϩⲣⲁⲓ̈ ⲛ̅ϩⲏⲧϥʼ ⲉⲓⲧⲉ ⲣⲱⲙⲉ ⲉⲓⲧⲉ ⲁⲅʼⲅⲉⲗⲟⲥ ⲉⲓⲧⲉ ⲙⲩⲥⲧⲏⲣⲓⲟⲛ ⲁⲩⲱ ⲡⲉⲓⲱⲧʼ

**Greek.** Ἰησοῦς ὄνομά ἐστι κρυπτόν, ὁ Χριστὸς ὄνομά ἐστι φανερόν. διὰ τοῦτο Ἰησοῦς μὲν οὐκ ἔστιν ἐν οὐδεμιᾷ γλώσσῃ, ἀλλὰ τὸ ὄνομα αὐτοῦ Ἰησοῦς ἐστιν, ὡς καλεῖται. ὁ δὲ Χριστός, τὸ ὄνομα αὐτοῦ συριστὶ Μεσσίας ἐστίν, ἑλληνιστὶ δὲ ὁ Χριστός· πάντως καὶ οἱ ἄλλοι πάντες ἔχουσιν αὐτὸ κατὰ τὴν γλῶσσαν ἑκάστου αὐτῶν. ὁ Ναζαρηνὸς τὸ φανερόν ἐστι τοῦ κρυπτοῦ. ὁ Χριστὸς ἔχει πάντα ἐν ἑαυτῷ, εἴτε ἄνθρωπον εἴτε ἄγγελον εἴτε μυστήριον, καὶ τὸν πατέρα.

**English.** "Jesus" is a hidden name; "Christ" is a manifest name. For this reason "Jesus" is in no language, but his name is Jesus, as he is called. But Christ: his name in Syriac is Messias, and in Greek it is Christos; and surely all the others have it in the language of each of them. The Nazarene is the manifest of the hidden. The Christ has everything in himself, whether human or angel or mystery, and the Father.

- ϩⲏⲡ "hidden" is κρυπτός, and ⲟⲩⲟⲛϩ ⲉⲃⲟⲗ "manifest" φανερός; the verb ⲟⲩⲱⲛϩ ⲉⲃⲟⲗ, of a person appearing, is φανερόω (units 5, 19).
- ⲙ̄ⲙⲛ̄ⲧⲥⲩⲣⲟⲥ, ⲙ̄ⲙⲛ̄ⲧⲟⲩⲁⲉⲓⲛⲓⲛ: συριστί, ἑλληνιστί. Μεσσίας … Χριστός (John 1:41) is a check. A Greek text naming its own tongue is left as it falls.
- Relation: a name given in two tongues, Ἑβραϊστί and ἐν τῇ Ἑλληνικῇ (Rev 9:11); the name written that no one knows but himself (19:12).

### 15 · ll. 169–174

**Coptic.** ⲛⲉⲧϫⲱ ⲙ̅ⲙⲟⲥ ϫⲉ ⲁⲡϫⲟⲉⲓⲥ ⲙⲟⲩʼ ⲛ̅ϣⲟⲣⲡʼ ⲁⲩⲱ ⲁϥⲧⲱⲟⲩⲛʼ ⲥⲉⲣ̅ⲡⲗⲁⲛⲁ · ⲁϥⲧⲱⲟⲩⲛ ⲅⲁⲣʼ ⲛ̅ϣⲟⲣⲡʼ ⲁⲩⲱ ⲁϥⲙⲟⲩ · ⲉⲧⲙ̅ ⲟⲩⲁ ϫⲡⲉ ⲧⲁⲛⲁⲥⲧⲁⲥⲓⲥ ⲛ̅ϣⲟⲣⲡʼ ϥⲛⲁⲙⲟⲩ ⲁⲛ · ϥⲟⲛϩ ⲛ̅ϭⲓ ⲡⲛⲟⲩⲧⲉ ⲛⲉⲣⲉ ⲡⲏ ⲛⲁⲙ[2---]2

**Greek.** οἱ λέγοντες ὅτι ὁ κύριος πρῶτον ἀπέθανε καὶ ἀνέστη πλανῶνται· ἀνέστη γὰρ πρῶτον καὶ ἀπέθανεν. ἐὰν μή τις κτήσηται πρῶτον τὴν ἀνάστασιν, οὐκ ἀποθανεῖται; ζῇ ὁ θεός· ἐκεῖνος ἔμελλεν ἀποθνῄσκειν.

**English.** Those who say the Lord first died and then rose are in error: he rose first, and then died. If one does not first acquire the resurrection, will that one not die? As God lives, that one was bound to die.

- ϫⲡⲟ is both "beget" and "acquire". Here and at unit 25 it is "acquire" (κτάομαι); at units 9 and 21 it is "beget" (γεννάω). This is a stated exception to one Coptic word, one Greek word.
- The unit's last word, ⲛⲁⲙ[ⲟⲩ], completes before the unit mark; the seat's sign there is passed through.
- Relation: Smyrna's order, ὃς ἐγένετο νεκρὸς καὶ ἔζησεν (Rev 2:8), "who was dead and lived"; the unit turns the order round.

### 16 · ll. 174–180

**Coptic.** ⲙⲗ̅ ⲗⲁⲁⲩ ⲛⲁϩⲱⲡʼ ⲛ̅ⲛⲟⲩⲛⲟϭ ⲙ̅ⲡⲣⲁⲅⲙⲁ ⲉϥⲧⲁⲉⲓⲏⲩ ϩⲛ̅ ⲟⲩⲛⲟϭ ⲛ̅ϩⲱⲃ · ⲁⲗⲗⲁ ϩⲁϩ ⲛ̅ⲥⲟⲡʼ ⲁⲟⲩⲁ ϩⲛ̅ⲧⲃⲁ ⲉⲧⲉ ⲙⲛ̅ⲧⲟⲩ ⲏⲡⲉ ⲁϥⲛⲟϫⲟⲩ ⲁⲩϩⲱⲃ ϩⲁ ⲟⲩⲁⲥⲥⲁⲣⲓⲟⲛ · ⲧⲁⲉⲓ ⲧⲉ ⲑⲉ ⲛ̅ⲧⲯⲩⲭⲏ · ⲟⲩϩⲱⲃ ⲉϥⲧⲁⲉⲓⲏⲩ ⲡⲉ · ⲁⲥϣⲱⲡⲉ ϩⲛ̅ⲛⲟⲩⲥⲱⲙⲁ ⲉϥϣⲏⲥ

**Greek.** οὐδεὶς κρύψει μέγα πρᾶγμα τίμιον ἐν μεγάλῳ σκεύει· ἀλλὰ πολλάκις τις ἔβαλε μυριάδας ὧν οὐκ ἔστιν ἀριθμὸς εἰς σκεῦος ἀσσαρίου. οὕτως ἡ ψυχή· τίμιόν ἐστιν, καὶ ἐγένετο ἐν σώματι ἀτίμῳ.

**English.** No one will hide a great and precious thing in a great vessel; but many a time someone has cast tens of thousands beyond number into a vessel worth an assarion. So it is with the soul: it is a precious thing, and it came to be in a body without honour.

- ϩⲱⲃ "thing" is the Coptic's most general noun, and it is rendered by sense: σκεῦος here, the vessel; ἔργα for its plural ϩⲃⲏⲩⲉ, the works (unit 7). ⲡⲣⲁⲅⲙⲁ and ⲁⲥⲥⲁⲣⲓⲟⲛ are the Coptic's own Greek words.
- ⲧⲁⲉⲓⲏⲩ and ϣⲏϣ, precious and despised, are τίμιος and ἄτιμος, so that the Greek keeps the pair.
- ϩⲛ̄ⲧⲃⲁ ⲉⲧⲉ ⲙⲛ̄ⲧⲟⲩ ⲏⲡⲉ: μυριάδες μυριάδων (Rev 5:11); the multitude no one could number (7:9). This is relation only.

### 17 · ll. 180–210

**Coptic.** ⲟⲩⲛ̅ ϩⲟⲉⲓⲛⲉ ⲣ̅ ϩⲟⲧⲉ ϫⲉ ⲙⲏⲡⲱⲥ ⲛ̅ⲥⲉⲧⲱⲟⲩⲛ ⲉⲩⲕⲁⲕⲁϩⲏⲩ · ⲉⲧⲃⲉ ⲡ[ⲁ]ⲉⲓ ⲥⲉⲟⲩⲱϣ ⲉⲧⲱⲟⲩⲛ ϩⲛ̅ ⲧⲥⲁⲣC · ⲁⲩⲱ̣ [ⲥ]ⲉ̣ⲥⲟⲟⲩⲛ ⲁⲛ ϫⲉ ⲛⲉⲧⲣ̅ⲫⲟⲣⲉⲓ ⲛ̅ⲧⲥ[ⲁⲣC ⲛ̅ⲧⲟ]ⲟ̣ⲩ ⲡⲉ ⲉⲧⲕⲏⲕⲁϩⲏⲩ ⲛⲁⲉⲓ ⲉⲧⲉ[......] ⲙ̅ⲙⲟⲟⲩ ⲉⲕⲁⲕⲟⲩ ⲉϩⲏ[ⲩ] ⲛ̣̅[ⲧⲟⲟⲩ ⲉⲧⲕ]ⲁⲕⲁϩⲏⲩ ⲁⲛ ⲙⲛ̅ ⲥⲁⲣCʼ [ϩⲓ ⲥⲛⲟϥ ⲛⲁ]ⲣ̣̅ⲕⲗⲏⲣⲟⲛⲟⲙⲉⲓ ⲛ̅ⲧⲙⲛ̅ⲧⲉ[ⲣⲟ ⲙ̅ⲡⲛⲟ]ⲩ̣ⲧⲉ · ⲛⲓⲙʼ ⲧⲉ ⲧⲁⲉⲓʼ ⲉⲧⲛⲁⲕⲗⲏⲣⲟⲛⲟⲙⲉⲓ ⲁⲛʼ · ⲧⲁⲉⲓ ⲉⲧϩⲓⲱⲱⲛ · ⲛⲓⲙ ⲇⲉ ⲧⲉ̣ ⲧⲁⲉⲓ ϩⲱⲱⲥ ⲉⲧⲛⲁⲕⲗⲏⲣⲟⲛⲟⲙⲉⲓ · ⲧⲁ <ⲓⲥ> ⲧⲉ ⲙⲛ̅ ⲡⲉϥʼⲥⲛⲟϥʼ · ⲇⲓⲁ ⲧⲟⲩⲧⲟ ⲡⲉϫⲁϥ ϫⲉ ⲡⲉⲧⲁⲟⲩⲱⲙ ⲁⲛ ⲛ̅ⲧⲁⲥⲁⲣC ⲁⲩⲱ ⲛ̅ϥⲥⲱ ⲙ̅ⲡⲁⲥⲛⲟϥʼ ⲙⲛ̅ⲧⲁϥ ⲱⲛϩ ϩⲣⲁⲓ̈ ⲛ̅ϩⲏⲧϥ̅ · ⲁϣ ⲧⲉʼ · ⲧⲉϥʼⲥⲁⲣC ⲡⲉ ⲡⲗⲟⲅⲟⲥ · ⲁⲩⲱ ⲡⲉϥʼⲥⲛⲟϥʼ ⲡⲉ ⲡ<ⲡⲛⲁ> ⲉⲧⲟⲩⲁⲁⲃ · ⲡⲉⲛⲧⲁϩϫⲓ ⲛⲁⲉⲓ ⲟⲩⲛⲧⲉϥʼ ⲧⲣⲟⲫⲏ · ⲁⲩⲱ ⲟⲩⲛ̅ⲧⲁϥʼ ⲥⲱ ϩⲓ ⲃ̅ⲥⲱʼ ⲁⲛⲟⲕʼ ϯϭⲛ̅ ⲁⲣⲓⲕⲉ ⲁⲛⲕⲟⲟⲩⲉ ⲉⲧϫⲱ ⲙ̅ⲙⲟⲥ ϫⲉ ⲥⲛⲁⲧⲱⲟⲩⲛ ⲁⲛ · ⲉⲓⲧⲉ ⲛ̅ⲧⲟⲟⲩ ⲙ̅ⲡⲉⲥⲛⲁⲩ ⲥⲉϣⲟⲟⲡʼ ϩⲛ̅ ⲟⲩϣⲧⲁʼ · ⲕϫⲱ ⲙ̅ⲙⲟⲥ ϫⲉ ⲧⲥⲁⲣCʼ ⲛⲁⲧⲱⲟⲩⲛ ⲁⲛ · ⲁⲗⲗⲁ ϫⲟⲟⲥ ⲉⲣⲟⲉⲓ ϫⲉ ⲁϣ ⲡⲉⲧⲛⲁⲧⲱⲟⲩⲛ ϣⲓⲛⲁ ⲉⲛⲁⲧⲁⲉⲓⲟⲕʼ · ⲕϫⲱ ⲙ̅ⲙⲟⲥ ϫⲉ ⲡⲡ<ⲛⲁ> ϩⲛ̅ ⲧⲥⲁⲣC ⲁⲩⲱ ⲡⲉⲉⲓⲕⲉⲟⲩⲟⲉⲓⲛ ⲡⲉ ϩⲛ̅ ⲧⲥⲁⲣC · ⲟⲩⲗⲟⲅⲟⲥ ⲡⲉ ⲡⲉⲉⲓⲕⲉ ⲉϥϩⲛ̅ ⲧⲥⲁⲣC · ϫⲉ % ⲡⲉⲧⲕⲛⲁϫⲟⲟⲥ ⲉⲕϫⲉ ⲗⲁⲁⲩ ⲁⲛ ⲙ̅ⲡⲃⲟⲗ ⲛ̅ⲧⲥⲁⲣC ϩⲁⲡⲥ̅ ⲡⲉ ⲉⲧⲱⲟⲩⲛ ϩⲛ̅ ⲧⲉⲉⲓⲥⲁⲣCʼ ⲉϩⲱⲃ ⲛⲓⲙʼ ϣⲟⲟⲡʼ ⲛ̅ϩⲏⲧⲥ̅ · ϩⲙ̅ ⲡⲉⲉⲓⲕⲟⲥⲙⲟⲥ ⲛⲉⲧϯ ϩⲓⲱⲟⲩ ⲛ̅ⲛ̅ϩⲃⲥⲱ ⲥⲉⲥⲟⲧⲡʼ ⲁⲛⲛ̅<ϩⲃ>ⲥⲱ · ϩⲛ̅ ⲧⲙⲛ̅ⲧⲉⲣⲟ ⲛⲙ̅ⲡⲏⲩⲉ <ⲛϩ>ⲃ̅ⲥⲱ ⲥⲉⲥⲟⲧⲡʼ ⲁⲛⲉⲛⲧⲁⲩⲧⲁⲁⲩ ϩⲓⲱⲟⲩ

**Greek.** εἰσί τινες φοβούμενοι μήποτε ἀναστῶσι γυμνοί. διὰ τοῦτο θέλουσιν ἀναστῆναι ἐν τῇ σαρκί, καὶ οὐκ οἴδασιν ὅτι οἱ φοροῦντες τὴν σάρκα, [αὐτοί] εἰσιν οἱ γυμνοί. οἳ δὲ ⟦ἑτοιμάζουσιν⟧ ἑαυτοὺς ἐκδύσασθαι, [αὐτοὶ] οὐκ εἰσὶ γυμνοί. σὰρξ [καὶ αἷμα] βασιλείαν [θεοῦ] οὐ κληρονομήσει. τίς ἐστιν αὕτη ἣ οὐ κληρονομήσει; ἡ ἐφ’ ἡμῖν. τίς δὲ καὶ αὕτη ἣ κληρονομήσει; ἡ τοῦ Ἰησοῦ, καὶ τὸ αἷμα αὐτοῦ. διὰ τοῦτο εἶπεν· ὁ μὴ φαγὼν τὴν σάρκα μου καὶ πιὼν τὸ αἷμά μου οὐκ ἔχει ζωὴν ἐν ἑαυτῷ. τί ἐστιν; ἡ σὰρξ αὐτοῦ ὁ λόγος ἐστίν, καὶ τὸ αἷμα αὐτοῦ τὸ πνεῦμα τὸ ἅγιον. ὁ λαβὼν ταῦτα ἔχει τροφήν, καὶ ἔχει πόμα καὶ ἱμάτιον. ἐγὼ μέμφομαι τοῖς ἄλλοις τοῖς λέγουσιν ὅτι οὐκ ἀναστήσεται· εἶτα ἀμφότεροι ἐν ὑστερήματί εἰσιν. σὺ λέγεις ὅτι ἡ σὰρξ οὐκ ἀναστήσεται· ἀλλ’ εἰπέ μοι τί ἀναστήσεται, ἵνα σε τιμήσωμεν. σὺ λέγεις· τὸ πνεῦμα ἐν τῇ σαρκί, καὶ τοῦτο τὸ φῶς ἐν τῇ σαρκί ἐστιν. λόγος ἐστὶ καὶ τοῦτο, ἐν τῇ σαρκὶ ὄν· ὅ τι γὰρ ἂν εἴπῃς, οὐδὲν λέγεις ἔξω τῆς σαρκός. ἀνάγκη ἀναστῆναι ἐν ταύτῃ τῇ σαρκί, ἐπεὶ πάντα ἐν αὐτῇ ἐστιν. ἐν τούτῳ τῷ κόσμῳ οἱ ἐνδυόμενοι τὰ ἱμάτια κρείσσονές εἰσι τῶν ἱματίων· ἐν τῇ βασιλείᾳ τῶν οὐρανῶν τὰ ἱμάτια κρείσσονά εἰσι τῶν ἐνδυσαμένων αὐτά.

**English.** There are some who fear that they may rise naked. For this reason they want to rise in the flesh, and they do not know that those who wear the flesh [are] the naked. Those who ⟦prepare⟧ themselves to strip off [are] not naked. Flesh [and blood] will not inherit the kingdom [of God]. Which is this that will not inherit? The one that is on us. And which is this that will inherit? That of Jesus, and his blood. For this reason he said: "Whoever does not eat my flesh and drink my blood has no life within." What is it? His flesh is the word, and his blood is the Holy Spirit. Whoever has received these has food, and has drink and clothing. I find fault with the others, who say that it will not rise. Then both are in want. You say the flesh will not rise; but tell me what will rise, so that we may honour you. You say: the spirit in the flesh, and this light too is in the flesh. This too is a word, being in the flesh; for whatever you say, you say nothing outside the flesh. It is necessary to rise in this flesh, since everything is in it. In this world, those who put on garments are better than the garments. In the kingdom of the heavens, the garments are better than those who have put them on.

- ⟦ἑτοιμάζουσιν⟧, F3: ⲉⲧⲉ[…] ⲙ̄ⲙⲟⲟⲩ ⲉ- wants a verb taking the reflexive and an infinitive, read as ⲥⲃ̄ⲧⲱⲧ, "prepare". The bride has made herself ready (ἡτοίμασεν ἑαυτήν) and is given fine linen to wear (Rev 19:7–8).
- ⲕⲁⲕⲁϩⲏⲩ is γυμνός and ⲕⲁⲕ ⲉϩⲏⲩ is ἐκδύομαι: the naked of Laodicea (Rev 3:17–18) and of 16:15, in relation.
- ϩⲃ̄ⲥⲱ is ἱμάτιον throughout, the word for the garments of Sardis and Laodicea (Rev 3:4–5, 18), by rule R.
- Flesh and blood: 1 Cor 15:50 is a check. The Coptic's future ⲛⲁ- governs over the parallel's οὐ δύναται (rule 6). John 6:53 is a check.
- ϭⲛ̄ ⲁⲣⲓⲕⲉ "find fault" is μέμφομαι; ϣⲧⲁ "want" is ὑστέρημα; ϩⲁⲡⲥ̄ is ἀνάγκη; ⲥⲟⲧⲡ "chosen, better" is κρείσσων.

### 18 · ll. 210–216

**Coptic.** ϩⲓⲧⲛ̅ ⲟⲩⲙⲟⲟⲩ ⲙⲛ̅ ⲟⲩⲕⲱϩⲧʼ ⲉⲩⲧⲟⲩⲃⲟ ⲙ̅ⲡⲙⲁ ⲧⲏⲣϥʼ ⲛⲉⲧⲟⲩⲟⲛϩ ϩⲓⲧⲛ̅ ⲛⲉⲧⲟⲩⲟⲛϩ ⲉⲃⲟⲗ ⲛⲉⲑⲏⲡʼ ϩⲓⲧⲛ̅ ⲛⲉⲑⲏⲡʼ · ⲟⲩⲛ ϩⲟⲉⲓⲛⲉ ⲉⲩϩⲏⲡʼ ϩⲓⲧⲛ̅ ⲛⲉⲧⲟⲩⲟⲛϩ ⲉⲃⲟⲗ ⲟⲩⲙ̅ⲙⲟⲟⲩ ϩⲛ̅ ⲟⲩⲙⲟⲟⲩ · ⲟⲩⲛ̅ ⲕⲱϩⲧʼ ϩⲛ̅ⲛⲟⲩⲭⲣⲓⲥⲙⲁ

**Greek.** διὰ ὕδατος καὶ πυρὸς καθαρίζεται ὁ τόπος ὅλος, τὰ φανερὰ διὰ τῶν φανερῶν, τὰ κρυπτὰ διὰ τῶν κρυπτῶν. εἰσί τινα κρυπτὰ διὰ τῶν φανερῶν. ἔστιν ὕδωρ ἐν ὕδατι, ἔστι πῦρ ἐν χρίσματι.

**English.** Through water and fire the whole place is made clean: the manifest by the manifest, the hidden by the hidden. There are some things hidden through the manifest. There is water in water; there is fire in an anointing.

- ⲧⲟⲩⲃⲟ is καθαρίζω; ⲭⲣⲓⲥⲙⲁ is the Coptic's own Greek word.

### 19 · ll. 216–233

**Coptic.** ⲁⲓⲥ̅ ϥⲓⲧⲟⲩ ⲛ̅ϫⲓⲟⲩⲉ ⲧⲏⲣⲟⲩ · ⲙ̅ⲡⲉϥʼⲟ̣ⲩⲱⲛ̣[ϩ] ⲅⲁⲣ ⲉⲃⲟⲗʼ ⲛ̅ⲑⲉ ⲉⲛⲉϥϣⲟⲟⲡʼ [ⲛ̅ϩ]ⲏ̣[ⲧⲥ · ⲁ]ⲗⲗⲁ ⲛ̅ⲧʼⲁϥⲟⲩⲱⲛϩ ⲉⲃⲟⲗ ⲛ̅ⲑⲉ ⲉⲧ[ⲟⲩⲛⲁϣ]ϭ̣ⲙ̅ ϭⲟⲙʼ ⲛ̅ⲛⲁⲩ ⲉⲣⲟϥʼ ⲛ̅ϩⲏⲧⲥ̅ · ⲛ[ⲁⲉⲓ ⲇⲉ ⲧⲏ]ⲣ̣ⲟⲩ ⲁϥⲟⲩⲱⲛϩ ⲉⲃⲟⲗ ⲛⲁⲩ · ⲁϥ̣[ⲟⲩⲱⲛϩ] ⲉ̣ⲃ̣ⲟⲗ ⲛ̅[ⲛ̅]ⲛⲟϭ ϩⲱⲥ ⲛⲟϭ · ⲁϥⲟⲩⲱ̣[ⲛϩ ⲉⲃⲟⲗ ⲛ̅]ⲛ̅ⲕⲟⲩⲉⲓ ϩⲱⲥ ⲕⲟⲩⲉⲓ · ⲁϥⲟ̣[ⲩⲱⲛϩ ⲉⲃⲟⲗ] [ⲛ̅ⲛ̅]ⲁⲅⲅⲉⲗ̣ⲟⲥ̣ ϩⲱⲥ ⲁⲅⲅⲉⲗⲟⲥ ⲁⲩⲱ ⲛ̅ⲣ̅ⲣⲱⲙⲉ ϩⲱⲥ ⲣⲱⲙⲉ · ⲉⲧⲃⲉ ⲡⲁⲉⲓ ⲁⲡⲉϥʼⲗⲟⲅⲟⲥ ⲁϥϩⲟⲡϥʼ ⲉⲟⲩⲟⲛ ⲛⲓⲙʼ · ϩⲟⲉⲓⲛⲉ ⲙⲉⲛʼ ⲁⲩⲛⲁⲩ ⲉⲣⲟϥʼ ⲉⲩⲙⲉⲉⲩⲉ ϫⲉ ⲛⲁⲩⲛⲁⲩ ⲉⲣⲟⲟⲩ ⲙ̅ⲙⲓⲛ ⲙ̅ⲙⲟⲟⲩʼ · ⲁⲗⲗⲁ ⲛ̅ⲧⲁⲣⲉϥʼⲟⲩⲱⲛϩʼ ⲉⲃⲟⲗʼ ⲛ̅ⲛⲉϥʼⲙⲁⲑⲏⲧⲏⲥ ϩⲛ̅ⲛⲟⲩⲉⲟⲟⲩ ϩⲓϫⲙ̅ ⲡⲧⲟⲟⲩ ⲛⲉϥⲟ ⲁⲛ ⲛ̅ⲕⲟⲩⲉⲓ · ⲁϥʼϣⲱⲡⲉ ⲛ̅ⲛⲟϭ ⲁⲗⲗⲁ ⲛ̅ⲧⲁϥⲣ̅ ⲙ̅ⲙⲁⲑⲏⲧⲏⲥ ⲛ̅ⲛⲟϭ ϫⲉⲕⲁⲁⲥ ⲉⲩⲛⲁϣϭⲙ̅ ϭⲟⲙ ⲛ̅ⲛⲁⲩ ⲉⲣⲟϥʼ ⲉϥⲟ ⲛ̅ⲛⲟϭ

**Greek.** Ἰησοῦς ἔκλεψεν αὐτοὺς πάντας. οὐ γὰρ ἐφανερώθη ὡς ἦν, ἀλλ’ ἐφανερώθη ὡς [ἐδύναντο] ἰδεῖν αὐτόν. [τούτοις δὲ πᾶσιν] ἐφανερώθη· ἐφανερώθη τοῖς μεγάλοις ὡς μέγας, ἐφανερώθη τοῖς μικροῖς ὡς μικρός, ἐφανερώθη τοῖς ἀγγέλοις ὡς ἄγγελος, καὶ τοῖς ἀνθρώποις ὡς ἄνθρωπος. διὰ τοῦτο ὁ λόγος αὐτοῦ ἔκρυψεν ἑαυτὸν ἀπὸ πάντων. τινὲς μὲν εἶδον αὐτόν, νομίζοντες ὅτι ἑαυτοὺς ἑώρων. ἀλλ’ ὅτε ἐφανερώθη τοῖς μαθηταῖς αὐτοῦ ἐν δόξῃ ἐπὶ τοῦ ὄρους, οὐκ ἦν μικρός· ἐγένετο μέγας, ἀλλ’ ἐποίησε τοὺς μαθητὰς μεγάλους, ἵνα δυνηθῶσιν ἰδεῖν αὐτὸν μέγαν ὄντα.

**English.** Jesus stole them all. For he did not appear as he was, but he appeared as [they were able] to see him. [To all these] he appeared: he appeared to the great as great, he appeared to the small as small, he appeared to the angels as an angel, and to humans as a human. For this reason his word hid itself from everyone. Some saw him, thinking they were seeing themselves. But when he appeared to his disciples in glory on the mountain, he was not small. He became great; but he made the disciples great, so that they might be able to see him being great.

- ϥⲓⲧⲟⲩ ⲛ̄ϫⲓⲟⲩⲉ, "took them by theft": ἔκλεψεν, with ϫⲓⲟⲩⲉ κλέπτω as at unit 13. Relation: ἥξω ὡς κλέπτης (Rev 3:3, Sardis; 16:15).
- In glory on the mountain: the eastern letter that tells it is Peter's, ἐπόπται … τῆς ἐκείνου μεγαλειότητος … ἐν τῷ ὄρει τῷ ἁγίῳ (2 Pet 1:16–18), a check and a relation on the eastern front.
- ϭⲙ̄ ϭⲟⲙ is δύναμαι; ⲉⲟⲟⲩ is δόξα; ⲙⲉⲉⲩⲉ is νομίζω throughout (unit 11).

### 20 · ll. 233–240

**Coptic.** ⲡⲉϫⲁϥʼ ⲙ̅ⲫⲟⲟⲩ ⲉⲧⲙ̅ⲙⲁⲩ ϩⲛ̅ ⲧⲉⲩⲭⲁⲣⲓⲥⲧⲉⲓⲁ ϫⲉ ⲡⲉⲛⲧⲁϩϩⲱ<ⲧⲣ> ⲙ̅ⲡⲧⲉⲗⲉⲓⲟⲥ % ⲡⲟⲩⲟⲉⲓⲛʼ ⲉⲡⲡ<ⲛⲁ> ⲉⲧⲟⲩⲁⲁⲃʼ ϩⲟⲧⲣ̅ ⲛ̅ⲁⲅʼⲅⲉⲗⲟⲥ ⲉⲣⲟⲛʼ ϩⲱⲱⲛ ⲁ ⲛϩⲓⲕⲱⲛ · ⲙ̅ⲡⲣ̅ⲕⲁⲧⲁⲫⲣⲟⲛⲉⲓʼ ⲙ̅ⲡϩⲓⲉⲓⲃ%82 · ⲁϫⲛ̅ⲧϥʼ ⲅⲁⲣʼ ⲙⲛ̅ ϣϭⲟⲙʼ ⲉⲛⲁⲩ ⲉⲡ[2ⲣ̅]2ⲣⲟʼ · ⲙⲛ̅ ⲗⲁⲁⲩ ⲛⲁϣϯ ⲡⲉϥʼⲟⲩⲟⲉⲓ ⲉϩⲟⲩⲛʼ ⲉⲡⲣ̅ⲣⲟ ⲉϥʼⲕⲏⲕⲁϩⲏⲩʼ

**Greek.** εἶπεν ἐν ἐκείνῃ τῇ ἡμέρᾳ ἐν τῇ εὐχαριστίᾳ· ὁ συζεύξας τὸ φῶς τὸ τέλειον τῷ πνεύματι τῷ ἁγίῳ, σύζευξον καὶ τοὺς ἀγγέλους ἡμῖν, ταῖς εἰκόσιν. μὴ καταφρονήσῃς τοῦ ἀρνίου· χωρὶς γὰρ αὐτοῦ οὐ δυνατὸν ἰδεῖν τὸν βασιλέα. οὐδεὶς δυνήσεται εἰσελθεῖν πρὸς τὸν βασιλέα γυμνὸς ὤν.

**English.** He said on that day, in the thanksgiving: "You who have yoked the perfect light to the Holy Spirit, yoke the angels to us also, to us the images." Do not despise the Lamb: without it no one can see the king. No one will be able to go in to the king naked.

- ϩⲱⲧⲣ̄ "join" is συζεύγνυμι, and ϩⲱⲧⲣⲉ "consort" (unit 22) is σύζυγος. Philip's joining is a joining in pairs: angel and image.
- ϩⲓⲉⲓⲃ is ἀρνίον, Revelation's Lamb, by rule R. Without the Lamb no one sees the king: the throne of God and of the Lamb (Rev 22:1–4), where they see his face.
- ⲉⲩⲭⲁⲣⲓⲥⲧⲉⲓⲁ, ϩⲓⲕⲱⲛ, ⲕⲁⲧⲁⲫⲣⲟⲛⲉⲓ are the Coptic's own Greek words. The seat's sign after ϩⲓⲉⲓⲃ (%82) is passed through.

### 21 · ll. 240–263

**Coptic.** ⲡⲣⲙ̅ⲙ̅ⲡⲉ ⲛⲁϣⲉ ⲛⲉϥʼϣⲏⲣⲉ ⲛ̅ϩⲟⲩⲟʼ ⲁⲡⲣⲙ̅ⲛ̅ⲕⲁϩ · ⲉϣϫⲉ ⲛ̅ϣⲏⲣⲉ ⲛ̅ⲁⲇⲁⲙʼ ⲛⲁϣⲱⲟⲩ ⲕⲁⲓⲧⲟⲓⲅⲉ ϣⲁⲩⲙⲟⲩ ⲡⲟⲥⲱ ⲙⲁⲗⲗⲟⲛ ⲛ̅ϣⲏⲣⲉ ⲙ̅ⲡⲧⲉⲗⲉⲓⲟⲥ ⲣ̅ⲣⲱⲙⲉ ⲛⲁⲉⲓ ⲉⲙⲁⲩⲙⲟⲩ ⲁⲗⲗⲁ ⲥⲉϫⲡⲟ ⲙ̅ⲙⲟⲟⲩʼ ⲟⲩⲟⲉⲓϣ ⲛⲓⲙʼ · ⲡⲉⲓⲱⲧʼ ⲧⲁⲙⲉⲓⲟ ϣⲏⲣⲉ · ⲁⲩⲱ ⲡϣⲏⲣⲉʼ ⲙⲛ̅ ϭⲟⲙ ⲙ̅ⲙⲟϥʼ ⲛ̅ϥⲧⲁⲙⲓⲉ ϣⲏⲣⲉ · ⲡⲉⲛʼⲧⲁⲩϫⲡⲟϥ ⲅⲁⲣʼ ⲙⲛ̅ ϭⲟⲙʼ ⲙ̅ⲙⲟϥʼ ⲛ̅ϥϫⲡⲟ · ⲁⲗⲗⲁ ⲉⲡϣⲏⲣⲉ ϫⲡⲟʼ ⲛⲁϥʼ ⲛ̅ϩⲛ̅ⲥⲛⲏⲩ ⲛ̅ϩⲛ̅ϣⲏⲣⲉ ⲁⲛ · ⲛⲉⲧⲟⲩϫⲡⲟ ⲙ̅ⲙⲟⲟⲩ ⲧⲏⲣⲟⲩ ϩⲙ̅ ⲡⲕⲟⲥⲙⲟⲥ ⲉⲩϫⲡⲟ ⲙ̅ⲙⲟⲟ̣[ⲩ] ⲉⲃⲟⲗ̣ ϩⲛ̅ ⲧⲫⲩⲥⲓⲥ · ⲁⲩⲱ ⲛ̅ⲕⲟⲟⲩⲉ ϩⲙ̣̅ [ⲡⲁⲉ]ⲓ̣ [ⲉⲧ]ⲟ̣ⲩϫⲡⲟ ⲙ̅ⲙⲟⲟⲩ ⲉⲃⲟⲗʼ ⲛ̅ϩⲏⲧϥ̣ [ⲉⲩⲥⲟⲉⲓ]ϣʼ ⲉⲃⲟⲗʼ ⲙ̅ⲙⲁⲩ ⲉⲡⲣⲱⲙⲉ ϫ̣[ⲓ ⲙ̅ⲡⲥⲟ]ⲉⲓϣ ⲉⲃⲟⲗ ϩⲙ̅ ⲡⲣ̅[ⲣ]ⲏⲧʼ ⲉϩ̣ⲟ̣[ⲩⲛ ⲉⲡⲧⲟ]ⲡⲟⲥ ⲙ̅ⲡⲥⲁ ⲛⲧⲡⲉ [........] ⲙ̣̅ⲙⲟϥʼ ⲉⲃⲟⲗ ϩⲛ ⲧʼⲧⲁⲡⲣⲟ [ⲁⲩⲱ ⲉⲛⲉ] ⲁ̣ⲡⲗⲟⲅⲟⲥ ⲉⲓ ⲉⲃⲟⲗ ⲙ̅ⲙⲁⲩ ⲛⲉϥⲛⲁⲥⲟⲉⲓϣ ⲉⲃⲟⲗ ϩⲛ̣̅ ⲧⲧⲁⲡⲣⲟ · ⲁⲩ[ⲱ] ⲛⲉϥⲛⲁϣⲱⲡⲉ ⲛ̅ⲧⲉⲗⲉⲓⲟⲥ · ⲛ̅ⲧⲉⲗⲉⲓⲟⲥ ⲅⲁⲣ ϩⲓⲧⲛ̅ ⲟⲩⲡⲉⲓ ⲉⲩⲱ= ⲁⲩⲱ ⲉⲩϫⲡⲟ · ⲇⲓⲁ ⲧⲟⲩⲧⲟ ⲁⲛⲟⲛʼ ϩⲱⲱⲛ ⲧⲛ̅ϯ ⲡⲓ ⲉⲣⲛ̅ ⲛ̅ⲛ̅ⲛⲉⲣⲏⲩ ⲉⲛϫⲓ ⲙ̅ⲡⲱ= ⲉⲃⲟⲗ ϩⲛ̅ ⲧⲭⲁⲣⲓⲥ ⲉⲧϩⲛ̅ ⲛ̅ⲛ̅ⲛⲉⲣⲏⲩ

**Greek.** τοῦ ἐπουρανίου ἀνθρώπου πλείονές εἰσιν οἱ υἱοὶ ἢ τοῦ χοϊκοῦ. εἰ οἱ υἱοὶ τοῦ Ἀδὰμ πολλοί εἰσιν, καίτοιγε ἀποθνῄσκοντες, πόσῳ μᾶλλον οἱ υἱοὶ τοῦ τελείου ἀνθρώπου, οἳ οὐκ ἀποθνῄσκουσιν ἀλλὰ γεννῶνται πάντοτε. ὁ πατὴρ ποιεῖ υἱόν, καὶ ὁ υἱὸς οὐ δύναται ποιῆσαι υἱόν· ὁ γὰρ γεννηθεὶς οὐ δύναται γεννῆσαι, ἀλλ’ ὁ υἱὸς γεννᾷ ἑαυτῷ ἀδελφούς, οὐχ υἱούς. πάντες οἱ γεννώμενοι ἐν τῷ κόσμῳ ἐκ τῆς φύσεως γεννῶνται, καὶ οἱ ἄλλοι [ἐν τούτῳ ἐξ οὗ] γεννῶνται [βόσκονται] ἐκεῖθεν. ὁ ἄνθρωπος [λαμβάνει τὴν βοσκὴν] ἐκ τῆς ἐπαγγελίας [εἰς] τὸν τόπον τὸν ἄνω· ⟦ὁ λόγος βόσκει⟧ αὐτὸν ἐκ τοῦ στόματος. [καὶ εἰ] ὁ λόγος ἐξῆλθεν ἐκεῖθεν, ἐβόσκετο ἂν ἐκ τοῦ στόματος καὶ ἐγένετο ἂν τέλειος. οἱ γὰρ τέλειοι διὰ φιλήματος συλλαμβάνουσι καὶ γεννῶσιν. διὰ τοῦτο καὶ ἡμεῖς φίλημα δίδομεν ἀλλήλοις, λαμβάνοντες τὴν σύλληψιν ἐκ τῆς χάριτος τῆς ἐν ἀλλήλοις.

**English.** The heavenly human has many more sons than the earthly. If the sons of Adam are many, though they die, how much more the sons of the perfect human, who do not die but are begotten at all times. The Father makes a son, and the son cannot make a son; for the one who was begotten cannot beget, but the son begets brothers for himself, not sons. All who are begotten in the world are begotten of nature, and the others [are fed] from there, [in the one of whom] they are begotten. The human [receives food] from the promise, [into] the place above; ⟦the word feeds⟧ the human from the mouth. [And if] the word had come out from there, the human would be fed from the mouth and would be perfect. For the perfect conceive through a kiss, and beget. For this reason we too give one another a kiss, receiving conception from the grace that is in one another.

- ⲣⲙ̄ⲙ̄ⲡⲉ and ⲣⲙ̄ⲛ̄ⲕⲁϩ: ὁ ἐπουράνιος and ὁ χοϊκός (1 Cor 15:47–49), a check.
- The son begets brothers, not sons (γεννᾷ ἑαυτῷ ἀδελφούς): the warrant for the frame's τοῖς ἀδελφοῖς (frame §4.1).
- ⲥⲟⲉⲓϣ is βόσκω, as at unit 11; ⲣⲏⲧ "promise" is ἐπαγγελία. Relation: the conqueror's promise in each of the seven letters.
- ⟦ὁ λόγος βόσκει⟧, F1 and F3: the eight letters before ⲙ̄ⲙⲟϥ ⲉⲃⲟⲗ ϩⲛ̄ ⲧⲧⲁⲡⲣⲟ take the subject the next clause names, the word. The word from the mouth is food: the little book eaten, sweet as honey in the mouth (Rev 10:9–10); the sword from his mouth (1:16).
- ⲡⲓ "kiss" is φίλημα; ⲱ̄ "conceive" is συλλαμβάνω. The frame's closing greets with the kiss (frame §4.2).

### 22 · ll. 263–268

**Coptic.** ⲛⲉ ⲟⲩⲛ̅ ϣⲟⲙⲧⲉ ⲙⲟⲟϣⲉ ⲙⲛ̅ ⲡϫⲟⲉⲓⲥ ⲟⲩⲟⲉⲓϣ ⲛⲓⲙʼ ⲙⲁⲣⲓⲁ ⲧⲉϥⲙⲁⲁⲩ ⲁⲩⲱ ⲧⲉⲥⲥⲱⲛⲉ ⲁⲩⲱ ⲙⲁⲅⲇⲁⲗⲏⲛⲏ ⲧⲁⲉⲓ ⲉⲧⲟⲩⲙⲟⲩⲧⲉ ⲉⲣⲟⲥ ϫⲉ ⲧⲉϥⲕⲟⲓⲛⲱⲛⲟⲥ ⲙⲁⲣⲓⲁ ⲅⲁⲣʼ ⲧⲉ ⲧⲉϥⲥⲱⲛⲉ ⲁⲩⲱ ⲧⲉϥʼⲙⲁⲁⲩ ⲧⲉ ⲁⲩⲱ ⲧⲉϥϩⲱⲧⲣⲉ ⲧⲉ

**Greek.** τρεῖς ἦσαν αἱ περιπατοῦσαι μετὰ τοῦ κυρίου πάντοτε· Μαρία ἡ μήτηρ αὐτοῦ, καὶ ἡ ἀδελφὴ αὐτῆς, καὶ Μαγδαληνή, ἣν καλοῦσι κοινωνὸν αὐτοῦ. Μαρία γὰρ ἡ ἀδελφὴ αὐτοῦ καὶ ἡ μήτηρ αὐτοῦ καὶ ἡ σύζυγος αὐτοῦ ἐστιν.

**English.** There were three who walked with the Lord at all times: Mary his mother, and her sister, and Magdalene, the one called his companion. For Mary is his sister and his mother and his consort.

- ⲕⲟⲓⲛⲱⲛⲟⲥ is the Coptic's own Greek word; ϩⲱⲧⲣⲉ is σύζυγος (unit 20).
- ⲙⲟⲟϣⲉ ⲙⲛ̄ is περιπατέω μετά: περιπατήσουσιν μετ’ ἐμοῦ ἐν λευκοῖς (Rev 3:4, Sardis), in relation.

### 23 · ll. 268–275

**Coptic.** ⲡⲉⲓⲱⲧ ⲙⲛ̅ ⲡϣⲏⲣⲉ ⲛ̅ϩⲁⲡⲗⲟⲩⲛ ⲛⲉ ⲣ̅ⲣⲁⲛ · ⲡ<ⲡⲛⲁ> ⲉⲧⲟⲩⲁⲁⲃ ⲟⲩⲣⲁⲛʼ ⲡⲉ ⲛ̅ⲇⲓⲡⲗⲟⲩⲛ · ⲥⲉϣⲟⲟⲡ ⲅⲁⲣʼ ⲙ̅ⲙⲁ ⲛⲓⲙʼ · ⲥⲉⲙ̅ⲡⲥⲁ ⲛⲧⲡⲉ · ⲥⲉⲙ̅ⲡⲥⲁ ⲙⲡⲓⲧⲛ̅ · ⲥⲉϩⲛ̅ ⲡⲉⲑⲏⲡʼ · ⲥⲉϩⲛ̅ ⲛⲉⲧⲟⲩⲟⲛϩ ⲉⲃⲟⲗ · ⲡⲡ<ⲛⲁ> ⲉⲧⲟⲩⲁⲁⲃʼ ϥϩⲙ̅ ⲡⲟⲩⲱⲛϩ ⲉⲃⲟⲗʼ · ϥϩⲙ̅ ⲡⲥⲁ ⲙⲡⲓⲧⲛ̅ · ϥϩⲙ̅ ⲡⲉⲑⲏⲡʼ ϥϩⲙ̅ ⲡⲥⲁ ⲛⲧⲡⲉ

**Greek.** ὁ πατὴρ καὶ ὁ υἱὸς ἁπλᾶ εἰσιν ὀνόματα· τὸ πνεῦμα τὸ ἅγιον ὄνομά ἐστι διπλοῦν. πανταχοῦ γάρ εἰσιν· ἄνω εἰσίν, κάτω εἰσίν· ἐν τῷ κρυπτῷ εἰσιν, ἐν τοῖς φανεροῖς εἰσιν. τὸ πνεῦμα τὸ ἅγιον ἐν τῷ φανερῷ ἐστιν· κάτω ἐστίν. ἐν τῷ κρυπτῷ ἐστιν· ἄνω ἐστίν.

**English.** "Father" and "Son" are single names; "Holy Spirit" is a double name. For they are everywhere: they are above, they are below; they are in the hidden, they are in the manifest. The Holy Spirit is in the manifest: it is below. It is in the hidden: it is above.

- ϩⲁⲡⲗⲟⲩⲛ and ⲇⲓⲡⲗⲟⲩⲛ are the Coptic's own Greek words.

### 24 · ll. 275–284

**Coptic.** ⲥⲉϣⲙ̅ϣⲉ ⲛ̅ⲛⲉⲧⲟⲩⲁⲁⲃʼ ϩⲓⲧⲛ̅ ⲛ̅ⲇⲩⲛⲁⲙⲓⲥ ⲙ̅ⲡⲟⲛⲏⲣⲟⲛʼ ⲥⲉⲟ ⲅⲁⲣ ⲛ̅ⲃⲗ̅ⲗⲉ ϩⲓⲧⲙ̅ <ⲡⲛⲁ> ⲉⲧⲟⲩⲁⲁⲃʼ ϫⲉⲕⲁⲁⲥ ⲉⲩⲛⲁⲙⲉⲉⲩⲉ ϫⲉ ⲉⲩⲣ̅ϩⲩⲡⲏⲣⲉⲧⲉⲓ ⲛ̅ⲛⲟⲩⲣⲱⲙⲉ ϩⲟⲡⲟⲧⲉ ⲉⲩⲉⲓⲣⲉ ⲛ̅ⲛⲉⲧⲟⲩⲁⲁⲃʼ · ⲉⲧⲃⲉ ⲡⲁⲉⲓ ⲁⲩ[4ⲙ̅]4ⲙⲁⲑⲏⲧⲏⲥ ⲣ̅ⲁⲓⲧⲉⲓ ⲙ̅ⲡϫⲟⲉⲓⲥ ⲛ̅ⲛⲟⲩϩⲟⲟⲩ ⲉⲧⲃⲉ ⲟⲩϩⲱⲃ ⲛ̅ⲧⲉ ⲡⲕⲟⲥⲙⲟⲥ · ⲡⲉϫⲁϥ ⲛⲁϥʼ ϫⲉ ⲉⲣⲓⲁⲓⲧⲉⲓ ⲛ̅ⲧⲉⲕⲙⲁⲁⲩ · ⲁⲩⲱ ⲥⲛⲁϯ ⲛⲁⲕ ⲉⲃⲟⲗ ϩⲛ̅ ⲁⲗⲗⲟⲧⲣⲓⲟⲛ

**Greek.** λατρεύονται οἱ ἅγιοι ὑπὸ τῶν δυνάμεων τοῦ πονηροῦ· τυφλαὶ γάρ εἰσι διὰ τοῦ πνεύματος τοῦ ἁγίου, ἵνα νομίζωσιν ὅτι ὑπηρετοῦσιν ἀνθρώπῳ, ὁπότε ποιῶσι τοῖς ἁγίοις. διὰ τοῦτο μαθητής τις ᾔτησέ ποτε τὸν κύριον περὶ πράγματός τινος τοῦ κόσμου. εἶπεν αὐτῷ· αἴτησαι τὴν μητέρα σου, καὶ δώσει σοι ἐκ τοῦ ἀλλοτρίου.

**English.** The saints are served by the powers of the evil one, for the powers are blind through the Holy Spirit, so that they think they are serving a human whenever they work for the saints. For this reason a disciple once asked the Lord for a thing of the world. He said to him: "Ask your mother, and she will give you of what is another's."

- ϣⲙ̄ϣⲉ is λατρεύω, the service of the throne (Rev 7:15; 22:3), by rule R; ⲣ̄ϩⲩⲡⲏⲣⲉⲧⲉⲓ is the Coptic's own ὑπηρετέω, and the Greek keeps the two apart.
- Relation: Philadelphia's promise, ποιήσω αὐτοὺς ἵνα ἥξουσιν καὶ προσκυνήσουσιν ἐνώπιον τῶν ποδῶν σου (Rev 3:9). The adversary's people are made to serve the church.
- ⲉⲓⲣⲉ, the Coptic's verb of doing, also takes ποιέω; it is the one place the Greek merges two Coptic verbs (with ⲧⲁⲙⲓⲟ, unit 1).
- ⲃⲗ̄ⲗⲉ is τυφλός: τυφλός, Laodicea's word (Rev 3:17), in relation.

### 25 · ll. 284–293

**Coptic.** ⲡⲉϫⲉ ⲛⲁⲡⲟⲥⲧⲟⲗⲟⲥ ⲛ̅ⲛ̅ⲙⲙⲁⲑⲏⲧⲏⲥ ϫⲉ ⲧⲙ̅ⲡⲣⲟⲥⲫⲟⲣⲁ ⲧⲏⲣⲥ̅ ⲙⲁⲣⲉⲥϫⲡⲟ̣ [ⲛ]ⲁ̣ⲥ ⲛ̅ⲟⲩϩⲙⲟⲩʼ ⲛⲉⲩⲙⲟⲩⲧⲉ [ⲉⲧⲥⲟⲫⲓ]ⲁ ϫⲉ ϩⲙⲟⲩ · ⲁϫⲛ<ⲧⲥ> ⲙⲁⲣⲉ ⲡⲣⲟⲥⲫ[ⲟⲣⲁ ϣⲱ]ⲡⲉ ⲉϥϣⲏⲡʼ · ⲧⲥⲟⲫⲓⲁ ⲇⲉ ⲟⲩⲥⲧⲉⲓⲣ[ⲁ ⲧⲉ ⲁϫⲛ̅] ϣⲏⲣⲉ · ⲇⲓⲁ ⲧⲟⲩⲧⲟ ⲉⲩⲙⲟⲩⲧⲉ ⲉⲣⲟ[ⲥ ϫⲉ ⲡⲕⲉ]ⲥⲉⲡⲉⲓ ⲛ̅ϩⲙⲟⲩ ⲡⲙⲁ ⲉⲧⲟⲩⲛⲁϣ̣[....]ⲛ̣̅ϣ̣ ⲛ̅ⲧⲟⲩϩⲉ ⲡⲡ<ⲛⲁ> ⲉⲧⲟⲩⲁⲁⲃ̣ [......] [ⲁⲩ]ⲱ̣ ⲛⲁϣ[ⲉ] ⲛⲉⲥϣⲏ̣ⲣⲉ

**Greek.** εἶπον οἱ ἀπόστολοι τοῖς μαθηταῖς· πᾶσα ἡ προσφορὰ ἡμῶν κτησάσθω ἑαυτῇ ἅλα. ἐκάλουν [τὴν σοφίαν] ἅλα· χωρὶς αὐτῆς οὐ γίνεται προσφορὰ δεκτή. ἡ δὲ σοφία στεῖρά [ἐστιν, ἄτεκνος]. διὰ τοῦτο καλοῦσιν αὐτὴν τὸ λοιπὸν τοῦ ἁλός. ὅπου ⟦τρέφουσι⟧ κατὰ τὸν τρόπον αὐτῶν, τὸ πνεῦμα τὸ ἅγιον ⟦ἐκεῖ ἐστιν⟧, [καὶ] πολλὰ τὰ τέκνα αὐτῆς.

**English.** The apostles said to the disciples: "Let our whole offering acquire salt for itself." They called [Wisdom] salt: without it no offering becomes acceptable. But Wisdom is barren, [without] child. For this reason they call her the remnant of the salt. Where they ⟦nourish⟧ in their own way, the Holy Spirit ⟦is there⟧, [and] her children are many.

- ϫⲡⲟ ⲛⲁⲥ "acquire for itself": κτάομαι, as at unit 15. ϣⲏⲡ "acceptable" is δεκτός: πνευματικὰς θυσίας εὐπροσδέκτους (1 Pet 2:5), an eastern check. Salt on every offering (Lev 2:13 LXX; Mark 9:49) is a check.
- ⲥⲉⲡⲉ "remnant" is λοιπόν: τῶν λοιπῶν τοῦ σπέρματος αὐτῆς (Rev 12:17), the woman's other children, in relation.
- ⟦τρέφουσι⟧, F3: the trace ]ⲛ̄ϣ before ⲛ̄ⲧⲟⲩϩⲉ reads as the end of ⲥⲁⲛ̄ϣ, "nourish", with the gap filled. The woman has a place prepared by God, ἵνα ἐκεῖ τρέφωσιν αὐτήν (Rev 12:6, 14). ⲥⲁⲛⲟⲩϣ is τρέφω, the verb of the same passage.
- ⟦ἐκεῖ ἐστιν⟧, F3: the six letters after the Holy Spirit, filled as the place of Rev 12:6. The barren one whose children are many: Isa 54:1 LXX (Gal 4:27), a check.

### 26 · ll. 293–298

**Coptic.** ⲡⲉⲧⲉⲩⲛ̅ⲧⲁϥϥʼ ⲛ̅ϭⲓ ⲡⲉⲓⲱⲧʼ ⲛⲁ ⲡϣⲏⲣⲉ ⲛⲉ · ⲁⲩⲱ ⲛ̅ⲧⲟϥ ϩⲱⲱϥʼ ⲡϣⲏⲣⲉ ⲉⲛ ϩⲟⲥⲟⲛ ϥⲟ ⲛ̅ⲕⲟⲩⲉⲓʼ ⲙⲁⲩⲡⲓⲥⲧⲉⲩⲉ ⲛⲁϥʼ ⲁⲛⲉⲧⲉ ⲛⲟⲩϥʼ · ϩⲟⲧⲁⲛ ⲉϥ ϣⲁϣⲱⲡⲉ ⲣ̅ⲣⲱⲙⲉ ϣⲁⲣⲉ ⲡⲉϥⲉⲓⲱⲧʼ ϯ ⲛⲁϥ ⲛⲉⲧⲉⲩⲛ̅ⲧⲁⲃⲥⲉ ⲧⲏⲣⲟⲩ

**Greek.** ἃ ἔχει ὁ πατὴρ τοῦ υἱοῦ ἐστιν· καὶ αὐτὸς ὁ υἱός, ὅσον μικρός ἐστιν, οὐ πιστεύουσιν αὐτῷ τὰ ἴδια. ὅταν δὲ γένηται ἄνθρωπος, ὁ πατὴρ αὐτοῦ δίδωσιν αὐτῷ πάντα ὅσα ἔχει.

**English.** What the Father has belongs to the son; and the son himself, so long as he is small, is not entrusted with what is his. But when he is grown, his father gives him all that he has.

- ⲣ̄ⲣⲱⲙⲉ is ἄνθρωπος throughout, here "grown".
- The heir who is a child is no different from a slave (Gal 4:1–2), a check; the slave and the son of unit 2.
