# The Ground Under the Building

## Talos Morrow: grounds and operations for *The Unfinished Original*

The Morrow layer, working v0.3: the Codex draft of 10 December (v0.1–v0.5, branch `codex/talos-inferential-honesty-20261210`, merged at b99817a), moved under `custody/morrow/` and transformed in place onto the two-sided grid (custody notebook §5.19el). Prepared under Lee Sharks's direction. This is a proposed additional voice in the edition, not an independent historical witness or a deposited work. The subject edition is Alexanarch #1842, v1.2, pinned in `source-manifest.json`.

### The commentary's task

Every consequential sentence has somewhere it stands. A quotation stands on a witness. A reading stands on an encounter between passages. A calculation stands on inputs and operations. A historical conclusion stands on an argument that connects those findings to a production history. A plate also stands on a rule: what its arrangement realizes and what the arrangement leaves undecided.

This layer gives those places addresses. From the vision, enter the argument. From the argument, enter the passage or computation. From a result, enter its design, inputs, outputs and calibration. At every passage between them, locate the operation that licenses the next step. A claim under challenge should lead to the exact disputed bridge and the evidence that could change it.

Feist walks the building. Sigil locates words and witnesses. Trace follows custody. Vox distinguishes the churches' decisions. Talos draws the ground under each of their steps. Their contribution is a navigable account of where the work is argued and computed, what each operation takes as given, and what later conclusions use it.

### What the review contributes

