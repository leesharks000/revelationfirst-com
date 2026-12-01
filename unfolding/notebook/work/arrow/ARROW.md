# The arrow, calibrated on the Septuagint: first run

Working file, 30 November 2026. Scripts and outputs are in this folder.

## 1. Design

The design was fixed in the docstring of `arrow.py` and sealed before the run (`arrow.design.seal.txt`). The Revelation rows were sealed separately (`rev_lxx_sealed.py`, sha256 `3efff985…2b6fb93819`, 2026-11-30T21:02:24Z).

There are two sets of rows whose direction is known, and one set under test:

- **Septuagint → Matthew:** the notebook's 85 scripture rows (42 explicit quotations, 43 tacit uses).
- **Septuagint → Revelation:** 88 rows, sealed from memory.
- **Revelation ↔ Matthew:** the ledger's 158 rows, the set under test.

Five measures are taken on each row. Each is computed as target minus source:

- **NAT (nativeness):** are the shared words more at home in the source book?
- **NV:** noun in the source becoming a verb in the target, at the shared stems.
- **PAST:** an oracle or command in the source becoming a past event in the target, at the shared verbs.
- **NAMES:** names added by the target.
- **EXP:** expansion, the target span's length over the source span's.

**The control:** each set's rows are also scored as exchanged pairings (each row's source against another row's target). A measure counts only by how much the true rows differ from the exchanged ones.

**The criterion:** a measure carries the arrow only if that difference has the same sign in both known-direction sets, and the 95 per cent interval excludes zero in both.

## 2. Result

**No measure passes.** Every interval includes zero in at least one known set. The only measure clear of zero, NAT on Septuagint → Matthew (−0.58, [−0.99, −0.19]), points the opposite way in kind from the prediction, and on Septuagint → Revelation it is +0.04, [−0.30, +0.34]. So the criterion licenses no reading of the Revelation ↔ Matthew rows, and none is made.

Part-of-speech coverage of the Septuagint, by word form against the tagged New Testament: 72.9 per cent of content words.

## 3. Why (`diag.py`)

The Septuagint's rows are mostly copying. Words shared with the Septuagint keep their part of speech:

| Rows | Part of speech changed at shared stems | Tense or mood changed at shared verbs |
|---|---|---|
| Septuagint → Matthew, explicit | 0 of 147 | 3 of 50 |
| Septuagint → Matthew, tacit | 0 of 79 | 0 of 18 |
| Septuagint → Revelation | 2 of 124 | 0 of 18 |
| Revelation → Matthew | 10 of 282 | 28 of 73 |

A known arrow made by quotation leaves no trace in a word's form, because quotation keeps the form. The Revelation–Matthew rows change tense or mood at 38 per cent of shared verbs, against 0 to 6 per cent in the Septuagint rows. That says what kind of relation they are: a transform, not a quotation. It says nothing about direction.

## 4. What follows

To calibrate an arrow for a transform, the known pairs have to be transforms. The seats hold three, each with its direction granted:

1. **Josephus, *Antiquities* 1–11, retelling the Septuagint's narrative:** Greek to Greek, the direction undisputed, and a narrative changed in the telling.
2. **Chronicles (Paraleipomena) retelling Kingdoms**, inside the Septuagint.
3. **The Completion of Jack Feist → The Gospel of Sharks**, the archive's own run. The direction is known because it was made, the procedure is the Matthew transform itself, and the rows already carry move labels.

The first two need only the seats and the same measures. The third is in English, so only the language-neutral measures (names, expansion, tense) carry over.

---

## 5. The outside reports (ChatGPT, two), checked

Each claim was checked before it was used.

