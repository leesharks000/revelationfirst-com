# GTH-01 and GTH-02: a Greek Thomas by rule — results

Seals: SEAL-GTH-01.md (ac7f8ae3…), SEAL-GTH-02.md (0e94abf3…), each sealed before its run. Scripts: gth_lex.py (the lexicons), gth01.py, gth02.py. Outputs: gth-lex.json, gth01.json, gth02.json, and **gth02-thomas-greek.json, the Greek Thomas**. Not committed. Nothing seated.

After GTH-01's seal and before any result was read, gth_lex.py was changed in one place: it keeps the ten best Greek roots per Coptic lemma instead of three. The seal's "licensed at Dice ≥ 0.05" asks for every licensed root, not only the top three.

## 1. Sources and their terms

| | Text | Terms |
|---|---|---|
| Thomas, Coptic | Coptic SCRIPTORIUM, NHC II,2 | CC-BY 4.0 (seated) |
| Thomas, Greek | P.Oxy. 654, 1, 655, DCLP | CC BY (seated); **restored letters count** (the author, 23:25), each root marked preserved or restored |
| Backoff, primary | the Sahidic OT, CoptOT (Crosswire), annotated by Coptic SCRIPTORIUM | CC-BY-SA 4.0 |
| Backoff, secondary | Sahidica, the Sahidic NT, © 2000–2006 J. Warren Wells, annotated by Coptic SCRIPTORIUM | academic use only; used, attributed, not seated (the author, 23:30) |

## 2. The lexicons (Dice over aligned verses)

- **OT:** 18,985 Coptic verses, 18,528 aligned with Swete; 2,313 lemmas.
- **NT:** 5,554 verses, 5,548 aligned with Nestle 1904; 1,296 lemmas.

Spot checks, OT first: ⲣⲱⲙⲉ ἄνθρωπος, ⲛⲟⲩⲧⲉ θεός, ϫⲟⲉⲓⲥ κύριος, ⲱⲛϩ ζάω, ϩⲏⲧ καρδία, ⲟⲩⲟⲉⲓⲛ φῶς, ⲕⲁⲕⲉ σκότος, ⲥⲱⲧⲙ ἀκούω, ⲉⲓⲱⲧ πατήρ, ⲙⲁⲁⲩ μήτηρ.

## 3. Results

| Measure | GTH-01 | GTH-02 |
|---|---|---|
| **G1**, leave-one-saying-out recall (≥ 0.30) | 0.298 (75/252), **failed** | **0.421 (106/252), held** |
| precision | 0.368 | 0.390 |
| recall, preserved roots only | 0.358 | 0.480 |
| precision by tier: T2 / T3 loans / T4-OT / T4-NT | 0.40 / 0.50 / 0.31 / 0.33 | **0.47** / 0.53 / 0.29 / 0.33 |
| **G2**, loan fidelity (≥ 0.60) | 0.50 (16/32), **failed** | same (T2 not involved) |
| **B1**, OT backoff places its controls | **held**: Jonah → Jonah (8), Ruth → Ruth (7) | same |
| **B2**, NT backoff places its controls | **failed**: Jonah → **Luke** (5), Jonah 3 | same |

**What GTH-01's failure was.** T2 let common roots win votes: ⲓⲏⲥⲟⲩⲥ → λέγω (from "λέγει Ἰησοῦς" in nearly every span), ⲉⲓⲱⲧ → θεός, ⲣⲱⲙⲉ → εἰμί. **Competitive linking (GTH-02) repairs it**: within each span a Greek root goes to the one Coptic word with the strongest claim on it. The pairs then read right: ⲓⲏⲥⲟⲩⲥ Ἰησοῦς, ⲣⲱⲙⲉ ἄνθρωπος, ⲉⲓⲱⲧ πατήρ, ⲉⲓⲣⲉ ποιέω, ⲉϩⲟⲩⲛ εἰσέρχομαι, ⲛⲁⲩ ὁράω, ⲕⲱ ἀφίημι, ϣⲓⲛⲉ ζητέω, ϩⲱⲡ κρύπτω, ⲛⲟⲩϫⲉ βάλλω, ⲟⲩⲱⲙ ἐσθίω, ϩⲏⲧ καρδία.

**What remains wrong in T2, visible in the pairs.**
- ⲉⲃⲟⲗ ("out") → εἰμί.
- Loan particles ⲁⲗⲗⲁ and ⲅⲁⲣ → οὐ. Their own roots are function words that the tagger drops, so they borrowed a neighbour.
- One ⲡⲉ → ἄνθρωπος.

Each is a token-level slip, not a systematic pull. A GTH-03 that keeps rootless loans out of T2 would fix the particle slip.

**The two failures, read.**
- **G2:** a loan in the Coptic stands where the papyrus has the same word half the time. Part of the other half is lacuna, since the span may not preserve that stretch. Part is the copies differing. The papyri are not the Coptic's own source, and Thomas's Coptic sometimes departs markedly from them.
- **B2:** the NT backoff pulls toward the NT. A Coptic Jonah retroverted through NT vocabulary lands closer to Luke than to Jonah. That bears out the ruling that the OT is primary, and it puts a number on the danger: anywhere the NT backoff fills a word, the result leans toward the NT.

## 4. The Greek Thomas (gth02-thomas-greek.json)

Thomas's 2,131 content words, by tier:

| T2, Thomas's own | T3, loans | T4-OT | T4-NT | unresolved |
|---|---|---|---|---|
| 969 | 137 | 816 | 42 | 167 |

Where a papyrus survives (21 aligned spans), its roots stand beside the Coptic retroversion, each marked preserved or restored.
- **Only 42 words (2%) rest on the NT backoff.** The instruments can run with or without them, and any relation that disappears without them rested on them.
- **The alignment** places each papyrus's lines on its sayings in order. P.Oxy. 654, for example: 0 lines 1–4, 1 lines 5–6, 2 lines 7–13, 3 lines 14–22, 4 lines 23–29. The full list is in gth02.json.

It is a sequence of Greek roots in Coptic word order, one per Coptic content word, each with its tier. It is not a literary Greek text, and it is what the instruments read.

## 5. Next

**Thomas, by this Greek, against every text.** Run at the configuration and phrase grains, sealed, with Thomas's own calibration: its sayings with received Synoptic parallels should find them above sayings without. It is run twice, with and without the T4-NT words.
