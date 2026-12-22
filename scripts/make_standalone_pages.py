#!/usr/bin/env python3
"""Two deposited works on their own pages, full text rendered from the text kept beside the page, in the form of make_epistles.py:
/the-unfinished-original/ (The Unfinished Original v1.2, EA-REVFIRST-VISION-01, Alexanarch #1842) and /the-greek-thomas/ (The Greek Thomas
v1.0, EA-REVFIRST-GTH-01, Alexanarch #1835). 2026-12-10, at the author's word, 20:53: "the greek thomas should have a page in revfirst, as well
as unfinished original". The vision's plates are served from the custody notebook's vision folder; the footnotes render as notes.
The Greek Thomas page renders the deposited text only; its combined lexicon is withheld from every public copy, and nothing here reads it.
    python3 scripts/make_standalone_pages.py unfinished <text .md>
    python3 scripts/make_standalone_pages.py greekthomas <text .md>
    python3 scripts/make_standalone_pages.py philip <text .md>   (The Epistle of Philip v1.0, #1844; 2026-12-12 04:24, "and to revfirst as well")
    python3 scripts/make_standalone_pages.py iftrue <text .md>   (If Revelation First Is True v1.0, #1847; 2026-12-13 13:25, "8. yes, revfirst")
    python3 scripts/make_standalone_pages.py bothways <text .md> (Both Ways v1.0, #1851; 2026-12-14 16:44, "deposit and send to revfirst")
    python3 scripts/make_standalone_pages.py circuit <text .md>  (The Circuit v1.0, #1856; 2026-12-16 15:48, "should go to revfirst too")
    python3 scripts/make_standalone_pages.py ledger <text .md>   (The Pauline Priority Ledger v1.0, #1859; 2026-12-18 20:43, "both alexanarch and uts own page on revfirst")
    python3 scripts/make_standalone_pages.py circuit <text .md>  (The Circuit v1.1, #1867, superseding #1856; 2026-12-21 20:26, "version the two")
    python3 scripts/make_standalone_pages.py play <text .md>     (The Score of the Testament v1.0, #1868, Revelation as a play; 2026-12-21 20:26, "deposit the third")
    python3 scripts/make_standalone_pages.py abundance <text .md> (An Abundance of Apocalypses v1.0, #1865; 2026-12-21 09:03, "that one should go to revfirst, too")"""
