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

The Coptic is printed from the seat's Unicode layer with the lines run together. Word breaks at line ends are joined. The escape before the supralinear stroke is dropped. The seat's / after a consonant is printed ʼ, its + is printed as the trema, and a double space in the seat is printed ·. The seat file itself is unchanged. The seat's own marks are kept: [4 … ]4 sets letters apart as superfluous, as at ⲁⲩ[4ⲙ̄]4ⲙⲁⲑⲏⲧⲏⲥ (24), and the Greek omits them; [2 … ]2 and [3 … ]3 mark letters the scribe corrected or added, and the Greek reads them by sense, at the unit.

## 3. The rules

1. **Composed text is read off the Coptic.** Content words are given by their sense in the unit. The Coptic's own Greek words are printed as the Greek words they are. Particles, prepositions and syntax are set by Greek grammar (Greek Thomas, rule 3).
2. **One Coptic word, one Greek word,** held throughout. Each exception is stated at its unit: ϫⲡⲟ is γεννάω, "beget", and κτάομαι, "acquire", with the reflexive dative (ϫⲡⲟ ⲛⲁ⸗) or with goods for its object (21, 52, 92); ⲥϩⲓⲙⲉ is θῆλυς of a form and γυνή of a woman (46); ⲧⲁⲙⲓⲟ and ⲉⲓⲣⲉ both take ποιέω (1, 24); ϩⲱⲃ, the most general noun, is rendered by sense (16); ⲙⲟⲟⲛⲉ is ποιμαίνω where it is transitive, "shepherd", and νέμομαι where it is intransitive, "graze" (10, 29).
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
