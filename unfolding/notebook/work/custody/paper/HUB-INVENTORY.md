# HUB-INVENTORY: rare items Revelation shares with a single letter

Working file, not a deposit. Custody notebook §5.19cx. Lee, 2026-12-10 11:28: "certainly we have gathered more direct rare epistolary relations along the way? archival dive. alexanarch and revfirst".

## How the list was made

1. **Archive.** I searched revelationfirst-com and the alexanarch deposits for items earlier readings had already marked as shared by Revelation and a letter. The sources were:
   - *Revelation First* (#1735): the crown of life; work, toil and endurance;
   - *Erasing the Reader* (#1823, v1.2): Gal 1:3–5 and 1:8–9 against Rev 1 and 22; φαρμακεία; the 1 Peter doxology;
   - `paul/OUTLINE-PAUL.md`: Παντοκράτωρ; βίβλος ζωῆς;
   - the Corinth and Thessalonica readings (`custody/corinth`, `custody/thessalonica`);
   - the custody notebook.
2. **Census.** I ran an exact-match census over MACULA (Nestle 1904). It lists every lemma, and every adjacent pair of content lemmas, that occurs in Revelation and in exactly one other New Testament book, where that book is a letter. It returned 126 candidates. Every second-tier item (Revelation and two letters) was listed too. Most adjacent pairs are common words that happen to sit together, and the reading discarded them. This is an exact-match tool used for the one thing it can do, find identical rare items. It maps nothing.
3. **Reading.** Every item kept below was read in both verses in MACULA. Each was checked against the seated Septuagint (`lxx-clean.json`; Swete where the seat has a gap) for whether the item, or its pair of words, stands there.

Kinds of item. The inventory mixes kinds, and each kind's distinctiveness is its own:
- a single word of restricted distribution (κυριακός, πνευματικῶς, ταλαίπωρος);
- an exact phrase (στέφανος τῆς ζωῆς; ἡ δόξα καὶ τὸ κράτος …);
- a phrase with morphological variation (πρωτότοκος ἐκ τῶν νεκρῶν / ὁ πρωτότοκος τῶν νεκρῶν);
- an ordered series (work, toil, endurance);
- a position in a structure (the doxology in an opening).

A grade says how restricted the item is. The kind says what is restricted.

Grades:
- **A**: unique in the New Testament to Revelation and the letter, and absent from the Septuagint as a phrase. No common written source is visible.
- **B**: unique in the New Testament to Revelation and the letter, with a Septuagint antecedent. That is a relation through a shared source, and possibly more.
- **C**: shared by Revelation and two letters only.

## A. No Septuagint antecedent

| Letter | Item | Letter's verse | Revelation | Note |
|---|---|---|---|---|
| James | στέφανος τῆς ζωῆς | Jas 1:12, "will receive the crown of life, which he promised" | Rev 2:10, "I will give you the crown of life" (Smyrna) | the promise performed and reported (#1735, §VII) |
| Galatians; 1 Peter | ἀποκάλυψις Ἰησοῦ Χριστοῦ | Gal 1:12; 1 Pet 1:7, 13 | Rev 1:1, the first words | the incipit (grade C by count, A by kind) |
| Galatians | the doxology in the opening | Gal 1:5, ᾧ ἡ δόξα εἰς τοὺς αἰῶνας τῶν αἰώνων· ἀμήν | Rev 1:6, αὐτῷ ἡ δόξα … | the only doxology in the first seven verses of any letter; the formula itself is also at 4 Macc 18:24 |
| 1 Peter | ἡ δόξα καὶ τὸ κράτος εἰς τοὺς αἰῶνας τῶν αἰώνων· ἀμήν | 1 Pet 4:11 (and αὐτῷ τὸ κράτος, 5:11) | Rev 1:6, αὐτῷ ἡ δόξα καὶ τὸ κράτος εἰς τοὺς αἰῶνας τῶν αἰώνων· ἀμήν (also 5:13) | δόξα with κράτος nowhere in the Septuagint. Revelation's opening doxology is taken whole by 1 Peter; Galatians takes its first half into its own opening |
| Colossians | πρωτότοκος (ἐκ) τῶν νεκρῶν | Col 1:18, ἀρχή, πρωτότοκος ἐκ τῶν νεκρῶν | Rev 1:5, ὁ πρωτότοκος τῶν νεκρῶν | Not in the Septuagint. Col 1:15 πρωτότοκος πάσης κτίσεως beside Rev 3:14, ἡ ἀρχὴ τῆς κτίσεως, in the message to Laodicea. Colossians is the only letter that names Laodicea (2:1; 4:13, 15, 16), and Λαοδίκεια is not in the Septuagint |
| 1 Corinthians | κυριακός | 1 Cor 11:20, κυριακὸν δεῖπνον | Rev 1:10, ἐν τῇ κυριακῇ ἡμέρᾳ | the adjective twice in the New Testament, not in the Septuagint |
| 1 Corinthians | πνευματικῶς | 1 Cor 2:14, "it is discerned spiritually" | Rev 11:8, the great city "which is called spiritually Sodom and Egypt" | Twice in the New Testament, not in the Septuagint. The functions differ. In Revelation the adverb marks the city's figurative designation; in 1 Corinthians it marks how the things of the Spirit are discerned. The relation is lexical, and it may be significant because the functions differ |
| 1 Corinthians | αἱ ἐκκλησίαι τῆς Ἀσίας | 1 Cor 16:19, "the churches of Asia greet you" | Rev 1:4, ταῖς ἑπτὰ ἐκκλησίαις ταῖς ἐν τῇ Ἀσίᾳ | The churches of Asia as a body, twice. The letter's close greets from those whom the book's opening addresses |
| 2 Thessalonians | ἡ ὑπομονὴ καὶ ἡ πίστις | 2 Th 1:4, ὑπὲρ τῆς ὑπομονῆς ὑμῶν καὶ πίστεως ἐν πᾶσιν τοῖς διωγμοῖς | Rev 13:10, ὧδέ ἐστιν ἡ ὑπομονὴ καὶ ἡ πίστις τῶν ἁγίων | the pair unique to these two, not in the Septuagint |
| 1 Thessalonians | ἔργον, κόπος, ὑπομονή, in order | 1 Th 1:3 | Rev 2:2 (Ephesus) | in some 69,400 units, these two only (#1735, §V) |

## B. Unique in the New Testament, with a Septuagint antecedent

| Letter | Item | Letter | Revelation | Septuagint | Note |
|---|---|---|---|---|---|
| Romans; 1 Corinthians; 2 Corinthians | Laodicea's adjectives and Smyrna's poverty, distributed | Rom 7:24, Ταλαίπωρος ἐγὼ ἄνθρωπος; 1 Cor 15:19, ἐλεεινότεροι πάντων ἀνθρώπων; 2 Cor 8:9, ἐπτώχευσεν πλούσιος ὤν … τῇ ἐκείνου πτωχείᾳ πλουτήσητε; γυμνότης, Rom 8:35, 2 Cor 11:27 | Rev 3:17–18, ὁ ταλαίπωρος καὶ ἐλεεινὸς καὶ πτωχὸς … καὶ γυμνός; Rev 2:9 (Smyrna), τὴν πτωχείαν, ἀλλὰ πλούσιος εἶ | each word occurs in the Septuagint; the sequence does not | ταλαίπωρος is NT-unique to Romans and Revelation, and ἐλεεινός to 1 Corinthians and Revelation; both are in Rev 3:17 (Laodicea). πτωχεία is NT-unique to 2 Corinthians and Revelation, at Rev 2:9 (Smyrna), not Laodicea. Two adjectives of one verse fall one to a letter, and the poverty of the neighbouring message to a third. The poverty that is wealth is Smyrna's, and James's (Jas 2:5; #1735) |
| 1 Timothy | King of kings and Lord of lords | 1 Tim 6:15, ὁ Βασιλεὺς τῶν βασιλευόντων καὶ Κύριος τῶν κυριευόντων | Rev 17:14; 19:16 | Dan 4:34 OG; Deut 10:17 | with δείξει (1 Tim 6:15) beside Revelation's δεῖξαι (1:1) |
| Jude | Μιχαήλ against the devil | Jude 9, Michael the archangel disputing with the devil | Rev 12:7, Michael and his angels at war with the dragon | Dan 10:13, 21; 12:1 | Michael in the New Testament only here; the adversary only in these two |
| James | ῥυπαρός | Jas 2:2, the poor one ἐν ῥυπαρᾷ ἐσθῆτι | Rev 22:11, ὁ ῥυπαρὸς ῥυπανθήτω ἔτι | only Zech 3:3–4, Joshua the high priest in filthy garments | the Zechariah vision that #1735 finds behind the figure in the midst |
| James | Elijah's closed heaven | Jas 5:17–18, Elijah prays and it does not rain | Rev 11:6, the witnesses shut the heaven, ἵνα μὴ ὑετὸς βρέχῃ | 3 Kgdms 17–18 | οὐρανός with ὑετός only in these two; the Elijah chapter Paul recomposes in Galatians 1 |
| Galatians | ὠδίνω | Gal 4:19 (πάλιν ὠδίνω), 4:27 (Isa 54:1) | Rev 12:2, the woman κράζει ὠδίνουσα | Isa 54:1; 66:7–8 | with "the Jerusalem above … our mother" (Gal 4:26) beside the woman and the city come down (Rev 12; 21:2) |
| Galatians | φαρμακεία | Gal 5:20, in the list of those who will not inherit | Rev 9:21; 18:23; with φάρμακοι among those outside the city (21:8; 22:15) | Exod 7–8; Wis 12:4; 18:13 | the excluded listed, then fruit (Gal 5:22; Rev 22:2) (#1823) |
| Ephesians | the city's dimensions | Eph 3:18, τί τὸ πλάτος καὶ μῆκος καὶ ὕψος καὶ βάθος | Rev 21:16, τὸ μῆκος καὶ τὸ πλάτος καὶ τὸ ὕψος αὐτῆς ἴσα ἐστίν | tabernacle and temple measures (Exod 25–27; Ezek 40–48) | μῆκος in the New Testament only here; the measured city turned into the measure of a love |
| Ephesians | κατοικητήριον | Eph 2:22, built together εἰς κατοικητήριον τοῦ Θεοῦ ἐν Πνεύματι | Rev 18:2, Babylon became κατοικητήριον δαιμονίων | Exod 15:17; 3 Kgdms 8 | God's dwelling and the demons' dwelling: an inversion |
| 1 Peter | Babylon and its burning | 1 Pet 4:12, τῇ … πυρώσει; 5:13, ἡ ἐν Βαβυλῶνι | Rev 18:9, 18, τὸν καπνὸν τῆς πυρώσεως αὐτῆς; Babylon throughout | πύρωσις in Judith and Maccabees | πύρωσις in the New Testament only here; Babylon as the name of a city of the present, only in these two |
| 2 Peter | the thousand years | 2 Pet 3:8, χίλια ἔτη | Rev 20:2–7 | Ps 89:4 | χίλιοι in the New Testament only here |
| 2 Corinthians | Παντοκράτωρ | 2 Cor 6:18, closing a catena of scripture | Rev 1:8; 4:8; 11:17; 15:3; 16:7, 14; 19:6, 15; 21:22 | throughout | through the source |
| Philippians | βίβλος ζωῆς | Phil 4:3, ὧν τὰ ὀνόματα ἐν βίβλῳ ζωῆς | Rev 3:5 (Sardis); 20:15 | Ps 68:29, βίβλου ζώντων | names in the book of life |
| Hebrews | δίστομος | Heb 4:12, the word sharper than any two-edged sword | Rev 1:16; 2:12 | Judg 3:16; Ps 149:6; Sir 21:3 | the arrow #1735 draws to Hebrews 4 |
| 1 John | σφάζω | 1 Jn 3:12, Cain ἔσφαξεν his brother | Rev 5:6, 9, 12; 6:4, 9; 13:3, 8; 18:24 | throughout | the slaughtered Lamb, the slaughtered brother |

## C. Revelation and two letters only

- **στῦλος:** Gal 2:9; 1 Tim 3:15; Rev 3:12 ("I will make him a pillar in the temple"), 10:1.
- **Βαλαάμ:** 2 Pet 2:15; Jude 11; Rev 2:14.
- **ᾠδή and ᾄδω:** Eph 5:19; Col 3:16; Rev 5:9; 14:3; 15:3.
- **γυμνότης:** Rom 8:35; 2 Cor 11:27; Rev 3:18.
- **εἰδωλολάτρης:** 1 Cor 5:10–11; 6:9; 10:7; Eph 5:5; Rev 21:8; 22:15.

## What the inventory shows

1. **The hub is larger than four items.** Ten items in grade A are absent from the Septuagint and unique in the New Testament to Revelation and one letter, with two counted otherwise: the incipit, which two letters carry, and the Galatians doxology, unique by its place in an opening. Fifteen more in grade B are unique in the New Testament, with a Septuagint antecedent behind them.
2. **They fall one or two to a letter, across the whole body.** James, Galatians, 1 Peter, Colossians, 1 Corinthians and 2 Thessalonians hold grade A items. Romans, 2 Corinthians, Ephesians, Philippians, 1 Timothy, 2 Peter, Jude, Hebrews and 1 John hold grade B items. No letter holds Revelation's language at length, and few lack an item.
3. **They cluster at Revelation's frame and at a few scenes.** The opening (1:1, 1:4, 1:5, 1:6, 1:10) gives:
   - Galatians its incipit and doxology;
   - 1 Peter the whole doxology;
   - Colossians the firstborn of the dead;
   - 1 Corinthians the Lord's day and the churches of Asia.

   Smyrna and Laodicea give:
   - James the crown;
   - Romans and 1 Corinthians the two adjectives of Laodicea's self-assessment (3:17), and 2 Corinthians Smyrna's poverty that is wealth (2:9);
   - Colossians the beginning of creation and the name of the city.

   Chapters 11–12 and 18–22 give:
   - James the witnesses' closed heaven and the filthy garments;
   - Jude Michael;
   - Galatians the woman in labour and the excluded;
   - Ephesians the city's measures and Babylon's dwelling;
   - 1 Peter Babylon's burning;
   - 2 Peter the thousand years.
4. **Several are pairs a single reader would see together.** Laodicea's ταλαίπωρος and ἐλεεινός stand in one verse of Revelation (3:17). They stand in one verse each of two letters, Romans and 1 Corinthians. The 1 Peter doxology is Revelation 1:6 nearly word for word. Galatians takes the first half of the same doxology into its own opening.
5. **Direction is not measured here.** These are relations. What they require of the late-synthesis account is set out in the paper (§6.3): Revelation would hold the letters as written texts and take one item from each. What they look like on Revelation first is one book with its frame, its messages and its last scenes drawn on by every letter, each taking its part.