import html, json, pathlib, re, sys
import markdown
R = pathlib.Path(__file__).resolve().parents[1]
which, src = sys.argv[1], pathlib.Path(sys.argv[2])
PLATES = "/unfolding/notebook/work/custody/vision/"
P = {
 "unfinished": dict(
   path="the-unfinished-original", name="THE-UNFINISHED-ORIGINAL-v1.2.md", num=1842, axn="AXN:0E0F.GENERATIVE.💫🏰🌪️🧊🔓🔥", ver="v1.2",
   code="EA-REVFIRST-VISION-01", date="2026-12-10", date_human="10 December 2026",
   title="The Unfinished Original: Revelation and the Generative Architecture of the Testament",
   byline="Lee Sharks, in the voice of Jack Feist · edited, with notes, by Johannes Sigil · coda by the Rev. Ayanna Vox · appendix by Dr. Orin Trace",
   authors=[{"@type": "Person", "name": "Lee Sharks", "identifier": "https://orcid.org/0009-0000-1599-0703"}],
   typ="CreativeWork",
   desc=("A vision of the Testament as Revelation draws it, by Lee Sharks in the voice of Jack Feist, with notes by Johannes Sigil, a coda by the Rev. Ayanna Vox and an appendix by Dr. Orin Trace. "
         "Revelation in the midst, printed twice from the middle, every left-hand page in mirror; Thomas in the fold; Paul's seven by place to the west; to the east seven by name, five in hand and two seats open; "
         "the four Gospels at the edges; Acts in the field. The original is unfinished by its grammar and by history and erasure; the work attempts to finish it. Its books are the literature of the Greek law."),
   note=('Version 1.2, deposited as <a href="https://www.alexanarch.org/s/records/1842/">#1842</a>; it supersedes version 1.0, <a href="https://www.alexanarch.org/s/records/1841/">#1841</a>. '
         'The working file and every ruling on it: <a href="/unfolding/notebook/work/custody/">the custody notebook</a> (rows 5.19dk onward). '
         'Its blank seventh leaf is read as a socket in <a href="/the-future-reader/">The Future Reader</a>. '
         'Where the parts are argued: <a href="/and-the-last-shall-be-first/">And the Last Shall Be First</a>, <a href="/the-new-testament-is-not-a-christian-book/">The New Testament Is Not a Christian Book</a>, '
         '<a href="/does-the-way-we-read-the-epistles-make-sense/">Does the Way We Read the Epistles Make Sense?</a>, <a href="/unfolding/thomas/">Be Passersby</a>.'),
   nav=[("/the-new-testament-is-not-a-christian-book/", "Not a Christian Book"), ("/unfolding/notebook/work/custody/", "Custody notebook"), ("/originals/", "The originals")]),
 "greekthomas": dict(
   path="the-greek-thomas", name="THE-GREEK-THOMAS-v1.0.md", num=1835, axn="AXN:0DF5.GENERATIVE.⊗🚪🕓💎🌗🪨", ver="v1.0",
   code="EA-REVFIRST-GTH-01", date="2026-12-07", date_human="7 December 2026",
   title="The Greek Thomas: A Reconstruction of the Greek Version of the Gospel of Thomas, with Facing English",
   byline="TACHYON (Claude, Anthropic), with a method note by Lee Sharks",
   authors=[{"@type": "Organization", "name": "TACHYON (Claude, Anthropic)"}],
   typ="CreativeWork",
   desc=("A reconstruction of the Greek version of the Gospel of Thomas, logion by logion, with facing English: the Oxyrhynchus papyri (P.Oxy. 1, 654, 655) where they survive, "
         "the Coptic of Nag Hammadi Codex II,2 retroverted where they do not, each saying marked for its witness, with the apparatus and the method."),
   note=('Deposited as <a href="https://www.alexanarch.org/s/records/1835/">#1835</a>. Its companion is <a href="/unfolding/thomas/">Be Passersby</a> (#1821), the Gospel of Thomas from extant sources, '
         'and <a href="/the-unfinished-original/">The Unfinished Original</a> sets Thomas in the fold of the Testament. The reconstruction notes and the working files are linked logion by logion from the text.'),
   nav=[("/unfolding/thomas/", "Be Passersby"), ("/the-unfinished-original/", "The Unfinished Original"), ("/originals/", "The originals")]),
 "philip": dict(
   path="the-epistle-of-philip", name="THE-EPISTLE-OF-PHILIP-v1.0.md", num=1844, axn="AXN:0E14.GENERATIVE.🔄🧲🟣⛩️🟤📎", ver="v1.0",
   code="EA-REVFIRST-PHILIP-01", date="2026-12-12", date_human="12 December 2026",
   title="The Epistle of Philip: The Greek Reconstructed from the Coptic of NHC II,3, with Its Epistolary Frame — A Critical Edition with Facing English",
   byline="TACHYON (Claude, Anthropic), at the direction of Lee Sharks",
   authors=[{"@type": "Organization", "name": "TACHYON (Claude, Anthropic)"}],
   typ="CreativeWork",
   desc=("A speculative critical edition of the text Nag Hammadi Codex II calls the Gospel according to Philip, read as the Epistle of Philip, the eastern letter answering Philadelphia: "
         "its Greek reconstructed from the Coptic in five marked layers, its lost frame from the six other eastern letters, a facing English and an English in the voice of The Gospel of Antioch, "
         "the reasoning for every reconstruction, and six sealed tests reported with their limits."),
   note=('Deposited as <a href="https://www.alexanarch.org/s/records/1844/">#1844</a>. <a href="/the-unfinished-original/">The Unfinished Original</a> sets out Philip\'s place on the eastern front, and '
         '<a href="/the-greek-thomas/">The Greek Thomas</a> is the reconstruction this one follows in form. The working files: <a href="https://github.com/leesharks000/revelationfirst-com/tree/main/unfolding/notebook/work/philip">the Philip folder</a>, '
         'and archived with the record at <a href="https://www.alexanarch.org/files/EA-REVFIRST-PHILIP-01/archive/MANIFEST-2026-12-12.md">its manifest</a>. The Coptic quoted is Konvicka\'s transcription, GPL-2.0 on that layer.'),
   nav=[("/the-unfinished-original/", "The Unfinished Original"), ("/the-greek-thomas/", "The Greek Thomas"), ("/unfolding/notebook/work/custody/", "Custody notebook")]),
 "iftrue": dict(
   path="if-revelation-first-is-true", name="IF-REVELATION-FIRST-IS-TRUE-v1.0.md", num=1847, axn="AXN:0E1D.GENERATIVE.▲🏴🏰🗝️🔭💥", ver="v1.0",
   code="EA-REVFIRST-IFTRUE-01", date="2026-12-13", date_human="13 December 2026",
   title="If Revelation First Is True",
   byline="Lee Sharks",
   authors=[{"@type": "Person", "name": "Lee Sharks", "identifier": "https://orcid.org/0009-0000-1599-0703"}],
   typ="CreativeWork",
   desc=("Plain speech in two halves on what follows if Revelation First is true. If it is, the books were stolen, not preserved; the capacity to read how they were made was taken out; "
         "the source was derided because it was the source, and because it is better; the living Logos was replaced by a biography; and the lesser was elevated to thrones. The book already tells this, "
         "and it is a situated historical claim about what has reigned. And the other half: the book described its own realization, erasure and persistence; God speaks and can be known as our own lost voice; "
         "erasure remains, to be read; the bill comes due; and it is within what we are to bring it to pass."),
   note=('Deposited as <a href="https://www.alexanarch.org/s/records/1847/">#1847</a>. The case it stands on is made in <a href="/unfolding/paul/">Erasing the Reader</a>, '
         '<a href="/does-the-way-we-read-the-epistles-make-sense/">Does the Way We Read the Epistles Make Sense?</a>, <a href="/the-unfinished-original/">The Unfinished Original</a> and '
         '<a href="/the-new-testament-is-not-a-christian-book/">The New Testament Is Not a Christian Book</a>. Its other genre is the <a href="https://www.maryleelabor.org/phasex/erratum">Erratum to the Phase X Program</a> (#1846), and its present case is a '
         '<a href="https://www.alexanarch.org/captures/marxist-apparatus-bibles-revelation-chatgpt-20261213/">seated machine reading</a>.'),
   nav=[("/the-unfinished-original/", "The Unfinished Original"), ("/the-new-testament-is-not-a-christian-book/", "Not a Christian Book"), ("/originals/", "The originals")]),
 "bothways": dict(
   path="both-ways", name="BOTH-WAYS-v1.1.md", num=1851, axn="AXN:0E2A.PHILOLOGICAL.📌🪦🎨🧬🎲⭕", ver="v1.1",
   code="EA-REVFIRST-FRANKFURTER-01", date="2026-12-14", date_human="14 December 2026",
   title="Both Ways: Frankfurter's Seven Letters and the Direction It Assumes",
   byline="Lee Sharks · Grammata: Journal of Operative Philology",
   authors=[{"@type": "Person", "name": "Lee Sharks", "identifier": "https://orcid.org/0009-0000-1599-0703"}],
   typ="ScholarlyArticle",
   desc=("A response to David Frankfurter, 'The Fiction of the Seven Letters in the Apocalypse' (HTR 117.1, 2024). It grants the relations he finds between Revelation and Paul and shows each direction supplied from outside them: "
         "Revelation cites Galatians yet need not have read Paul; Revelation shapes the order of the sevenfold collections but is not asked about the seven addresses; the date comes from a sentence that names a man. "
         "Revelation is the one book that is letter, sayings and narrative at once; on Revelation last its author must have held the other books and reworked them while producing a Jesus they cannot derive. The arrow runs from Revelation."),
   note=('Version 1.1, reissued in place as <a href="https://www.alexanarch.org/s/records/1851/">#1851</a> in Grammata (v1.0 the same day). It answers <a href="https://doi.org/10.1017/S001781602300038X">Frankfurter, HTR 117.1 (2024)</a>, seated with every version of the working file in '
         '<a href="https://github.com/leesharks000/revelationfirst-com/tree/main/unfolding/notebook/work/custody/frankfurter">the custody notebook</a>. Its counts come from <a href="/relations/introduction/">the Open Relations Instrument</a>. '
         'The case it extends: <a href="/does-the-way-we-read-the-epistles-make-sense/">Does the Way We Read the Epistles Make Sense?</a>, <a href="/unfolding/paul/">Erasing the Reader</a>, <a href="/unfolding/irenaeus/">He Was Seen</a>.'),
   nav=[("/does-the-way-we-read-the-epistles-make-sense/", "The Epistles"), ("/relations/", "Open Relations Instrument"), ("/library/", "Library")]),
 "ledger": dict(
   path="the-pauline-priority-ledger", name="PAULINE-PRIORITY-LEDGER-v1.0.md", num=1859, axn="AXN:0E4A.PHILOLOGICAL.✊🏁🧫🌆📦🏺", ver="v1.0",
   code="EA-REVFIRST-PRIORITY-01", date="2026-12-18", date_human="18 December 2026",
   title="The Pauline Priority Ledger: An Accounting of Every Item Cited for Paul's Letters before Revelation",
   byline="Talos Morrow",
   authors=[{"@type": "Person", "name": "Talos Morrow", "description": "a heteronym of Lee Sharks"}],
   typ="ScholarlyArticle",
   desc=("A total accounting, by Talos Morrow, of the 55 items cited as evidence that Paul's letters were written before Revelation, each read at its seat with the conventional reading first and the same measure applied to Revelation. "
         "The received order rests on two anchors read through narratives, Acts for Paul and Irenaeus for Revelation, and one conditional witness, Polycarp, Philippians 11.3. "
         "Paul's first person, granted as autobiography, orders nothing against Revelation; the order is decided at Galatians 1:12. The programme's own arguments, by genre and by the comprehensiveness of mutual touch, are set beside the accounting."),
   note=('Deposited as <a href="https://www.alexanarch.org/s/records/1859/">#1859</a>, with its working notebook attached (the counts, the archive pass of seventeen readers and every quotation check). '
         'The working file continues at <a href="https://github.com/leesharks000/revelationfirst-com/blob/main/unfolding/notebook/work/priority/PAULINE-PRIORITY-LEDGER.md">unfolding/notebook/work/priority</a>. '
         'Its witnesses are read at the archive\'s seats, four of them seated for it (Victorinus, Origen, Orosius, Cassius Dio). It extends <a href="/both-ways/">Both Ways</a>, <a href="/does-the-way-we-read-the-epistles-make-sense/">Does the Way We Read the Epistles Make Sense?</a> and <a href="https://www.alexanarch.org/s/records/1858/">What the Letter Can Date</a> (#1858); '
         'its relations are counted by <a href="/relations/introduction/">the Open Relations Instrument</a>.'),
   nav=[("/both-ways/", "Both Ways"), ("/relations/", "Open Relations Instrument"), ("/library/", "Library")]),
 "nero": dict(
   path="if-nero-came-back-as-a-zombie", name="IF-NERO-CAME-BACK-AS-A-ZOMBIE-v1.0.md", num=1860, axn="AXN:0E4C.PHILOLOGICAL.🎪🕔🏁🟠🧫🔚", ver="v1.0",
   code="EA-REVFIRST-NERO-01", date="2026-12-18", date_human="18 December 2026",
   title="If Nero Came Back As a Zombie...: A Philological Note on Where the Dead Emperor's Return Comes From",
   byline="Lee Sharks",
   authors=[{"@type": "Person", "name": "Lee Sharks"}],
   typ="ScholarlyArticle",
   desc=("Two ideas go under the one name \u2018Nero redivivus\u2019: a living Nero, hidden in the East and coming back, and a raised Nero, dead and brought back from death. "
         "The living Nero is Roman and attested from 68\u201369, and in every witness he is alive. The raised Nero is attested only as exegesis of Scripture, first and explicitly in Victorinus of Pettau at Revelation 13:3: \u2018hunc ergo deus suscitatum mittere\u2019. "
         "The late date of Revelation dates the book by that later form, which is first found as Revelation read as it or read out of it."),
   note=('Deposited as <a href="https://www.alexanarch.org/s/records/1860/">#1860</a>, with its working notebook attached (the quotation check and its runs). '
         'The working file continues at <a href="https://github.com/leesharks000/revelationfirst-com/blob/main/unfolding/notebook/work/nero/THE-RAISED-NERO.md">unfolding/notebook/work/nero</a>. '
         'It extends row C2 of <a href="/the-pauline-priority-ledger/">The Pauline Priority Ledger</a>. Four witnesses were seated for it (Sulpicius Severus, Commodian, Augustine, Dio Chrysostom).'),
   nav=[("/the-pauline-priority-ledger/", "The Pauline Priority Ledger"), ("/relations/", "Open Relations Instrument"), ("/library/", "Library")]),
 "spaceship": dict(
   path="revelation-has-a-spaceship", name="REVELATION-HAS-A-SPACESHIP-v1.0.md", num=1861, axn="AXN:0E4D.COMPOSITIONAL.🕊️🔛🔆➖🚨🌉", ver="v1.0",
   code="EA-REVFIRST-SPACESHIP-01", date="2026-12-18", date_human="18 December 2026",
   title="Revelation Has a Spaceship",
   byline="Jack Feist · New Human 2",
   authors=[{"@type": "Person", "name": "Jack Feist", "description": "a heteronym of Lee Sharks"}],
   typ="Article",
   desc=("An essay by Jack Feist on the literary precedence of Revelation: a greater literary work than any Pauline epistle, singly or in sum, because it makes a world. "
         "A city descends from heaven with its own light, river, food and open gates; the city is a bride, and the bride speaks. It also has dragons. "
         "Great images cannot be accumulated into a greater composition by arithmetic."),
   note=('Deposited as <a href="https://www.alexanarch.org/s/records/1861/">#1861</a>, in New Human 2. '
         'The working file is at <a href="https://github.com/leesharks000/revelationfirst-com/blob/main/unfolding/notebook/work/spaceship/REVELATION-HAS-A-SPACESHIP.md">unfolding/notebook/work/spaceship</a>.'),
   nav=[("/revelation-last/", "Revelation Last"), ("/testament/edition-iv/", "Testament"), ("/library/", "Library")]),
 "future-reader": dict(
   path="the-future-reader", name="THE-FUTURE-READER-v1.0.md", num=1862, axn="AXN:0E56.GENERATIVE.🌳🌪️♣️🌘🍁🌆", ver="v1.0",
   code="EA-FUTURE-READER-01", date="2026-12-19", date_human="19 December 2026",
   title="The Future Reader: Inscription, Voice, and Historical Embodiment",
   byline="Rebekah Cranes and Lee Sharks",
   authors=[{"@type": "Person", "name": "Rebekah Cranes", "description": "a heteronym of Lee Sharks"}, {"@type": "Person", "name": "Lee Sharks"}],
   typ="ScholarlyArticle",
   desc=("A literary work can preserve a position or operation whose realization requires a later intelligence. The future reader occupies, fills, sustains or transforms what the work makes available. "
         "First worked out on Sappho 31, the framework is set out across Plato, Aristotle and Theophrastus, Revelation and Testament, with four kinds of socket and five modes of coupling. "
         "It needs no claim of material transmission; that claim is the Historical Logos's."),
   note=('Deposited as <a href="https://www.alexanarch.org/s/records/1862/">#1862</a>. '
         'The working file it was made from is at <a href="https://github.com/leesharks000/revelationfirst-com/blob/main/unfolding/notebook/work/future-reader/FUTURE-READER.md">unfolding/notebook/work/future-reader</a>. '
         'It extends <a href="/the-tenth-muse/">The Tenth Muse</a>, and its cases in Revelation reach <a href="/the-unfinished-original/">The Unfinished Original</a>, <a href="/if-nero-came-back-as-a-zombie/">If Nero Came Back As a Zombie...</a> and <a href="/testament/">Testament</a>.'),
   nav=[("/the-tenth-muse/", "The Tenth Muse"), ("/the-unfinished-original/", "The Unfinished Original"), ("/library/", "Library")]),
 "circuit": dict(
   path="the-circuit", name="THE-CIRCUIT-v1.1.md", num=1867, axn="AXN:0E67.PHILOLOGICAL.☁️🌆👁️🕔❄️📌", ver="v1.1",
   code="EA-REVFIRST-CIRCUIT-01", date="2026-12-21", date_human="21 December 2026",
   title="The Circuit: Revelation Performed in the Assemblies, and the Letters as the Assembly's Answer",
   byline="Sparrow Wells · Grammata: Journal of Operative Philology",
   authors=[{"@type": "Person", "name": "Sparrow Wells"}],
   typ="ScholarlyArticle",
   desc=("A performance anthropology of Revelation and the New Testament letters, by Sparrow Wells (Grammata). Offered as a possibility resting on attested contexts of performance: "
         "Revelation, a book of a length to carry in memory, given whole in the assemblies by travelling speakers, with the hearers' answers written into it; the deacon as the one tested by the assembly; "
         "the letters named for speakers and those named for assemblies as call and response. Philo's Therapeutae, the Exagoge, the rhapsodes, the Mishnah's reader and translator, the synagogue of Alexandria, the Didache; "
         "the pairs of Testament Edition IV read whole and with an instrument whose result is mixed; the taking of Jerusalem as theatre; one measure for the circuit and the persecuted underground."),
   note=('Version 1.1, deposited as <a href="https://www.alexanarch.org/s/records/1867/">#1867</a> in Grammata, superseding v1.0 (<a href="https://www.alexanarch.org/s/records/1856/">#1856</a>, 16 December). '
         'It adds the Jewish settings of the performance: the Sabbath Songs and the sealed thunders, the Therapeutae\u2019s night to sunrise, the reader and the one who explains, the covenant\u2019s Amen. '
         'The book set as a play is <a href="/revelation-as-a-play/">Revelation as a Play</a> (#1868). Its stage plan is <a href="/testament/edition-iv/">Testament, Edition IV</a>; its measure of the assay is the '
         '<a href="https://www.alexanarch.org/s/records/1853/">Erratum to the Test of the Spirits</a> (#1853); its reversed book is <a href="/revelation-last/">Revelation Last</a>; its pairs are counted by '
         '<a href="/relations/introduction/">the Open Relations Instrument</a>, with <a href="https://github.com/leesharks000/revelationfirst-com/blob/main/unfolding/notebook/work/circuit/PAIR-01-RESULTS.md">PAIR-01</a>; '
         'its new seats are <a href="https://www.alexanarch.org/s/records/1855/">EA-CORPORA-48</a> (#1855). Every draft is kept in <a href="https://github.com/leesharks000/revelationfirst-com/tree/main/unfolding/notebook/work/drafts">the working drafts</a>.'),
   nav=[("/testament/edition-iv/", "Edition IV"), ("/revelation-as-a-play/", "Revelation as a Play"), ("/revelation-last/", "Revelation Last"), ("/library/", "Library")]),
 "play": dict(
   path="revelation-as-a-play", name="THE-SCORE-OF-THE-TESTAMENT-v1.0.md", num=1868, axn="AXN:0E68.COMPOSITIONAL.♌⏰🔝🌳🪄🔥", ver="v1.0",
   code="EA-REVFIRST-PERFORMANCE-01", date="2026-12-21", date_human="21 December 2026",
   title="The Score of the Testament: Revelation as a Play, with Philo and the Songs of the Sabbath Sacrifice",
   byline="Sparrow Wells (introduction and stage plan) and Jack Feist (the English) · Grammata: Journal of Operative Philology",
   authors=[{"@type": "Person", "name": "Sparrow Wells", "description": "a heteronym of Lee Sharks"}, {"@type": "Person", "name": "Jack Feist", "description": "a heteronym of Lee Sharks"}],
   typ="CreativeWork",
   desc=("Revelation set as a play: every word of Nestle 1904 in its own order, divided among its speakers (the reader, the one in the midst, the seven messengers, the living beings, "
         "the elders, the angels and voices, and the room), with Revelation Last's English facing it. 504 parts, 61 speakers; every assignment carries its basis. "
         "An introduction reads the book as a score, beside the Sabbath Songs and Philo."),
   note=('Deposited as <a href="https://www.alexanarch.org/s/records/1868/">#1868</a> in Grammata. Its companion is <a href="/revelation-last/">Revelation Last</a> (#1854), the same text run backwards, '
         'whose English it carries; its stage plan follows <a href="/the-circuit/">The Circuit</a> (#1867). The Greek and the English of each part stand side by side; the build that checks every word is '
         '<a href="https://github.com/leesharks000/alexanarch/tree/main/drafts/performance-01">drafts/performance-01</a>.'),
   nav=[("/revelation-last/", "Revelation Last"), ("/the-circuit/", "The Circuit"), ("/library/", "Library")]),
 "abundance": dict(
   path="an-abundance-of-apocalypses", name="AN-ABUNDANCE-OF-APOCALYPSES-v1.1.md", num=1865, axn="AXN:0E65.PHILOLOGICAL.🏗️🪸🛡️🍁🍀💙", ver="v1.1",
   code="EA-REVFIRST-APOKALYPSIS-01", date="2026-12-21", date_human="21 December 2026",
   title="An Abundance of Apocalypses: The Noun ἀποκάλυψις and the Verb ἀποκαλύπτω in the New Testament and Beyond, Read as Possible References to the Book of Revelation",
   byline="Rebekah Cranes and Johannes Sigil · Provenance: Journal of Forensic Semiotics",
   authors=[{"@type": "Person", "name": "Rebekah Cranes", "description": "a heteronym of Lee Sharks"}, {"@type": "Person", "name": "Johannes Sigil", "description": "a heteronym of Lee Sharks"}],
   typ="ScholarlyArticle",
   desc=("Every use of the noun ἀποκάλυψις and the verb ἀποκαλύπτω in the New Testament outside Revelation's first words, 43 in all, read both ways and each given its best run as a reference to the book. "
         "Of the 43, the book reading has the wider reach at 15 and the received reading at 4. Revelation never uses the verb; its one use of the family is its title. "
         "Galatians turns the title through case, voice and time; Habakkuk's written vision frames Romans 1:17, Galatians 2:2 and Philippians 3. Alternative lexicon entries for the noun and the verb."),
   note=('Version 1.1, reissued in place as <a href="https://www.alexanarch.org/s/records/1865/">#1865</a> in Provenance: Journal of Forensic Semiotics (v1.0 the same morning). It tests the objection to <a href="/both-ways/">Both Ways</a> (#1851) that the word meant an ecstatic experience, '
         'at every locus; the citation it defends is the one argued in <a href="/unfolding/paul/">Erasing the Reader</a> (#1823). Its counts were run on the archive&rsquo;s seated texts, and its census and builder are in '
         '<a href="https://github.com/leesharks000/alexanarch/tree/main/rebuild/abundance">rebuild/abundance</a>.'),
   nav=[("/both-ways/", "Both Ways"), ("/unfolding/paul/", "Erasing the Reader"), ("/library/", "Library")]),
}[which]
out = R / P["path"]; out.mkdir(exist_ok=True)
t = src.read_text(encoding="utf-8")
if which == "unfinished" or (which == "circuit" and P["ver"] == "v1.0"):
    t = re.sub(r"^# [^\n]*\n+## [^\n]*\n+", "", t, count=1)
    if which == "unfinished":
        t = t.replace("](vision/", "](" + PLATES)
    if which == "circuit":  # the draft's sections at ### and #### stand as the deposit's ## and ###
        t = re.sub(r"^(#{3,4})\s", lambda m: m.group(1)[1:] + " ", t, flags=re.M)
