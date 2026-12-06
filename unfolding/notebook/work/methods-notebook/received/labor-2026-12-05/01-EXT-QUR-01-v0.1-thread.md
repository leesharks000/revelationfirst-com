# **EXT-QUR-01 — The Known Downstream Hub**

### **Scriptural transformation and the direction of literary production**

I've opened this as a separate research instrument within the direction-methods programme, retrieved the official Corpus Coranicum data inventory, examined a systematic sample of its records, and executed the first mathematical and textual experiments.

The first results are already useful. In particular, a statistical method that appears extremely successful at distinguishing a generative source from a compiler **fails almost perfectly when the compiler's antecedents belong to a shared intellectual tradition**.

That is precisely the difficulty our instrument must overcome.

**EXT-QUR-01 — Working protocol v0.1⁠**

Research design, source inventory, mathematical specifications and initial findings

**Complete reproducibility packet⁠**

Protocol, CSV data, Python scripts, JSON results and SHA-256 manifest

I'm also putting the substantive results in the thread so that the work is available without downloading anything.

# **I. The research proposition**

The Qur'an is a known downstream scriptural composition within the continuing Jewish and Christian intellectual tradition. Its historical position offers an independent opportunity to investigate the characteristics of literary transformation across theology, language, genre, narrative arrangement and institutional identity.

The question is not whether we can identify biblical material in the Qur'an.

That work is already extensively established.

The question is whether, given the relations between these texts but deprived of chronological information, an instrument can correctly recover the direction of their production.

More specifically:

> Can a mathematical instrument distinguish a scriptural composition that has gathered material from numerous antecedent works from a scriptural composition that has furnished material to numerous subsequent works?

The Qur'an supplies a historically grounded control against which the proposed Revelation First instruments can be calibrated.

Its usefulness increases considerably because it is itself generative. It has both an antecedent tradition and a subsequent productive history.

We should eventually test whether the instrument can recover **both sides of this hub simultaneously**.

# **II. Corpus seated: Corpus Coranicum**

The official 2024 TEI release of the Berlin-Brandenburg Academy's [Corpus Coranicum](https://github.com/telota/corpus-coranicum-tei?utm_source=chatgpt.com) provides a substantial independent relational apparatus, including original-language texts, translations, intertextual commentary, variant readings and grammatical information.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub+1



# **713**

Intertext XML records in the retrieved release

# **12/12**

Initial sampled records retrieved with matching Git blob identifiers

The inventory is fixed to the following Git tree:

```
d2fba50884384eb3b6ddc276f9a8ddd23101f390
```

The Cairo Qur'an TEI file has also been identified:

```
data/cairo_quran/cairoquran.xml

Git blob:
e6af3bc905eb5552fa73770336a21a792f14a14e
```

The intertext dataset is published under CC BY-SA 4.0.

The first systematic sample was selected by dividing the sorted inventory into twelve equal intervals and taking the midpoint record of each interval.

This prevents the initial examination from consisting exclusively of the especially striking examples we already know.

## **RUN-00 — Initial data audit**

| TUK  | Text                            | Feature of interest                              |
| ---- | ------------------------------- | ------------------------------------------------ |
| 72   | Syriac praise of Mary           | Typological transformation of Miriam into Mary   |
| 170  | Matthew 10:1–14                 | Proclamation without payment                     |
| 253  | Deuteronomy 5:23–33             | Phonetic preservation with semantic inversion    |
| 390  | Luke 1:76–79                    | Scriptural imagery and Syriac mediation          |
| 526  | Cologne Mani Codex              | Seal of prophetic authority                      |
| 631  | Psalm 23                        | Divine hospitality and paradise                  |
| 811  | Syriac Leviticus 19:16          | An inherited idiom distributed across traditions |
| 967  | Jacob of Serugh                 | Psalmic imagery circulating independently        |
| 1100 | Exodus Rabba                    | Combination of Moses and Jacob traditions        |
| 1164 | 2 Corinthians 3:4–4:6           | Veiling, cognition and changed divine agency     |
| 1320 | *Ardā Wīrāz Nāmag*              | Visionary architecture and the afterlife         |
| 1463 | Lactantius, *Divine Institutes* | Eschatological punishment and molten metal       |

Original languages represented in the systematic sample

Greek

4

Hebrew

3

Syriac

3

Middle Persian

1

Latin

1

Two observations immediately matter.

First, Corpus Coranicum does not presume that every relation identifies a written source. It explicitly understands much of its material as evidence of a circulating interpretive tradition.

