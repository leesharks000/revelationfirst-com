# MA summary — methods sweep of #1569 (AXN-0661, Notebook, Rounds 1–54) and #1571 (AXN-0663, PREREG-LEDGER)

Both files were read in full with Read. #1569 is 4,569 lines and #1571 is 1,175. The output is /tmp/rl/MA.jsonl, with **100 objects**. A script checked every object: each line parses as JSON, and each quote appears verbatim on the line or lines it cites. All 100 passed.

Kinds: instrument 15 · protocol 14 · test 11 · control 13 · calibration 4 · result 21 · limit 13 · principle 19 (approximate; see `kind` per object).

## Ten most promising for DIRECTION, ranked

1. **Completion of abandoned executions (MA31, with MA34, MA36, MA77 R2).** EA-COMPLETE-01 asks whether the later text finishes an operation the earlier text ran and declared impossible (ὃ ἔφαμεν ἀδύνατον). It found one figure, one abandonment and two completions (Theaetetus 196c → De anima 424a + De memoria 450a). The relation is asymmetric by construction, and MA36 notes that it fixes the order of positions whatever the maker count. Its weak points are that "completion" is judged, n = 6, and aporia is a genre convention. RELFORM R2 adds the required denominator (completions / abandonments available) plus frozen severity weights. That version is PENDING.
2. **Fulfilment operator calibrated on Sappho 31 → Catullus 51 (MA55, MA56, MA57, MA59, MA60).** It is defined on Matthew's own formula (ἵνα πληρωθῇ). The results were C = 11/16, sequence kept with one inversion, aspect shifted from aorist and perfect to present, and four slots replaced. A construct-validity control (Catullus 5 vs 64, 0.023) passed. A later correction found that close transformers announce the relation, by metre, form and name in Catullus and by formula in Matthew. Announcement should therefore be read at the loci of interlock. Two ceilings are stated: maximal C is compatible with distinct authors, and the fit test shows that a relation exists, not which way it runs.
3. **Comic-layer property trajectory (MA91).** This was run on a pair of known order (the Apology names the Clouds). Each property is classed as quoted-only (ἀεροβατεῖν), transferred as a marked term (φροντιστής), relabelled (δίκαιος/ἄδικος → ἥττων/κρείττων λόγος), or absent from the earlier layer (μαιευ- 0 vs 13). The design ports directly to Revelation/Matthew. The record says the relabelling still needs reading, not counting.
4. **Transfer class (MA76).** It looks for places where text A faults B for a property that A itself carries at a higher measured rate. Two instances were measured. The class is proposed but not enumerated, and a kill condition is stated.
5. **The feature arrives with the source (MA41, MA42).** In documented dependent texts (Aquinas, Albert), the source's reflex concentrates where the source is being glossed: 3.72 and 1.31 per 100k there, against 1.07 and 0.00 elsewhere, with a positive control passing. This is a directional design calibrated on known dependence. It needs the contamination rule for any third source both texts share, such as Daniel or Zechariah.
6. **Inconsistent tetrad (MA87).** It lists propositions that cannot all stand and records which word each traditional reading has to move. "Before" was never moved for Plato. This makes chronology an explicit premise.
7. **Differential determinacy with frozen targets (MA48, MA49).** T-F gave "FIT CONFIRMED; DIFFERENTIAL WEIGHT UNRESOLVED — COMPARATOR NOT CALIBRATED". A clean A → B fit has to beat the rival hypothesis, not just be intelligible under one. Finds from open search score NULL.
8. **Reverse-transform count (MA3, MA5, MA7).** This asks whether any term runs back from the later text's technical use to the earlier text's particular use, with the 31/83-term class as denominator. Frozen as T-B; **never run**. Argument-shape search with no shared vocabulary (MA7) is the matching search tool.
9. **Socket discharged / socket opened (MA79, MA80).** A grammatically specified incompletion in one text is filled exactly in another, and each fill opens a new socket, which in principle orders a chain. There is an unresolved chronology problem (see the last section).
10. **Order of grasp, and an order the texts state about themselves (MA45, MA85, MA90).** The earlier position states that it does not grasp what its operation entails (ξυνίεσαν); the later states the entailment. Separately, the ladder relocation tests an order a corpus states about itself against the order of the corpus. Stated falsifiers: "show the order runs otherwise". Both are design ideas, not measurements.

