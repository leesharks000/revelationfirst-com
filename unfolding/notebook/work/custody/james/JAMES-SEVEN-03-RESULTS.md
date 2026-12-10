# James against all seven: the pair emerges, the order remains open

JAMES-SEVEN-03 · 10 December 2026 · exploratory instrument run and post-run reading

[Protocol](JAMES-SEVEN-03-PROTOCOL.md) · [Computed profiles/order diagnostics](seven03/analysis.json) · [Greek witnesses and development checks](seven03/run.json) · [Crown adjudication and feature audit](seven03/post-run-reading.json) · [Raw score arrays](seven03/scores.npz)

**The unmodified current instrument puts Philadelphia first and Smyrna second under the declared size-matched retrieval comparison. Both sensitivity views retain that pair. It does not recover a convincing canonical linear or circular sequence through the addresses. A newly noticed crown frame supplies a concrete candidate for preserved Smyrna material and polarity-changed Philadelphia material within Jas 1:12.**

This is an actual LINKS v0.3.1 run over 7,943 NT verse-feature records, with **all 108 James verses scored against all 405 Revelation verses**. The six upstream files and MACULA input were checksum-verified at the pinned revisions. Only the local input path was adapted before import; no upstream score, root rule, feature weight or church assignment was changed. There is no one-to-one assignment step.

## The seven-address comparison

Each James verse retains its whole-Revelation top-5% candidates, with positive boundary ties. For a church, count James verses with at least one retained candidate inside its address. Compare that count with every Revelation window of exactly the same length. The percentile below is the church’s midrank among those windows, **not mapped coverage, a p-value, or a probability that it generated James**.

| Upstream direct rank | Address | Address verses | James verses retrieving it | Same-length-window percentile |
|---|---|---:|---:|---:|
| 1 | Philadelphia | 7 | 49 of 108 | 93.7 |
| 2 | Smyrna | 4 | 34 of 108 | 92.8 |
| 3 | Sardis | 6 | 37 of 108 | 84.6 |
| 4 | Ephesus | 7 | 35 of 108 | 70.6 |
| 5 | Pergamum | 6 | 31 of 108 | 68.1 |
| 6 | Thyatira | 12 | 40 of 108 | 38.2 |
| 7 | Laodicea | 9 | 29 of 108 | 29.0 |

Longer addresses get more chances, which is why raw counts and percentiles differ. Thyatira’s 40 is not automatically stronger than Smyrna’s 34. Laodicea’s low whole-James breadth does not erase its strong, concentrated links at Jas 5:1–3 and 5:9.

Philadelphia/Smyrna remain first/second under upstream context (93.6/92.9) and under the newly specified balanced direct view without SPAN, learned weights or context (95.9/92.8). The latter is a sensitivity view, not a separately calibrated instrument. The three views share their input and many features; they are not three independent replications.

The budget is relative retrieval, not an absolute relation threshold. All rows have a nominal 21 candidates; inclusion of ties expands the observed range to 21–33 for upstream direct and 21–75 in the balanced sensitivity view. Context breaks those ties and has exactly 21 per row. The size-matched windows use each row’s actual candidates, including ties. Most retrieved candidate pairs remain outside the seven addresses: upstream direct has 371 in the letters and 1,935 elsewhere. These are candidate-pair counts, not literary coverage.

## What the instrument actually recovers

| Supplied development relation | Rank of the proposed Revelation verse among all 405, upstream direct |
|---|---:|
| Jas 1:12 → Smyrna’s crown, Rev 2:10 | 1 |
| Jas 2:5 → poor/rich, Rev 2:9 | 4 |
| Jas 2:2 → assembly, Rev 2:9 | 5 |
| Jas 5:1 → wretched rich, Rev 3:17 | 1 |
| Jas 5:3 → gold/fire, Rev 3:18 | 2 |
| Jas 2:17 → Sardis’s name alive / dead, Rev 3:1 | 1 |
| Jas 2:22 → faith/works, Rev 2:19 | 1 |
| Jas 2:3 → Philadelphia’s feet, Rev 3:9 | 87 |
| Jas 1:27 → keeping/world, Rev 3:10 | 41 |
| Jas 1:4 → Sardis’s incomplete works, Rev 3:2 | 41 |
| Jas 3:6 → Pergamum’s mouth/sword, Rev 2:16 | 367 |
| Jas 5:17 → witnesses’ rain power, Rev 11:6 | 2 |
| Jas 3:11 → sweet/bitter, Rev 10:9 | 1 |
| Jas 3:3 → horse bridles, Rev 14:20 | 1 |

