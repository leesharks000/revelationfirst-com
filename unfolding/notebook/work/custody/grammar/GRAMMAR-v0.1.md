# The grammar of Testament — working file v0.1

*Custody notebook §5.19ho. Opened 14 December 2026. Working file, not deposited.*

## 0. What this is

Lee Sharks, 2026-12-14 12:42: "each wing, from center: three branches, a gospel, the witness, a gospel, three branches. or a gospel, three branches, the witness, three branches, a gospel. we can create the basic frame with a generative combinatorics grammar. this grammar could expand to include the entire range of deteurocanonical, gnostic, etc, proliferations of gospels, epistles, cosmologies, and visions. and unfilled positions: thomas reexteriorized, gospels generated from epistles and epistles from gospels, re-apocalypticization, etc. the argument would be that this grammar is itself what revelation is as a literary work." 12:56, to the proposal of this file: "yes".

The file has two layers. The **frame grammar** places books in positions; it is code (`enumerate.py`) and its derivations are arrangement files the typesetter sets. The **generative grammar** makes the books that fill positions; it is a set of operators, each read from the archive's own work, with attested instances and unrun productions.

## 1. The received reading, first

1.1. Revelation is an apocalypse: a vision report in a letter frame (1:4; 22:21), with seven letters to churches (2–3), a throne vision (4–5), three cycles of seven (seals, trumpets, bowls), the woman and the dragon (12), the beasts (13), Babylon (17–18), and the city (21–22). Its figures (lampstands, creatures, elders, gates) are symbols: the churches, the cherubim, the people of God. Its place last in the collection is its date.

1.2. The collection's order is the received order of a canon closed in the fourth century: Gospels, Acts, Paul by length, the catholic letters, Revelation. Books outside it (deuterocanonical, the Nag Hammadi codices, the apocryphal acts, gospels and apocalypses) are other books, around a closed set.

1.3. The reading here: the figures are positions, and the book is the grammar that places and makes the books that fill them. Revelation is an outline, not a summary (Lee, 2026-12-09; §5.19ak).

## 2. The frame grammar

```
BOOK    → WING_west · CENTRE · WING_east
CENTRE  → REVELATION ⊃ SAYINGS            (Edition I: Thomas)
        | REVELATION ⊃ SAYINGS ⇄ SAYINGS′  (Edition II: Thomas facing Antioch)
WING    → B B B  W  B B B  G G             corners   (Editions I and II)
        | B B B  G  W  G  B B B            flank     (Lee 12:42, first)
        | G  B B B  W  B B B  G            ends      (Lee 12:42, second)
W       → the witness, at the shaft, fourth outward from Revelation
B       → west: a letter by the place it was sent; east: a letter by the name of its sender
        | ruled, blank, for the reader
G       → a Gospel
order   → the Fragment's count turned so that the witness stands at the shaft
```

2.1. **One rule makes both editions.** The west is the Muratorian count (*prima* Corinth … *septima* Rome) turned so that the witness stands fourth. Witness Colossae gives Corinth, Ephesus, Philippi, **Colossae**, Galatia, Thessalonica, Rome: Edition I. Witness Corinth gives Galatia, Thessalonica, Rome, **Corinth**, Ephesus, Philippi, Colossae: Edition II. `enumerate.py check` derives both deposited arrangement files, every tab, position, shaft and book, from the grammar.

2.2. **The two shapes Lee named** put a Gospel inside the wing. *Flank*: the Gospels stand either side of the witness. *Ends*: one Gospel stands next to Revelation and one at the wing's edge. Revelation has the creatures in both places at once: ἐν μέσῳ τοῦ θρόνου καὶ κύκλῳ τοῦ θρόνου τέσσερα ζῷα (4:6), in the midst of the throne and round about it. The editions so far set both Gospels at the edge (*corners*).

2.3. **The count.** A shape for each wing (3 × 3), a witness for each wing (7 × 7), the four Gospels two to a wing in either order (6 × 2 × 2): 10,584 frames. With Hebrews held as the eastern witness: 1,512. In Lee's two shapes only, Hebrews held: 672. The seventh's filling, the inset, the letters to persons and the language multiply each.

## 3. The figures it is read from

Greek from Nestle 1904 as seated (testament/edition-1/modules/revelation.json).

