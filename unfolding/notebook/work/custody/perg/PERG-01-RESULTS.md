# PERG-01 — results (arm PA, Paul alone)

Custody notebook §5.19bt (design) and §5.19bu (results). Scorer `perg_score.py`, sealed at e621403, sha256 `b23fc8163afbf7cf…`, run once unchanged. Breaches: none. Data: `perg-results.json`. The transformations, every step: `PERG-01-COMPOSITIONS.md`.

The job: transform each of Paul's seven units into the letter to Pergamum (Rev 2:12–17, cut into 22 clauses), one operation per step, recording each intermediary text. Then account for every clause as derived from the source or imported. The seven Ignatian epistles go through the same card as the control. Writers: haiku, sonnet, opus. 42 jobs.

## 1. The conventional reading, first

The writers know Revelation and Paul, and they are given the target, so they recognize it. A derivation a writer claims is a path a modern writer can build under these rules. It is not a recovered ancient path.

Paul and Revelation share the idiom of the early churches:
- stumbling block, idol food and fornication;
- repentance and faith;
- the name, the witness;
- Satan, who appears in Romans 16:20.

Ignatius writes later, in another idiom. So the conventional account predicts that Paul supplies more of Pergamum than Ignatius does, whichever text came first. The difference between Paul and Ignatius does not decide direction.

## 2. Validity

All 42 final texts are the target, token for token (validity 1.0). Every writer read every source to its end, the long units included. BLIND-01's truncation did not recur.

## 3. Paul against Ignatius

| Measure | Paul | Ignatius | p (Paul greater) |
|---|---|---|---|
| Clauses claimed from the source | 0.913 | 0.461 | 0.0001 |
| Clauses whose claim passes the audit | 0.548 | 0.043 | 0.0001 |
| Same, weighted by content words | 0.568 | 0.032 | 0.0001 |
| Clauses imported | 0.087 | 0.539 | — |
| Steps | 26.0 | 45.9 | 0.92 |

The audit scores each claimed clause against the verses the writer cited, using RECOVER-01's instrument. That score is set against the same clause scored on the same number of verses drawn at random from the same source. A claim passes above the 95th percentile.

**Claims are cheap; the audit discriminates.** Opus took 98 to 145 steps on each Ignatian epistle and claimed 91–100% of the clauses from the source. Few of those claims pass: 0.00–0.32, most under 0.10. On Paul, Opus took 58 to 72 steps and passes 0.41–0.91.

The instrument recognizes fewer Ignatian word forms: 84% of tokens against 97% for Paul (BLIND-01). That handicaps the audit on the control, but by far less than a gap of 0.55 against 0.04.

## 4. Which unit

Mean share of clauses passing the audit, three writers each:

| Unit | Verses | Passing the audit |
|---|---|---|
| **Rome** | 432 | **0.788** |
| Corinth (1–2 Cor) | 693 | 0.758 |
| Thessalonica (1–2 Thess) | 136 | 0.591 |
| Ephesus | 155 | 0.515 |
| Colossae | 95 | 0.439 |
| Philippi | 104 | 0.394 |
| Galatia | 149 | 0.349 |

- **Writer agreement** on the order of the seven: Kendall's W 0.825, p 0.0023.
- **Each writer's top unit:** haiku Corinth; sonnet Rome; opus Rome.
- **The candidates:**

  | Candidate | Source of the candidate | Rank |
  |---|---|---|
  | Rome | the working assignment, §5.19bf | 1 |
  | Ephesus | BLIND-01 compression | 4 |
  | Colossae | BLIND-01 compression | 5 |
  | Philippi | third on the Muratorian and Tertullian lists | 6 |
  | Galatia | third on Victorinus's list | 7 |

**Size, not controlled in the design.** The two largest units come first. A larger source offers a writer more verses to choose from. The null controls for chance within a unit, not for the range of choice.
- Across all seven units, size and audited share go together, Spearman 0.64 (p 0.12).
- Among the five shorter units, size and share are unrelated, Spearman 0.10.
- Rome ranks above Corinth although it is a little over half its size (432 verses against 693).

So Rome first is not size alone, but size explains much of the order at the top.

## 5. The clause map

How many of the 21 Pauline jobs, and of the 21 Ignatian, pass the audit on each clause:

| Clause | Target | Paul | Ignatius | Pauline units |
|---|---|---|---|---|
| T1 | τῷ ἀγγέλῳ … ἐκκλησίας γράψον | 19 | 0 | all seven |
| T2 | ὁ ἔχων τὴν ῥομφαίαν τὴν δίστομον τὴν ὀξεῖαν | 3 | 0 | Galatia, Rome |
| T3 | οἶδα ποῦ κατοικεῖς | 11 | 3 | all seven |
| T4 | ὅπου ὁ θρόνος τοῦ Σατανᾶ | 12 | 1 | Colossae, Corinth, Rome, Thessalonica |
| T5 | κρατεῖς τὸ ὄνομά μου | 16 | 2 | all but Galatia |
| T6 | οὐκ ἠρνήσω τὴν πίστιν μου | 10 | 2 | Corinth, Ephesus, Philippi, Rome |
| T7 | Ἀντιπᾶς ὁ μάρτυς μου ὁ πιστός μου | 19 | 0 | all seven |
| T8 | ὃς ἀπεκτάνθη παρ' ὑμῖν | 11 | 0 | all but Galatia, Philippi |
| T9 | ὅπου ὁ Σατανᾶς κατοικεῖ | 17 | 4 | all but Galatia |
| T10 | ἔχω κατὰ σοῦ ὀλίγα | 1 | 0 | Thessalonica |
| T11 | κρατοῦντας τὴν διδαχὴν Βαλαάμ | 6 | 1 | Corinth, Rome, Thessalonica |
| T12 | βαλεῖν σκάνδαλον ἐνώπιον τῶν υἱῶν Ἰσραήλ | 13 | 0 | all seven |
| T13 | φαγεῖν εἰδωλόθυτα καὶ πορνεῦσαι | 16 | 2 | all but Philippi |
| T14 | τὴν διδαχὴν τῶν Νικολαϊτῶν ὁμοίως | 11 | 0 | Colossae, Corinth, Philippi, Rome, Thessalonica |
| T15 | μετανόησον οὖν | 7 | 3 | Corinth, Rome, Thessalonica |
| T16 | ἔρχομαί σοι ταχύ | 14 | 0 | all but Corinth |
| T17 | πολεμήσω … ἐν τῇ ῥομφαίᾳ τοῦ στόματός μου | 15 | 1 | all seven |
| T18 | ὁ ἔχων οὖς ἀκουσάτω … | 7 | 0 | all but Ephesus |
| T19 | τῷ νικῶντι δώσω … τοῦ μάννα τοῦ κεκρυμμένου | 6 | 0 | Colossae, Corinth, Ephesus, Rome |
| T20 | δώσω αὐτῷ ψῆφον λευκήν | 8 | 0 | Corinth, Ephesus, Galatia, Rome, Thessalonica |
| T21 | ὄνομα καινὸν γεγραμμένον | 18 | 0 | all seven |
| T22 | ὃ οὐδεὶς οἶδεν εἰ μὴ ὁ λαμβάνων | 13 | 1 | all but Thessalonica |

- **Shared stock**, passing from every unit: the address (T1), the faithful witness (T7), the stumbling block before the sons of Israel (T12), the sword-war (T17), the new name written (T21).
- **Hardest for Paul to reach:**
  - the double-edged sword as self-description (T2: Galatia and Rome only);
  - "I have a few things against you" (T10: one job);
  - the teaching of Balaam (T11);
  - the hidden manna (T19).
- **What the control reaches at all:** dwelling (T3, T9), the throne of Satan (T4), the name (T5), denying the faith (T6), Balaam (T11), idol food (T13), repentance (T15), the sword (T17), the unknown name (T22).

## 6. Limits, recorded as data

1. **Origin is given per clause, so partial imports are hidden.** In 212 of the Pauline clauses claimed from the source, the writer's note records an import inside the clause, usually a name: Antipas, Balaam, Balak, the Nicolaitans. The audit tests the cited verses against the whole clause; it does not separate the imported word.
2. **The audit sees each clause against its cited verses directly.** A long chain of substitutions that ends far from its verses fails the audit even when every step is honest. A short chain that keeps words passes.
3. **Frame kinds are not seen**, as in RECOVER-01.
4. **Size is not controlled** (§4).

## 7. Standing

1. Paul supplies far more of Pergamum than Ignatius does under the same rules. The conventional account predicts this too; it does not decide direction.
2. Among Paul's seven, Romans reaches Pergamum best, and Corinthians next. The three writers agree on the order (W 0.83, p 0.002). Rome–Pergamum, the pair in the working assignment (§5.19bf, from ROOT2 within Paul), comes first here; BLIND-01's compressions did not repeat it (Rome→Thyatira). Size explains part of the order, though Rome stands above the larger Corinthians.
3. The ancient lists' units at Pergamum's place come last: Philippi sixth, Galatia seventh.
4. The full-book arm (PB) is sealed and waiting for your word.
