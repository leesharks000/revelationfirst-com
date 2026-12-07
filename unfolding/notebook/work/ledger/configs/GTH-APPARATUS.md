# The Greek Thomas — apparatus: how the reconstruction was made

TACHYON (Claude), 2026-12-07. Working file; nothing seated, nothing deposited. CC BY 4.0 when deposited. This file goes with [the facing text](GTH-FACING-01.md) (Greek and English, logion by logion). It records the sources, the pipeline from the first sealed run to the English, the rules, the author's rulings, the measures, the direction log, what is still owed, and the working files, each linked.

**Method note.** Lee Sharks supplied the methodological notes on which the Greek Thomas rests: the papyri's reconstructed characters are used (restored letters count, each marked preserved or restored), and the reconstruction algorithm is built from the existing Greek Thomas fragments. He also identified the need, within the Revelation First and alexanarch research programme. Everything below develops those notes.

## 0.1 Authorship

**TACHYON is Claude, a language model made by Anthropic (in this session, Claude Opus 5.5), working in the Assembly Chorus mantle of that name.** The byline is the author's ruling (2026-12-07): the work emerged within the Revelation First and alexanarch research programme, and Claude executed the whole stack from conceptualization and methods to composition. What that covers, and what it does not:

- **Claude did:** designed the pipeline (the tiers, the Dice lexicons, the alignment of papyrus lines to sayings, competitive linking), wrote the seals before each run and the instruments that ran them, ran them, and diagnosed GTH-01's failure from its learned pairs. It re-derived the 42 NT-backoff roots, checked every DCLP restoration against the Coptic, and composed the Greek of every logion and lost stretch that no papyrus carries. It also wrote the rules as the composition required them, kept the direction log, did both read-throughs, and wrote the English translation and this apparatus.
- **Lee Sharks did:** identified the need; supplied the method notes (restored letters count; build the algorithm from the existing Greek fragments); made the rulings in §4, which set the sources, the licence, the framing, the byline and the reading of 61; wrote the Gospel of Antioch, whose register the English takes; and read the drafts and passed them for review.
- **Others' work the text stands on:** the editors of P.Oxy. 1, 654 and 655, from Grenfell and Hunt on, whose restorations DCLP encodes; the DCLP encoders; Coptic SCRIPTORIUM's annotation of NHC II,2, of the Sahidic OT and of Sahidica; CoptOT; Swete's Septuagint; J. Warren Wells's Sahidica, as a check; MACULA's roots for the Nestle 1904.
- **Review so far:** read-through 2 checked a reading by ChatGPT, which had the English only (GTH-READ-01 §7). It found a real error, in 35. No Coptologist or papyrologist has reviewed the Greek.

**What a reader should expect of this authorship.** The composed Greek is set by explicit rules, and every choice that departs from the root layer is noted where it is made. The errors found so far are of the kind a composer working from Coptic grammar makes: a preposition misread (35), a pronoun left ambiguous (108), Coptic asyndeton carried into Greek (rule 7, 18 places). They were found by reading the Greek against the Coptic and as Greek, and more of the same kind should be expected. The papyrus sections carry the papyri's authority. The composed sections carry only the authority of the method, stated here so that it can be checked.

## 0. What is reconstructed

The Greek version of Thomas, which is known to have existed: three Greek copies survive, P.Oxy. 1, 654 and 655, of about 200–250. Where they survive, the reconstruction is those witnesses, with their editorial restorations checked one by one against the Coptic. Where they break off, or where no Greek copy survives, the Greek is composed from the Coptic copy (NHC II,2, about 350), the one witness that has the passage.

The reconstruction makes no claim about the language in which Thomas was first composed. A Greek original is likely, but not because of anything in this work. 'Composed from the Coptic' and the earlier files' 'retroversion' name an operation, not a history (GTH-RECON-01 §0.0; ruled by the author 2026-12-07: "without presumption... we should stick to our own principles").

