# Reader P: summary

Range read whole with the Read tool: PAUL-WORKING.md lines 1–2168 (v0.28), OPS-MAP.md lines 1–288 (v0.2), OUTLINE-PAUL.md lines 1–159 (v0.1). All three are in /home/claude/repos/revelationfirst-com/unfolding/notebook/work/paul/.

Output: /tmp/rl/P.jsonl, **375 objects**.
- 273 from PAUL-WORKING.md, 71 from OPS-MAP.md and 31 from OUTLINE-PAUL.md.
- By kind: lexical 155, configurational 89, relational 46, count 39, structural 24, order 15, other 7.
- Every quote was checked by script: each one is a verbatim substring of one of the lines it cites. No failures remain.
- Six objects are marked superseded:
  - P110: the joints-gather-at-the-seven-letters claim, withdrawn at P13.3.
  - P124: the GALSRC run, replaced by the calibrated GALSRC2.
  - P135: map v0.1 counts, replaced by v0.2.
  - P239: Findlay's footnote, corrected at P30.3.
  - P259: "direction untouched", replaced by P31.2.
  - P263: the answer from John as witness, replaced at P31.3.
- Ids P-OM* are the OPS-MAP survey (S) candidates, 49 rows of view 2. They were instrument hits, not read, and no families are listed. The map's R rows repeat PAUL-WORKING readings and were not extracted again. Ids P-OU* are the outline.

How part files were joined: the parts were written with Write, then joined into P.jsonl by a script that ran the quote check (/tmp/rl/Pwork/assemble.py), and the parts were then deleted.

## The 10 most important relations

1. **P001 / P267 / P268: Rev 1:1 → Gal 1:12, the citation.** The same three words stand in the same order, with the case διά requires. At P31 (19:07) the author ruled that the citation is the book's priority: "if paul is citing revelation, revelation came first". This replaces the earlier disavowals of direction at lines 169, 1936 and 1994. Those disavowals concerned tense and person (DESIGN-DIR), not the order of the books.
2. **P255: the frame test (DESIGN-FRAME). All five forecasts held.**
   - Rev 1:4–6 and 22:21 frame all nine church letters and no control.
   - Galatians has 9 of the 10 opening elements, and is the only book with the full doxology in its opening.
   - The one missing element, ἀγαπ-, is held back to 2:20 (P256).
3. **P011 / P012 / P258: the prescript run, Rev 1:4–6 = Gal 1:3–5.** It is the only NT opening with greeting, the deed for sins and doxology together.
   - The doxology's wording is 4 Macc 18:24, and Revelation's κράτος is 1 Peter's (1 Pet 4:11).
   - Notebook: the received account finds Galatians' opening hard to explain; the thesis finds the doxology's wording hard to explain.
4. **P005 / P177 / P200: the curse.** Rev 22:18–19 and Gal 1:8–9 split one Septuagint field, Deut 12:32–13:5. Revelation takes "do not add". Galatians takes the prophet with a sign, raised to an angel, plus Rev 14:6's angel with a gospel. Read as "mediated" at the calibration. The sealed instrument (P208) could not see it.
5. **P053 / P182 / P201 / P210: Rev 12 (and 21) → Gal 4:4–31.**
   - Shared: ὠδίνω, the son, διώκω, the wilderness, the Jerusalem above, κληρονομέω.
   - Isa 26:17 goes to Revelation and Isa 54:1 to Galatians.
   - The instrument confirms the Isaiah division by step (b).
