# MC summary: #1815, The First Draft v1.1 (`data/texts/AXN-0DA2-text.md`, 1,801 lines)

Read the whole file in chunks: §§0–43 (v1.0 as seated, including the embedded v0.42 front matter), §44 (2026-11-30), Appendix A (v0.55 §§35–44), and the SPXI hash section. I skipped only the SPXI JSON kernels and the YAML keyword lists. v0.55 §35/35.1 (the retrieval-trigger literature and anchor decay) is about record visibility, not direction, so I did not extract items from it. I note it here under unresolved places.

**Object count: 123** (MC01–MC123) in `/tmp/rl/MC.jsonl`. A script checked every quote against the file: each one occurs verbatim on the line cited, all 123 pass, and no id repeats. I deduped within the file and recorded restatements in `note`.

By kind: instrument 11 · protocol 17 · test 17 · control 9 · calibration 14 · result 26 · limit 24 · principle 15. A few items arguably sit across two kinds.

## Ten most promising for DIRECTION (ranked)

1. **MC108 / MC99 / MC112 / MC115: directed rare-term uptake** (lines 1540, 1359, 1585, 1600).
   - This is the only instrument in the line that is asymmetric by design. It measures the share of y's distinctive terms (length ≥ 6, df ≤ 4) that x uses, z-scored per source.
   - Fragment → Λ scores +5.04 and the reverse +2.17. The fragment → Λ edge ranks 1 of 1,482 directed edges.
   - It is validated on documented continuations: AUC 0.937 in Greek and 0.971 in Pessoa, stable over twenty threshold settings.
   - Limit stated in the text: it measures continuation and uptake, not priority, because "a school reading its founder closely would produce the same edge."
   - On Revelation and Matthew it would show which book takes up the other's distinctive vocabulary, not which came first.