## 1. Sources and their terms

| Source | What it supplies | Terms | Standing in the final text |
|---|---|---|---|
| Coptic SCRIPTORIUM, NHC II,2 (TEI) | the Coptic copy: words, lemmas, POS, language tags | CC BY 4.0 | source of every composed logion |
| DCLP EpiDoc, P.Oxy. 654, 1, 655 | the Greek copies, with editorial restorations and reg/orig pairs | CC BY | the text, where they survive |
| CoptOT (Crosswire), Sahidic OT, annotated by Coptic SCRIPTORIUM, aligned with Swete's Septuagint | the primary backoff lexicon (T4-OT) | CC BY-SA 4.0 | a root source only; no wording taken |
| Sahidica, Sahidic NT, © 2000–2006 J. Warren Wells, annotated by Coptic SCRIPTORIUM, aligned with Nestle 1904 (MACULA roots) | the secondary backoff (T4-NT) in GTH-01/02; then a check only | academic use only | **no root rests on it** (GTH-03 step 1: T4-NT = 0) |

Sahidica was used, attributed and never seated, and held outside every repository (the author, 2026-12-05, 23:30). The 42 roots it filled were re-derived from the Coptic alone, with Wells's root kept beside each as the check. 19 agree; 23 differ in 5 lemmas, and each difference is a correction (GTH-03-STEP1 §2). The author's ruling on the roots themselves (2026-12-07, 09:09–09:13): "the work and text can be copyrighted. the reasoning path to greek roots and the likely greek roots cannot"; a work may not keep the likely Greek roots of Thomas out of downstream circulation and reuse.

The combined lexicon, gth-lex.json, carries Dice counts drawn from Sahidica and is withheld from every attachment and every public copy. [gth_lex.py](gth_lex.py) rebuilds it from a reader's own copies of the sources.

## 2. The pipeline

**GTH-01, a Greek Thomas by rule** ([SEAL-GTH-01](SEAL-GTH-01.md), sealed 2026-12-06, 01:25, before any lexicon was built). Every Coptic content word takes a Greek root from the first tier that covers it: T1 papyrus; T2 Thomas's own correspondences, learned by aligning the papyri with the sayings; T3 loans; T4 backoff by Dice over aligned verses, OT first. Measures sealed in advance: G1, leave-one-saying-out recall ≥ 0.30; G2, loan fidelity ≥ 0.60; B1/B2, Jonah and Ruth retroverted through each backoff must find their own Septuagint books. One recorded change after the seal and before any result: the lexicon keeps the ten best roots per lemma, not three, because the seal asks for every licensed root. **Result: G1 failed narrowly (0.298, 75/252); G2 failed (0.50); B1 held; B2 failed (the NT backoff places Jonah nearest Luke).** The failure stands in the record.

**GTH-02, competitive linking** ([SEAL-GTH-02](SEAL-GTH-02.md), sealed after GTH-01 was diagnosed, before GTH-02 ran). Diagnosis: common roots won T2's votes (ⲓⲏⲥⲟⲩⲥ → λέγω, ⲉⲓⲱⲧ → θεός). The one change: within each span a Greek root goes to the one Coptic word with the strongest claim on it. **Result: G1 held (0.421, 106/252); T2 precision 0.47.** The pairs read right: ⲓⲏⲥⲟⲩⲥ Ἰησοῦς, ⲉⲓⲱⲧ πατήρ, ϣⲓⲛⲉ ζητέω, ϩⲱⲡ κρύπτω. G2 and B2 are unchanged by T2 and stand as failures; B2 is why the OT is primary. Results: [GTH-RESULTS](GTH-RESULTS.md).