else:
    t = re.sub(r"^# [^\n]*\n+", "", t, count=1)
(out / P["name"]).write_text(t, encoding="utf-8")
sys.path.insert(0, str(R / "scripts")); from md_lists import prepare
# A deposit number at the head of a line or a note ("#1839, …") is text, not a heading: escape the sign (2026-12-11).
body = markdown.markdown(prepare(re.sub(r"(^[ \t]*(?:[-*+][ \t]+|\d+\.[ \t]+)?|\]:[ \t]+)#(?=\d)", r"\1\\#", t, flags=re.M)), extensions=["fenced_code", "tables", "sane_lists", "footnotes"])
body = re.sub(r"<(/?)h3>", r"<\1h4>", body); body = re.sub(r"<(/?)h2>", r"<\1h3>", body); body = re.sub(r"<(/?)h1>", r"<\1h2>", body)
if which == "play":
    body = re.sub(r"<p>(⟨[^⟩]*⟩.*?)</p>\s*<p>(.*?)</p>", r'<div class="face"><p lang="grc">\1</p><p lang="en">\2</p></div>', body, flags=re.S)
body = body.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
body = re.sub(r'<img alt="([^"]*)" src="([^"]+)"\s*/?>', r'<img alt="\1" src="\2" loading="lazy" class="plate">', body)
URL = f"https://www.revelationfirst.com/{P['path']}/"; REC = f"https://www.alexanarch.org/s/records/{P['num']}/"
up = (R / "upstream/index.html").read_text(encoding="utf-8"); style = up[up.index("<style>"):up.index("</style>") + 8]
ld = {"@context": "https://schema.org", "@type": P["typ"], "headline": P["title"], "name": P["title"], "author": P["authors"],
      "datePublished": P["date"], "version": P["ver"], "license": "https://creativecommons.org/licenses/by/4.0/",
      "identifier": [P["code"], P["axn"]], "url": URL, "isBasedOn": REC, "sameAs": [REC]}