2. **MC91: the dependency protocol, v3** (line 1254; the full text is #1602). It has three columns that never substitute for one another: A, the observed correspondence; B, evidence of direction; C, exclusion of an independent common source. Column C is exactly the shared-LXX/shared-tradition problem for Revelation and Matthew.
3. **MC18–MC21: the relation typology** (lines 313, 342, 344).
   - It classifies each section of one text against the other as presupposes, continues, contests, shares or elsewhere, with every locus checked against the seated text.
   - It decided method-order at the fragment↔Λ seam. Its own hypothesis lost: the fragment stands after Λ 6–8.
   - It works per unit, so it would give a direction profile across shared Revelation/Matthew material.
4. **MC93: order fixed by connectives** (line 1266, *The Astronomers' Account*). Back-pointing τούτων, forward τὸ δὲ μετὰ ταῦτα, and ἀφ᾽ ἧς requiring its antecedent fix sequence at eight loci. The paper then refuses to convert order into direction between authors, so this is the sentence-level evidence that distributional tools cannot see.
5. **MC70: reciprocal relations are written by the later text** (line 941). A later fragment points back and an earlier one cannot point forward. This becomes a test once restated: which text carries the back-reference or the "fulfilment" pointer?
6. **MC06 and MC07: which text treats the other's content as given** (lines 154, 160). These are criticism-vocabulary and aporia-to-thesis mapping tests. Each has the received reading's inverse prediction stated in advance (MC04, the paired-inverse protocol).
7. **MC92: the aconite case returns direction against its author** (line 1258). It is the line's one validation that a direction procedure can return a result its user did not want, decided by precedence in the source (996 characters). Any new direction method should pass this kind of check.
8. **MC15: counting the source's signature apparatus inside the other text, and which signature formulae it omits** (line 263). Here the fragment carries Λ's mover/desire/actuality stems but not κινεῖ ὡς ἐρώμενον or νόησις νοήσεως. The test transfers directly, but it has to be read alongside MC17 and MC24.
9. **MC33 / MC26: scoring shared quotations for status** (lines 495, 428). The same words can carry a different status in each text, such as architecture against specimen (the Homer line). For shared OT quotations and images in Revelation and Matthew this is concrete. The file does not state a rule that turns status into direction.
10. **MC100: collation against an independent textual branch** (line 1654). It asks whether Isḥāq's Arabic, which descends from outside the surviving Greek stemma, preserves the hinge. The transferable form is to use early versions and citations as independent branches. It was not run because the edition is in copyright.

Supporting principles to carry:
- MC22: state is not position.
- MC17 / MC24: absence of the other's vocabulary is equally produced by stripping or by genre.
- MC106: "No distributional instrument can see" an argument continued.
- MC94: the teacher–pupil arrow comes from the texts it is then used to read.
- MC40: splitting a corpus at a name manufactures a teacher → pupil arrow.
- MC59: refining a hypothesis on the data is allowed; the brake is out-of-sample prediction.

## Instruments that failed, and why

- **Pilot distances (MC09, MC10).** They cannot bear on order, hand or maker-count; the pilot says so itself.
- **Frame-vocabulary count (MC05 → MC24).** The frame vocabulary is specific to the *Ethics*, so its absence elsewhere does not indicate stripping.
- **Capitalized tokens as a person→type proxy (MC32).** They pick up setting names, not agents.
- **Connective repertoire as "simpler = earlier" (MC08).** Held on counts, but it is not discriminating; abridgement or genre would produce the same.
- **Residual test of operational distance at identical topic (MC105).** Fragment ~ Λ gives z = +0.07, a null. It failed because the seam is sentence-level and frequency measures cannot see it (MC106).
- **A-priori operation labels (MC56).** The headline result was not reproduced on blind labels, because the drafter's labels had already seen the instrument.
- **Claims withdrawn after referee rounds (MC87, MC122):**
  - "the names are at chance"
  - "remove the correlate and the name is not there"
  - "an assumed voice does not split" (Chatterton splits at 0.864)
  - "the difficulty is identical"
  - `compare_partitions` was a no-op
- **Elision control (MC121).** It was reported as run but never actually ran, because a koronis bug in the tokenizer defeated the normalization. On rerun nothing moved more than 0.015.
- **Kierkegaard uptake ground truth (MC112).** *Enten–Eller* is a montage, so "adjacent parts" was false ground truth and that row was voided.
- **Wills (MC116).** No authorship test is possible: they are below the length floor, written to a genre template, and possibly dictated.
- **Splice instruments #1596 and #1597 (MC90).** Neither met the acceptance test of explanatory reach.
- **The line's own close (MC97).** "direction, at every seam" is unresolved.

## Calibration designs on known cases

- **Aristophanes** as a closed single-author corpus: 33 of 33 neighbours his own (MC79).
- **Comedy vs tragedy**: 100%, but this is register, not hand (MC78).
- **Tragedians on spoken portions**: 94% three-way, 96% four-way (MC80).
- **Marx vs Engels letters**: 84% (MC81). *Kapital* I attributed from the letters at 98%. The *Kapital* II–III test of the editor's hand was designed but not run (MC82).
- **Joyce across modes**: 0.859, or 0.842 on whole works. **Chatterton's two personae** split at the same magnitude, so the measures are mode-sensitive and author-blind (MC83).
- **Fused control**: Sophocles vs Euripides cut to the matched cell's sizes separates at 0.96, while the two names separate at 0.53–0.64 (MC85).
- **Blind discovery calibrated on blinded known cases** (MC102, MC103): two authors 92%, Chatterton 75%, target names 69%, operation 95%.
- **Pessoa and Kierkegaard**, documented single hands under constructed names: supervised 0.789 / 0.653, blind 91% / 95% (MC104). Pessoa's orthonym is the least recoverable name.
- **Calibration ladder at the seam** (MC118): the seam's 0.938 sits among the one-hand heteronym pairs, so its magnitude is uninformative about hands.
- **Uptake instrument scored on documented continuations** (MC112, MC113). This is the only calibration that bears on a directional instrument.
- **Out-of-sample prediction**: 11 of 12 held-out texts (MC61). **Instrument stability** across three feature families (MC54). **One edition end to end** (MC55).

## Places I could not resolve

- **#1596, #1597 and #1602** (splice instruments and dependency protocol v3) are only summarized here. Their internal methods, the eight loci of *The Astronomers' Account*, and the exact basis of the aconite "996 characters" direction need those deposits.
- **The uptake asymmetry reading.** Line 1546 reads the asymmetry as continuation "rather than a shared source". Line 1600 says a school would produce the same edge. The file never states a test that separates continuation by a later reader from priority, and that is the open problem for direction.
- **"Direction" in §43 (MC120)** is a vector in feature space, not literary priority. I marked it to avoid conflation.
- **The §34.1 Revelation / *De lapidibus* comparison (MC88)** touches Revelation directly but makes no dependency claim.
- **v0.55 §35/35.1** (retrieval literature, anchor decay) is out of scope for direction, so I did not extract it.
- **Figures in Appendix A** were not recomputed (§44.4), and no code for them was found, so they stand as recorded.
- **#1593's reference file** had four defects (defect 8) and needed re-deposit; whether it was repaired was not checked in this text.
