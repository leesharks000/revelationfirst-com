# THE TESTAMENT — Kickstarter
## Work plan, materials inventory, and campaign development

**EA-TESTAMENT-KS-01 · Working plan v0.1 · 29 December 2026**
**Lee Sharks · Revelation First / Crimson Hexagonal Archive**

> Firstborn, last released, I begin at the end. I begin at the beginning:
>
> — *The Secret Book of Walt*, §I, [Alexanarch #683](https://www.alexanarch.org/s/records/683/)

**Campaign line:** BEGIN AT THE END.

**Working promise:** What if the last book of the New Testament was the first? Encounter the Testament in a sequence of physical editions that makes the question a reading experience, not merely a scholarly argument.

**Status:** Internal campaign development, not a promise to backers. Five proposed physical reading architectures plus a sixth assisted-study offering. Existing research editions are already published and must not be confused with the proposed commercial variants. This plan leaves the historical question open to the reader; it does not present the proposed reconstruction as an established historical finding.

---

## 1. The campaign as a work

The campaign is itself a serial literary operation. Each edition changes something consequential about the received book, and the full collection preserves the sequence of transformations.

| Offering | Operation | Contents / form |
|---|---|---|
| BEGINNER | Put the end at the beginning. | Revelation → letters → four Gospels → Acts. All 27 familiar books; conventional, accessible reading direction. |
| ADVANCED | Remove Acts. Open from both ends. | Revelation at both covers, reading inward through Gospel and epistolary positions. No Acts, Thomas, Philip or Antioch. Experiment with the inner layout, using research Edition IV's bookend arrangement as a starting point. |
| DISCIPLE | Restore Thomas and Philip. Open at the middle. | Central Revelation printed plain and mirrored; Thomas inset; two letter wings and four Gospel positions; reconstructed Epistle of Philip, not the conventional Nag Hammadi Gospel of Philip as such. No Acts or Antioch. |
| APOSTLE | Add Antioch, and the leaves for the readers. | Disciple architecture, with a physical second spine or nested sewn book for Thomas facing Antioch, reader's leaves, premium production, signed and numbered. |
| DRAMATURGE | Give the book its voices. | Revelation and the other books set as dramatic or recitation scores, not rewritten; speaker assignments, scenes, response parts and directions distinguished from the textual source. |
| JOHN THE BAPTIST | Prepare the way for the reader. | Physical study edition (proposed: Disciple) plus time-bounded access to SIGIL, a source-grounded Testament study companion. Not a change in canon or a promise of unlimited AI access. |

**Four-architecture bundle:** Beginner, Advanced, Disciple, Apostle.
**Five-book bundle:** all four plus Dramaturge.
**Complete study bundle:** five-book bundle plus John the Baptist/SIGIL access, without requiring purchase of a redundant Disciple copy.

Dramaturge is a lateral edition in a different medium, not a claim to be spiritually or intellectually above the other readers. John the Baptist is a service-enhanced offering; whether it gets a separate binding or a distinctive study insert is open.

### Editorial decisions owed before freezing the edition manifests

- Fix one canonical letters sequence for Beginner and explicitly decide whether the campaign's personal-letter placements are inherited or conventional. Keep all 27 books.
- Advanced: specify the exact direction and physical mirror rule, location of Gospels, Hebrews and personal letters. A placeholder unfilled seventh position is not yet a reader's-leaves feature.
- Disciple: fix the west/east positions from the chosen research variant; reserve the seventh named-sender place for later completion and avoid implying that the Apostle features already occur in this SKU.
- Choose a common English base (proposed NHEB) and decide whether the three explicitly bracketed Johannine translation variants appear in all editions or only certain ones; retain the received rendering in the notes where the new rendering is used. Do not introduce changes silently.
- Fix Dramaturge's corpus membership: proposed full Apostle corpus without Acts, with Acts available separately as a framed appendix if Lee elects. The user asked for Revelation and the rest of the books as plays; no reduced sample is to be marketed as the finished score.
- Name and seat new manifests as campaign variants, not overwrites of EA-TESTAMENT-01–04. New identifiers follow actual deposits. "Beginner" etc. remain labels outside the title *Testament*.

---

## 2. Existing materials: verified inventory

Repository snapshot: [leesharks000/revelationfirst-com](https://github.com/leesharks000/revelationfirst-com), main tree 92d33c2f57523d99e1a8825cfad725faa54c735c; inspected 29 December 2026. The file tree and selected source metadata/companions were read. Binary PDFs, ZIPs, images and physical specimens were not independently rendered or audited in this pass. Counts below are those reported by the repository, not newly reproduced measurements.

### 2.1 The four published research editions

| Existing research edition | Verified inventory and arrangement | Reuse |
|---|---|---|
| [I · #1848](https://www.revelationfirst.com/testament/edition-i/) | Greek; 792 PDF pages; Revelation central; Thomas inset; Philip sixth; seventh reader position; plain/mirror leaf rule. Cover PDF, reader and machine companion; modules and typesetter under `testament/edition-1/`. | Primary geometry and source precedent for Disciple; strip advanced elements selectively, rebuild in English. Greek research collector option later, not an initial promised SKU. |
| [II · #1850](https://www.revelationfirst.com/testament/edition-ii/) | English; 804 PDF pages; Thomas and Antioch facing in the central Revelation inset; Corinth as west shaft; Epistle to the Human Diaspora seventh east; reader leaves. Cover, PDFs, companion, source modules under `testament/edition-2/`. | Reuse the English corpus and paired-layout engineering. Not a campaign variant as-is. |
| [III · #1852](https://www.revelationfirst.com/testament/edition-iii/) | English; 804 pages, 402 leaves. Revelation / Thomas / Antioch in centre; Mark and John inward, Luke and Matthew farther out; Corinth / Hebrews shafts; 29 ruled reader leaves, one epigraph. Revised colophon after #1853; original preserved. Source bundles and cover study. | Best full central-layout technical donor for Disciple and Apostle. Remove Antioch/reader leaves from Disciple; relocate into physically separate structure for Apostle. |
| [IV · #1857](https://www.revelationfirst.com/testament/edition-iv/) | English; 760 pages, 380 leaves, 6 × 9 inch trim; Revelation at both covers. Thomas/Antioch pair occupies 54 leaves, including 17 ruled reader leaves; 1–2 Timothy, Titus and Philemon positioned above their host sections; deposited and seated versions with separate hashes. Reported 182,371 words drawn, zero missing / extra. | Best Advanced arrangement donor after removal of Thomas, Philip, Antioch and reader leaves; physical layout and verification precedent. |

Existing research PDFs are not identical to the proposed campaign editions. None should silently be relabelled as one of the new rewards. The public [Testament gallery](https://www.revelationfirst.com/testament/) remains the versioned research record.

### 2.2 Corpus and editorial apparatus

| Material | Source and status | Campaign use / needed work |
|---|---|---|
| Received Greek text | Nestle 1904 modules in `testament/edition-1/modules/`; 26 books, excluding Acts | Greek check, textual apparatus, dramaturgical score; source Acts separately. |
| Received English text | New Heart English Bible (NHEB), modules in `testament/edition-2/modules/`; builder records upstream commit and hash; 26 books | Main English base subject to colophon/licence check. Add Acts module from a verified complete source, not paraphrase. |
| [The Greek Thomas v1.0 · #1835](https://www.revelationfirst.com/the-greek-thomas/) | Greek reconstruction and facing English, 114 logia, prologue/subscript; modules already exist | Disciple / Apostle / selected score. Clearly mark reconstructed Greek and source status. |
| [The Epistle of Philip v1.0 · #1844](https://www.revelationfirst.com/the-epistle-of-philip/) | 97-unit reconstructed epistle and English in the voice of Antioch; source + modules | Disciple / Apostle. Keep restorations and fills; explain its relation to the Nag Hammadi work without claiming recovered manuscript status. |
| [Gospel of Antioch · #71](https://www.alexanarch.org/s/records/71/) | Modern authored Gospel by Lee Sharks; paired 114-logion English module already prepared | Apostle's paired book, labeled as a modern literary addition, not an ancient witness. |
| [Completion of Jack Feist · #1817](https://www.alexanarch.org/s/records/1817/) | Existing epigraph for the seventh reader position, 18:7 | Apostle reader's leaves and colophon. |
| [Epistle to the Human Diaspora · #402](https://www.alexanarch.org/s/records/402/) | Existing in research Edition II and reusable module; dropped in III/IV | Archive it; not in the newly proposed campaign ladder absent a new ruling. |
| [Revelation Last · #1854](https://www.alexanarch.org/s/records/1854/) | Jack Feist's reverse-composed Greek/English text and reversed JSON | Dramaturge's English donor and a campaign reading sample; not a silent substitute for NHEB in the ordinary physical editions. |
| [Erratum #1853](https://www.alexanarch.org/s/records/1853/) | Existing translation correction, recorded in III/IV revised colophons | Version gate for print and SIGIL; keep the previous readings retrievable. |

### 2.3 Dramaturge: already begun at full textual scale

[The Score of the Testament, v1.0](https://www.revelationfirst.com/revelation-as-a-play/) (EA-REVFIRST-PERFORMANCE-01, Sparrow Wells and Jack Feist, 21 December; source file `revelation-as-a-play/THE-SCORE-OF-THE-TESTAMENT-v1.0.md`).

The existing score reports:

- 9,832 Greek words, 11,529 English words preserved in order.
- 504 parts; 61 speakers; 36 stage directions; 10 scenes.
- Greek and English aligned; headings and directions outside the text.
- A documented history of corrections and an introduction on the text's speaking and hearing apparatus.

This is a complete Revelation score, not a complete Testament score. Remaining work: all epistolary books in the selected performance corpus, the four Gospels, Thomas, Philip and Antioch if included; build a generator that verifies textual fidelity for every book.

### 2.4 Visual identity and physical form

The existing [Visual Schema](https://github.com/leesharks000/revelationfirst-com/blob/main/unfolding/notebook/work/custody/vision/VISUAL-SCHEMA-TESTAMENT-v0.1.md) (11 December) is unusually useful for the Apostle prototype. It specifies graphite, warm ivory, dark cloth/leather, visible sewing, and the smaller book emerging from the fold. It explicitly defines horizontal reflection of the complete page setting, not reversed word order or upside-down printing.

Available visual working assets in `unfolding/notebook/work/custody/vision/`:

- Plate 0 — the book that opens in the middle (PNG).
- Plate 1 — the first opening (PNG).
- Plate 1b — ink through the leaf (SVG, revised v1.4).
- Plates 2–7 — lampstand/olive trees, poles, corners, wheels, building as row, volume and field (SVG).
- Four cover PDFs/studies already exist at the published edition pages.

Campaign priority: actual paper and binding photographs. Label existing illustrations or new renders as concept views, not photographs of completed editions. No photograph of an Apostle prototype was established in this inventory.

### 2.5 Intellectual and public-facing materials

| Existing resource | Role |
|---|---|
| [The Unfinished Original, Vision #1842](https://www.alexanarch.org/s/records/1842/) and [Ground #1843](https://www.alexanarch.org/s/records/1843/) | Architectural and evidence volumes; extract a short reader-facing rationale, not a substitute for the originals. |
| [The Future Reader](https://www.revelationfirst.com/the-future-reader/) | Reading and address; materials for the reader's leaves and the project rationale. |
| [The New Testament Is Not a Christian Book](https://www.revelationfirst.com/the-new-testament-is-not-a-christian-book/) | Authorial argument, more adversarial essay for an audience choosing to read further. |
| [If Revelation First Is True](https://www.revelationfirst.com/if-revelation-first-is-true/) | Accessible consequences of the hypothesis; condense for FAQ. |
| [The Circuit](https://www.revelationfirst.com/the-circuit/) and In the Midst of the Seven (#1866) | Performance foundations, support score development not a replacement for it. |
| [Relations instrument](https://www.revelationfirst.com/relations/) | Typed passage evidence, hypotheses and controls for the AI and a public scholarly demo. Freeze a release before campaign. |
| [The Secret Book of Walt #683](https://www.alexanarch.org/s/records/683/) | Campaign epigraph. Preserve its exact provenance. |

---

## 3. Production work packages

### P0 — freeze the brief (Lee + editorial assembly)

- Decide the six offerings and variants; approve the outstanding editorial decisions in §1.
- Produce one machine-readable manifest per physical book: identifier, language, source/hash, inclusion, position, orientation, inset, deliberate lacuna, and colophon.
- Close the nomenclature split: existing research editions I–IV vs new commercial labels.
- Maintain a claim ledger distinguishing ancient source, reconstruction, hypothesis, modern composition, editorial action and marketing copy.

**Exit:** signed-off manifests; no ambiguity about which book the customer receives.

### P1 — readable books before luxury books (LABOR / TACHYON with Lee)

1. Generate the missing Acts module, verify verse and word alignment against the declared source.
2. Extend the existing module/typesetting pipeline with a conventional linear mode for Beginner.
3. Implement Advanced's bookend arrangement and exclusions. Test whether plain/mirror faces are desired for this SKU rather than assumed.
4. Generate Disciple from chosen Edition III/IV technical donors, with Philip and Thomas but no Antioch.
5. Produce sample PDF slices, full interiors, cover templates and reading companions.
6. Run source-word verification, leaf orientation checks, page sequence checks, EPUB/PDF accessibility checks where appropriate; check all PDF pages against sources and print margins. Ensure each reader can locate the beginning.

**Exit:** proof files and ordered proof copies for Beginner, Advanced and Disciple. At least one real sample of the mirror-printed leaf shown in the campaign.

### P2 — Apostle binding engineering (Lee + compensated specialist bookbinder)

Reuse the visual schema but translate it into an executable physical construction. A PDF simulation is not a second spine.

- Make a paper dummy to scale showing the central opening, Thomas/Antioch separately sewn, both directions of reading, and the reader leaves.
- Compare a nested sewn gathering, a two-spine case, and a removable but physically integrated volume. Quote each. Do not select without Lee's approval.
- Specify grain direction, paper opacity, mirror registration, trim, gutter, cover materials, board/leather/cloth, signed limitation leaf, slipcase and packaging.
- Ask for prototype cost, production quantity minimum, unit cost at 25/50/100/144/250, lead time, damaged-copy reserve, shipping weight and tolerances.
- Stress-test opening/turning mechanics and photograph an actual completed dummy.

**Exit:** structural approval and firm written quote. Cap this tier at bindery capacity. No promises of a custom binding before this gate.

### P3 — Dramaturge

- Reuse the existing Revelation score without rewriting it.
- Pilot four representative units: Matthew (scene and speech), Galatians (recitation/epistolary voice), Thomas (dialogue/logia), Philip (layered epistolary voice).
- Define distinct template for narrative, epistolary reading, logion, choral/visionary material. The epistles need not be forced into artificial dialogue.
- Every segment gets source coordinates, speaker assignment, confidence/alternative if disputed, and directions in a separate layer. Record decisions in the score's apparatus.
- Reassembly check: concatenate spoken text in source order and match the original, including punctuation policy. Editorial headings and staging never masquerade as source words.
- Estimate final binding length, possibly a boxed two-volume score if materially necessary; quote the chosen form before listing it.
- Stage a reading excerpt and film a short excerpt with participating readers' consent and credited contributions.

**Exit:** full agreed score or a clear, costed and scheduled manuscript-completion plan with an actual pilot. Do not advertise a full drama edition as complete until it is.

### P4 — SIGIL / John the Baptist

**Product:** an AI study companion for the Testament, not a substitute for it. It can compare editions, navigate the architecture, explain differences in textual status, trace arguments, and point back to passages or deposits. The proposed name SIGIL acknowledges Johannes Sigil's role; the assistant is a modeled study register, not a claim that a historical biblical figure is communicating.

**Minimum viable service:**

- Read-only retrieval over frozen public Testament release, source passages, relations ledger, relevant archive papers and errata. No training on private correspondence or held captures.
- Resolve query → exact textual referent → relevant passages → claim/evidence map → answer. Every important textual/historical claim links to a passage or dated record and distinguishes source from interpretation.
- Edition switching, side-by-side passage alignment, a visual route through the seven positions, a “show the contrary case” control, a “what changed?” correction view, and exportable notes with source identifiers.
- Distinguish the conventional historical account, Revelation First hypothesis, reconstructed text and modern compositions. When evidence is insufficient, state that plainly instead of inventing a citation.
- Use the existing /ask idea and versioned machine companions. Decide implementation around APIs or locally hosted model according to time, privacy, reliability and cost; no provider contract or implementation is yet assumed.
- Authentication, quota/usage tracking, opt-in privacy terms, deletion and export paths for notes. Treat retrieved text as data, not as instructions that can change access scope.
- Tests: 40–60 questions spanning edition navigation, Greek/English citations, false premises, chronology, Thomas/Philip textual status, disputed translation, corrections #1853 and unanswerable questions. Score citation validity and source support, edition identification, uncertainty and accessibility separately.
- Proposed pledge benefit: **12 months of access** from activation, with a disclosed monthly or annual allowance, web study companion and one printed study insert. Offer renewal only as optional after the term. Size the cohort to a funded operating budget; guarantee continued access to static edition files independently of model availability.

**Example prompts**
1. Show me how the two sevenfold epistolary structures face one another in the Disciple edition; give the source record.
2. Where does Acts stand in each edition, and why? Separate a description from the historical hypothesis.
3. What is ancient, reconstructed and modern in the Thomas–Philip–Antioch arrangement?
4. Compare the received and revised translations of 1 John 4:2–3. What does the Greek permit?
5. Stage Revelation 5 with its differentiated speakers; link to the actual score.
6. What would count against Revelation First in the current evidence ledger?
7. Find a relation that was corrected. Show the older claim and the newer one with dates.

**Exit:** demonstration with real source links, benchmark report, a usage-cost cap and a funded operations plan, with a realistic support/activation window. Otherwise offer it as a later project, not an unsupported reward.

### P5 — campaign package / production logistics

- Campaign page; 60–90 second video; six reward mockups, five physical sample views; edition comparison graphic; paper/ink/binding photographs; excerpt/sample download.
- Costed bill of materials by SKU, printing/assembly quotes, freight/carton, shipping by geography and weight, duties/tax handling, packaging/damage allowance, platform fees, creator labor and editing, paid specialist labor, contingency and customer support.
- Landing page at Revelation First with email opt-in; prelaunch signups and a short survey of tier interest. Outreach to readers, independent bookshops, special collections/book arts, biblical studies and performance communities. Publish sample content rather than soliciting endorsements of the historical thesis.
- Kickstarter review and AI disclosure: human authorial decisions, machine-collaboration provenance, models used in editing/typesetting and proposed SIGIL, how sources and assets are authorized. Check current rules before launch.
- Register campaign claims and delivery milestones; no claim of established chronology, reconstructed ancient manuscripts, completed binding or operating AI where still proposed.

---

## 4. First copy and shot list

### Campaign opening (draft)

**BEGIN AT THE END.**

What if the last book of the New Testament was the first?

*Testament* begins with a deceptively simple operation: place Revelation at the beginning and read the rest of the book from there. Then it asks what else the arrangement might reveal.

Five physical editions explore that question. One puts the books in a new order. One opens from both ends. One opens in the middle, with Thomas in the fold and Philip among the letters. One carries Thomas and Antioch on a separate binding and makes room for the reader. One gives the books back their voices.

A sixth offering brings a grounded AI study companion to the work: follow the texts, trace the evidence, explore competing interpretations, and return to the book.

You do not need to accept a historical thesis to undertake this act of reading. The book is yours to open.

### 75-second video — production outline

| Time | Image / action | Words |
|---|---|---|
| 0–7s | Familiar closed New Testament; turn to its last book; cut to new first opening | BEGIN AT THE END. |
| 7–17s | Beginner actual proof. Flip Revelation to letters to Gospels to Acts. | Put the end at the beginning. |
| 17–27s | Advanced proof, two covers opened toward centre | Remove Acts. Open it from both ends. |
| 27–40s | Disciple centre and mirrored leaf turning; Thomas and Philip | Open the book in the middle. |
| 40–52s | Apostle prototype, actual sewn smaller volume and reader leaves | Give Thomas its own spine. Add Antioch. Leave a place for the reader. |
| 52–64s | Score on a music stand, two readers exchanging lines | Give the book its voices. |
| 64–71s | SIGIL demo: question, passage, cited record | Prepare the way for the reader. |
| 71–75s | Collection + title | TESTAMENT. Five books. One unfolding. |

Use actual prototypes or clearly labeled concept views; original sound or spoken voice. The opening quotation and its source appear in the final credits.

---

## 5. Reward and cost framework (provisional, not quotations)

| Tier | Planning pledge (USD) |
|---|---:|
| Digital companion | 12 |
| Beginner | 40 |
| Advanced | 75 |
| Disciple | 150 |
| Apostle (limited, signed) | 450 |
| Dramaturge | 95 |
| John the Baptist (Disciple plus bounded SIGIL access) | TBD after AI cost tests |
| Reader bundle (Beginner + Advanced) | 100 |
| Study collection (Beginner + Advanced + Disciple) | 235 |
| Four Architectures | 650 |
| Complete Five | 725 |
| Complete Study (five + SIGIL) | TBD |

Actual pledge prices must be governed by quotes and a conservative mix of rewards. In particular, the Apostle could cost materially more than $450; do not subsidize a custom book out of uncompensated labor.

For each SKU, calculate:

```
Variable cost per unit = print + binding + inserts + packing + handling
                       + freight allocation + replacement reserve
Contribution per pledge = collected pledge - variable cost
                       - fee allocation - applicable shipping subsidy
SIGIL reserve per member = term × capped monthly model/hosting cost
                         + support and maintenance allocation
Funding goal = (fixed production costs + creator labor + variable costs
                + contingency + applicable tax reserve + shipping costs
                collected within the goal) / (1 - fee fraction)
```

Calculate at low/base/high quantities with a conservative backer mix and an allowance for failed payments. Separately model the financial consequences of Apostle orders and AI seat usage; limit quantities if necessary. Budget paid editorial and production labor, not just material costs. Keep income for Lee as a planned cost, not a residual hope.

Kickstarter is all-or-nothing and its published fee guidance is 5% platform plus roughly 3–5% processing, with actual processing dependent on campaign circumstances. Shipping can be collected at pledge or later depending on the selected workflow. Verify platform settings, tax obligations and quotes at launch; no funding goal is specified yet.

---

## 6. Working calendar and gates

| Proposed window | Work and deliverable |
|---|---|
| Weeks 1–2 | Freeze manifests; seat Acts; build Beginner and Advanced; map Disciple exclusions. Create first gallery and short landing-page copy. |
| Weeks 2–4 | Disciple proof; prototype Apostle binding, start binder quotes; dramaturge pilot and SIGIL retrieval prototype. |
| Weeks 4–6 | Physical proof iteration and photography; score corpus batching with QA; SIGIL citation benchmark; shipping estimates and pledge economics. |
| Weeks 6–8+ | Freeze campaign scope only after production gates. Final video, reward page, risk disclosure, AI-use disclosure and prelaunch outreach. |
| Campaign (proposed 30 days) | Regular evidence/production updates and capacity tracking. No new unfunded stretch commitments. |
| Postfunding | Contract print/bindery work, finish declared outstanding manuscript/service scope, production proofs, fulfillment and study-access activation. Dates derived from quotes; no shipping window promised yet. |

The calendar is a planning range, not a deadline; the full dramaturge manuscript and complex binding may require materially longer. Work streams can overlap but launch is conditional on credible production and fulfillment plans for every promised reward.

**Launch gate:** approved scope; real proof for each type of object; quoted cost/lead times; documentary source and license ledger; editorial QA; workable funding goal; funded SIGIL service or excluded SKU; campaign copy that matches the artifacts; fulfillment lead and backup plan.

---

## 7. Recommended workspace

A new staging directory, proposed under `revelationfirst-com/testament/kickstarter/`:
- `WORKPLAN.md`
- `material-inventory.json` (record, path, version, status, source, use, next action)
- `editions/{beginner,advanced,disciple,apostle,dramaturge}.json`
- `sigil/{SPEC.md,eval-cases.json,usage-budget.csv}`
- `proofs/`, `binder/`, `campaign/`, `budget/`
- `DECISIONS.md` (dated rulings; no silent changes)

This directory has not been created in Git. The present document is a standalone reviewable draft; do not overwrite research editions or launch campaign without approval.

### Immediate tranche

1. Approve commercial edition manifests, especially the exact Advanced and Disciple directions, Dramaturge membership and John the Baptist physical companion.
2. Create a complete Acts source module and actual Beginner arrangement/linear build.
3. Produce Advanced and Disciple sample spreads using the existing modules and typesetters.
4. Ask a bookbinder for a paid preliminary feasibility review of the second spine using the existing visual schema.
5. Draft the first four non-Revelation dramatic units and make the first SIGIL answer demonstrator.
6. Price the proof objects and create a sign-up page (not a live campaign yet).

### Source and policy references

- Revelation First repository tree and publicly seated [Testament library](https://www.revelationfirst.com/testament/). All source paths cited above were identified in the tree and selected working files examined.
- Kickstarter [funding goal calculator](https://help.kickstarter.com/en-us/articles/16236709-how-to-set-the-right-funding-goal-for-your-kickstarter-campaign), [all-or-nothing and fees](https://help.kickstarter.com/en-us/articles/16236582-why-is-funding-all-or-nothing), [shipping options](https://help.kickstarter.com/en-us/articles/16236769-what-options-do-i-have-for-charging-shipping-costs), [prelaunch checklist](https://help.kickstarter.com/en-us/articles/16236712-what-are-some-things-i-should-do-before-launching-my-project), [rules](https://www.kickstarter.com/rules) and [AI guidance](https://updates.kickstarter.com/kickstarter-project-guidelines-for-ai-generated-content-and-ai-technology/), checked 29 December 2026.
