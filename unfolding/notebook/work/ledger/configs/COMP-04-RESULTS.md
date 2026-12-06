# COMP-04 — results: complementarity at clause grain

Seal: SEAL-COMP-04.md (sha256 c6b64b9350655…), sealed before any clause was cut or matched. Script: comp04.py. Output: comp04.json. Not committed.

**A bug, fixed before these results.** The first run's source filter let our "possible" rows into every attachment that included our layer, though the seal admits only probable and certain on the decisive line. The filter was corrected to the seal (comp04.py, comment at the fix) and the run repeated. The first run's output is kept at /tmp/comp04-buggy.json for this session. Its decisive line equalled the all-confidence line below.

## 1. The scores

| Attachment | shared fields | clauses both take | null mean | z | one-sided p | **C1** | Revelation vs OTHERS, same fields | **C2** |
|---|---|---|---|---|---|---|---|---|
| **decisive: received + ours (probable, certain)** | 23 | 3 | 5.34 | −1.15 | 0.19 | **fails** | +1.53 (17 fields) | **holds** |
| received + ours (all) | 40 | 7 | 9.84 | −1.03 | 0.20 | fails | +2.72 | holds |
| ours alone (probable, certain) | 11 | 1 | 2.33 | −0.97 | 0.29 | fails | +0.88 | holds |
| received alone | 3 | 0 | 0.34 | −0.63 | 0.69 | fails | −0.27 | fails |

Clause rule: cuts at . , · ; : ?, as sealed. 1,894 rows were assigned a clause; 367 received rows shared no stem with any clause of their verse and left the test (WH 239, Swete 1906 59, Charles 1920 50, Swete 1900 15, Burton/Lightfoot 4). All of ours were assigned.

**C1 fails** at clause grain as at verse grain. Revelation and Galatians share 3 clauses where chance gives 5.3, about one standard deviation below, z −1.15 against −1.07 at verse grain. The finer grain did not sharpen the partition beyond chance.

**C2 holds**, more strongly than at verse grain. In the same chapters, Revelation takes the clauses other NT books cite more often than chance (z +1.53 decisive; +2.72 on the widest). It takes Galatians' clauses less often than chance (z −1.15). The gap between the two, about 2.7 z on the decisive attachment and 3.75 on the widest, is the clearest result of the four complementarity runs. Revelation leaves Galatians' clauses alone in chapters where it does take what others cite.

## 2. The guard of §4.2 did not work, and why

The seal's guard removed the five verses inspected after COMP-03 from both texts' takes. Results: decisive 0 clauses against 4.95, p 0.004; widest 4 against 9.41, p 0.027. These are **not evidence**. The five verses were picked for inspection because they were the overlaps. Removing them from the takes while their clauses stay in the null's pool removes the observed overlap by construction. The guard was ill-designed, and its numbers stand only as a record of that. The honest guard is the attachments where those five verses do not decide the count. On the widest attachment, four of the seven shared clauses are outside the five verses (Gen 3:15, Isa 43:18, Isa 61:10, Jer 10:25, all from our possible rows of Galatians). There C1 also fails (z −1.03).

## 3. The shared clauses (decisive attachment)

| Clause | Text | Revelation | Galatians |
|---|---|---|---|
| Deut 13:1, clause 1 | Ἐὰν δὲ ἀναστῇ ἐν σοὶ προφήτης ἢ ἐνυπνιαζόμενος τὸ ἐνύπνιον καὶ δῷ σοι σημεῖον ἢ τέρας | 13:14 (ours) | 1:8 (ours) |
| Deut 29:20, clause 3 | καὶ κολληθήσονται ἐν αὐτῶ πᾶσαι αἱ ἀραὶ τῆς διαθήκης ταύτης αἱ γεγραμμέναι ἐν τῷ βιβλίῳ τούτῳ | 22:18–19 (WH, Swete 1906) | 3:10 (ours, certain) |
| Isa 65:17, clause 1 | Ἔσται γὰρ ὁ οὐρανὸς καινὸς καὶ ἡ γῆ καινή | 21:1 (WH, Swete 1906, Charles) | 6:15 (ours) |

The fixed rule bears out two of the three verse-splits read after COMP-03. Gen 12:3 (all the tribes of the earth / blessed in you) and Deut 10:17 (God of gods and Lord of lords / who does not regard persons) part at the comma, and neither is an overlap here. It does not bear out the third. Deut 13:1's prophet and his sign stand in one comma-unit, so Revelation's sign-worker and Galatians' messenger take the same clause. The rule was fixed before the cut, and its verdict stands against my reading as well as with it.

## 4. Where the four runs leave the partition

| Run | grain | fields | overlap / chance | z | C1 | C2 |
|---|---|---|---|---|---|---|
| COMP-02 | verse in chapter, WH | 3 | 0 / 0.77 | −1.06 | fails | holds |
| COMP-03 | verse in chapter, received + ours | 25 | 5 / 7.33 | −1.07 | fails | holds (+0.07 others) |
| COMP-04 | clause in chapter, received + ours | 23 | 3 / 5.34 | −1.15 | fails | holds (+1.53 others) |

Across grains and attachments the pattern is constant: Revelation and Galatians meet less than chance predicts, by about one standard deviation, never enough to stand alone. Revelation meets the other NT books in the same chapters at or above chance. The specificity is robust. The dependence, measured as an overlap deficit, is not established at any grain yet tried.

## 5. The next grain: episodes (COMP-05, recorded in SEAL-COMP-04 §5)

The author, 21:36: "if galatians is citing verses of a chapter, and revelation citing others, not overmapping, that also seems to me a relevant split". At chapter grain that split is already what the null scores: different verses of one chapter. The episode grain asks it of the unit the text itself marks. The field becomes the Masoretic paragraph (petuhot and setumot of the Leningrad Codex, seated as `hebrew-wlc`), a segmentation neither we nor the hypothesis made. Two questions would be scored:
- within a shared paragraph, does each text take a different part;
- across a book, do the two texts take different paragraphs of the same chapter.

To be sealed before any paragraph is mapped to Swete's numbering.


## Rerun on the repaired seats, 6 December 2026

COMP-04 rerun unchanged after the Swete and Philo seat repairs. The first run stays in git history (revelationfirst 2dbfab5). The observed counts are the same in every arm; the null means fall, so every z moves toward zero.
- Decisive, five inspected verses removed: z −2.52 → −2.51, p 0.0044 unchanged.
- **Received + ours (all confidences), five removed: z −2.00 → −1.71, p 0.0265 → 0.0572.** This arm crosses 0.05.
- Ours alone, five removed: p 0.084 → 0.123.