The supplied relations were already known to the reader; this is recovery/development checking, not held-out validation. Some are proposed readings rather than established dependencies. The instrument sees several important anchors and bundles, while missing or weakly retrieving spatial and wider compositional relations.

Coverage includes lemma, roots, opposed roots, meaning subdomains, paired concepts, short spans, grammatical roles and labelled frame transforms. Effective contributions are uneven: across James × the seven addresses, broad meaning-subdomain evidence supplies about 46% of direct score mass, short spans 23%, roots 15%, lemmas 12%, paired roots 3%, opposition 2%, and frames below 0.1% (rounded estimates from exported weights). Thus this is more than exact-lemma matching, but it is not yet a comprehensive semantic mapping instrument.

Some high cells require rejection or qualification on reading. For example, Jas 2:25 against Rev 2:15 is largely a short-span match, with generic same-verse “likewise” and “also”; neighboring Revelation supplies stronger content than the scored address itself. The artifact retains the witness instead of silently calling that a Rahab/Nicolaitan mapping.

## A crown relation the earlier prose comparison missed

| Text | Greek core | Operation suggested |
|---|---|---|
| Smyrna, Rev 2:10 | δώσω σοι τὸν στέφανον τῆς ζωῆς | I will **give you** the crown of life. |
| Philadelphia, Rev 3:11 | ἵνα μηδεὶς λάβῃ τὸν στέφανόν σου | So **nobody takes** your crown. |
| Jas 1:12 | λήμψεται τὸν στέφανον τῆς ζωῆς | The approved person **will receive** the crown of life. |

The instrument ranks Smyrna first and Philadelphia 3:11 second for Jas 1:12. It explicitly finds a **F_NEGATE** frame between James and Philadelphia: the same verb root, **λαμβάνω**, and the same patient/object root, **στέφανος**, with negation changed. This is not merely “crown” appearing twice.

The earlier summaries described Philadelphia as crown retention and concluded that its polarity was not changed. **That assessment omitted the negative take-clause and needs revision.** Jas 1:12 is a concrete candidate for keeping Smyrna’s distinctive object phrase while affirming a take/receive predicate that Philadelphia places under negation. The candidate occurs within one verse, rather than being constructed from unrelated parts of James.

The whole transformation is larger than F_NEGATE. Philadelphia blocks an indefinite other person from taking the addressed community’s crown; James promises receipt to the approved recipient. Agents and possession differ, and contextual taking-away is not identical to legitimate receiving. James has a future-middle indicative, Philadelphia an aorist-active subjunctive; the frame code groups non-passives as active. This is a labelled partial grammatical relation, not proof that every role is retained or that James contradicts the source’s values.

A whole-NT lemma-pair check also finds **1 Cor 9:25**: athletes obtain a perishable crown. The same-verse λαμβάνω + στέφανος pair occurs at that verse, Jas 1:12 and Rev 3:11. It is therefore not unique to James/Philadelphia. The life-crown phrase remains the Smyrna-specific anchor. The post-run adjudication embeds all three Greek witnesses and their annotated frames. No historical direction is inferred.

## Ordered relationships: checks executed without a bijection

The fixed 23-section James inventory supplies reporting units. A unit can retain multiple addresses or none. For each unit, each source address is compared with all same-length Revelation windows; positive enrichment above the median is retained as a weight. No winning church is assigned to the unit.

