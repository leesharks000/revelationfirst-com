# The Unwarranted Arrow
## Identifiability, editorial fatigue, and the foundations of literary source criticism

Working paper v0.1 · 5 December 2026 · Revelation First / Operative Philology

Draft for Lee Sharks; research assistance: ChatGPT (LABOR). Not a deposit. No archival identifier or publication status assigned.

### Abstract

Literary criticism distinguishes the direction of textual production from the existence of a textual relation only inadequately when a hypothetical act of composition is allowed to enter the description of the observed text. This paper develops an identifiability framework for textual direction, taking editorial fatigue as its first extended case. The strong form of the fatigue argument identifies a characteristic opening difference, subsequent agreement and a resulting incoherence as evidence of dependence by the less coherent work. We show constructively that the same textual states, including their independently supplied stylistic profiles, are compatible with partial revision in one direction, repair in the other, and sibling production. Twelve constructed configurations, each executed under these three histories and a coherent-restyling control, give 48 recorded production histories. Every collision is exact. The results are witnesses of nonidentifiability, not empirical frequency estimates. We also examine the Kaufman effect in Aramaic textual criticism and distinguish the observed positional distribution of forms from the process inferred to produce it. The study places these findings alongside earlier exact results on order preservation, hub-conditioned selection, and unrestricted gain/loss models. It proposes a calibration programme in which a method must recover independently documented production histories, including histories that reverse its expected polarity, before being entitled to orient disputed historical relationships. The programme is indifferent to the ultimate outcome of Revelation First: either reliable directional inference or a demonstrated limit of existing inference constitutes a scientific result.

### 1. The observational object

Two texts stand before the critic. They agree and differ. Neither agreement nor difference is intrinsically a report of the event by which it came about. The history of an operation and the record it leaves must be distinguished.

Let X be the complete observed object: textual states, alignments, local and extended contexts, externally supplied style profiles, and relevant witness evidence. Let H be a production history, including a direction if one exists, and let F(H) be its observable output. A directional property d is identifiable on a class of admissible histories if F(H1)=F(H2) implies d(H1)=d(H2). For stochastic models replace equality of observations with equality of observable probability distributions. An observation-specific certificate is possible when all admissible histories that explain that observation agree on the orientation. A statistical warrant instead concerns likelihood or predictive discrimination and requires a defensible model of error and variation. It is not logical exclusion.

A process name may itself smuggle in a direction. Calling a difference an addition already places something before the addition; calling it an omission does the converse. Calling a discrepancy fatigue places an antecedent before a later writer, supplies a sequence of editorial acts and gives a psychological explanation of the result. It is entirely legitimate to hypothesize these things. It is not legitimate to report the hypothesis as the observation that establishes it.

The four-layer architecture separates undirected relations R, executable transforms T, independently tested directional warrants D, and surviving histories H. A hypothesis arrow is not an established direction. The proposed work of science takes place in the passage from T to D. Neither the mere existence of a transform nor the absence of an objection certifies it.

### 2. What editorial fatigue claims

Mark Goodacre, 'Fatigue in the Synoptics,' New Testament Studies 44 (1998), 45–58, DOI 10.1017/S0028688500016349, begins by recognizing the reversibility of earlier arguments about Greek roughness and order. His new argument invokes unintentional failures to sustain early changes to an antecedent narrative (46). Examples include Herod's title in Matthew 14 and Mark 6, the injunction to silence in the leper episode, the absent or implicit house in Matthew 12 and Luke 5, the sower and its interpretation, and the location of the feeding in Luke 9. The argument is more demanding than simply preferring the coherent account: Goodacre appeals especially to the characteristic opening diction of the putatively secondary author and less characteristic subsequent agreements (52–54). Two double-tradition examples are used to argue for Luke's use of Matthew.

We take that stronger form seriously. Separate four propositions:

* O: an early difference, later agreement, and a local discrepancy are observed; stylistic evidence can strengthen the description.
* T: incomplete revision of one work into the other can produce O.
* M: the actual writer underwent a lapse of attention or failed to complete a particular intention.
* D: observing O warrants the orientation of the relation.

