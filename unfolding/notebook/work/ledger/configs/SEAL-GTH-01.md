# SEAL-GTH-01: a Greek Thomas, reconstructed by rule, with its accuracy measured

Sealed before any lexicon was built or any alignment scored, 6 December 2026, about 01:25. Instrument: gth01.py. Not committed. Nothing here is seated.

## 1. The rulings

The author:
- **23:05:** "we might as well reconstruct a greek thomas if one is not public domain yet". None was found: the scholarly retroversions are under copyright.
- **23:20:** "what we would ideally want to do, is look at the particular relationship between the extant greek thomas and the coptic, and let that form the translation algorithm for the rest".
- **23:25:** "i think the reconstructed letters will have to count... besides - that is the atomistic level at which philologists do their jobs extremely well."
- **23:30:** "we can make ot primary but it is ok to work with wells' text - were not seating it, well attribute it appropriately, and this is as cleanly academic use as it is possible to be."

## 2. Texts

- **Thomas, Coptic:** Coptic SCRIPTORIUM, NHC II,2, TEI (CC-BY 4.0; seated as coptic-gnostic). Units are sayings 0–114 plus the subtitle. Words are taken with lemma, POS and language tag.
- **Thomas, Greek:** P.Oxy. 654, 1, 655, DCLP EpiDoc (CC BY; seated as nh-greek-witnesses). **Restored letters count** (23:25). Every Greek root is marked *preserved* if all its letters are on the papyrus, *restored* otherwise.
- **Backoff, primary:** the Sahidic Old Testament, CoptOT (Crosswire), as annotated by Coptic SCRIPTORIUM (sahidic.ot, TT format; CC-BY-SA 4.0), aligned verse by verse with Swete's Septuagint as seated.
- **Backoff, secondary:** Sahidica, the Sahidic New Testament (© 2000–2006 J. Warren Wells, for academic use only), as annotated by Coptic SCRIPTORIUM (sahidica.nt, TT format), aligned verse by verse with the Nestle 1904 Greek (MACULA roots). Used, attributed, not seated (23:30). Held in a scratch folder outside every repository.
- **Greek roots** are tagged as everywhere in the ledger: `cfg_multi.tag` (MACULA roots for the NT, lem.py elsewhere).

## 3. Units of translation

**Coptic content words:** POS in N, NPROP, V, VSTAT, VIMP, ADV, NUM, and every word tagged Greek. Articles, pronouns, prepositions, auxiliaries and conjugation bases are left out; they carry grammar, not lexis.

## 4. The tiers

Each Coptic content word of Thomas receives a Greek root from the first tier that covers it, and carries that tier's name.

**T1 — Papyrus.** Where a saying survives in Greek, its Greek roots stand as the text: preserved or restored, marked.

**T2 — Thomas's own correspondences.**
- **Aligning the papyri with the sayings.** Each papyrus's lines are aligned to the sayings in its scope, in the papyrus's own order (P.Oxy. 654: 0–7; P.Oxy. 1: 26, 27, 28, 29, 30+77b, 31, 32, 33; P.Oxy. 655: 24, 36–39). The alignment is monotone segmentation, maximizing the backoff-lexicon score between each line span and its saying.
- **Learning the pairs.** Within each aligned span, every (Coptic content lemma, Greek root) co-occurrence is a candidate. A candidate is accepted when it is either:
  - a loan identity (the transliterated loan's root is the root); or
  - a pair the backoff lexicon licenses at Dice ≥ 0.05, where the Greek root chosen is the one Thomas's papyrus actually has. This is the translator's choice among licensed Greek words.
- The learned pairs apply to Thomas's Coptic everywhere.

**T3 — Loans.** A Greek-tagged Coptic word is transliterated (as SEAL-MAP-TS-01 §3.2) and tagged as Greek. Its reliability is measured, not assumed (§6.2).

**T4 — Backoff.** For each Coptic lemma, the Greek root with the highest Dice score over aligned verses, at Dice ≥ 0.05 and at least 3 co-occurrences. OT first; where the OT has no entry, the NT, marked as such.

**Unresolved** words stay in the text as gaps, marked.

## 5. Dice

Over aligned verse pairs, Dice(c, g) = 2·n(c, g) / (n(c) + n(g)), counted on verse presence. A Coptic lemma or Greek root counts once per verse.

## 6. Measures, all reported

6.1 **Leave one saying out (the papyrus sayings).** For each saying aligned in T2, T2 is rebuilt without it. Its Coptic is retroverted through T2–T4, with T1 withheld, and the predicted Greek root set is compared with the papyrus's roots for its span. Precision and recall are reported overall, by tier, and on preserved roots alone beside all roots.

6.2 **Loan fidelity.** In the aligned spans: the share of Coptic loans whose root appears among the papyrus's roots for the same span.

6.3 **Backoff bias, by controls.**
- Sahidic Jonah and Ruth are retroverted by T4 built without them, once from the OT lexicon and once from the NT lexicon.
- Each retroversion is scored against every Greek text, as COMP's salience is: the share of its roots found in each Septuagint book and each NT book.
- **Prediction B1:** under the OT lexicon, each control's best Greek match is its own Septuagint book. **B2:** under the NT lexicon, likewise. If B2 fails where B1 holds, the NT backoff pulls toward the NT, and by how much is reported.

6.4 **Coverage.** Thomas's content words by tier: T1, T2, T3, T4-OT, T4-NT, unresolved.

## 7. Predictions

- **G1.** Leave-one-out recall on all papyrus roots, tiers T2–T4, is at least 0.30.
- **G2.** Loan fidelity (6.2) is at least 0.60.
- **B1** as stated in 6.3.

## 8. Output

`gth01-thomas-greek.json`: per saying, the ordered Coptic content words, each with its Greek root, tier and score, and for T1 its preserved or restored mark. It is not a literary text and does not claim to be one. It is the reading the instruments take.