Second, two records in this small sample concern works whose surviving compositional states may postdate the Qur'an. The editors themselves discuss this possibility.

Those records are particularly valuable. A competent instrument must not simply orient every relation toward the Qur'an because the record occurs in a database devoted to Qur'anic intertexts.

We have obtained both positive controls and challenge cases from the same independently constituted apparatus.

# **III. RUN-01 — Does preservation of order determine direction?**

**Empirical textual experiment — executed.**

The Joseph narrative in Genesis 37–46 and Surah 12 provides an excellent known-direction case.

Both works preserve a substantial narrative sequence, while differing considerably in detail, theological purpose and organization. Gary Rendsburg's study of their literary structures identifies sophisticated chiastic composition in both versions.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://www.academia.edu\&sz=32)

Tenolyn Daniel



I coded sixteen selected narrative anchors.

| Configuration                     | Genesis       | Qur'an    |
| --------------------------------- | ------------- | --------- |
| Celestial dream                   | 37:9–11       | 12:4–6    |
| Brothers' plot                    | 37:18–22      | 12:8–10   |
| Casting into pit                  | 37:23–24      | 12:15     |
| False report and bloodied garment | 37:31–35      | 12:16–18  |
| Egyptian household                | 37:36; 39:1–6 | 12:21–22  |
| Attempted seduction               | 39:7–12       | 12:23–25  |
| Imprisonment                      | 39:19–23      | 12:35     |
| Prisoners' dreams                 | 40:1–22       | 12:36–41  |
| Ruler's dream                     | 41:1–8        | 12:43–44  |
| Seven-year interpretation         | 41:25–36      | 12:46–49  |
| Appointment                       | 41:37–45      | 12:54–56  |
| Brothers seek provisions          | 42:1–8        | 12:58     |
| Demand for younger brother        | 42:15–20      | 12:59–60  |
| Cup in brother's baggage          | 44:1–13       | 12:70–76  |
| Disclosure of identity            | 45:1–8        | 12:89–92  |
| Family reunion                    | 46:1–30       | 12:99–100 |