T can be demonstrated without M or D. M requires evidence about production. D requires the observable pattern to distinguish that process from relevant alternatives, at least probabilistically. The original article argues by comparative plausibility within the disputed Synoptic material; it does not supply a blinded reference population of observed literary production with independent directions and negative cases. Our literature search was targeted, not a comprehensive systematic review. We do not claim no validation of any related revision phenomenon exists.

Tobias Hägerland (2019) has challenged the inference from fatigue to the improbability of Q, including assumptions about comparable editorial behavior and the claimed absence of Matthean fatigue in double tradition. Jeffrey Stackert (2023) extends the concept to ancient revisionary composition; Aaron Koller (2024) questions the extent to which these examples distinguish scribal lapses from literary choices. These are important interlocutors, not interchangeable with a ground-truth dataset.

### 3. The regularizer's counterexample

Consider two constructed works. A begins by describing the sole exit from a courtyard as a gate. B begins with its characteristic introductory formula and describes the sole exit as a tunnel. Both conclude with the identical statement about a character locking the gate. The restrictions in the two statements make the discrepancy explicit; no judgment about the plausibility of an unstated house is needed.

A: The courtyard had exactly one exit, a gate. Mara locked the courtyard gate, its only exit.

B: Now mark this: The courtyard had exactly one exit, a tunnel. Mara locked the courtyard gate, its only exit.

Independently constructed background writing marks B's opening phrase as characteristic and A's as absent. In the forward history, A is written and B is produced by changing the opening only. In the reverse history, B is written and A is produced by repairing the early description and normalizing the introductory register. In the third history a recorded common plan generates each independently. All three yield exactly the same observable texts and style profiles. The first history is a programmed partial edit; the experiment does not purport to produce or measure a mental lapse.

Proposition 1. On any class admitting all three histories, the direction is not identifiable from the fatigue signature, even when local contradiction and characteristic diction are supplied as data.

Proof. The three constructions have identical F(H), while d(H) is respectively A→B, B→A and no direct edge. Hence the implication in §1 fails. The construction is explicit and reproducible. QED.

The style qualifier does not rescue the implication: regularization can remove an earlier author's characteristic form. A reader may reasonably think one operation more frequent than the other. That is an empirical claim about a population of production histories, not an implication of O. An observed pattern can have predictive utility despite nonidentifiability; the present result establishes the need to measure it, not that every possible fatigue-based probability model is worthless.

### 4. RUN-F01: exact collision suite

The standard-library runner run_fatigue.py executes twelve distinct local configurations (space, instrument, number, possession, time and others), with four histories per configuration. The detector uses explicit incompatible and compatible states, exact late agreement, early difference, and fixed independent background style samples. It tests both orientations, and label-swapping is asserted. It is a precise special-case operationalization of Goodacre's strong signature, not a general NLP implementation or an independent reading panel.

| Constructed history | n | Correct | Reversed | Spurious direct edge | Abstained |
|---|---:|---:|---:|---:|---:|
| Partial early edit A→B | 12 | 12 | 0 | 0 | 0 |
| Reverse repair B→A | 12 | 0 | 12 | 0 | 0 |
| Common plan, siblings | 12 | 0 | 0 | 12 | 0 |
| Coherent restyling A→B | 12 | 0 | 0 | 0 | 12 |

For each of the twelve collision groups the first three observations have identical SHA-256 digests. Their production traces are recorded in cases.json; predictions in results.csv. Given equal weight to the three histories in a collision group, any non-abstaining classifier restricted to the observations has accuracy at most one third on that group. Given just the two sequential histories with equal weight, accuracy cannot exceed one half. These are decision-theoretic bounds for the constructed design, not estimates of literary-historical frequencies. More sophisticated scoring cannot distinguish identical observations without additional information or restrictions.

The experiment is adversarial by construction. A successful empirical defence of editorial fatigue would show that real literary production often restricts the model class sufficiently for this signature to discriminate. The experimental obligation now has a determinate form.

### 5. The positional effect and the process that produces it

Koller cites Edward M. Cook, 'The Kaufman Effect in the Pseudo-Jonathan Targum,' Aramaic Studies 4 (2006), 123–132, as a more substantial case. Cook's own article is careful about the textual situation: the two surviving witnesses are close, and his tabulations use the manuscript edition. The observed distribution is not a time series of an individual scribe's activity. He investigates early clustering of linguistic forms, interprets it in terms of recurrent scribal interventions, and explicitly entertains another source or renewed archaization where the distribution is nonuniform.