| Figure | Locus | Text | In the grammar |
|---|---|---|---|
| The lampstands and the one in their midst | 1:12–13 | εἶδον ἑπτὰ λυχνίας χρυσᾶς, καὶ ἐν μέσῳ τῶν λυχνιῶν ὅμοιον υἱὸν ἀνθρώπου | CENTRE amid the seven |
| Three, one, three | Exod 25:30–31 Swete; Philo *Her.* 216 (§5.19hl) | Philo: ἓξ καλαμίσκους ἔχουσα, τρεῖς ἑκατέρωθεν, ἑβδόμη δὲ αὐτὴ μέση | B B B W B B B |
| The witnesses are lampstands | 11:4 | αἱ δύο ἐλαῖαι καὶ αἱ δύο λυχνίαι | W, one to a wing |
| The creatures, in the midst and around | 4:6 | ἐν μέσῳ τοῦ θρόνου καὶ κύκλῳ τοῦ θρόνου τέσσερα ζῷα | G: corners, flank or ends |
| The elders around | 4:4 | κυκλόθεν τοῦ θρόνου θρόνους εἴκοσι τέσσαρας | open (§5.19aj, the twelve) |
| Three gates to each quarter | 21:13 | ἀπὸ ἀνατολῆς πυλῶνες τρεῖς … ἀπὸ δυσμῶν πυλῶνες τρεῖς | the threes, by compass |

## 4. The generative grammar: operators

Each operator turns one genre into another. The attested instances are the archive's own readings and makings.

| Operator | From → to | Attested | Where it is argued or made |
|---|---|---|---|
| interiorize | apocalypse → sayings | Revelation → Thomas, one genre step | GENERATION.md §A–C; Morrow 2.8 |
| narrate | vision → a life | Revelation → the Gospels, several steps | *How to Write Matthew from Revelation* (#1812) |
| epistolize | the seven letters → letters | Revelation 2–3 → Paul, the catholic letters | #1839; the arrow at the level of the body (§5.19cd) |
| historicize | letters, a life → acts | → Acts (the extended field) | Lee 2026-12-10: Acts does to the letters what the Gospels do to Revelation |
| revoice | sayings → sayings′ | Thomas → the Gospel of Antioch | #71; *New Human* (ANTIOCH-WORKING) |
| fill | a lacunose derivation → a whole one | the Coptic Philip → the Greek Philip with its frame; Melchizedek | #1844; #1845 |
| narrate, outside | a corpus → a told life | the Feist transforms | feist-transforms working files |
| epistolize, later | the seed → a letter | the Epistle to the Human Diaspora (2014), now seventh in the east | #402; Edition II (#1850) |

## 5. Unrun productions

5.1. The inverses: **exteriorize** (sayings → apocalypse: Thomas re-exteriorized; Antioch re-exteriorized); **gospel → letter**; **letter → gospel**; **re-apocalypticize** (Revelation's own operator run on a book already derived from it).

5.2. The book names its unrun productions. The seven thunders are heard and sealed: Σφράγισον ἃ ἐλάλησαν αἱ ἑπτὰ βρονταί, καὶ μὴ αὐτὰ γράψῃς (10:4). The seer is sent again: Δεῖ σε πάλιν προφητεῦσαι ἐπὶ λαοῖς καὶ ἔθνεσιν καὶ γλώσσαις καὶ βασιλεῦσιν πολλοῖς (10:11). The commission has three tenses: γράψον οὖν ἃ εἶδες καὶ ἃ εἰσὶν καὶ ἃ μέλλει γενέσθαι μετὰ ταῦτα (1:19). Lee, 2026-12-08: "its archotecture is only partislly realized".

5.3. The open eastern seats are productions the grammar predicts and the record does not hold (§5.19hk). The extended field (Lee, 2026-12-09 12:22: the Gospel of Peter, the Vision of James, Melchizedek; Barnabas, Hermas) enters as derivations to be read and placed, each by the operator it shows; none is placed here.

## 6. The thesis and its test

6.1. Lee's thesis: the grammar is what Revelation is as a literary work. Every genre the collection unfolds stands in it as a compressed rule: the letters (2–3), the life (the child, 12:5, ἔτεκεν υἱόν), the sayings (the "I am" sayings), the hymns around the throne. It commands its own realization.

6.2. Acceptance is explanatory reach (Lee, 2026-09-08). The grammar is tested by what it generates: the attested books, with the genre steps already measured (one for Thomas, more for the Gospels); the attested proliferations, each as a production; and the residue, what it cannot generate, as the measure.

## 7. The code

`enumerate.py check` derives Editions I and II from the grammar and compares them with their arrangement files. `enumerate.py count` gives the counts of 2.3. `enumerate.py emit spec.json out.json` writes an arrangement file for any derivation (Edition II's page, type and centre as the base), which `testament/edition-2/typeset.py` sets. A derivation names a shape and a witness for each wing, the Gospels of each wing (upper, lower), and the east's seventh.

---

*Version notes.* v0.1, 14 December 2026, at Lee's word of 12:42 and 12:56. The frame grammar is code and checked against both deposited editions. The generative operators are read from deposits and working files; their table is a first draft.