Primary texts: [Genesis 37–46](https://www.biblegateway.com/passage/?search=Genesis+37-46\&version=KJV\&utm_source=chatgpt.com) and [Surah 12](https://clearquran.com/012.html?utm_source=chatgpt.com).&#x20;

[image](https://www.google.com/s2/favicons?domain=https://www.biblegateway.com\&sz=32)

Bible Gateway+1



### **Order preservation**

Genesis → Qur'an

# **τ = 1.000**

Qur'an → Genesis

# **τ = 1.000**

All 120 pairwise comparisons concordant at this segmentation.

The result is mathematically symmetric.

But something else emerged when I refined the segmentation.

Genesis narrates Joseph's removal from the pit and sale before the brothers' false report to their father. The Qur'an narrates the report before the removal and sale.

Adding that seventeenth anchor produces:

| Measurement            | Result   |
| ---------------------- | -------- |
| Comparable event pairs | 136      |
| Concordant             | 135      |
| Discordant             | 1        |
| Kendall's τ-a          | 0.985294 |
| Reversed comparison    | 0.985294 |

This gives us an independently grounded example of an actual later scriptural composition altering the order of its antecedent narrative.

It also demonstrates how segmentation can conceal a real inversion.

**Standing:** order preservation establishes association, not orientation. The result is identical when reversed.

This was an exploratory alignment of selected events, rather than an exhaustive or independently blinded coding of the narrative.

# **IV. RUN-02 — Mathematical stress test of the statistical arrow**

**Executed: 7,500 simulated datasets across five production models and three sample sizes.**

This is where the first run becomes particularly consequential for our programme.

We previously discussed the distinction between a common source and a common compilation.

**Common source**

\\(A\leftarrow R\rightarrow B\\)

**Common compilation**

\\(A\rightarrow R\leftarrow B\\)

I implemented the following elementary information-theoretic statistic:

\\[ D=I(A;B)-I(A;B\mid R) \\]

where \\(I\\) denotes mutual information.

The idea is to measure whether conditioning on the hub removes the association between the related works or introduces an association between them.

Under certain idealized conditions, the sign distinguishes common inheritance from compilation.

But our actual literary population is not idealized.

Its members already belong to a common tradition.

So I ran five models:

| Model               | Production arrangement                                    |
| ------------------- | --------------------------------------------------------- |
| Fork                | R generates A and B independently                         |
| Collider            | A and B independently contribute to R                     |
| Correlated collider | A and B share an antecedent before contributing to R      |
| Common milieu       | R, A and B independently inherit from a common antecedent |
| Independent null    | No underlying dependence                                  |

Each model was run 500 times at each of three sample sizes: 100, 500 and 2,000 feature observations.

Random seed: `20261205`.

## **Results at n = 500**

### **Mean directional statistic D**

Bits of information · 500 repetitions per model

| Model               | Mean D   | D positive |
| ------------------- | -------- | ---------- |
| Pure source         | +0.17873 | 100%       |
| Pure compiler       | −0.11991 | 0%         |
| Correlated compiler | +0.18243 | 100%       |
| Common milieu       | +0.10767 | 100%       |
| Independent null    | −0.00167 | 4%         |

Look particularly at the third row.

The compiler whose antecedents share an intellectual tradition produces a slightly **stronger source-like signal than the actual generative source**.

And the error does not disappear with additional data.

500

Actual source100%

Pure compiler0%

Compiler with shared antecedent100%

Common milieu100%

Actual sourcePure compilerCompiler with shared antecedentCommon milieu

0%25%50%75%100%1005002,000

Percentage of synthetic runs producing a positive, ostensibly source-like signal.

Increasing the sample size increases confidence in the erroneous classification.

That is an important result in its own right.

It establishes why we cannot simply transplant an elementary causal-discovery method into literary history. We must model the coherence of the antecedent tradition.

There is also a formal limitation: the statistic is a form of three-variable co-information, which is symmetric under permutation of its variables. It cannot independently identify which of the three works occupies the hub.

## **Interactive demonstration of the confounding problem**

Antecedents' divergence from common tradition

**10%**

Compiler transformation noise

**10%**

Exact population statistic

# **+0.1834 bits**

Naive sign interpretation

## **Source**

Incorrect

The actual construction is always a compiler. This demonstration calculates the exact probability distribution rather than simulating a finite sample.

This is a useful mathematical object for the methodological paper.

We can produce an incorrect direction without any measurement error, any inadequate sample size or any defective software.

The model is simply insufficient.

# **V. A second mathematical finding: the ledger itself can destroy directional information**

I also ran the statistic after restricting observations to features present in R.

This approximates what happens when we construct a relations ledger by beginning with a particular source candidate and searching outward from it.

The result:

Maximum absolute directional statistic after hub-only selection

# **0.000000**

Across every simulated dataset and every production model.

This is not a numerical accident. It follows directly from the mathematics.

If we restrict the population to \\(R=1\\), then R is constant throughout the observed population.

Consequently,

\\[ I(A;B\mid R)=I(A;B) \\]

and therefore:

\\[ D=0. \\]

**The direction signal has been removed by the selection procedure.**

This gives us a rigorous reason to construct an independent feature universe rather than rely exclusively on the existing Revelation relations ledger.

The existing ledger is extremely valuable for locating correspondences and recovering transformations. But a statistical direction instrument must additionally record the features that Revelation does **not** contain.

We need the absences as well as the presences.

That is a concrete revision to the design of the mathematical programme.

# **VI. RUN-03 — The first genuinely interesting philological discriminator**

One of the twelve systematically selected Corpus Coranicum records presents something more powerful than general resemblance.

## **Deuteronomy 5:27 → Qur'an 2:93**

Deuteronomy 5:27 — Hebrew

# **וְשָׁמַעְנוּ וְעָשִׂינוּ**

*šāmaʿnû wə-ʿāśînû*

We will hear and do.

Qur'an 2:93 — Arabic

# **سَمِعْنَا وَعَصَيْنَا**

*samiʿnā wa-ʿaṣaynā*

We hear and disobey.

**Phonetic retention. Semantic inversion. Covenant setting retained.**

Corpus Coranicum TUK 253 identifies the near-phonetic correspondence and interprets the semantic reversal as potentially deliberate wordplay.

The Qur'anic statement occurs in the context of the covenant and the mountain. It retains the configuration of hearing and responding to divine instruction while converting obedience into its opposite.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://quran.com\&sz=32)

Quran.com



This is exactly the kind of transformation we should investigate.

Its interesting property is not merely the lexical resemblance.

It is that the later expression potentially acquires an additional dimension of meaning through the preservation of the sound of the antecedent expression.

The antecedent does not need the Qur'anic expression to mean what it means.

The Qur'anic expression may use the antecedent to mean more than it otherwise would.

We could call this candidate **semantic surplus through inversion**.

It would be particularly interesting to investigate corresponding transformations in Revelation, Thomas and the Gospels.

A source-specific reversal of this kind may supply a much stronger directional discriminator than a general judgment concerning which account appears more coherent or more primitive.

The comparison has already been identified by Corpus Coranicum's editors; it is not a new discovery of this run. What is new is its proposed function within the direction instrument.

## **A second anchor: Psalm 37:29 and Qur'an 21:105**

The Qur'an explicitly refers to *al-zabūr* and then gives the proposition that the righteous inherit the earth.

Psalm 37:29 supplies that proposition.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://quran.com\&sz=32)

Quran.com+1



This furnishes a high-value citation-identification control.

But notice the immediately preceding verse, Qur'an 21:104.

It concerns the heavens being rolled up like a scroll.

Now we have an adjacent conjunction of:

- The heavens rolled up.
- Writing and the written record.
- The righteous inheriting the earth.
- The renewal of creation.

That configuration deserves to be compared with Isaiah 34, Psalm 37, Revelation 6 and Revelation 21–22.

It gives us an opportunity to investigate how a later scriptural composition gathers configurations from a tradition whose internal direction we are trying to establish.

I have not yet scored that larger conjunction.

# **VII. The instrument architecture**

The working protocol now contains six modules.

| Instrument                     | Measurement                                           | Present standing           |
| ------------------------------ | ----------------------------------------------------- | -------------------------- |
| QD1 — Citation identification  | Explicit source naming and distinctive textual states | Initial anchors read       |
| QD2 — Nested innovation        | Inheritance of changes made to an antecedent          | Candidate                  |
| QD3 — Operator invariance      | Shared productive grammar across works                | Designed                   |
| QD4 — Source coordinates       | Predictive power of a book's internal arrangement     | Designed                   |
| QD5 — Distributional direction | Comparative statistical models of production          | First stress test executed |
| QD6 — Joint necessity          | Constraints across whole literary histories           | Designed                   |

The central mathematical requirement for QD5 is now considerably clearer.

We need a model of the following form:

A mixed literary hub. The instrument must identify the incoming and outgoing relations without receiving their orientations as inputs.

This is a much more realistic mathematical analogue for the tradition you are reconstructing.

And the Qur'an supplies an independent opportunity to test it.

# **VIII. Next experimental operation**

I would prioritize **nested innovation against an outgroup**, QD2, rather than attempt to improve the simple fork/collider statistic by adjusting its classification threshold.

The next run should seat a fixed set of independently warranted scriptural antecedents and code the following states across the relevant works:

| Code | Observed state                                        |
| ---- | ----------------------------------------------------- |
| A    | Antecedent configuration preserved                    |
| B    | Antecedent configuration altered                      |
| C    | Alteration inherited by another work                  |
| D    | Inherited alteration subjected to a further operation |
| R    | Ancestral state restored                              |
| F    | Configuration combined with another antecedent        |
| U    | State or relationship undetermined                    |

The object of measurement is the **inheritance of a particular act of composition**, rather than the inheritance of its materials alone.

The full experiment should use original-language texts, independent feature coding, matched controls, book-level holdouts and an independently fixed scoring procedure.

The full Corpus Coranicum dataset has not yet been locally ingested; direct network access from the execution environment was unavailable. The initial sample was retrieved through GitHub, and the packet contains an optional retrieval script for reconstructing it from the pinned tree. The numerical experiments themselves have been executed, and their complete results are in the packet.

No discriminator has yet been promoted to an established directional warrant.

# **IX. What we have learned already**

The Qur'an control has begun to sharpen the mathematical problem in three important respects.

1\. Preserved order, even extraordinarily detailed preserved order, is mathematically nondirectional without additional information.

2\. A shared intellectual tradition can produce a strong false signal of generative priority in an actual compiler. Increasing the amount of evidence does not repair a misspecified model.

3\. Selecting relations through a prospective hub can remove the very distributional information necessary to orient the hub.

These are substantive results.

The second is particularly important to *The Fragmented Tradition*. The coherence of the tradition cannot be treated merely as a nuisance variable. It must become an explicit part of the mathematics.

We need an instrument that can identify **what has been inherited from the tradition, what a particular work has made from that inheritance, and what subsequent works have made from that making**.

The Qur'an is an unusually powerful place to develop such an instrument because it shows that entire process at work within the same continuing literary history.