RUN-F02 recomputes two published tabulations (126, 128). The two forms of the conjunction 'when' occur as 20:61, 0:54, 0:15, 6:47, 1:40, in Pentateuchal order. The two variants of 'another' occur as 9:5, 5:2, 1:6, 3:10, 1:10. The marked proportions in Genesis and Exodus combined versus the remaining three books are 20/135 vs 7/109 (14.81% vs 6.42%) and 14/21 vs 5/31 (66.67% vs 16.13%). Neither bookwise sequence is monotonically decreasing. The first variant has an early/late odds ratio 2.534; the second 10.4. No inferential p-values are supplied: opportunities are not independent random trials and this is a reanalysis of selected published examples, not a new representative sample.

A positional decline is not uniquely diagnostic of psychological fatigue. Let c_j be the probability an editing pass reaches locus j, and r be a constant probability of editing conditional on reaching it. The marginal modification probability is r c_j. A full pass with position-specific edit probability r_j=r c_j has the same one-locus marginals. Repeated starts with constant conditional editing can therefore yield the same marginal pattern as declining editing intensity. The mechanisms may differ in their joint distributions or material traces. Such additional observations should be sought rather than reading a cognitive process from the marginal trend. cook_counts.py computes a simple exact demonstration.

Cook's work deserves serious engagement as a study of linguistic distribution and text criticism. It also clarifies what remains to be tested for creative literature. Repeated transmission, stylistic variation, creative rewriting and a single writer's momentary attention are distinct processes.

### 6. Existing mathematical and empirical limits

The companion EXT-QUR-01 v0.2 contains the following executed results. Their local checksums were verified for this paper; the present draft relies on the recorded data and results and does not claim an independent re-fetch of all ancient primary witnesses.

* Kendall rank association is invariant under swapping the two orderings. A selected alignment of sixteen Joseph narrative anchors yielded tau=1; adding one displaced anchor yielded 135 concordances and one discordance in 136 comparisons. Neither statistic orients the relation.
* In the matched Joseph windows the known downstream Qur'anic narrative is shorter at 15 of 17 anchors by the chosen original-language unit counts. Hebrew word elements and Arabic whitespace units differ; this is a cross-linguistic stress case, not a Greek-prose error-rate estimate.
* Three-variable co-information separates the selected pure fork and collider models but gives a strong false fork-like signal in a synthetic correlated collider and common milieu. Selection restricted to features present at the hub makes the co-information zero by definition. An independently constituted feature universe including absences is required.
* An unrestricted binary gain/loss model admits exact reverse factorizations even when an ancestral state is polarized. In a 125-setting stress grid, a derived-feature accumulation rule gives 60 correct, 60 reversed and five abstentions. Independently justified restrictions can recover partial identifiability; numerical bounds used in the demonstration are not historical estimates.

The objects are not all of the same type. Some are exact impossibility results for specific statistics or model classes; others are empirical counterexamples to universal rules; still others are synthetic stress tests. They must not be pooled into a generic numerical indictment of a discipline.

### 7. Calibration protocol: from a candidate to a warrant

The experiment should now be conducted at the scale of actual literary production. Select a source population independently of the presence of the diagnostic. Fix aligned episodes and observation windows by rule; include null and discrepant instances. The reference histories must be warranted independently of the test, using production logs, material drafts, documented adaptation, or explicit reuse with independently supported textual states. Historical dates can be used to authenticate controls; disputed dates must not enter the detector. Broad historical precedence and direct written dependence are different labels.

Stratify source/target pairs by language, genre, dependence density and compositional process. Include known direct adaptations, purposeful revisions, regularizations, compilations, and independent siblings. For each passage, have independent readers annotate the early difference, the later shared state, the alleged contradiction, the strength of its contextual resolution, and the characteristic diction using held-out authorial material. Permit disagreement and abstention. Freeze all coding before releasing the production labels. Disagreement about whether there is a contradiction is data, not noise to be eliminated by adjudication in favor of a chronology.

