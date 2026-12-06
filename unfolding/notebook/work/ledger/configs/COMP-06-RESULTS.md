# COMP-06 — results: what each text makes of a shared episode

Seal: SEAL-COMP-06.md (sha256 2710d7b3b15887a2…), sealed before any verse was coded. The instrument hashes were fixed in the seal and confirmed unchanged at scoring: coding sheet 79def2f7…, key bdf91c37…. Coders: two, independent, blind to references, to the NT and to which verses are taken (each opened only the codebook and the sheet, by their own report). Codes: `map/coding/coder-A.tsv`, `coder-B.tsv`. Script: comp06.py. Output: comp06.json. Not committed.

## 1. The coders

Agreement on the 600 verses: 84.3% raw, Cohen's κ 0.776. They differ most on IMAGE: A codes 26 verses IMAGE, B 54. Where A writes EVENT, B more often writes IMAGE or ADDRESS.

| | IMAGE | PROPOSITION | EVENT | ADDRESS |
|---|---|---|---|---|
| coder A | 26 | 194 | 248 | 132 |
| coder B | 54 | 201 | 194 | 151 |

## 2. The scores (decisive attachment: 15 shared episodes; Revelation takes 26 verses in them, Galatians 22)

| | coder A | coder B |
|---|---|---|
| Revelation's taken verses | PROPOSITION 16, EVENT 5, IMAGE 4, ADDRESS 1 | PROPOSITION 15, IMAGE 7, EVENT 3, ADDRESS 1 |
| Galatians' taken verses | PROPOSITION 12, ADDRESS 7, EVENT 3 | PROPOSITION 11, ADDRESS 8, EVENT 3 |
| S (Revelation–Galatians), permutation p | 0.084, p 0.086 | 0.192, **p 0.014** |
| S (Revelation–OTHERS) | −0.072 | +0.080 |
| Revelation IMAGE vs base rate | 4/26 vs 4.3%, **p 0.025** | 7/26 vs 9.0%, **p 0.007** |
| Galatians PROPOSITION vs base rate | 12/22 vs 32.3%, **p 0.026** | 11/22 vs 33.5%, p 0.081 |

- **C1 (role partition, p ≤ 0.05 on both coders): fails.** It holds on coder B (p 0.014) and not on coder A (p 0.086). The seal requires both.
- **C2 (specificity): holds on both coders.** Revelation's contrast with Galatians (0.084; 0.192) exceeds its contrast with the other NT books in the same episodes (−0.072; +0.080).
- **C3 (beyond genre): holds as stated on both coders, against the base rate of all 600 coded verses.** *Narrowed after LABOR's COMP-AUDIT-01 (6 December), checked here by rerun:* the base rate of all 600 verses does not control for genre. Against each shared episode's own composition, Revelation's IMAGE lean holds on coder B only (p 0.012; A p 0.107). Galatians' PROPOSITION lean holds on both coders for the wider attachment (p 0.022, 0.006) but on neither for the decisive one (0.054, 0.087). Galatians' ADDRESS disappears. Every lean stays in the predicted direction. In shared episodes Revelation takes images at three to four times the base rate (significant on both), and Galatians takes propositions at about one and a half times the base rate (significant on A, p 0.08 on B).

Widest attachment (27 episodes; 48 and 40 verses): S 0.108 (p 0.20) on A, 0.188 (p 0.036) on B; C3's shares hold on both, all four p < 0.02.

## 3. What it shows

3.1 **The predicted direction is present on every reading, and C1 does not clear its bar.** In episodes they share, Revelation leans to images and Galatians to propositions more than chance and more than the rest of the NT. On one coder that clears p 0.05 and on the other it does not. A two-coder rule was sealed, and the test fails it.

3.2 **This is a lean, not a partition.** Revelation's taken verses in the shared episodes are mostly propositions: 16 or 15 of 26. The vision takes the promises, curses and statutes too, and takes the image more than anything else in the NT does. Image against proposition is a difference of proportion inside a shared field. It is not a clean division of the field.

3.3 **Galatians takes address as well as proposition** (7 or 8 of 22): oracle, summons and blessing spoken to someone, which an argument can cite as speech. Revelation hardly takes address at all in these episodes (1 of 26).

3.4 **The coders' disagreement is itself a finding for the instrument.** Whether a verse "presents something that can be pictured" or "narrates what happened" is where trained readers part (A 26 IMAGE, B 54). A finer test needs the category split before coding (object described / scene enacted), not after.

## 3a. After LABOR's audit (COMP-AUDIT-01, checked here, 6 December)

- **The main statistic reproduces exactly** by complete enumeration: decisive A p 0.0861, B 0.0136. LABOR's script, rerun here on our own files (input blob hashes match), gives LABOR's results.json exactly.
- **C1 is fragile under leave-one-episode-out on A.** p ranges 0.035–0.190, and 1 of 15 omissions clears 0.05. **On B it is robust**: 0.004–0.043, 15 of 15. Leaving out all of Isaiah takes B to 0.056.
- **The sign of COMP-05's overlap deviation depends on the null.** The observed 5 shared verses in shared episodes sit against 5.59 expected under our salience-weighted null, 3.34 under uniform selection within each episode (recomputed here independently: 3.34), and 2.73/2.76 under selection conditioned on each text's role counts. A fitted model of salience and role together is owed before "less overlap than chance" can carry any weight.

## 4. The series, COMP-02 to COMP-06

| Run | what is compared | Revelation–Galatians | Revelation–OTHERS | C1 | C2 |
|---|---|---|---|---|---|
| COMP-03 | verse overlap in chapter | z −1.07 | +0.07 | fails | holds |
| COMP-04 | clause overlap in chapter | z −1.15 | +1.53 | fails | holds |
| COMP-05 E1 | verse overlap in episode | z −0.34 | +0.71 | fails | holds |
| COMP-05 E2 | episode overlap in book | z +1.77 | +2.62 | fails | holds |
| COMP-06 | role of what each takes, in episode | S 0.08–0.19 | −0.07–+0.08 | fails (one coder of two) | holds |

The specificity is the stable result of the series. At every grain and in every measure, Revelation and Galatians stand apart more than Revelation and the rest of the NT do in the same places. In COMP-06 they also stand apart in what they take, in the direction the author's reading of the fields predicted. The dependence the author's ruling would infer from a clean partition is not established. The two texts share episodes, take different verses at about chance, and take different kinds of verse at a rate near the threshold.
