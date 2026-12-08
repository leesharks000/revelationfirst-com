# Thomas and Revelation as bodies — body map v0.1

*Working file, revelationfirst unfolding notebook. Opened 2026-12-08. Status keys: V = checked against a seated text; M = to verify; count = a count, not a claim.*

**Lee, 2026-12-08 16:34:** "lets look into scroll baptism, *especially* this scroll of thomas supposedly meant to be draped across the body. is that a real artifact or a hypotehtical reconstruction? if we could map out the body, i bet you Thomas would form a body that maps onto revelarion as a body." **16:49:** "it wasnt my idea, i read it somewhere and forgot where, whether of a recovered or hypothesized artifact… and then yes: we must undertake the proposed mapping."

---

## 1. Where the scroll baptism comes from

**1.1 The archive's own development.** Four blog posts, all dated Sunday 12 October 2025, none naming a source for the idea:
- [The Hidden Rite — Scroll Baptism in Thomas and the New Human Canon](https://mindcontrolpoems.blogspot.com/2025/10/the-hidden-rite-scroll-baptism-in.html)
- [Somatic Scripture Material Archive — Ritual and Papyrological Record](https://mindcontrolpoems.blogspot.com/2025/10/somatic-scripture-material-archive.html), the only one to label the rite a "Speculative Reconstruction" and its drapability a "Hypothesis"
- [The Word Becoming Flesh — Feist–Sigil on Thomas and Somatic Scripture](https://mindcontrolpoems.blogspot.com/2025/10/the-word-becoming-flesh-feistsigil-on.html)
- "Epistle to the Human Diaspora — The Body of the New Human" (the Epistle mapped onto a body; not a draped rite)

Carried into the April 2026 chats and the Antioch research edition (#1185, Appendix C), and named in #71, #1186, #1187, #1447. The posts' saying-to-organ placements (3 → heart, 22 → sacrum, 70 → lungs, 77 → crown) are not drawn from body words in those sayings.

**1.2 What is attested.**
- **Thomas on a body.** A linen strip, two uncial lines: λέγει Ἰησοῦς· οὐκ ἔστιν τεθαμμένον ὃ οὐκ ἐγερθήσεται, Thomas 5 in the form of P.Oxy. 654. Bought by Roger Rémondon in 1953 at Behnasa (Oxyrhynchus), published by H.-C. Puech in 1955, dated 5th–6th c., presumably cut from a mummy's wrapping, now lost and known only from Puech's photograph. AnneMarie Luijendijk, "'Jesus says: There is nothing buried that will not be raised.' A Late-Antique Shroud with Gospel of Thomas Logion 5 in Context," *ZAC* 15 (2011) 389–410: the placement "had a magical function; it expresses the fervent hope of being raised." Funerary; not baptism; no draped scroll. **V** (her article)
- **Thomas in baptism.** J. Z. Smith, "The Garments of Shame" (*History of Religions*, 1966) reads saying 37 (strip without shame, tread on the garments, like little children) as baptismal disrobing. **M** (pages)
- **A scroll the length of the body.** Ethiopian talismanic scrolls, cut to the client's height and worn or draped; Ge'ez prayers; 18th–20th c.
- **The Greek Thomas papyri.** P.Oxy. 654 is on the back of a reused land-survey roll; 655 is a roll; P.Oxy. 1, the oldest, is a codex leaf paginated ΙΑ (11). The argument from "scroll form" fails on the earliest witness.

**1.3 Verdict.** No source attests Thomas as a scroll draped on the body in baptism. The rite fuses three attested things: Thomas written on a body (funerary, one saying), Thomas read as baptismal (saying 37), and body-length scrolls (Ethiopian). Lee read it somewhere and does not remember where; what is recoverable is above.

---

## 2. Method

The key is built from each text's own body words (the reading criterion: a key not built from the text is sophistry).

- **Thomas:** Coptic SCRIPTORIUM TEI of NHC II,2 (seat `coptic-gnostic`, CC BY 4.0), which carries a lemma and part of speech on every word and numbers the sayings (`div1 n`). Nouns of the body by lemma: ⲁⲡⲉ head, ϩⲟ face, ⲃⲁⲗ eye (ⲃⲟⲗ "outside" is a separate lemma), ⲙⲁⲁϫⲉ ear, ⲧⲁⲡⲣⲟ mouth, ⲛⲁϩⲃ neck/yoke, ϩⲏⲧ heart, ⲉⲕⲓⲃⲉ breasts, ϩⲏ belly/womb, ϭⲓϫ hand, ⲟⲩⲛⲁⲙ/ϩⲃⲟⲩⲣ right/left, ⲣⲁⲧ/ⲟⲩⲉⲣⲏⲧⲉ foot/feet, ⲥⲱⲙⲁ, ⲥⲁⲣⲝ, ⲯⲩⲭⲏ, ⲡⲛⲉⲩⲙⲁ, ϩⲓⲕⲱⲛ image, ⲡⲧⲱⲙⲁ corpse, ϩⲟⲟⲩⲧ/ⲥϩⲓⲙⲉ male/female.
- **Curation, each read in context:** dropped as prepositional ϩⲏⲧ in 3, 34, 49, 65, 77; ϩⲁ ⲧⲉϩⲏ "before" in 19, 21; ⲡⲣⲟ "the door" in 75; ⲡⲙⲁⲁϫⲉ ⲙⲡϭⲗⲙⲉⲉⲓ "the handle of the jar" in 97. Added: the refrain at 63, spelled ⲙⲁϫⲉ and lemmatized apart (Marcion transcription l. 455 confirms); "stand" (ⲱϩⲉ/ⲁϩⲉ ⲉⲣⲁⲧ, on the feet) at 16 and 23.
- **Revelation:** Nestle 1904 (seat `gnt-nestle1904`, Rev.txt), by stem per verse; οὖς (ear) separated from the relative οὕς by accent (1:20 dropped); ψυχρός "cold" (3:15–16) dropped from soul; ποδήρης kept apart from foot.
- Scripts and data: `work/body/` (`thomas_words.py`, `thomas_body.py`, `curate.py`, `rev_body.py`; `thomas_body.json`, `rev_body.json`).

---

## 3. The two bodies

**Thomas, by saying** (curated):

| Saying | Body words |
|---|---|
| 5 | face |
| 8 | ear (refrain) |
| 13 | mouth |
| 14 | mouth ×2, spirit |
| 15 | face, female |
| 16 | stand |
| 17 | eye, ear, hand, heart |
| 18 | stand |
| 21 | hand, ear (refrain) |
| 22 | eye ×2, hand ×2, feet ×2, image ×2, male/female |
| 23 | stand |
| 24 | ear (refrain) |
| 25 | soul, eye |
| 26 | eye ×4 |
| 28 | stand, flesh, soul, heart |
| 29 | flesh, spirit ×2, body |
| 33 | ear ×3 |
| 35 | hand |
| 37 | feet |
| 41 | hand |
| 44 | spirit |
| 45 | heart ×2 |
| 46 | eye, female |
| 50 | image |
| 53 | spirit |
| 56 | corpse ×2 |
| 60 | corpse ×2 |
| 62 | right, left |
| 63 | heart, ear (refrain) |
| 65 | ear (refrain) |
| 69 | heart, belly |
| 75 | stand |
| 79 | womb ×2, breasts ×2, female |
| 80 | body ×2 |
| 83 | image ×3 |
| 84 | image |
| 86 | head |
| 87 | body ×2, soul |
| 90 | yoke |
| 91 | face |
| 96 | ear (refrain), female |
| 98 | hand |
| 99 | stand |
| 108 | mouth |
| 112 | flesh ×2, soul ×2 |
| 114 | male/female, spirit |

**Revelation, by part** (verses):

| Part | Verses |
|---|---|
| head | 1:14; 4:4; 9:7, 17 ×2, 19; 10:1; 12:1, 3 ×2; 13:1 ×2, 3; 14:14; 17:3, 7, 9; 18:19; 19:12 |
| hair | 1:14; 6:12; 9:8 ×2 |
| eye | 1:7, 14; 2:18; 3:18; 4:6, 8; 5:6; 7:17; 19:12; 21:4 |
| ear | 2:7, 11, 17, 29; 3:6, 13, 22; 13:9 |
| mouth | 1:16; 2:16; 3:16; 9:17–19; 10:9, 10; 11:5; 12:15, 16 ×2; 13:2 ×2, 5, 6; 14:5; 16:13 ×3; 19:15, 21 |
| face | 1:16; 4:7; 6:16; 7:11; 9:7 ×2; 10:1; 11:16; 12:14; 20:11; 22:4 |
| forehead | 7:3; 9:4; 13:16; 14:1, 9; 17:5; 20:4; 22:4 |
| breast | 1:13 (μαστοῖς); 15:6 (στήθη, the seven angels) |
| heart, kidneys | 2:23 (both); 17:17; 18:7 |
| belly/womb | 10:9, 10 (κοιλία); 12:2 (γαστρί) |
| hand / right | hand 1:16; 6:5; 7:9; 8:4; 9:20; 10:2, 5, 8, 10; 13:16; 14:9, 14; 17:4; 19:2; 20:1, 4 · right 1:16, 17, 20; 2:1; 5:1, 7; 10:2, 5; 13:16 |
| thigh | 19:16 |
| foot | 1:15, 17; 2:18; 3:9; 10:1, 2; 11:11; 12:1; 13:2; 19:10; 22:8 · robe to the feet 1:13 |
| flesh, body | flesh 17:16; 19:18 ×5, 21 · body 18:13 |
| soul | 6:9; 8:9; 12:11; 16:3; 18:13, 14; 20:4 |
| image | 13:14, 15 ×2; 14:9, 11; 15:2; 16:2; 19:20; 20:4 |
| corpse | 11:8, 9 ×2 |
| blood | 19 occurrences, 1:5 to 19:13 |

---

## 4. First result

**4.1 No head-to-foot descent.** Thomas does not read down a body. Its one head is at 86; standing runs from 16 to 99; the eyes cluster 17–46; womb and breasts sit at 79. Whatever body Thomas forms, it is not a blazon laid top to bottom along the text, so the drape (crown to heel, saying by saying) is not how its body is arranged. **count**

**4.2 Where the two bodies lock.** The same body word attached to the same figure, at the points below.

| # | Thomas | Revelation | Status |
|---|---|---|---|
| 4.2.1 | **Standing in the midst.** 28: ⲁⲉⲓⲱϩⲉ ⲉⲣⲁⲧ ϩⲛ̄ ⲧⲙⲏⲧⲉ ⲙ̄ⲡⲕⲟⲥⲙⲟⲥ ⲁⲩⲱ ⲁⲉⲓⲟⲩⲱⲛϩ ⲉⲃⲟⲗ ⲛⲁⲩ ϩⲛ̄ ⲥⲁⲣⲝ, "I stood in the midst of the world, and in flesh I appeared to them". Thomas's one first-person standing; P.Oxy. 1 preserves it in Greek | 1:13 ἐν μέσῳ τῶν λυχνιῶν; 5:6 ἐν μέσῳ τοῦ θρόνου… Ἀρνίον ἑστηκός. The centre of the frame (custody notebook §5.1, §5.12) | V (Coptic, Nestle); M (the Greek of P.Oxy. 1, Grenfell–Hunt 1897) |
| 4.2.2 | **The son of man and his head.** 86: ⲡϣⲏⲣⲉ ⲇⲉ ⲙ̄ⲡⲣⲱⲙⲉ ⲙⲛ̄ⲧⲁϥ ⲛ̄ⲟⲩⲙⲁ ⲉⲣⲓⲕⲉ ⲛ̄ⲧⲉϥⲁⲡⲉ, "the son of man has no place to lay his head". Thomas's only singular son of man and its only head | Revelation's two υἱὸν ἀνθρώπου, 1:13 and 14:14, each with his head: white (1:14), crowned with gold (14:14) | V |
| 4.2.3 | **The ear.** Eight sayings: the refrain ×6 (8, 21, 24, 63, 65, 96), plus 17 and 33 | Eight: the refrain closing each of the seven letters, plus 13:9. Revelation's refrain closes its letters; Thomas's closes parables | V; count |
| 4.2.4 | **Womb and breasts.** 79: the womb that bore you and the breasts that nursed you, then the womb that has not conceived and the breasts that have not given milk. Thomas's only breasts | 12:2 ἐν γαστρὶ ἔχουσα, the woman bearing the male child; 1:13 μαστοῖς, the sash at the son of man's breasts | V |
| 4.2.5 | **Into the mouth, out of the mouth.** 14: what goes into your mouth will not defile you, what comes out of your mouth will; 108: whoever drinks from my mouth will become as I am | 10:9–10: the seer eats the βιβλαρίδιον, sweet in the mouth, bitter in the belly; the sword from the mouth (1:16; 2:16; 19:15, 21); spewed from the mouth (3:16) | V |
| 4.2.6 | **The eye cleared to see.** 26: cast out the beam from your eye, then you will see | 3:18 κολλούριον ἐγχρῖσαι τοὺς ὀφθαλμούς σου ἵνα βλέπῃς, in the same verse as the white garments | V |
| 4.2.7 | **The lamb and the corpse.** 60: a Samaritan carrying a lamb; it becomes a corpse when killed; seek a place of rest lest you become a corpse and be eaten. 56: whoever has known the world has found a corpse | 5:6 Ἀρνίον… ὡς ἐσφαγμένον; 11:8–9 τὸ πτῶμα, Revelation's only corpses, the two witnesses in the street; 19:17–18 flesh eaten | V |

**4.3 Revelation has its own scroll entering the body.** 10:9–10: the little book, βιβλαρίδιον, taken from the angel's hand and eaten, in the mouth and then the belly. The same word names Hermas's little books (Vis 2.1.3, 2.4.3; custody notebook §5.11). Of the three ways a text goes into a body (drape, wrap, eat), eating is the one Revelation attests, and Thomas 108 ("whoever drinks from my mouth") is its counterpart. **V**

---

## 5. Open

1. **Garments.** Thomas strips: 21 (children take off their clothes), 36, 37 (tread on the garments), 78. Revelation clothes: white garments (3:4–5, 18; 6:11; 7:9, 13–14), robes washed white in the blood of the Lamb (7:14), the robe dipped in blood (19:13). The baptismal axis Smith found in 37 meets Revelation's washed robes. Not yet mapped.
2. **Position.** Do the locks sit where the letters are? Revelation gives its body to the seven letters (right hand 2:1, sword-mouth 2:12, 16, eyes and feet 2:18, kidneys and hearts 2:23, feet 3:9, eye-salve 3:18, ear ×7). Test whether Thomas's locks fall in a matching order across the 114.
3. **Control.** Run the same lemma map on a sayings text with no claim on Revelation (the lemmatized Coptic seat also holds the Pistis Sophia; the Gospel of Philip, NHC II,3, is seated only in the Marcion transcription, without lemmas) to see how many locks a text gets without being related.
4. **The Greek.** Check 4.2.1 and 26–33 against the Greek of P.Oxy. 1 (Grenfell–Hunt 1897, public domain).