6. **P015: Rev 2:2 + 2:19 → 1 Thess 1:3 (FUSE).** κόπος with ὑπομονή stands in one verse only there, in a census of 69,397 units. Sealed P5a and P5b held; P5c failed.
7. **P017 / P018 / P019: Thyatira in Romans.** Rev 2:23 is split between Rom 8:27 (Revelation's verb ἐραυνάω) and Rom 2:6 (the words of Ps 61:13). There are four Thyatira hooks in Romans.
8. **P031–P036 / P043: 1 Thess 4:9–5:3 against Rev 3:7 → 4:1 → 11:12 → 12:5 → 16:17 → 20:5.** This is a forward run through Revelation. Trumpet, voice and heaven share one verse only at Rev 4:1 and 1 Thess 4:16. ἐν γαστρὶ ἔχουσα with ὠδίν stands only at Rev 12:2 and 1 Thess 5:3. It was read and not tested.
9. **P252 / P253 / P254: the order test on the generation's own places (DESIGN-ORD).**
   - Global order failed (tau 0.078). Interior order failed (−0.002).
   - Local clustering held strongly: O/E 2.43, z 10.7.
   - Conclusion: Revelation supplies the configurations and Galatians orders them. Galatians does not follow Revelation's sequence.
   - P217: by verse-word overlap (DESIGN-SEQ), Revelation does not order Galatians more than a Septuagint block of the same size does.
10. **P118: Παντοκράτωρ.** It stands only at 2 Cor 6:18 and nine times in Revelation, inside the received interpolation 2 Cor 6:14–7:1. The passage shares a dwelling and coming-out field with Rev 21:3 and 18:4.

Also important among the failed counts:
- P021: the one-to-one spine failed (S1–S3).
- P110: the joints do not gather at the seven letters.
- P208: the ancestral-field test failed 3 of 4 and is blind at step (a).
- P214 / P219: grading B3–B5 failed, and failed again on ROOT.
- P260: no future-to-past direction (D2–D4 failed). The measured "direction toward address" (P262) concerns tense and person, not the order of the books.
- Reception, P248 / P249: R1–R4 held. Seven commentators cite Rev 1:1 at Gal 1:12, each for the case, none as the thing cited.

## GALATIANS-GENERATION.md: the structured files

There is **no structured file of the generation rows themselves.** The per-verse Greek, received reading, source, operation and standing exist only as prose in GALATIANS-GENERATION.md. The nearest structured derivatives, all in the same folder:

- **anc.json → `verses`**: 149 rows keyed by Galatians verse. Parsed from the generation by anc.py, run 2 (P21).
  - Fields: `standing` (sourced 109 / candidate 31 / residue 9), `places` (Revelation places named), `reach`, `best`, `agree`, `lexical`, `configurational`, `operative`, `discriminating`, `rev_ratio`, `other_ratio` (by corpus).
  - Also top-level `fields`: the C1–C6 and N fields per intermediary, with anchors, gal, shared, places, kept, reopened, reading.
- **ord.json → `places`**: 149 rows keyed by verse, each `{R: [Revelation verses], LXX: [Septuagint loci]}`. This is the audited extraction of P27, reproducing 139 verses with Revelation named and 28 with the Septuagint named. The audit sits under `audit`.
- **ops_map.json**: a list of 237 relations with fields `locus`, `kind`, `source`, `place`, `what`, `ops`, `note`.
  - By kind: reading (P11.2) 101, reading (P16) 51, reading (P16) candidate 7, survey (galsrc2, V3) 77, joint transform (P13) 1.
  - It predates the generation (OPS-MAP v0.2), so it is not the generation.
- **gal_whole.json** (`lemmas`: 26, `text`: 55) and **gal_read.json** (`lemmas`: 22, `lxx`: 4, `text`: 38): lemma distributions and verse texts that support the P8 and P11 readings, not generation rows.
- **dir.json → `H_lists`**: verse lists only.

## Not resolved

- **Two reach figures for the P11 reading.** Line 591 says about 68 of 149 verses; line 880 says about 60. Both are recorded (P092, P125).
- **Loci not given in the notebook.**
  - The κράτος doxology in Jude and 1 Timothy (P013).
  - The Isaiah locus of the "stone" texts (P102).
  - The hearing refrain's verses at P16.3. They are given later, at line 1867.
  - The scroll lines of 4Q504 and 1Q14 at line 931. They are given in OPS-MAP.
- **Uncertain readings.**
  - Rückert's parallel, read from OCR "21ll; Xn, 1", is unclear between 2 Cor 12:1 and Rev 1:1.
  - Lipsius's critic who would strike the words: the siglum is cut in the OCR.
- **Items marked from memory by the notebook** carry "from-memory" in their test field: Deut 4:2/13:1 at first, Daniel and Zechariah at 1 Thess 4, Rev 11:15, Rom 11:26–Rev 7:4, the Phil 3:14–Rev 4:1 link, and the received seams.
- **Not extracted.** Commentary-corpus inventory lists with no locus relation (P24.1), and the run-repair notes (P22.6).