- **Matthew 2:20 keeps the plural of Exodus 4:19 — holds in the seats.** Exodus has τεθνήκασιν γὰρ πάντες οἱ ζητοῦντές σου τὴν ψυχήν. Matthew has τεθνήκασιν γὰρ οἱ ζητοῦντες τὴν ψυχὴν τοῦ παιδίου, plural, though one persecutor has died. The example of motivational residue stands.
- **"Dependence class is a conditioning variable" — adopted.** The first run calibrated on quotation and was asked about a transform. The second run calibrates on transforms.
- **Four tasks: relation, direction, common source, abstention — adopted, with one correction.** For a measure computed as target minus source, the exact reversal is recovered at the complement of the forward rate by construction. So the reversal is not a separate test; the per-row rate is. The second run reports direction by row. Common source and abstention are owed.
- **RES (motivational residue) — operationalized mechanically and run.** It measures how much the shared words recur in each text's own neighbourhood, against expectation, and it failed both calibrations (below). The reader's version, with numbers, grammar, references, order and symbols judged row by row, is not tested.
- **The cost difference, Δ = C(B→A) − C(A→B) — not built.** It needs measured costs of moves, and the Secret Works II records could supply them (moves attempted, withdrawn, ruled). It is owed.
- **Secret Works II as the control matched to the operation, with the prospective gospel material kept apart from the scenes traced afterwards — agreed and owed.** The works are in English, so only the measures that do not depend on Greek carry over.
- **Freeze the instrument before reading the disputed rows — done.** The second design was sealed (`arrow2.design.seal.txt`, sha256 `c8f1db82…4dd77e`, 2026-11-30T21:14:23Z) before any row was scored. The first run's seal, criterion and failure stand as they were.

## 6. Second run: calibrated on retellings, by row (`arrow2.py`)

**Calibration sets.**

- **Kingdoms retold in Chronicles (K→C):** 713 rows. A row is a verse of Chronicles with the verse of Kingdoms that shares most with it.
- **Kingdoms retold in Josephus, *Antiquities* 6–10 (K→J):** 529 rows.

Both are Greek, and both directions are undisputed.

**Method.** A row's value is its value on the true pair less its mean over twenty exchanged pairs from the same books. The sign is fixed on K→C and frozen. A measure passes if it recovers at least 60 per cent of rows in both sets, with a one-sided p below 0.01 in each.

