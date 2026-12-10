# Calibrating for the relation under investigation

9 December 2026 · working development brief v0.1 · custody §5.19ar / queue 28  
Saved-result inspection at repository commit `7f9c36f97b2165b7eccccc3fbcf9bfbd1a8b00cb`. This brief adds no experiment, execution seal or passage observation.

## The anchors

The Muratorian Fragment says that Paul, *following the order of his predecessor John* (*sequens prodecessoris sui Iohannis ordinem*), writes by name to seven churches, and that John in the Apocalypse, though he writes to seven, speaks to all (Tregelles 1867, continuous text: *et Johannis enim in apocalebsy licet septem eccleseis scribat tamen omnibus dicit*). We take that testimony as the organizational calibration anchor and represent what it says: a relation between the two sevens, and a direction, John first and Paul following. The calibration requires an instrument to recover the relation. No measurement here is read as deciding direction, either way. The received reading, that "predecessor" names John's earlier apostleship and that the comparison defends Paul's letters to particular churches as universal, is recorded beside the witness, not in place of it.

*Corrected 2026-12-10 (custody §5.19dt): the brief formerly said that the calibration "brackets historical direction". The bracketing was of the instrument's measurements; the witness itself states a direction.*

The Fragment's Pauline sequence is Corinth, Ephesus, Philippi, Colossae, Galatia, Thessalonica, Rome. Corinth and Thessalonica each contain two letters while remaining one recipient branch. Individual addressees and Hebrews are outside this seven. This is an explicit relation between collections, not a supplied seven-pair correspondence between particular church letters. Its ordering, grouping and exclusions must remain inspectable. Source standing: custody §5.4, citing the Fragment seated for #1838; any subsequent transcription or edition change must retain that provenance.

The Galatians Generation supplies a second, compositional anchor: 109 sourced Galatians verses with 389 recorded Revelation links and named operations. These are the project's known mapping and development data. Their presence is the positive control for recovery; it does not make every edge an independently established historical dependency. Compositional candidates range over the whole of Revelation. The boundary of the seven church letters cannot be imposed as a boundary of composition.

## What the completed runs establish

| Capability | Saved result | Present standing |
| --- | --- | --- |
| Recover Pastorals and selected Synoptic affinities with A2 | UNIT-CAL-02: 24/30, passes its declared gate | Separate capability check; does not establish sensitivity to Revelation–Paul transformations |
| Recover Galatians–Revelation with the A2 unit measure | UNIT-CAL-03: median rank 20/26 both ways; zero top-three windows | Fails the relevant positive control |
| Recover a known mapped Revelation partner at verse grain | UNIT-CAL-04: LEM 0.550, SUB 0.505, SENSE 0.532 recall@20 | All pass the declared gate against shuffled mappings |
| Test the proposed architectural assignments | E6-CH-01 and E6-CH-02 retain their failed numerical gates | Vocabulary results only; set aside as tests of the frame after target-calibration failure and the church-letter boundary correction |

CAL04's null means are 0.108, 0.124 and 0.087 respectively. Its gate is recall@20 at least 0.30 and above the 95th percentile of 200 mapping derangements. Twenty of 405 candidate verses is approximately five percent. SENSE has the largest relative lift, about 6.1 times its null mean; LEM has the highest absolute recall. These are distinct comparisons.

The saved ranks and arithmetic were inspected here; the corpus experiments were not rerun. Git history contains the code-only seal commits `93e26425f95636af507591b18f4c788b88237a7b` (CAL03) and `58a114c1010b6347ace382bc37b92744aa8d78cd` (CAL04), preceding the reviewed result snapshot. Commit order documents publication order, not independent observation of execution time. The result field named `sha256_of_this_file` hashes the script, not the result file.

The contrast establishes detection at verse grain and failure of this pooled measure. It does not establish that the composition has no larger units. Nor does a shared Louw–Nida entry by itself identify TURN, INVERT or another compositional operation. Recovery of a reader-built mapping is a useful calibration result; semantic and lexical channels share annotation and source-selection dependencies.

## Queue 28: build, transfer, then survey

1. **Retain local detections when measuring a branch.** Develop the unit statistic from verse-level matches across all of Revelation. Keep the seven western address groups, their constituent letters, and their verse denominators explicit. Report letter-level results alongside branch aggregates so repeated letters do not silently determine branch weight. Preserve the local partner records rather than replacing them with pooled vocabulary.
2. **Define a hit for an unmapped text.** In CAL04 a hit means that a known mapped partner falls in the top twenty. That definition cannot be transferred unchanged to an unannotated branch: every verse always has a highest-scoring partner. Specify a score or other evidential threshold, its comparison population and its null before a prospective survey. Measure recall on known mappings and precision on adjudicated candidate pairs; an absent edge in an incomplete key is not automatically a false positive. Mapping shuffles test recovery of supplied edges; a discovery measure additionally needs a null for exceptional matches when no edge key is supplied. An unmapped work is not thereby an unrelated negative control.
3. **Develop on Galatians; freeze before transfer.** Fix scoring, thresholds, aggregation, candidate scope, treatment of ties, verse-length effects and mapping multiplicity. Pin input versions and check locator expansion, including ranges across chapters. Report misses and coverage by operation, not just a pooled success rate. Examine the SENSE recoveries without shared lemmas to determine what the meaning channel adds. Retain the original CAL03/CAL04 files unchanged.
4. **Test a second known relation.** Use a declared Matthew-generation or Thomas mapping not used to select the rule. State any previous exposure and language/reconstruction conditions. A retuned second dataset becomes development data; a further untouched set is then needed for transfer. Passing Galatians alone does not establish general sensitivity to the tradition.
5. **Survey the seven western addresses.** After transfer, run the frozen measure over the complete western population. Report counts, denominators, uncertainty, background expectations and where the partners fall: the seven letters; other explicitly defined sevenfold regions; elsewhere in Revelation. Declare those regional boundaries before inspecting the distribution. Keep the whole-book results available. Distribution describes where matches occur; a one-to-one church assignment or rotational transform requires a separate outcome and test.

The organizational anchor, compositional recovery, aggregation, and historical direction are separate outcomes. Their separation lets the Fragment guide the investigation without forcing every detected passage into a slot. New unsuccessful runs remain recorded. Instrument development can continue until the positive controls are recovered; confirmation then depends on performance beyond the material used to build it.

## Sources and continuing record

- [Custody notebook](../unfolding/notebook/work/custody/CUSTODY-RELATIONS.md), §§5.4, 5.19ar and queue 28.
- [Galatians Generation](../unfolding/galatians/generation.json).
- [CAL03 code](../unfolding/notebook/work/custody/explore/cal03.py) and [saved result](../unfolding/notebook/work/custody/explore/cal03-results.json).
- [CAL04 code](../unfolding/notebook/work/custody/explore/cal04.py) and [saved result](../unfolding/notebook/work/custody/explore/cal04-results.json).
- [Dated instrument review](INSTRUMENT-REVIEW-2026-12-09.md) and [workplan progress](WORKPLAN-PROGRESS.md).
