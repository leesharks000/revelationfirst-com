# Inferential Foreclosure — instrument v0.1 (working, not a deposit)

Authorial direction: Lee Sharks; implementation: LABOR. 7 December 2026.

## Estimand

Measure the visibility of a historically available, textually admissible alternative in a defined opportunity to examine it. Do not infer truth, intent, censorship, or dependence from a missing alternative. Rejection after actual examination is not absence. Distinguish the visibility of a reading from its philological warrant, its acceptance, and its consequences for the candidate source. The hypothesis is a disproportionate, directionally convergent reduction of the visibility of Revelation's possible source status.

## Coding and sampling

Unit: witness × bounded treatment × specified alternative. Freeze editions, treatment boundaries, inclusion rules, matched controls, and admissible alternatives before coding. For older witnesses eligibility requires evidence the alternative and text were accessible then (not merely conceivable now). If eligibility cannot be established, mark unknown. Full means the defined treatment, not a whole publication. A target not covered by the witness is not a zero. A source citation is not necessarily examination of the specified alternative. 

Visibility: absent (eligible, covered, no statement); mentioned (stated but no reasoned examination); examined (reasons offered for or against); adopted (explicit acceptance); unknown (unobservable). Adoption is not scored as evidence of correctness. Record evidence and locus for each code, with exact page/section, edition, link, relevant quotation or concise paraphrase, and access status. Code separate fields for local warrant, chronology imported, explicit comparison, interpretive operation, consequence, reviewer, and uncertainty. Do not force every case into an operation. Register counterexamples.

Stage 1: blind language/genre experts to the proposed chronology where feasible; give locally adequate context; elicit alternative readings and rank their local support without telling them which favors Revelation First. Record disagreements and cases where blinding fails. Stage 2: independent coders read the historical treatment, not the author's reconstruction of it, and code visibility and warrant without being told the desired outcome. Reconcile only after retaining independent records. Report coder agreement and contested cases. Stage 3: unblind and classify directional consequences, including against the hypothesis. An alternative can be absent and locally weak; report local support strata, not merely absence.

Controls: within same writer/edition and same task where possible. Compare ambiguous subject in similarly situated Greek clauses; explicit verbal identity and disputed citations between other books; organized dependencies involving Philo/Hebrews and other comparably complex candidates; marked language in other comparable Greek texts. Match for genre, chronology of access, evidence richness, length and commentary purpose. Compare source-favoring and source-disfavoring possibilities for Revelation itself. Sample editions by predefined date strata; flag derivative commentaries as genealogically clustered, not independent observations.

## Measures

Primary descriptive measure: absent / observable opportunities. Secondary: (absent + mentioned without examination) / observable opportunities. Neither alone proves foreclosure. In sealed matched pairs, report target-only absent, control-only absent, both, neither and difference in paired rates. Report by family and period. Do not pool unlike operations or treat dependent decisions as independent. For an adequately sampled dataset use clustered uncertainty or exact matched tests appropriate to the design; this implementation reports descriptive counts only. No omnibus significance claim from the four selected loci.

A stronger result needs convergence in direction across independently defined families and asymmetry against matched controls, especially where independent local readers favor or seriously entertain the omitted alternative. A null or reversed difference is meaningful; an ordinary well-supported rejection does not support the mechanism. Separate prior chronology that is independently supported from chronology derived from the contested locus. Document how a conclusion migrates into premises across the citation genealogy.

## Run

Node 18+: node audit.mjs pilot.json
Self-test: node audit.mjs --self-test

Pilot is retrospective, illustrative, single-coded; two observable examples and two unresolved seats. No controls have been seated yet, no estimate of prevalence, no causal inference. The selected pilot is not a census. The full historical study needs original commentary passages, sampled comparison treatments, and independent coding.