Other design rules that carry over: validation on known pairs before use (MA18, MA63); calibration pairs whose order is documented independently of textual resemblance (MA68); one variable at a time, no composite score (MA62); identify the fit before scoring it (MA61); two-sided ledgers of latent assumptions (MA46); don't control away the mechanism, e.g. genre (MA53).

## Instruments that failed, and why

- **Leak deficit I** (MA92). Degenerate lower tail: 8 of 61 null pairs at exactly zero, so the predicted signature could not be observed.
- **Leak deficit II** (MA93). VOID: the Josephus sanity control fired.
- **Five synthetic nulls** (MA94). One was the DTW monotone-alignment null, biased upward by the path's own selection of high-similarity cells. A "monotone whole-text alignment" also returned null. This bears directly on sequence-alignment approaches.
- **EA-YIELD-01** (MA25). Wrong observable; saturation blindness.
- **Lexical battery F1–F9** (MA65, MA66, MA70). Tracks period, dialect, genre, subject and corpus size, and has no discriminatory power once size is controlled. F9 is the direction of a density shift, not literary direction.
- **G2 n-gram overlap** (MA72). A Greek-language artifact.
- **G4 forward-minus-reverse asymmetry** (MA71). The sign is inconsistent across three documented known-direction pairs (+5.7, +1.5, −5.0), so it does not recover known direction. The record does not define its computation.
- **COV/REV coverage geometry** (MA73). Collapses under contiguous size matching.
- **Reception capture** (MA99). VOID: the selection rule was altered mid-run.
- **Corpus-wide naming rate as "announcement"** (MA58, MA60). Wrong form of the property; Rounds 28–29 void as tests.
- **Predication-direction test** (MA39). The "inward" bucket caught ordinary particles.
- **Polarity-formula base rate** (MA11). Proximity-negation cannot see propositional contradiction.
- **Lexical density as yield** (MA23).
- **Aquinas as object-conditioning control** (MA51). He descends from the object.
- **Pessoa genre control** (MA53). Controlled away the mechanism.
- **Calibration-object verdict test** (MA16). Sources unavailable; prediction backwards.
- **Method disagreement** (MA17). 1 of 3 on known pairs.
- **Attestation-confinement inference** (MA78). The split is by kind of figure.
- **Positional snub claim** (MA4). Cherry-picking, caught by a base rate.

## Calibration designs on known cases

- Sappho → Catullus as the C standard, with Catullus 5/64 as negative (MA55, MA56). #1532's Catullus 51 floor (MA21).
- Clouds → Apology, known order (MA91).
- Documentary master–student pairs: Albert → Aquinas, Freud → Jung, Wundt → Titchener. Isocrates → Isaeus and Isaeus → Demosthenes were excluded as circular (MA68, MA69).
- Albert and Aquinas commentary vs independent works, with a positive control (MA41).
- Pessoa (25 positions) and Kierkegaard as positive controls for heteronymy, Josephus as sanity control (MA54, MA93, MA96).
- Orators as the K4 base rate (MA38). Random lens R4 (MA27). Greek vs non-Greek n-gram (MA72). 55-pair parity base rate (MA52). Hegel/Marx registered but never run (MA99).
- One instrument classified Plato|Xenophon as SAME against a known-different truth (MA17).

## Places I could not resolve

- **Socket chronology (MA79).** The chain has Catullus filling "Longinus' extension" (ἐπεὶ καὶ πένητα). On received dates Longinus is later than Catullus. The record does not say whether the extension is Sappho's line or Longinus' own, so the socket's direction as stated is unclear.
- **COV cited after it was ruled out (MA73, MA88).** Round 52 §232(c) cites the size-matched COV result as evidence ("Albert→Aquinas falls BELOW every heteronymic pair"). Round 39 §157 had already judged COV unusable at those sizes.
- **G4 (MA71).** The fwd/rev computation is never defined, so I can't tell what the sign means.
- **Never run or still pending:**
  - EA-UNLOCK-01 targets T-A to T-E, including T-B, the reverse-direction test
  - EA-RELFORM-01
  - EA-FULFIL-01 scoring of Albert→Aquinas and Plato→Aristotle
  - the completion baseline on Isaeus→Demosthenes (Round 14)
  - the transfer-class enumeration
  - the Theophrastus naming-rate check
  - the residual-vs-total parity base rate
  - Round 50 §221's E/M/L reversal
- **No headings for Rounds 1 and 4.** The record says these predate the heading convention (line 4313). Their content is in §§1–13 and was read.