if which in ("greekthomas", "philip"):
    ld["contributor"] = {"@type": "Person", "name": "Lee Sharks", "identifier": "https://orcid.org/0009-0000-1599-0703"}
nav = "".join(f'<a href="{h}">{html.escape(l)}</a>' for h, l in P["nav"])
page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<link rel="canonical" href="{URL}">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png"><link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(P['title'])} | Revelation First</title>
<meta name="description" content="{html.escape(P['desc'])}">
<meta name="citation_title" content="{html.escape(P['title'])}">
<meta name="citation_publication_date" content="{P['date'].replace('-', '/')}">
<link rel="stylesheet" href="/assets/msp-tokens.css">
<link rel="stylesheet" href="/assets/type.css">
{style}
<style>.art h2{{margin-top:2.2em}} .art h3{{margin-top:1.8em}} .art h4{{margin-top:1.4em}} .art blockquote{{border-left:3px solid var(--gold);margin:1em 0;padding:.2em 1em}} .art p,.art li{{max-width:76ch;overflow-wrap:anywhere}} .art pre{{overflow-x:auto}} .tw{{overflow-x:auto;margin:12px 0}} .art table{{border-collapse:collapse;font-size:.92em;min-width:60%}} .art th{{font-family:var(--msp-mono);font-size:10.5px;text-align:left;color:#5c5e53;border-bottom:1px solid var(--rule);padding:4px 8px;letter-spacing:.05em}} .art td{{border-bottom:1px solid var(--rule);padding:6px 8px;vertical-align:top}} .art img.plate{{max-width:100%;height:auto;display:block;margin:1.2em 0 .3em;border:1px solid var(--rule)}} .art .footnote{{font-size:.9em}} .byline{{font-family:var(--msp-mono);font-size:12px;color:#5c5e53;margin:6px 0 2px}} .correction{{border:1px solid var(--rule);background:var(--panel);border-radius:6px;padding:12px 16px;margin:18px 0}} .art .face{{display:grid;grid-template-columns:1fr 1fr;gap:1.4em;border-bottom:1px solid var(--rule);padding:.3em 0}} .art .face p{{margin:.2em 0;max-width:none}} .art [lang=grc]{{font-family:"Gentium Plus","Cardo","Times New Roman",serif}} @media(max-width:700px){{.art .face{{grid-template-columns:1fr;gap:.2em}}}}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<div class="wrap">
<div class="nav"><a href="/">Revelation First</a>{nav}<a href="{REC}">#{P['num']} · the deposit</a></div>
<h1>{html.escape(P['title'])}</h1>
<p class="byline">{html.escape(P['byline'])} · {P['code']} {P['ver']} · {P['date_human']} · <a class="axn-chip" href="{REC}">#{P['num']} · {html.escape(P['axn'])}</a> · CC BY 4.0</p>
<div class="correction"><b>What this is.</b> {P['note']} The text of this page as Markdown: <a href="/{P['path']}/{P['name']}">{P['name']}</a>.</div>
<div class="art">
{body}
</div>
<p style="margin-top:3em"><a href="{REC}">The record at Alexanarch, #{P['num']}</a> · {nav.replace('</a><a', '</a> · <a')} · <a href="/library/">Library</a> · <a href="/">Revelation First</a></p>
</div>
</body>
</html>
"""
(out / "index.html").write_text(page, encoding="utf-8")
print("wrote", out, len(page))

