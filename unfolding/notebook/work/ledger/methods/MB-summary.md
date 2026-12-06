# MB reader summary: methods sweep

Files read in full with the Read tool: #1570 AXN-0662-text.md (2,215 lines), #1572 AXN-0664-text.md (667), #1583 AXN-0673-text.md (135), #1586 AXN-0679-text.md (319), #1593 AXN-0686-text.md (745, including Appendix R `operation_axis.py` v0.5 and Appendix S `rigor.py`). I also compared the two attachment copies of `operation_axis.py`.

**Object count: 148** (#1570: 67, #1593: 33, #1572: 20, #1586: 18, #1583: 10). A script checked every quote against the line it cites. Line numbers were confirmed with `grep -n`; a few of my first readings had been one line off and were corrected.

## operation_axis.py: what it computes

Two copies:
- `data/attachments/measuring-the-operation/operation_axis.py`: v0.5, sha256 `fb9ff4d9…`, 421 lines. It matches the deposit's Appendix R.
- `data/attachments/operation_axis.py`: v0.4, sha256 `0c9b89e6…`, 337 lines.

The file needs only NumPy. It contains:
- **Tokenization.** NFC normalization first, Greek and Latin scripts, accent stripping, final sigma, long s, a table normalizing elided and movable-nu forms, and a TEI stripper that keeps the `<lem>` reading.
- **Feature families.** Short words (top 120), word-boundary character trigrams (top 400), and 2- and 3-letter endings (top 300).
- **Block profiles.** Relative frequencies per block, z-scored.
- `axis()`: first principal component and k=2 k-means over blocks, with no labels.
- `attribute()`: leave-one-text-out nearest-centroid classification with vocabulary and scaling fitted inside each fold. It returns balanced accuracy, recalls, the confusion matrix, block- and text-weighted accuracy, and the majority baseline.
- `permutation_null()`: shuffles labels at the text level.
- `p_value()`: (b+1)/(n+1).
- `compare_partitions()`: each partition against its own null, plus a bootstrap over texts of the gap between them.
- `matched_removal()`
- `project()`: trains on one corpus and scores texts it never saw.
- `localize()`: rolling-window lean along one text.
- `report()`

**Nothing in the file computes direction, order or sequence.** Every procedure is a symmetric similarity or partition measure.

The v0.4 copy still has the defects that were later fixed or withdrawn:
- the invalid difference test (`compare_partitions`, line 229);
- tokenizing before NFC normalization;
- a Latin pattern that drops the long s;
- deleting the whole `<app>`, including its `<lem>`.

The deposit itself records one defect still present in v0.5: elision normalization fails for editions that write the mark as U+1FBD (#1593 line 222).

## The 10 methods most promising for DIRECTION, ranked

1. **Completing an abandoned execution: R2, the relational form** (MB54 #1572:242; MB131 #1570:1324; MB145 #1570:2089). One text tries a procedure and declares it impossible (Theaetetus wax block, ὃ ἔφαμεν ἀδύνατον). Another keeps the machinery and supplies the missing element without citing it (De anima 424a, ἄνευ τῆς ὕλης). This is asymmetric by nature: the completing text presupposes the failed attempt. R2 states it as a rate over the available abandonments, with no Greek content. It has no denominator or base rate yet, and the school objection is conceded.
2. **Maas's shared-error principle, one level up** (MB59 #1572:287). Shared correct method proves nothing. What discriminates is a structure that could not have been passed on as doctrine, because the doctrine itself says it failed. This is the most transferable principle in these files for literary dependence.
3. **The hinge, summary and landing tests from #1583** (MB36–MB43). Look at transition grammar (μέχρι μὲν … τὸ δὲ μετὰ ταῦτα, compared with the other text's own εἴρηται/λεκτέον hinges). Check whether one text summarizes the other's results, clause by clause, as already established. Then check whether it takes up the next question, contests the other's method in that text's own terms, and ends on the other's open problems in its own rare word. These give the order of the inquiry (achieved, next, contested, unresolved) and explicitly not dates. The paper states falsifiers. This is philology rather than measurement and has no calibration.
4. **Vocabulary retention when one text is folded into another, T8** (MB98 #1570:556). This is directional by construction: how much of the source's vocabulary survives in the receiver. It already has pairs of known direction: Sappho→Longinus 100%, LXX Pentateuch→Philo 76%, LXX→Josephus 44%, Plato→Metaphysics 33%, Plato→Xenophon 0%. An **Ezekiel/Daniel→Revelation run failed on a filename glob and was never rerun.** It would need computing in both directions with size control.
5. **The transfer class, M51** (MB144–MB145 #1570:2111, 2139). For each charge one text brings against the other, test whether the accuser shows the charged property at a higher rate. Five of eight charges transfer. The μῦθος charge runs the expected way and serves as an internal control. A kill condition is stated. This gives the direction of framing (a charge made in the accuser's vocabulary and applied backwards). Anachronistic critical vocabulary, such as μεταφορ- (0 in Plato, 112 in Aristotle), is the clearest case.
6. **Directionality of technical terms and the 31-term class** (MB99–MB100 #1570:610, 602; MB102 #1570:671). The question: does a term that is loose or failing in A become technical in B (σιμόν; συμβεβηκός 2×→449×), and does any term run the other way? This was proposed and never attempted. The 31-term class would be the denominator.
7. **Monotone and non-monotone alignment** (MB89 #1570:453; MB101 #1570:618; MB90 #1570:455). This is DTW of one text's block sequence onto another's, against a shuffle null. Every Plato→Aristotle candidate stayed within ±1.2, so no order-preserving operator was found. It is the only sequence-mapping instrument in these files. Its limits:
   - alignment is symmetric, so it does not say which way;
   - it was run on block vectors of surface frequencies (what the files call the substrate);
   - it cannot see reordering;
   - the DTW null is biased upward by the path's own selection.
   An alignment that allows reordering, or uses units other than blocks, was proposed and never built.
8. **Source showing through: commentary versus independent work** (MB72 #1572:512; MB133 #1570:1366). A feature appears in B only where B is handling A's material and is absent from the rest of B. Albert and Aquinas use the naming-gap reflex only when glossing Aristotle. For Revelation and Matthew, the test is where shared features fall within each text's own material.
9. **Whether a transformation is announced, and expansion versus compression** (MB55 #1572:244; MB73 #1572:514). Matthew's fulfilment formula (ἵνα πληρωθῇ τὸ ῥηθέν) is named as the model of an announced transformation. Catullus announces three times; commentary expands its source (Aquinas 4.61×); a close transformation compresses (Sappho→Catullus). These are features of the mode of transformation with known examples, but they have no rate.
10. **The independently specified order track, the external dating check, and the method statement** (MB67 #1572:649; MB87 #1570:509; MB121 #1586:271). Define an ordering criterion without using the measured features. Check any internal order against dating evidence that does not come from style. Refinement after seeing the data is allowed; "the brake is prediction out of sample". None of these was built for order.

Strong design rules that support all of the above:
- labels fixed outside the phenomenon, with the targets entering unlabelled (M37b, M43b);
- no controls from inside the hypothesis space (M33, M36a), which directly excludes other NT texts as calibration pairs;
- the received default needs its own kill condition (M38a);
- "could" is not a likelihood (M45);
- a paired bootstrap for comparing two hypotheses on the same texts, since a difference test permuting one labeling is invalid (#1593:168, 176).

## Instruments that failed, and why

- **The whole lexical/distributional battery, M48** (F1–F9, G1–G5, coverage geometry; #1570:1971; #1572 Part II). It reads period, dialect, genre, subject and corpus size, not relation type. Four things killed it:
  - **size**: novel-vocabulary rate and **direction-uniformity** are artefacts of a small master corpus;
  - **language**: Greek word order;
  - **period and dialect**: Lysias→Isocrates beats Isaeus→Demosthenes;
  - **random token sampling** broke the block structure.
- **The direction-like statistics** do not recover known direction:
  - **G4 forward-minus-reverse asymmetry** has inconsistent signs on documented master→pupil pairs (+5.7, +1.5, −5.0; MB137);
  - **COV/REV** collapsed under contiguous size-matching (Albert→Aquinas went to 0.0).
- **Content-vocabulary complementarity, M37.** It reads topic overlap; documented succession and documented independence are indistinguishable.
- **Reception capture, M46/M47.** It occurs in every class: Freud on Sophocles shows the strongest capture of all. The attribution "rescue" was refuted, and term sets were chosen after the fact. EA-CAPTURE-01 is void because its rule was applied unevenly.
- **Ownership statistic, M18; effective rank and shared-region correlation, T4–T6; ending profiles, T1** (circular: the spurious works were partly defined by the very difference being measured).
- **The leak-deficit tests, M25.** Void: pooling homogenizes blocks. The five broken nulls (#1570:466–476) are not to be rebuilt.
- **Stylometric separation as evidence of makers, #1593.** Chatterton writing as Rowley separates from Chatterton's own verse at 0.864, as strongly as three different tragedians (0.872). The v0.2 rule "an assumed voice moves without splitting" was withdrawn as false.
- **The withdrawn difference test** (#1593:176) reduced to a single-partition permutation test.
- **Revelation on the particle-transition instrument** (M19/M20). Revelation's nearest neighbour is Mark (0.0329/0.0460, inside the same-author band), read as a shared Semitizing register. The instrument reads register as authorship.
- **The First Axis** (#1586:303) states outright: "nothing in the axis orders the texts." At the hinge seam, the passage most continuous in its inquiry is stylistically far apart.
- **The general reason given:** substrate instruments read what individuates (the files' ὕλη); only measures of operations or propositions reached the relation, and none was calibrated for direction (#1570:688; #1572 Part II §VIII).

## Calibration designs on known cases

- **The #1593 control series** (all from the deposit's tables): Aristophanes self-attribution 100%; three tragedians 0.872 balanced against a null of 0.309; Marx–Engels letters 84%; Kapital I projected from the letters at 98% of 841 blocks, later qualified as measuring consistency, not discrimination; Joyce 0.842.
- **Documented forgeries:** Chatterton run; Ireland's Vortigern and Macpherson's Ossian abandoned (genre, small sample).
- **Owed but unrun:** Ireland imitating a named author against his own acknowledged plays (the nearest thing in these files to a calibration on a known imitation direction); a two-hand corpus presented as one; Kapital II–III, edited by Engels.
- **Known pairs:**
  - Sappho 31→Catullus 51 alignment, C = 0.688 with sequence preserved; it calibrates the ceiling of closeness, not direction;
  - the T8 retention pairs (Sappho→Longinus, LXX→Philo, LXX→Josephus);
  - the M1 same-author band from Josephus only (0.0148–0.0323);
  - the 61-pair empirical null.
- **Documented relationship classes, M43/M48:** master–student pairs admitted only on contemporary documents (Wundt→Titchener, Freud→Jung, Albert→Aquinas; teaching pairs inferred from style are excluded as circular); Pessoa and Kierkegaard as documented heteronymic systems; H/S/C/I/O classes labelled externally.
- **#1586:** predictive test on 14 held-out texts with labels fixed in advance (11/12 on each of three families); blind second-reader labels (74–76%).
- **#1572:** the late validation check found agreement on 1 of 3 known-status pairs. "No measure built in this investigation was scored on known-status pairs before being applied." That panel was itself invalid under M33.

## Places I could not resolve

- **G4 "asymmetry (fwd−rev)" and the fwd/rev columns** (#1570:1931–1937): the register gives no definition of how forward and reverse were computed. Its failure as a direction signal is clear from the signs; its construction is not.
- **The T8 retention measure** is given as percentages only, with no stated method (term set, size control, direction of computation). The Ezekiel/Daniel→Revelation figure does not exist.
- **M23 DTW:** the block-content vector, the 40-block resampling and the shuffle null are not specified beyond the label. Proposed reorder-tolerant variants are not specified either.
- **Cross-references not in my files:** the completion results (Round 13), EA-COMPLETE-01, EA-SNUB-01 §§9–18 and EA-YIELD-02 are cited but live elsewhere (notebook EA-NOTEBOOK-01, PREREG-LEDGER). The base rate for abandoned-execution completion may be there.
- **Two numbers that differ by text:** #1572 ¶4 says 15 distributional features where #1570 M48 shows nine F-features plus five G-measures. The plants-and-animals exclusion is 0.547 in #1593's §5c table (line 152) but the "real removal" is 0.564 in the matched-removal paragraph (line 170). The text does not reconcile the two.