Two models were enumerated across all **5,040 source-label orders**:

1. Linear agreement: do earlier James units preferentially relate to earlier source addresses?
2. Circular neighborhood: do adjacent James units preferentially relate to nearby source addresses on the received seven-address circle?

The primary order diagnostic uses balanced direct evidence without SPAN, context or order-trained kind weights. The instrument’s upstream views are disclosed sensitivities because their learned weights/context already use true verse neighborhoods.

| View | Linear agreement | Two-direction permutation tail | Circular-neighborhood tail |
|---|---:|---:|---:|
| Balanced direct, no SPAN — primary diagnostic | 0.0335 | 0.2496 | 0.7528 |
| Upstream direct | 0.0527 | 0.1877 | 0.7306 |
| Upstream context | 0.0671 | 0.0944 | 0.7222 |

The tails are conditional descriptive permutation results, not probabilities of the architecture or independent confirmatory p-values. They do not make either order model convincing. The primary canonical forward order ranks 629th of 5,040. Arbitrary best retrospective orders are retained in the JSON but are not adopted or used to rearrange the collection.

The profile shows interleaving and localization: early testing/endurance has Ephesus and Philadelphia material; the poor/crown cluster strongly retrieves Smyrna; the faith/works/death argument recruits Sardis and Thyatira as well as the pair; the ending’s rich/gold/door material has concentrated Laodicean matches. This is evidence to inspect for many-to-many composition. It is not yet a recovered ordered grammar. Operator-specific sequences, wider discontinuous links, or other fixed structural transforms are not exhausted by these two models.

![James’s section-by-address retrieval profile](seven03/james-seven-profile.png)

## Concrete feature gaps found

The root audit returns **πούς → πουσ** and **ὑποπόδιον → υποποδι**: they do not share a root id. The proposed foot/footstool relation is therefore missing at the root layer. A0/A1 frames also do not represent the full above/below/before arrangement or distinguish what a passage depicts from what it endorses.

The declared give/receive opposition is not triggered for **δίδωμι → διδω** and **λαμβάνω → λαμβαν** in this implementation. The source opposition table includes that relation, but the effective root keys do not activate it. Thus even the Smyrna give → James receive operation is incompletely represented. These are coverage/implementation findings, not reasons to discard the literary relations. They are recorded without patching the upstream instrument or retroactively changing this run.

## Reproduction and current standing

The protocol was written before inspecting this run’s output, but the earlier candidate passages and hypotheses were already known. Protocol and result are deposited together; no prior public seal is claimed. The original corpus and six upstream code files are pinned in `seven03/run.json`. Input attribution: CC BY 4.0, Clear-Bible/macula-greek, upstream Biblica attribution.

```sh
python james_seven03.py --macula /path/to/macula-greek-Nestle1904.tsv
python analyze_james_seven03.py
```

`james_seven03.py` validates the source hashes before importing the unmodified instrument. `scores.npz` retains all James × Revelation scores in the three views and every normalized feature-kind matrix. `run.json` retains 123 selected verse-pair witnesses and development ranks. `analysis.json` retains the complete many-to-many profile and order calculations. The reporting inventory is the continuous 108-verse partition in `JAMES-SMYRNA-01.json`; the seated James 4:8–9 boundary is also the MACULA boundary and has not been silently changed.

A separate-process replay with `PYTHONHASHSEED=0` reproduces the complete derived analysis exactly. The maximum raw score-array difference is 7.11e-15, from floating-point accumulation order. Input/output hashes and Python/NumPy/SciPy versions are retained in [verification.json](seven03/verification.json). This establishes implementation reproducibility for these inputs, not independent validation of the literary readings.

**Current conclusion:** the Smyrna–Philadelphia pair now emerges from this declared comparative retrieval run; the crown supplies a newly specified polarity/agency candidate; a collection-level order and a general differential-polarity rule remain unrecovered. The witness identification is not tested by these score rankings. No registry observations or public release totals are incremented merely by this exploratory export.
