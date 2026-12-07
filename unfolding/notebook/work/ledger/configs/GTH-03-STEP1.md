# GTH-03, step 1: the 42 NT-backoff words, re-derived

Script: `gth03_rederive.py`. Outputs: `gth03-rederive.json` (the 42, each with root, basis, Wells's root and agreement) and `gth03-thomas-greek.json` (GTH-02's Greek Thomas with the 42 replaced). TACHYON (Claude), 2026-12-07.

## 0. Why

GTH-02 filled 42 of Thomas's 2,131 content words from the NT backoff: Sahidica, the Sahidic NT © J. Warren Wells, academic use only. The author's ruling (09:09–09:13): the reasoning path to a Greek root, and the likely root, cannot be copyrighted; a work may not keep the likely Greek roots of Thomas out of downstream circulation; where it matters, re-derive with Wells as a reference. Each of the 42 is derived here from the Coptic alone. Sahidica's root is kept beside it as the check.

## 1. Method

1. **LOAN (T3).** The word is Greek written in Coptic letters. The root is read off the spelling: ϩⲟⲧⲁⲛ ὅταν, ⲡⲗⲏⲛ πλήν, and the names ⲓⲱϩⲁⲛⲛⲏⲥ, ⲥⲓⲙⲱⲛ, ⲓⲁⲕⲱⲃⲟⲥ, ⲙⲁⲑⲑⲁⲓⲟⲥ. The tagger had not marked these as loans, so they fell through to the backoff.
2. **SENSE (TS, new tier).** A native Coptic word. The root is the Greek word carrying the same sense, chosen from the word's meaning in its saying. A Synoptic parallel, where one exists, is named as a check and never used as the source.

## 2. Result

42 words, 17 lemmas. **19 agree with Wells. 23 differ, in 5 lemmas.** Every difference is a correction:

| Coptic | n | Wells (Dice alignment) | Re-derived | Why the alignment missed |
|---|---|---|---|---|
| ϩⲟⲧⲁⲛ | 19 | τοπ (Dice 0.066) | **οταν** | A Greek loan. Its own root is a function word the tagger drops, so the alignment lent it a neighbour. **P.Oxy. 654 l.7 preserves καὶ ὅταν εὕρῃ (Th 2), and P.Oxy. 655 i.22 preserves ὅταν ἐκδύσησθε (Th 37).** |
| ϩⲟⲉⲓⲛⲉ | 1 | φαρισαι | **τισ** | 'Some' (Th 9, ϩⲟⲉⲓⲛⲉ ⲙⲉⲛ ⲁⲩϩⲉ, 'some fell'). A pronoun that the alignment attached to a frequent noun. |
| ⲃⲗⲃⲓⲗⲉ | 1 | σιναπι (Dice 1.0) | **κοκκ** | 'Grain' (Th 20). It always stands beside ϣⲗⲧⲁⲙ 'mustard', so the alignment gave it its neighbour's root. κοκκ was second at 0.59. |
| ⲡⲗⲏⲛ | 1 | ανεκ | **πλην** | A Greek loan. |
| ϣⲁⲓ | 1 | επιβλη (Dice 1.0) | **καιν** | 'New' of cloth. In Mk 2:21 it qualifies the patch (ῥάκους ἀγνάφου); in Th 47 the garment (ϣⲧⲏⲛ ⲛ̄ϣⲁⲓ). The alignment took the patch for the word. ἄγναφος is the alternative root. |

The 12 that agree: ⲟⲩⲱϩⲉ ἁλιεύς, ⲱϭⲧ πνίγω, ⲥⲁϩ διδάσκαλος, ⲡⲣⲱ χειμών, ⲁⲥ παλαιός (×3), ⲧⲟⲉⲓⲥ ἐπίβλημα, ϫⲟⲟⲗⲉⲥ σής, ⲉϣⲁⲩ χοῖρος, and the four names (×7).

## 3. The Greek Thomas now

| T2 | T3 | T4-OT | TS | T4-NT | unresolved |
|---|---|---|---|---|---|
| 969 | 164 | 816 | 15 | **0** | 167 |

No root rests on Sahidica. The OT backoff (CoptOT, CC BY-SA 4.0) remains a source; Coptic SCRIPTORIUM and the papyri are CC BY.

## 4. Seen on the way, for step 2

- The same function-word slip runs through T2 and T4-OT: ⲁⲗⲗⲁ and ⲅⲁⲣ → ου, ⲇⲉ → λεγ, ⲙⲉⲛ → διχηλ, ϩⲱⲥ → σπαρτι, ⲕⲁⲧⲁ → ποι, ⲉⲃⲟⲗ → ειμι, ⲡⲉ → ανθρωπ, ⲉϩⲣⲁⲓ → κυρι. The readable reconstruction has to set every particle and preposition by grammar, not by alignment.
- ϣⲗⲧⲁⲙ 'mustard' (Th 20) is unresolved. Its root is σιναπ, the root the alignment gave to its neighbour.
- Th 47 reverses the Synoptic patch: old patch on a new garment, where Mk 2:21 and Lk 5:36 have new on old. The re-derived ϣⲁⲓ keeps the reversal visible; Wells's root erased it.
