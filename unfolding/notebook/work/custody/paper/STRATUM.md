# STRATUM-01: the reading- and writing-mediated stratum of the letters

Working file, not a deposit. Custody notebook §5.19cj. Data: `lxxstratum.json`, `lxxstratum2.py` (Septuagint rewriting); `stratum.json`, `stratum.py` (the vocabulary of writing, reading and revelation).

Lee, 2026-12-10 10:20: "excluding it means excluding the entire reading and writing mediated stratum of paul, which is a lot of it - and that is *exactly* what the tradition has done". 10:21: "that is how the settiement is maintained, across the board". 10:30: "that is not how you track reading and writing related material. any time paul is rewriting the septuagint, that is reading mediated. that is the whole point - you dont need paul to hit you on the head with im working with the books and teachings anywhere else". 10:31: "and yet paul, this tissuework of rewriting, is read predominantly thru the lens of unmediated mysticsl experience".

## The stratum is the rewriting

Reading mediation in the letters is wherever they rewrite the Septuagint, marked or not. The first version of this file counted only the words that announce writing or reading (below); that is the surface, not the stratum. The stratum is the rewriting itself.

## What string-matching can see of it

STRATUM-02 (`lxxstratum2.py`, exploratory, not sealed). Each verse of the letters is matched against every verse of the Septuagint (Swete) by shared adjacent word pairs (words of four or more letters, cut to five-letter stems, accents dropped; only pairs found in 50 or fewer Septuagint verses count). A verse's score is the most pairs it shares with any single Septuagint verse. Null: Aeschines' speeches cut into pieces of the same lengths as Paul's verses (2785 pieces). Calibration: the 74 Pauline verses carrying or following a quotation formula (γέγραπται, ἡ γραφή, γεγραμμένον).

| Shared pairs | Null rate (Aeschines) | Quotation-formula verses found | Paul (2,031) | Catholic letters + Hebrews (735) | Revelation (405) |
|---|---|---|---|---|---|
| ≥ 2 | 1.1% | 39% | 175 | 122 | 80 |
| ≥ 3 | 0.0% | 27% | 56 | 52 | 7 |

At two pairs, with a 1% null, Paul by letter: Rom 64, 1 Cor 21, Eph 22, Gal 14, 2 Cor 12, Col 10, 2 Tim 10, 1 Th 8, 2 Th 5, Phil 4, Titus 3, 1 Tim 2, Phlm 0.

**What this measures is the near-verbatim tier, and it is a floor.** Even among verses that announce a quotation, the instrument finds about two in five at a 1% null. Rewriting that transforms the wording, or the narrative without the wording (Abraham, Adam, Moses' veil, Hagar and Sarah, the wilderness in 1 Cor 10), leaves few shared pairs and is not seen. The stratum is larger than anything here, by a factor the instrument cannot state. Its unmarked finds include Rom 2:6 (Ps 61:13), Eph 2:17 (Isa 57:19), 2 Th 1:9 (Isa 2:10), and the doxology Gal 1:5, Phil 4:20, 1 Tim 1:17, 2 Tim 4:18 and Rom 16:27 share with 4 Macc 18:24.

## The surface: words that announce writing, reading or revelation (STRATUM-01)

## Definition

A verse is in the stratum if it carries a lemma of writing or reading (γράφω, γραφή, γράμμα, ἐπιστολή, ἐπιστέλλω, ἀναγινώσκω, ἀνάγνωσις, βιβλίον, βίβλος, μεμβράνα, χάρτης, μέλαν, χειρόγραφον, ἐγγράφω, προγράφω, ἐπιγράφω, ὑπογραμμός) or of revelation (ἀποκαλύπτω, ἀποκάλυψις). The wider ring adds the hidden-and-disclosed vocabulary: μυστήριον, φανερόω, ἀποκρύπτω, γνωρίζω.

## Counts, Paul (13 letters, 2,031 verses)

| Measure | Verses | Share of verses | Share of words |
|---|---|---|---|
| Lemma in the verse | 127 | 6.3% | 7.0% |
| Lemma, wider ring | 170 | 8.4% | 9.5% |
| Within two verses of a lemma | 517 | 25.5% | 25.8% |
| Within two verses, wider ring | 657 | 32.3% | 32.7% |

By lemma, verse count in Paul: γράφω 62, ἐπιστολή 16, γραφή 14, ἀποκαλύπτω 13, ἀποκάλυψις 13, γράμμα 7, ἀναγινώσκω 6, προγράφω 3, ἐγγράφω 2, ἀνάγνωσις 2, βιβλίον 2, βίβλος 1, χειρόγραφον 1, μεμβράνα 1. γέγραπται stands in 31 verses; Paul says "I write" (first person γράφω) in 18.

By letter, lemma verses: Rom 35, 1 Cor 27, 2 Cor 23, Gal 14, 2 Th 8, Eph 4, Phil 3, 1 Th 3, 1 Tim 3, 2 Tim 3, Col 2, Phlm 2, Titus 0. The four letters the standing account calls undisputed and central (Rom, 1–2 Cor, Gal) hold 99 of the 127. 2 Th has the densest stratum in the corpus (17%).

Catholic letters and Hebrews (735 verses): 38 lemma verses, 5.2%; 1 Pet and 1 John 10 each.

## What the surface counts say

Lemma verses are a small share of the text. Passages are not: a quarter of Paul's text sits within two verses of writing, reading or revelation, and a third once the hidden-and-disclosed vocabulary is counted. The stratum is concentrated where the standing account places Paul's own voice.

The census (CENSUS.md) codes the work it takes to keep each revelation locus from being a citation. The moves it finds (experience set against text, writing beside it set aside, κατὰ ἀποκάλυψιν split from κατὰ τὰς γραφάς) are not local. Each is a rule for reading the stratum. Applied, they remove from the letters the reading- and writing-mediated character of revelation in a quarter to a third of Paul's text. That is the settlement's mechanism.
