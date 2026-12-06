# COMP-05 — results: the episode (Masoretic paragraph)

Seal: SEAL-COMP-05.md (sha256 8be4a43d783e8566…), sealed before any paragraph was mapped. Script: comp05.py. Output: comp05.json. Not committed.

The segmentation: the open and closed paragraphs of the Leningrad Codex (WLC, seated), in 23 books whose numbering Swete's seat follows, with Psalms as one field per psalm. Paragraphs per book run from 1 (Obadiah) to 210 (Isaiah). Rows in excluded books (Exodus, Jeremiah, 3–4 Kingdoms, Job, Proverbs, Daniel, Esther, Joel, Malachi, Ezra–Nehemiah, Chronicles, the books without Hebrew) leave the test: on the decisive attachment, 219 of Revelation's and 28 of Galatians'.

## 1. The scores

| Attachment | test | fields | both take | null mean | z | p (below) | **C1** | vs OTHERS z | **C2** |
|---|---|---|---|---|---|---|---|---|---|
| **decisive: received + ours (probable, certain)** | E1, verses within a shared episode | 15 episodes | 5 verses | 5.59 | −0.34 | 0.49 | **fails** | +0.71 | **holds** |
| | E2, episodes within a shared book | 10 books | 15 episodes | 10.48 | **+1.77** | 0.97 | **fails** | +2.62 | **holds** |
| received + ours (all) | E1 | 27 | 8 | 9.83 | −0.78 | 0.29 | fails | +1.51 | holds |
| | E2 | 13 | 27 | 18.10 | **+2.78** | 1.00 | fails | +2.47 | fails |
| ours alone (probable, certain) | E1 | 8 | 1 | 1.93 | −0.80 | 0.38 | fails | +1.00 | holds |
| | E2 | 8 | 8 | 4.10 | +2.17 | 0.99 | fails | +1.67 | fails |
| received alone | E1 | 3 | 0 | 0.46 | −0.75 | 0.60 | fails | +0.35 | holds |
| | E2 | 6 | 3 | 3.13 | −0.09 | 0.62 | fails | +1.83 | holds |

## 2. What it shows

2.1 **Across episodes (E2) the two texts converge, they do not part.** Within a shared book, Revelation and Galatians enter the same Masoretic paragraphs more often than chance: 15 against 10.5 (z +1.77), and 27 against 18.1 on the widest attachment (z +2.78). The NT books generally do the same with Revelation (OTHERS +2.62). The NT draws on the same episodes: the Abraham promises, the curses of Deuteronomy, the servant and new-creation paragraphs of Isaiah. Revelation's convergence with Galatians is a little weaker than with the others, so C2 holds on the decisive line and fails on the widest.

2.2 **Within an episode (E1) the overlap is what chance gives.** Given that both enter an episode, they take the same verse 5 times against 5.6 expected (z −0.34). The deficit seen at chapter grain (COMP-03: 5 against 7.33, z −1.07) mostly disappears when the field is the episode the text itself marks. The chapter null spread its draws over whole chapters. But both texts go to the same episodes within a chapter, and inside those small paragraphs a shared verse is more likely. So the chapter-grain deficit was partly the episode structure: both texts enter the same paragraph, and that alone makes a shared verse likelier than a chapter-wide null assumes.

2.3 **The author's question, answered on this segmentation.** "If galatians is citing verses of a chapter, and revelation citing others, not overmapping": they do enter the same episodes, more than chance, and within them they mostly take different verses. In 15 shared episodes they share 5 verses. But the different verses are about as different as chance makes them. The split is real as description and not significant as departure from chance. One case runs the predicted way strongly: Isa 49's servant paragraph, where Galatians takes four verses (the call, 49:1, 3, 4, 6) and Revelation one (49:2), none shared.

2.4 **Specificity (C2)** holds within episodes on every attachment: in the same episodes, Revelation meets the other books' verses more (+0.71 to +1.51) than Galatians' (−0.34 to −0.80). The steady result of the series holds at this grain too.

## 3. Where the series stands (COMP-02 to COMP-05)

| Grain | field | Revelation–Galatians z | Revelation–OTHERS z |
|---|---|---|---|
| verse, in chapter (COMP-03) | chapter | −1.07 | +0.07 |
| clause, in chapter (COMP-04) | chapter | −1.15 | +1.53 |
| verse, in episode (COMP-05 E1) | Masoretic paragraph | −0.34 | +0.71 |
| episode, in book (COMP-05 E2) | book | +1.77 | +2.62 |

- **Dependence as an overlap deficit is not shown at any grain**, and the episode grain weakens it.
- **What holds at every grain:** Revelation meets Galatians less than it meets the rest of the NT in the same places. The gap runs from about 0.9 to 2.7 z.
- **What the episode grain adds:** the two texts are drawn to the same episodes, as the whole NT is. The partition the author's ruling predicts would therefore have to be sought where they meet: within the shared episode, at clause grain, in which member of an episode each takes, and in what each makes of it. The overlap count cannot see that. The comparison of operations (the ledger's operation field; LABOR's OP-INHERIT-01) can.

## 4. Limits

Rows in the excluded books leave the test: 219 of Revelation's and 28 of Galatians' on the decisive attachment, Exodus, Jeremiah and Daniel among them. The mapping is by identity of chapter and verse; where Swete's verse division departs from the Hebrew inside an included book, a verse may fall in a neighbouring paragraph. The segmentation was unseen; the attachments were not (SEAL §5.4).


## Rerun on the repaired seats, 6 December 2026

COMP-05 rerun unchanged after the Swete and Philo seat repairs. The first run stays in git history (revelationfirst 2dbfab5). The observed counts are the same in every arm. The across-episode excess strengthens: received + ours (all) E2 z 2.78 → 3.15; decisive E2 1.77 → 2.12. The within-episode arms stay at chance.