| Measure | K→C recovered | K→J recovered | Passes |
|---|---|---|---|
| NV (part of speech at shared stems; frozen sign: the reteller turns the source's verbs into nouns) | 121 of 155, **78.1%**, p 6×10⁻¹³ | 139 of 186, **74.7%**, p 5×10⁻¹² | **yes** |
| NAMES | 59.5%, p 2×10⁻⁷ | 55.8%, p 0.0045 | no (under 60% in K→J) |
| NAT | 61.6% | 50.8% | no |
| RES | 51.1% | 48.1% | no |
| EXP | 51.6% | 50.5% | no |
| PAST | 1 row | 1 row | no (undefined) |

**One measure carries the arrow of a retelling.** At the stems a reteller shares with its source, the source's verb becomes the reteller's noun three times in four, in two independent retellings. The direction runs from event to name, from the thing done to the thing called.

**The frozen reading of Revelation ↔ Matthew by NV: the instrument abstains.** NV is defined on only 26 of the 158 rows. Of those, 12 read as Revelation → Matthew (46.2%), p 0.72 for that direction and 0.42 for the other.

**The quotation sets, read with the same frozen sign as a check of the conditioning.** NV is defined on 5 rows of Septuagint → Matthew and 2 of Septuagint → Revelation: too few to read. Quotation keeps the word, so the instrument for retelling has almost nothing to read in it, as the conditioning predicts.

**A plain statement about #1812.** XIII.1c reports that eight of fourteen root-kept-and-form-remade cases are a noun of Revelation become a verb in Matthew. The calibrated retelling signature runs the other way: retellers nominalize. If Matthew retells Revelation the way Chronicles and Josephus retell Kingdoms, those eight cases are not that operation's signature. Either the operation is of another class, or the cases point the other way. Row by row the instrument abstains, so it decides neither.

**Seen and not read.** NAMES failed the frozen criterion, so it is not read. It is recorded here because it was seen. With its frozen sign it recovers:
- the two quotation sets: 64.7% (p 0.004) and 77.0% (p 2×10⁻⁷);
- Revelation ↔ Matthew: 109 of 158 rows as Revelation → Matthew, 69.0%, p 1×10⁻⁶.

What NAMES measures as a pair-specific value is not yet clear: names dropped against names added, relative to chance. The Revelation ↔ Matthew figure has been looked at. Any later criterion that would admit NAMES must therefore be sealed and tested on calibration sets not yet used, before it can count, and even then this figure stays marked as seen.

## 7. Next, in order

1. **Secret Works II:** the prospective gospel rows (vision → gospel) as the operation-matched known arrow, and the scenes traced afterwards kept apart as the control for mistaken direction. Measures that do not depend on language only.
2. **A further retelling for replication, untouched so far:** Josephus, *Antiquities* 1–4 against the Pentateuch.
3. **Common-source resistance:** Chronicles ↔ Josephus at places where both retell Kingdoms. An instrument should not find an arrow between them, or should find the known one if Josephus used Chronicles.
4. **NAMES, only under a new seal,** with its pair-specific meaning stated first.
5. **The cost instrument,** once Secret Works II has given measured move costs.

---

## 8. The prophets recomposed in Revelation (`arrow3.py`; design sealed `arrow3.design.seal.txt`, sha256 `96670229…c03ab20a`, 2026-11-30T21:21:23Z)

8.1. **A granted arrow, of the visionary kind.** Revelation is later than the prophets on every account, and it never names one: it recomposes them. That makes it the known arrow for the operation the programme says Matthew performs, with the roles turned round. In Revelation's case the vision is the target.

8.2. **The automatic rows failed their relation control, and the failure is the finding.**

- The rule: align every verse of Revelation with the verse of the prophets that shares most with it, keeping rows that share at least three content stems and at least 0.3 of the smaller set.
- It makes 0.286 rows per verse of Revelation, and 0.298 per verse of 1 Maccabees, which recomposes no prophet.
- So the recomposition everyone grants does not stand out from chance at the level of shared words. It is below the word, as Matthew's use of the scrolls was (DSS-AND-MATTHEW §6) and as Matthew's use of Revelation is.

The automatic rows are therefore not read for direction. Their order figures (§8.4) are reported only beside the sealed ones.

8.3. **Parity of evidence.** Shared content stems per row, from §3:

| Rows | Mean shared stems |
|---|---|
| Septuagint → Revelation, the reader's sealed allusions | 1.61 |
| Revelation → Matthew, the ledger | 1.78 |
| Septuagint → Matthew, tacit | 1.93 |

By lexical weight, the ledger's rows are as strong as the allusions by which Revelation's dependence on the prophets is granted. The two are the same kind of evidence: a configuration recognized by a reader and checked for its words. If that evidence admits the prophets as Revelation's source, it admits Revelation as a source by the same standard. That is the admissibility argument in a measurement. On the sealed allusions, the frozen-sign NAMES recovers 77 per cent (§6, seen). NV is defined on two rows and cannot be read.

8.4. **Order, as a property of the operation.** Spearman's rho between the source's place and the target's place, with a permutation p:

| Operation | Rows | rho | p |
|---|---|---|---|
| Kingdoms → Chronicles (retelling) | 715 | 0.57 | 0.0005 |
| Kingdoms → Josephus (retelling) | 529 | 0.48 | 0.0005 |
| Ezekiel → Revelation, sealed rows | 14 | **0.61** | 0.009 |
| Isaiah → Revelation, sealed rows | 29 | 0.35 | 0.03 |
| Daniel → Revelation, sealed rows | 13 | 0.04 | 0.45 |
| Exodus → Revelation, sealed rows | 8 | −0.64 | n.s. |
| Ezekiel → Revelation, automatic rows | 20 | 0.53 | 0.008 |
| Revelation → Matthew, the ledger | 158 | −0.06 | 0.77 |

The two retellings keep their source's order. Revelation keeps Ezekiel's order (the throne, the scroll eaten, the mark, Gog, the city and the river) and loosely Isaiah's, and does not keep Daniel's. Matthew does not keep Revelation's.

So there are at least three operations with different order profiles:
- **retelling**, which keeps order;
- **recomposition into vision**, which keeps the order of one governing source and scatters the rest;
- **Matthew's use of Revelation**, which keeps none: one place divided, many places gathered.

The third is the move #1812 calls PARTITION and the stretch gathered from many places. Order does not give direction. It tells which class each relation belongs to, and the class conditions which direction instrument can be used.

8.5. **What it changes in the plan.**
- The order profile, read under seal, is a classifier of operation. It runs before any direction measure, as the reports proposed.
- The known arrow that matches Matthew's operation in order (none kept, material dispersed) is still not found among the ancient controls. Secret Works II is that control: the gospel was made from the vision by dispersal. Its order statistic is the next thing to compute, and then its direction measures.