Train on some literary families and evaluate on entire held-out families. No paragraph or repeated myth from one family can populate both training and test as though independent. Report orientation-specific errors, invented dependencies on siblings, false negatives, abstentions, coverage, and uncertainty clustered at family level. Evaluate conditional likelihood ratios for the signature under competing mechanisms, not simply the number of attractive examples. Compare to a chronology-free baseline. Estimate prevalence separately where the intended application permits it; an equal-weight stress suite is not a historical prior. Any claimed generalization to ancient Greek narrative needs same-language, relevant genre controls.

A parallel process experiment should collect timestamped drafts, keystrokes or successive manuscript states from consenting writers working with newly created sources. Assign partial adaptation, comprehensive repair, coherent restyling and common-source generation separately. If the claim concerns attention or fatigue, operationalize attention independently and manipulate or measure it without assuming the direction from the outcome. AI transformations are useful computational controls, not human psychological evidence. The ancient record does not have to supply the author's mental state if the goal is only a validated predictive diagnostic; the claims should be distinguished.

Positive controls include the Qur'an as a known downstream scriptural hub at the level of traditions, the John–Nonnus paraphrase for ancient Greek transformation, documented Holinshed–Shakespeare reuse, the Ovidian mixed hub, and physically documented revisions. Unresolved local edges remain challenge cases. The next constructive direction instrument is source-specific innovation nested across multiple receiving works and calibrated against independent production histories. The unit of inference is not limited to a pair of passages: it can be a whole literary system, provided its observations and model restrictions are inspectable.

### 8. The status of the received arrow

A plausible production story is not yet a directional instrument. If the proposed method works, its success must be demonstrable outside the disputed examples it was designed to explain. If it does not work, the historical argument that depends on it must be re-evaluated. Neither result decides the whole Synoptic Problem by itself.

The question is not whether an editor can fail to sustain a change. The question is whether a pattern of difference and agreement permits the critic to distinguish that occurrence from the other operations of literary composition. The historical direction must emerge from independently established constraints, not be installed in the vocabulary of the observation.

The scientific programme is therefore twofold: construct a warranted arrow wherever the evidence can sustain one, and withdraw unwarranted arrows wherever it cannot. Both are recoveries of the historical object.

### References and materials

* Goodacre, Mark. 1998. 'Fatigue in the Synoptics.' New Testament Studies 44:45–58. https://doi.org/10.1017/S0028688500016349 ; author's full text https://www.markgoodacre.org/Q/fatigue.htm (read).
* Hägerland, Tobias. 2019. 'Editorial Fatigue and the Existence of Q.' New Testament Studies 65:190–206. https://doi.org/10.1017/S0028688518000371 (abstract and reference apparatus inspected).
* Cook, Edward M. 2006. 'The Kaufman Effect in the Pseudo-Jonathan Targum.' Aramaic Studies 4:123–132. https://www.academia.edu/2122223/2006_The_Kaufman_Effect_in_the_Pseudo_Jonathan_Targum (article text inspected; counts on pp. 126,128).
* Stackert, Jeffrey. 2023. 'Scribal Fatigue in Ancient Revisionary Composition.' In Esther Eshel and Michael Langlois, eds., The Scribe in the Biblical World, 343–370. https://www.academia.edu/91891982/Scribal_Fatigue_in_Ancient_Revisionary_Composition (opening/abstract inspected; full chapter not independently read).
* Koller, Aaron J. 2024. 'The Scribal Turn in Biblical and Ancient Near Eastern Studies.' Hebrew Studies 65:151–162. https://www.academia.edu/125527519/Koller_The_Scribal_Turn_a_Review_essay_of_The_Scribe_in_the_Biblical_World_ed_Esther_Eshel_and_Michael_Langlois_and_Van_de_Mieroop_Before_and_After_Babel (relevant review discussion read).
* EXT-QUR-01, v0.1 and v0.2, working research records, 5 December 2026. v0.2 packet and checksums retained.
* DIRECTION-METHODS.md, working file v0.2, 5 December 2026. Four-layer architecture and principles.

### Reproduction

Run `python run_fatigue.py` and `python cook_counts.py` in this directory (Python standard library only). They regenerate JSON and CSV outputs. `sha256sum -c SHA256SUMS` checks the complete new packet. No access to an LLM or network required. The two experiments are exploratory, not preregistered human studies. The counterexample suite is exact by construction; it measures identifiability, not population performance. No new historical arrow has been admitted to the D layer. The empirical, blinded reference-population test is outstanding.