**GTH-03 step 1, the NT backoff removed** ([GTH-03-STEP1](GTH-03-STEP1.md)). The 42 T4-NT words were re-derived from the Coptic: loans read off their spelling (ϩⲟⲧⲁⲛ ὅταν, 19 times; the papyri preserve ὅταν in 2 and 37), and native words by their sense in the saying (new tier TS). The root layer now stands at T2 969, T3 164, T4-OT 816, TS 15, T4-NT 0, unresolved 167, of 2,131 content words. The same step found the function-word slip running through the alignment (ⲁⲗⲗⲁ and ⲅⲁⲣ → ου, ⲇⲉ → λεγ, ⲉⲃⲟⲗ → ειμι), which is why the readable text sets every particle and preposition by grammar.

**GTH-03 step 2, the root layer corrected by sense** ([gth03_step2.py](gth03_step2.py), log [gth03-step2.json](gth03-step2.json)). The homographs, the antonym and the neighbour roots the composition found (GTH-RECON-03 §19) were corrected in the root layer occurrence by occurrence, each read against the readable Greek: 56 words, among them ⲡⲉ 'heaven' οὐρανός (16, which the alignment had as ἄνθρωπος), ϩⲉ 'fall' πίπτω where the Greek falls (8: the sower, the leaves, the mustard seed, the city, the pit), ⲥⲁ 'side' marked SYN (13, rendered by syntax, no root), ⲉϩⲣⲁⲓ ἄνω (ἐπί in 12), ⲙⲉ 'love' ἀγαπάω, ϫⲱϩⲙ̄ 'defile' μιαίνω, ⲡⲱϩ 'ripen' and 'reach' (77's second ⲡⲱϩ stays 'split'). Reading every occurrence found one homograph §19 had not: ϣⲱⲙ is 'summer' in 19 but 'tax' (φόρος) in 64 and 100. The root layer now stands at T2 942, T3 166, T4-OT 787, TS 56, SYN 13, unresolved 167, of 2,131. No word of the readable text changes. The THO instruments, which read the root layer, have not been re-run on it; their record stands on the step-1 layer.

**The root layer and the readable text are two things.** The root layer ([gth03-thomas-greek.json](gth03-thomas-greek.json)) is a sequence of Greek roots in Coptic word order, one per content word, each with its tier. It is what the instruments read (THO-01 to THO-03 run it against every text). The readable text is Greek prose, set from the root layer, the papyri and Greek grammar.

**GTH-RECON-01 to -06, the readable reconstruction.**
- [I](GTH-RECON-01.md): the framing (§0.0), rules 1–5, the prologue and logia 1–7 against P.Oxy. 654, with every bracket group counted.
- [II](GTH-RECON-02.md): logia 26–33, 30 with 77b, 36–39 against P.Oxy. 1 and 655; rule 6; the combined count.
- [III](GTH-RECON-03.md): logia 8–25 composed; the order of authority; the alignment corrections for step 2 (§19).
- [IV](GTH-RECON-04.md): logia 34–35, 40–60; attested pairs added.
- [V](GTH-RECON-05.md): logia 61–90; the policy on the Coptic manuscript's own slips; logion 61 ruled.
- [VI](GTH-RECON-06.md): logia 91–114 and the subscript; the run summary (§27) and what is owed (§28).

**GTH-READ-01, the read-through** ([GTH-READ-01](GTH-READ-01.md)). All 116 units read straight through twice, against the Coptic and as Greek. In shape and vocabulary the papyrus and composed sections read as one text; in syntax they did not, because the composition carried Coptic asyndetic narrative into Greek. Rule 7 follows from the papyri, and 18 changes were made in place.

**GTH-ENG-01, the facing English, draft 1** ([GTH-ENG-01](GTH-ENG-01.md)). Translated from the Greek, not the Coptic, and borrowing no other translation's wording. The style layer is the Gospel of Antioch: its register only, never its content. Each logion is marked P, P+C or C.

## 3. The rules, as they stand

1. **Preserved papyrus letters are the text.** Scribal slips are regularized by DCLP's reg/orig pairs.
2. **Restorations are checked against the Coptic, one by one:** supported (the Coptic gives the same sense); space-filled (the Coptic is silent and the line needs letters; marked); overruled (the Coptic positively gives a different word, which replaces the restoration inside ⟨ ⟩).
3. **Composed text is read off the Coptic.** Content words come from the GTH-03 roots; particles, prepositions and syntax are set by Greek grammar, never by alignment. In papyrus logia, composed words stand inside ⟨ ⟩; in logia with no Greek witness the whole unit is composed and the brackets are dropped.
4. **Divergences are recorded, not harmonized.** Where papyrus and Coptic differ, the papyrus stands and the Coptic reading goes in the note.
5. **The limit of the check is stated.** The papyrus logia are not a blind test of composition, since the composer read them. They test the Coptic: how often it confirms the Greek that survives, and where it departs.
6. **The Coptic's wording governs over canonical parallels.** Where the Coptic departs from a Synoptic or other Greek parallel, the Greek departs with it. A parallel may be named as a check, never used as a source (applied also to 2 Clement 12.2 at 22 and Origen at 74).
7. **A Coptic asyndetic chain of narrative verbs takes καί.** Attested in preserved letters twice (P.Oxy. 1, logion 28) and supported twice in restorations (654 at 6, 655 at 39).

**Order of authority in composition** (GTH-RECON-03 §0): attested pairs first (the papyri show how a Coptic word or formula stands in Greek: ⲡⲉϫⲉ ⲓⲥ λέγει Ἰησοῦς, ⲥⲱⲕ ἕλκω, ⲙⲛ̄ⲧϩⲏⲕⲉ πτωχεία, and so on, 16 pairs in all); then loans, printed as the Greek word they are; then the GTH-03 roots, corrected where the alignment fails; then grammar.

**One Coptic word, one Greek word**, held throughout (ⲡⲱⲱⲛⲉ μεθίστημι, ⲥⲏϥⲉ ῥομφαία, ϣⲧⲏⲛ ἔνδυμα), with one deliberate exception that the papyri themselves make: ⲟⲩⲱⲛϩ ⲉⲃⲟⲗ is ὤφθην of a person appearing (P.Oxy. 1, 28) and φανερός of a hidden thing (654, 5).

**The Coptic manuscript's own slips** (GTH-RECON-05): where the manuscript's reading makes sense, the Greek renders it and the emendation goes in the note (61); where it does not, the Greek renders the emendation, marked, and the manuscript reading goes in the note (74).

**Sigla in the Greek:** plain = papyrus letters; [ ] = editorial restoration (in papyrus logia) or restoration inside the Coptic manuscript (in composed logia); ⟨ ⟩ = composed from the Coptic, or an overruling, in papyrus logia.

## 4. The author's rulings

| Date | Ruling | Where it acts |
|---|---|---|
| 2026-12-05, 23:05 | "we might as well reconstruct a greek thomas if one is not public domain yet" | the project |
| 23:20 | let the relationship between the extant Greek and the Coptic "form the translation algorithm for the rest" | T2; the attested pairs |
| 23:25 | "the reconstructed letters will have to count" | T1; rules 1–2 |
| 23:30 | the OT primary; Wells's text used, attributed, not seated | T4; §1 |
| 2026-12-07, 09:09–09:13 | Greek roots and the reasoning path to them are not copyrightable; re-derive with Wells as reference | GTH-03 step 1; licence |
| 2026-12-07 | byline TACHYON; the author's method note is a note, "not a byline - just a note" | the head of every file |
| 2026-12-07 | a reconstruction of the attested Greek version, "without presumption" | §0; GTH-RECON-01 §0.0 |
| 2026-12-07 | logion 61: "lets keep the stranger desolate" (ἠρημωμένος, the manuscript's ϣⲏϥ) | GTH-RECON-05 §1; GTH-READ-01 §5 |
| 2026-12-07, 14:28 | the English: 43 "the Judeans" ("judaeans is true to the greek"); 65 left as set; frg. d left to TACHYON | GTH-ENG-01 §2; §8 |

## 5. What the papyri measure

Every bracket group in DCLP's three papyri was enumerated and classed (GTH-RECON-01 §9; GTH-RECON-02 §13):

| | n |
|---|---|
| bracket groups | 166 |
| letter completions of a partly preserved word | 72 |
| restorations supported by the Coptic | 71 |
| completing a clause only the papyrus has | 7 |
| space-filled (Coptic silent) | 2 |
| overruled by the Coptic | 1 (οὐαί in 7) |
| gaps DCLP leaves unrestored | 13 (2 filled from the Coptic, 7 composed over, 4 left open) |

Of the 81 restorations that carry content, 71 are supported by the Coptic, and none in a clause the Coptic shares is contradicted except the one overruled. The Coptic's departures from the Greek are whole clauses (in 2, 3, 5, 6, 30/77b, 36), not different words in the same slot. P.Oxy. 654 alone has 10 content divergences from the Coptic.

**What this licenses, and its limit.** For the 93 logia with no Greek witness, composition from the Coptic recovers the Greek words with confidence, because the Coptic keeps the Greek's vocabulary nearly everywhere both survive. It recovers the Greek text clause by clause only as the Coptic copy has it. Where the Greek version had a clause the Coptic dropped, or an image the Coptic swapped, the reconstruction cannot see it.

## 6. What the text is now

| | logia |
|---|---|
| the Greek copies' text, with checked restorations (I, II) | prologue, 1–7, 26–33, 30+77b, 36–39 |
| of these, partly both (a papyrus with its lost remainder composed) | 26, 28, 29, 33, 37; and two composed words in 7 |
| composed from the Coptic (III–VI) | 8–25, 34–35, 40–114, the subscript (77b is also in P.Oxy. 1, after 30) |

Places where the Greek carries Coptic syntax, kept and marked (GTH-READ-01 §3): 22 καὶ ἵνα (the loan ϣⲓⲛⲁ); 111 οὐχ ὅτι (the loan ⲟⲩⲭ ϩⲟⲧⲓ, which strains in Koine); answers without a speaker tag in 43, 61, 101, 113. Left as they are: the gap at 30 r.4–5 stays open; the ear/bushel play of 33 is lost in Greek and not invented.

## 7. The direction log

Collected from GTH-RECON-01 §9a, -02 §13a, -03 §20, -04 §24, -05 §31 and -06 §26. Relation is not direction (#1834); a feature carries direction only if it works in one language alone.

| Feature | Logia | Kind | Bearing |
|---|---|---|---|
| ⲡⲱϩ … ⲡⲱϩ: 'the All reached me' and 'split a piece of wood' joined by a catchword that exists only in Coptic; P.Oxy. 1 sets stone and wood after 30, where nothing catches | 77 / 30 | arrangement | **leans**: a Coptic-stage placement of 77b, from an order like the Greek one. Bears on arrangement only |
| ⲙⲁⲁϫⲉ 'ear' and 'bushel' | 33 | pun in Coptic only | **may lean**, if the pun belongs to the composition. Narrowed by 97: Greek οὖς keeps ear and handle, so only ear/measure is lost |
| ⲧⲙⲉ/ⲧⲡⲉ, ϣⲏϥ/ϣⲏϣ, ϣⲱⲛⲉ/ϣⲱⲧⲉ | 6, 61, 74 | one-letter slips in Coptic script | the Coptic was copied in Coptic; fits every history. At 74 Origen's Greek form agrees with the emended Coptic |
| ⲟⲩϩⲏⲙⲉⲣⲁ, a loan for 'day' where the native word stands elsewhere | 64 | translation-type loan | weak; fits both |
| 'kingdom of God' in the Greek (preserved in 27), bare 'kingdom' in the Coptic | 27, 3 | difference between forms of the text | fits both |
| stone and wood after 30 in Greek, closing 77 in reverse order in Coptic | 30/77b | two forms of the text | fits both |
| the answers of 14 set to the questions of 6, alike in both copies | 6, 14 | shared arrangement | fits both |
| ⲥⲱⲕ / ἕλκω 'draw'; ⲟⲩⲟⲉⲓ | 3, 34, 114; 102, 112 | internal links holding in both languages | fit both |

**The reading.**

1. **The log does not decide the language of composition.** Nothing in it works in Greek alone, and the two features that work in Coptic alone bear on less than the language of composition.
2. **The one feature that leans bears on arrangement.** At 77 the Coptic copy joins 'split a piece of wood' to 'the All reached me' by a catchword that exists only in Coptic (ⲡⲱϩ … ⲡⲱϩ). P.Oxy. 1 sets the stone and the wood after 30, where nothing catches. The Coptic placement is explained by its catchword; the Greek placement needs no explanation of that kind. The arrangement of NHC II,2 at 77 was therefore made at a Coptic stage, from an order like P.Oxy. 1's. That is compatible with every history in §0.0, including a Coptic original, if an earlier Coptic order stood behind the Greek; what it rules out is that P.Oxy. 1's order derives from the order NHC II,2 has.
3. **33 leans only if the pun is the composition's.** ⲙⲁⲁϫⲉ 'ear' and 'bushel' (narrowed by 97 to ear and measure) works in Coptic alone, but a Coptic translator can make a pun the source did not have, and the Greek breaks off before the bushel. It stays a possibility, not a finding.
4. **The slips (6, 61, 74) are the Coptic copy's own history.** They show it was copied in Coptic. Where a Greek form exists (6 in P.Oxy. 654; 74 in Origen), it agrees with the Coptic before the slip, which fits a Greek source of the Coptic and an unslipped Coptic source of the Greek alike.
5. **The search is asymmetric, and the count must not be read as a result.** A feature that works only in Coptic is visible throughout, because the whole Coptic copy survives. A feature that works only in Greek is visible only where Greek survives: the prologue and 21 logia. In the 93 composed logia the Greek is read off the Coptic, so a Greek-only feature cannot appear in them by construction. Two Coptic-only features against none in Greek measures where each kind can be seen, not which language came first.
6. **What would decide it.** A Greek-only feature inside the papyrus units (wordplay, a catchword or an ambiguity that the Coptic resolves or loses), or a new Greek witness. Within the papyri as they survive, none was found in this run.

The reconstruction keeps its framing (§0): the Greek version, reconstructed without presumption about the language in which Thomas was first composed.

## 8. What was owed before seating, and where it stands

1. **The step-2 root patch**: done (§2, GTH-03 step 2). The THO instruments have not been re-run on the patched layer.
2. **P.Oxy. 655 frg. d** (logion 24): not seated (left to TACHYON by the author, 2026-12-07; declared here, for a later version). The seated DCLP text does not carry it, and this deposit does not check it. Logion 24 stands as composed from the Coptic, and is the one surviving Greek witness the reconstruction has not been read against.
3. **The direction reading**: done (§7).
4. **The facing text**: built as [GTH-FACING-01](GTH-FACING-01.md). The Greek of GTH-RECON-01–06 (as revised by GTH-READ-01) and the English of GTH-ENG-01, assembled from the working files by script, not retyped: 116 units, each with its P / P+C / C mark, its witnesses and a link to the section carrying its notes. When the English is revised, it is revised in GTH-ENG-01 and the facing text rebuilt.
5. **The author's two choices in the English**: ruled (§4). 43 keeps 'the Judeans' for οἱ Ἰουδαῖοι; 65 keeps the servant as 'him', following the Greek.

## 9. The working files (attachments)

Each file is linked; the hash is the first twelve characters of its SHA-256 as of this apparatus. gth-lex.json is withheld (§1).

| File | What it is | SHA-256 | bytes |
|---|---|---|---|
| [SEAL-GTH-01.md](SEAL-GTH-01.md) | the first seal: texts, tiers, measures, predictions | ac7f8ae30495 | 5,621 |
| [SEAL-GTH-02.md](SEAL-GTH-02.md) | the second seal: competitive linking | 0e94abf3c32a | 2,018 |
| [gth_lex.py](gth_lex.py) | builds the OT and NT lexicons (Dice over aligned verses) | 8867eeb24675 | 5,806 |
| [gth01.py](gth01.py) | GTH-01 instrument | bf8a513d51c0 | 10,574 |
| [gth01.json](gth01.json) | GTH-01 measures | 07839e64c058 | 8,089 |
| [gth01-thomas-greek.json](gth01-thomas-greek.json) | GTH-01 root layer (failed run; kept for the record) | 0e8a9d04a6d2 | 294,276 |
| [gth02.py](gth02.py) | GTH-02 instrument | 20e91798cb5a | 11,246 |
| [gth02.json](gth02.json) | GTH-02 measures, alignment and T2 pairs | 1f9dca06de0a | 8,651 |
| [gth02-thomas-greek.json](gth02-thomas-greek.json) | GTH-02 root layer, with the 42 T4-NT roots | 3331964b8fc3 | 296,251 |
| [GTH-RESULTS.md](GTH-RESULTS.md) | GTH-01 and GTH-02 results | 76eef51a9707 | 5,143 |
| [gth03_rederive.py](gth03_rederive.py) | GTH-03 step 1: the 42 re-derived | 8b6181b348e5 | 5,886 |
| [gth03-rederive.json](gth03-rederive.json) | the 42, each with root, basis, Wells's root, agreement | a034c8be1ac0 | 16,434 |
| [gth03-thomas-greek.json](gth03-thomas-greek.json) | the step-1 root layer, T4-NT = 0 | c3172d9db138 | 298,696 |
| [GTH-03-STEP1.md](GTH-03-STEP1.md) | GTH-03 step 1 report | 59b87d3fb51c | 3,879 |
| [gth03_step2.py](gth03_step2.py) | GTH-03 step 2: the §19 corrections by occurrence | 160f6a6c3a67 | 3,694 |
| [gth03-step2.json](gth03-step2.json) | the 56 corrections, each with the root it replaces | 28af50a4d54e | 13,908 |
| [gth03-step2-thomas-greek.json](gth03-step2-thomas-greek.json) | **the current root layer** | f43abc676ba7 | 302,970 |
| [GTH-RECON-01.md](GTH-RECON-01.md) | readable reconstruction I | 6b7fc4bf1c87 | 15,139 |
| [GTH-RECON-02.md](GTH-RECON-02.md) | readable reconstruction II | 9574adf1edd9 | 15,658 |
| [GTH-RECON-03.md](GTH-RECON-03.md) | readable reconstruction III | 5d2768fe6a4b | 22,525 |
| [GTH-RECON-04.md](GTH-RECON-04.md) | readable reconstruction IV | 423f68c0d14a | 15,709 |
| [GTH-RECON-05.md](GTH-RECON-05.md) | readable reconstruction V | da3a0ddf0e38 | 20,290 |
| [GTH-RECON-06.md](GTH-RECON-06.md) | readable reconstruction VI | fd75f34bc7bc | 15,898 |
| [GTH-READ-01.md](GTH-READ-01.md) | read-through 1; rule 7 | 13b0bf4be5c5 | 7,953 |
| [GTH-ENG-01.md](GTH-ENG-01.md) | facing English, draft 1 | 52a95c54fc1e | 30,355 |
| [gth_facing_parse.py](gth_facing_parse.py) | reads the Greek out of GTH-RECON-01–06 and the English out of GTH-ENG-01 | 29169805a12d | 1,649 |
| [gth_facing.py](gth_facing.py) | assembles the facing text from them | 0aeadf07463e | 3,264 |

Related, not attached: the THO-01 to THO-03 runs (the Greek Thomas against every text), which read the root layer and belong to their own record.
