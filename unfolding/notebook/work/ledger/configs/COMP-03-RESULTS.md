# COMP-03 — results: complementarity on the full map

Seal: SEAL-COMP-03.md (sha256 3a09a761957d322c…), sealed before any null, salience or per-field result was computed. Script: comp03.py (COMP-02's machinery; attachment from received lists and our reading). Output: comp03.json. Not committed.

## 1. The scores

| Attachment | shared fields | verses both take (±1) | null mean | z | one-sided p | **C1** | Revelation vs OTHERS, same fields: z | **C2** | **C3** (Revelation more salient) |
|---|---|---|---|---|---|---|---|---|---|
| **decisive: received + ours (probable, certain)** | 25 | 5 (10) | 7.33 | −1.07 | 0.21 | **fails** | +0.07 (19 fields) | **holds** | **9 of 14** (sign p 0.21) |
| received + ours (all) | 43 | 9 (21) | 12.88 | −1.37 | 0.11 | fails | +1.10 | holds | 11 of 21 (p 0.50) |
| ours alone (probable, certain) | 11 | 1 (5) | 2.22 | −0.94 | 0.31 | fails | +1.40 | holds | 3 of 6 (p 0.66) |
| received alone | 4 | 0 (1) | 1.00 | −1.24 | 0.29 | fails | −2.08 | fails | 3 of 3 (p 0.125) |

**C1 fails** on every attachment. This time it is not for want of fields: on the decisive attachment the null expects 7.3 shared verses across 25 fields and the texts share 5. That is below chance, about one standard deviation, and well short of p ≤ 0.05. In the widest attachment (43 fields, all our rows) the gap grows to 9 against 12.9, and p falls to 0.11, still short.

**C2 holds** on the decisive attachment and on both readings that include our layer. In the same fields, Revelation takes the verses the other NT books cite at about the rate chance gives (z +0.07; +1.10 and +1.40 on the wider attachments), and takes Galatians' verses less often. So "Revelation avoids cited verses as such" does not explain the gap between Revelation and Galatians. On the received lists alone C2 fails: with four fields, Revelation avoids the other books' verses even more than Galatians'.

**C3 holds as a majority** (9 of 14 fields where salience differs, Revelation's verses the more salient). With 14 fields no sign test passes (p 0.21), and on the widest attachment the majority thins to 11 of 21.

## 2. The five verses both texts take (decisive attachment)

| Verse | Revelation takes | Galatians takes | Read |
|---|---|---|---|
| Gen 12:3 | "all the tribes of the earth" (Rev 1:7, which mourn over him; ours) | "in you shall be blessed" (Gal 3:8; WH, Swete 1900, Burton/Lightfoot) | split within the verse. Galatians drops the very phrase Revelation takes. Burton: Paul substitutes πάντα τὰ ἔθνη of Gen 18:18 and omits τῆς γῆς |
| Deut 10:17 | "God of gods and Lord of lords" (Rev 17:14, 19:16; Swete 1906, WH) | "who does not regard persons" (Gal 2:6, πρόσωπον … οὐ λαμβάνει; ours) | split within the verse: the title to Revelation, the impartiality to Galatians |
| Deut 13:1 | the prophet who gives a sign (Rev 13:14, πλανᾷ … διὰ τὰ σημεῖα; ours) | the messenger who preaches another word (Gal 1:8, "even if … an angel from heaven"; ours) | the same law, different members: Revelation the sign-worker, Galatians the messenger; Galatians also takes 13:15, the ban (ἀνάθεμα) |
| Deut 29:20 | the curses "written in this book" and the name blotted out (Rev 22:18–19; Swete 1906, WH) | "written in the book of the law" (Gal 3:10; ours, certain) | shared element: both take "written in the book" |
| Isa 65:17 | the new heaven and new earth (Rev 21:1; Charles, Swete 1906, WH) | the new creation (Gal 6:15; ours) | shared element: both take "new" |

This reading was made after the run, and it is not counted. Of the five verses scored as overlaps, three part within the verse: each text takes a different clause, and in Gen 12:3 Galatians drops exactly the clause Revelation keeps. Two share an element. Read at clause grain, the overlap would be two, not five. Chapter grain with verse units is what was sealed, so the score stands at five.

## 3. What this shows and what it does not

3.1 **Dependence (C1) is not established.** With 25 fields and enough expected overlap to test, Revelation and Galatians take the same verse somewhat less often than chance, about one z below, not significantly. The partition the author's ruling predicts is in the data at that size. A test at verse grain cannot show it beyond chance.

3.2 **Specificity (C2) is established on our attachments:** Revelation avoids Galatians' verses more than other books' verses in the same chapters. That is the result the rival could not produce.

3.3 **The grain of the partition.** Where the two texts meet in a verse, they mostly take different clauses of it. The sealed unit (the verse) cannot see that. The next test, if the author wants it, is the same complementarity at clause grain. The clauses would come from the seat's punctuation by a fixed rule, and the seal would be written before the clauses are matched. §2 above is the reason to run it, and it was found after this run; the test would have to stand on clauses it has not yet seen.

3.4 **Orientation (C3)** points the predicted way but cannot be decided on 14 fields.

3.5 **Limits.** Our layer is one reading by one model family. The readers did not know the hypothesis, and no reader read both texts. On our reading alone (11 fields) the direction of every score is the same as on the decisive attachment: C1 below the null, C2 holding. That is the check that the result is not one source's habit.


## Rerun on the repaired seats, 6 December 2026

COMP-03 rerun unchanged after the Swete and Philo seat repairs (both had read their apparatus into the text). The first run stays in git history (revelationfirst 2dbfab5). One verdict moves: under "ours alone (probable, certain)" C3 goes from not holding to holding (Revelation more salient in 3 fields, Galatians in 1, from 3 and 3), with sign p 0.31, still undecidable. The other verdicts are unchanged.