The immediate bases are [Critique of Pure Inference, #1766](https://www.alexanarch.org/s/records/1766/) §§3.7–3.21 and 9.1–9.12; [The Unwarranted Arrow, #1834](https://www.alexanarch.org/s/records/1834/) §§1.1, 7, 11 and 16; [Who Benefits from Bad Inference?, #1802](https://www.alexanarch.org/s/records/1802/) §§21–22; and the argument and data directory of [Does the Way We Read the Epistles Make Sense?, #1839](https://www.alexanarch.org/s/records/1839/). Exact pinned text identities and reading scopes accompany the source register.

The specification below adapts those works into this edition's commentary. Its data structure and interface are proposals developed here; they are not reported as an existing calibrated inference engine.

### The unit and the route

A paragraph is a navigational address. Its component assertions are the eventual unit of evidential assessment. A single paragraph can contain a located quotation, an interpretation, a numerical result and a historical conclusion; these require separate routes even when they occupy one sentence.

The route displayed to a reader is:

**Where stated → where argued → witnesses or inputs → operation → output → conditions of use → affected claims.**

Only the relevant branches appear. A finite combinatorial proof does not acquire an experimental obligation merely because another entry reports an experiment. A narrative design instruction is assessed as an instruction; any accompanying claim that it recovers an ancient design has a historical route of its own.

For a computation the route includes the exact script/version, input identities and normalization, parameters, seed if used, unit of analysis, outputs, dependency structure, development exposure, calibration and transfer domain. A results report and an actual rerun are separate events. A checksum verifies bytes; it does not adjudicate interpretation.

### Formal object

Let the commentary be a typed graph \(G=(V,E)\). Nodes include editions, passages, claims, arguments, operations, protocols, executions, outputs, calibration objects, rival histories and corrections. An inference is represented explicitly as a node with a **set of premises**, a rule, assumptions, scope and conclusion. Its incoming citations are not independent votes.

An inferential record has the form:

\[
I=\langle P,r,A,D,c,W,U\rangle,
\]

where \(P\) is the premise set, \(r\) the operation or rule, \(A\) its assumptions, \(D\) the domain, \(c\) the conclusion, \(W\) the located warrant for the application, and \(U\) its unresolved alternatives or conditions. This is bookkeeping for an inspectable argument, not a universal decision procedure.

Edges say what actually occurred: quotes, reports, interprets, calculates-from, uses-as-premise, tests, calibrates-on, derives-from, challenges, supersedes. **A navigation link has its own type.** It cannot silently become an evidential-support edge. A source's assertion of dependence remains a reported-dependence node until the dependence argument is inspected.

The critical distinction for direction follows Talos's methods paper. For a declared admissible class of histories \(C\), observation map \(F\), and direction \(d\):

\[
F(h_1)=F(h_2)\implies d(h_1)=d(h_2)\quad(h_1,h_2\in C).
\]

An identified direction requires that condition. A calibrated discriminator instead owes its demonstrated error behavior in its declared domain. A comparative historical argument owes its rival histories, constraints and bearings of evidence. These are different claims and receive different records.

### The card behind a sentence

| Field | What the reader can inspect |
|---|---|
| Statement | Exact edition, block, line range and hash; eventual subclaim span |
| Kind | Textual observation, reading, proof, measurement, historical argument, construction or reception claim |
| Argument | Precise section or notebook row where the step is developed |
| Witness | Edition and native locus; original wording and receiving passage kept distinct |
| Operation | What is preserved, changed, selected, aggregated or inferred |
| Computation | Protocol, code, inputs, parameters, output and execution identity |
| Calibration | Known cases, exposure, controls and demonstrated transfer range |
| Dependence | Shared witnesses, reused columns, derivative reports and disputed independence |
| Comparison | Each rival's constraints and evidence; the same standards applied to all |
| Entitlement | What this route supports in its domain; no aggregate confidence badge |
| Open step | The exact unresolved comparison, witness or computation |
| Consequences | Which conclusions use the step; which survive its correction |

The accepted account receives the same card when it enters as a premise or rival. Its conventional standing is recorded as reception, with the argument for its historical claims separately located. A challenger does not owe exhaustive proof before the received explanation owes its own grounds.

### Computational inferential honesty

Every reviewed entry requires a paired comparison: what the proposed account's grounds support, what the received account's grounds support, and which received transition those grounds do not supply. A list of uncertainties attached only to the proposed architecture fails the data contract. No default historical account is exempt from its own inferential obligations.

The checker makes obligations executable on declared inputs: relation does not alone orient dependence; a bounded negative assignment does not confirm a rival chronology; canonical position does not date composition; experiential interpretation does not exclude reading mediation; and reused data do not become independent replication. A supplied warranted bridge can change the finding. Interpretation and adequacy of the supplied grounds remain inspectable judgments.

These checks withdraw a particular entitlement where its grounds do not supply it, preserve findings that survive, and locate the argument that could earn a stronger conclusion. They neither force an agnostic verdict nor assign equal probabilities to rivals. The comparative ledger records actual bearings of evidence.

Role-exchange controls run the same declared inference under received, Revelation First, institutional and unpopular labels. The output must remain invariant where the label supplies no evidence. Legitimately bounded conclusions are controls too. A machine detecting unfamiliarity or ambition has not thereby detected an inferential defect.

### How this differs from another summary

The card at §2.8 opens the Thomas generation at its reconciled count and then at the sayings. It preserves weak and unlocated units beside the checked readings. The card at §9.11 opens SEVEN-01's report, raw result and scorer, preserving reuse of PERG-01. The card at §9.9 opens the body-level argument and distinguishes that argument from the instruments that failed directional calibration. The card at §9.8 sets each instrument at its standing: the sealed order result, and the exploratory link result note 26 cites, recorded as what a link instrument saw (CR 5.19cv).

An ordinary hyperlink can carry a reader to a paper that mentions a subject. Talos's route specifies which passage performs which inferential job. A paper linked as a historical argument cannot be silently counted as an independent experiment. The commentary therefore records both the link and the relation the link is offered to establish.

### Corrections travel through the map

Changing a source, interpretation or input marks the routes that depend on it for review. An independently supported route remains available. Mechanical invalidation means “this route's checked identity changed”; a historical judgment still needs reassessment. Corrections keep their earlier states, dates and reasons.

For the custody claims, extend the record using #1802's audit: authority, allocation, beneficiary, control, notice and repair. A documented interpretive transfer is distinct from a demonstrated policy, and each from a measured material consequence. An interested position is not evidence of a hidden motive. The annotations should expose these relations where the source record permits them.

### Realization in this first build

`reader.html` is a self-contained local reading surface. The full subject text has addressable blocks, original note links, and a route at each block. Forty-eight paragraphs have specifically reviewed paired commentary routes, including every numbered paragraph in §§1–4. All remaining blocks retain their declared notes and section navigation, explicitly labelled as not yet semantically audited. No block is silently counted as grounded merely because it has a link.

`topography.json` carries the same edition blocks, precise source locators, typed routes, dependency links and scoped validation checks. `COVERAGE.md` reports address coverage separately from reviewed paragraph routes and clause-level grounding. `source-manifest.json` carries forty-four pinned source files with Git blob identities, SHA-256 and reading scopes. `build.py` reproduces the outputs from those exact files. `fetch_sources.py` can retrieve those public pinned files before the build; the repository corpus texts are not republished as a new corpus bundle.

The tests verify source identities; internal addresses and references; enumeration of the three Gospel pairings; consistency of the reported SEVEN-01 residual with its rounded matrix; preservation of repeated register IDs; required paired accounts; and label-invariance of declared inference rules. They do not rerun the historical experiments, re-collate ancient manuscripts or certify the architecture. The forty-eight cards are inspected routes, not a declaration that forty-eight whole paragraphs have been proved.

### Completion of the full commentary

The unit inventory supplies the finite work queue. Split mixed paragraphs into consequential subclaims; replace navigation routes with located argument/passage/computation edges; retain counterarguments and alternative readings at the same loci; resolve edition-specific primary text addresses; and link each recorded output to its execution and calibration. Captions, notes and unnumbered prose remain in that queue.

For completion, every load-bearing subclaim must have either an inspected route at the kind of warrant it asserts, an explicit construction rule, or a precisely identified open step. “Unverified” alone is insufficient. The record must say which witness, comparison, computation or inferential bridge remains to be inspected. Coverage then measures a completed navigational and evidential apparatus, not unanimity about the thesis.

The resulting reader should be able to disagree with the vision at an exact place and reach the materials that make the disagreement answerable.

### Reproduce

Python's standard library is sufficient for source retrieval and the build:

```sh
python3 fetch_sources.py
python3 build.py
```

Then open `output/reader.html`. The optional local interaction check needs Playwright and Chromium:

```sh
python3 check_reader.py --browser /path/to/chromium
```

The recorded check used local Chromium at desktop and emulated-phone dimensions. The editable source files, generated commentary, coverage report and checks are served from the revelationfirst notebook at `custody/morrow/topography/`. The deposited book is unchanged. The pinned sources are fetched or staged into `sources/`, which is not committed.

### Codex draft v0.2: the foundational tranche

All numbered paragraphs in §§1–4 now have paired routes. Primary checks reproduce the robe-word count, distinguish lampstand from lamp, retain the writing-command verses, and check the Mark/Luke conjunction within the declared nine-letter cohort. The complete NT also contains the conjunction in 2 Timothy and Philemon, outside that cohort. Philo's native lines locate the six-and-one arrangement, dividing Logos and unmeasured lampstand, with original licensing retained. The textual checks strengthen the grounds they actually inspect.

The expanded Muratorian route distinguishes component-letter priority, collection history and seven-church corpus priority. The received account must establish the configuration it invokes; earlier components do not supply that configuration automatically.

A bare Boolean cannot now certify a bridge. The checker requires inspectable premises, rule, domain, assumptions, conclusion kind and warrant locations, and returns a registered bridge for review. This keeps the checker from laundering a declaration of warrant into warrant. Source-change review reaches are computed through the explicit dependency graph; unaffected routes remain available.

Reproduce all textual checks with `python3 verify_primary.py` or the complete build. No historical experiment has been rerun.

### Codex draft v0.3: the eastern front

All numbered paragraphs in §5 now have paired routes. `EASTERN-REVIEW.md` gives the substantive findings and exact remaining witness work. `east_checks.py` verifies native passages and six inventory alternatives; its output is `output/east-checks.json`. The reader shows the count alternatives as a table, alongside expandable primary text. Hebrews/Barnabas grouping and a distinct lower Barnabas candidate are kept as alternatives: grouping them and adding Philip leaves six occupied branches, not seven.

Direct Eusebius, Tertullian, Barnabas, Polycarp and Muratorian routes replace indirect pointers where inspected. Printed editorial cross-references are distinguished from ancient citation, and native sectioning is retained. The historical conversion claim and the received claim of original completeness are separately exposed to their required warrants. Four additional inferential boundaries bring label-exchange checks to 76 over 19 fixtures.

The 26 retained source identities, 58 paired routes and full §1–5 routing coverage are reproducible. Clause-level grounding and remaining primary witness work are still explicit. No historical experiment or live deployment is claimed.

### Codex draft v0.4: Gospels, twelve and wheels

Every numbered paragraph of §§6–7 now has paired routes. `GOSPEL-REVIEW.md` distinguishes primary occurrence checks, authored narrative-role comparisons and formal placement results. `gospel_checks.py` reproduces these bounded checks; it explicitly disclaims an exhaustive relational mapping or direction test. `gospel_visual.py` renders the selectable pairing figure and its standalone SVG.

With book identities held fixed, the pole-to-corner relocation changes the opposition matching. It therefore cannot be a rigid rotation. The twelve counts lateral positions under two six-plus-one premises, alongside two shafts, not twelve recovered book identities. A frontage result stays attached to the document/name grouping that produced it. Irenaeus supplies direct ancient fourfold interpretation without independently certifying each received production claim.

The reader preserves the Matthew 12:42 counterexample to the notebook's earlier south-absence claim and the transcription anomaly at Numbers 2:3. The source book is unchanged. Thirty-two retained source identities and 71 paired routes are checked, with 92 rule-label exchanges. No historical experiment has been rerun.

The 33 computation routes are first-class graph edges: each has a result artifact, resolving JSON pointer, result kind, producer hash, output hash and frozen input source identities. The reader links to the result and reproduction code. `computation_change_review_index` propagates review through declared dependencies, without converting a changed result into an automatic historical retraction. Artifact links are shipped beside the reader as well as at the draft root.

### Codex draft v0.5: open headings, measured argument and custody

Every numbered paragraph in §§8–10 now has paired routes. `CUSTODY-REVIEW.md` gives the substantive findings. `custody_checks.py` locates the Josephus, Tacitus, Hippolytus and Dionysius witnesses, reaggregates saved PHR/CONSTRAIN/FRAME output, and retains the typed comparative operations. It does not replay the original scoring or infer an ancient maker from a textual relation.

The reader gives §9.8 its differentiated eastern intervals and separate internal-Revelation ordering result. Four primary institutional inspection records in `web-observations.json` state catalogue versus image inspection explicitly. The proposed historical conversion and the received claims of original completeness, independently authenticated events and source ineligibility all retain their required bridges.

The checkpoint has 95 paired routes, 55 exact computation routes, 44 verified source-file identities and 116 label exchanges. The local inspection-record identity is included in the computation provenance. Twenty-four numbered paragraphs remain, plus mixed-claim, caption and note work. Historical experiment reruns and live deployments remain zero.

### Morrow v0.3: the two-sided grid

On Lee Sharks's word (11 December, 01:35: "adopted. lets do it"), this draft became the Morrow layer's machinery, and its cards move onto one grid with the received account. What changed in place:

- A card on the grid states both accounts: the vision as it states itself, and the received reading stated first and in full. Each comes with what it stands on, by the same codes, and with what it owes. `received.json` carries the Morrow layer's §R (R1–R23) as data, and each card points to the rows it meets. The transition field is always X → Y.
- Link and string instruments keep their standing (CR 5.19cv). What they saw is recorded; their nulls weigh nothing; a share of link mass is not a measure of how far a letter reworks the book. The Codex v0.5 reading of §9.8, that the vision's catholic-seven wording "exceeds the enrichment result", is withdrawn.
- §9 is on the grid: eleven cards. The other cards follow section by section, and until then the Morrow v0.2 entries stand beside them. `validation.json` records which cards are on the grid, which transition fields are not yet transitions (TM-19–48), and the open steps by side.
- A route to a table row or a JSON key stops at that line.
- Nine sources were added and pinned: Exodus and Psalms in Swete, #1829, #1746, the custody notebook at c37ff15, HUB-INVENTORY, GALATIANS-TRACE, the Morrow counts and the Morrow v0.2 commentary.
