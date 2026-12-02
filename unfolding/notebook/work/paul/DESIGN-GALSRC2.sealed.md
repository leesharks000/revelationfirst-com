# DESIGN-GALSRC2 — the instrument calibrated on Galatians' own citations, then every source again (sealed before any count)

Sealed 2 December 2026, before any count under it. Working file PAUL-WORKING.md, P15. Script galsrc2.py, bound to this hash. Follows DESIGN-GALSRC (82afbf82…), whose G1 failed: the instrument found the cited place at 2 of Galatians' 9 Septuagint citations. Its other results stand as they fell, but an instrument that cannot see the citations a letter makes in the open cannot be read for what else it reaches. The exemplar is the calibration point (the author's rule, 2026-09-08).

## Variants, fixed before calibration

All use the families, stop words, corpora, control and reach rule of DESIGN-GALSRC. They differ in unit and score.

- **V1** — as DESIGN-GALSRC: Galatians three-verse windows against source three-unit windows; score = Σ weights over shared families; at least 3 shared.
- **V2** — Galatians verse against source unit (verse; Philo or Josephus section; 20-word block for OCR and control); score = Σ weights; at least 2 shared.
- **V3** — as V2, score = Σ weights / √(number of families in the source unit); at least 2 shared.
- **V4** — as V3, at least 3 shared.

Weights as before: log(N/df) + log(NV/(1+NTDF)), N and df counted over the units of the variant. The control under V2–V4 is Epictetus in 20-word blocks. Under V1 it stays at 55 words.

## Calibration and selection (the rule is fixed here)

The nine citations: 3:6 Gen 15:6; 3:8 Gen 12:3; 3:10 Deut 27:26; 3:11 Hab 2:4; 3:12 Lev 18:5; 3:13 Deut 21:23; 4:27 Isa 54:1; 4:30 Gen 21:10; 5:14 Lev 19:18. A citation is found when the variant's best Septuagint place for the citing verse lies in the cited book, within two verses of the cited verse. The selected variant is the one that finds the most. Ties go to the variant whose Galatians windows are reached by the Septuagint least often (the stricter instrument). The scrolls keep thorough.py's measure in every variant (it is calibrated in #1812 and is a different instrument).

The calibration reads only the nine citing verses' Septuagint results. The reach counts below are then computed once, with the selected variant.

## Predictions (for the selected variant)

H1. The selected variant finds at least seven of the nine.
H2. Revelation reaches at least 30 of the 149 verses.
H3. The Septuagint reaches more verses than Revelation.
H4. The extant sources together (Revelation, the Septuagint, the catholic letters, Philo, Josephus, the scrolls; the OCR corpora apart) reach at least 50% of the verses.
H5. Revelation alone reaches at least ten verses that no other source reaches.
H6 (described). The verse-by-source matrix; reaches; unique reaches; the residue; and the agreement between the instrument's Revelation reach and the reading of P11.2 (verses with a row there).

A seat defect found in the first run: the Swete file tlg006 (Joshua) labels its verses "The_Old_Testament_in_Greek". It is reported and left as seated; the place labels say so.

Rulings as in DESIGN-GALSRC: Philo reported alone and with Revelation; Josephus as a source. Nothing here bears on direction. Counts are reported as they fall.
