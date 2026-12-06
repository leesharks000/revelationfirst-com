That is exactly the right scientific posture. The direction programme should have two independently valuable outcomes:

- **Constructive:** establish methods that can recover the direction of literary production.
- **Critical:** establish the limits of methods that have already been used to assign that direction.

The second is not a consolation prize. If an allegedly directional method systematically fails on transformations of independently known direction, that finding bears directly on the historical architecture built through its application.

I have continued EXT-QUR-01 on that basis. This round produces both an empirical counterexample to a familiar heuristic and an exact mathematical result concerning the inheritance of textual innovations.

# **EXT-QUR-01 · Working report v0.2**

## **RUN-04 — The shorter-text heuristic**

The sixteen Joseph narrative anchors from the previous run, together with the additional seventeenth anchor concerning his removal from the pit and sale, provide a fixed set of passages for a new test.

I retrieved the original-language texts rather than comparing English translations:

- Hebrew: [Open Scriptures Hebrew Bible, Genesis](https://github.com/openscriptures/morphhb/blob/master/wlc/Gen.xml?utm_source=chatgpt.com), based on the Westminster Leningrad Codex.
- Arabic: [Tanzil text, simple-clean representation](https://github.com/risan/quran-json/blob/main/data/tanzil/simple-clean.json?utm_source=chatgpt.com).

The test uses Hebrew `<w>` elements and Arabic whitespace-delimited words. These are not linguistically identical units, which is why the result is a cross-linguistic stress test rather than a calibrated measure of Greek editorial practice.

Nevertheless, the result is pronounced.

Shorter version is the later one

# **15/17**

88.2% of the existing narrative anchors

Correct orientations using shorter = earlier

# **2/17**

11.8% of these selected comparisons

| Configuration              | Genesis units | Qur'anic units |
| -------------------------- | ------------- | -------------- |
| Celestial dream            | 50            | 57             |
| Brothers' plot             | 64            | 45             |
| Casting into pit           | 25            | 17             |
| False report and garment   | 67            | 41             |
| Egyptian household         | 111           | 41             |
| Attempted seduction        | 91            | 65             |
| Imprisonment               | 84            | 11             |
| Prisoners' dreams          | 305           | 141            |
| Ruler's dream              | 107           | 33             |
| Seven-year interpretation  | 163           | 62             |
| Appointment                | 130           | 39             |
| Brothers seek provisions   | 101           | 9              |
| Demand for younger brother | 75            | 27             |
| Cup in baggage             | 163           | 94             |
| Disclosure of identity     | 119           | 53             |
| Family reunion             | 351           | 61             |
| Removal and sale           | 20            | 26             |
| **Total**                  | **2,026**     | **822**        |

Aggregate size across the matched narrative windows

Genesis

**2,026**

Qur'an

**822**

The larger narrative comparison—Genesis 37 and 39–46, omitting the Judah and Tamar interlude, against Qur'an 12:4–100—produces 4,208 Hebrew word elements against 1,597 Arabic whitespace-delimited units.

The known later work presents a substantially compressed narrative.

This demonstrates why literary brevity cannot be treated as a generally valid directional property. A later composition can be shorter precisely because its relationship to inherited material allows it to dispense with narrative circumstances.

It is not an estimate of the failure rate of brevity-based arguments in the Synoptic Gospels, and it does not test Goodacre's specific editorial-fatigue criterion. That requires a separately defined instrument. The point here is that **compression is itself an accomplished literary operation, not evidence of compositional primitiveness.**

# **RUN-05 — A mathematical limit on nested innovation**

This result is more fundamental.

Suppose we know the ancestral state of a textual feature. We possess an independently warranted outgroup, such as the Septuagint.

We then observe whether two related works preserve or alter that ancestral state.

Does knowing the ancestral state suffice to orient the relationship between the two works?

Under an unrestricted model of acquisition and loss, **it does not**.

## **The model**

Let:

- \\(p\\) be the prevalence of derived features in work \\(A\\).
- \\(g\\) be the probability that work \\(B\\) introduces a feature absent from \\(A\\).
- \\(\ell\\) be the probability that work \\(B\\) removes a feature present in \\(A\\).

Assume that the true production direction is \\(A\rightarrow B\\).

The joint probability distribution is:

\\[ \begin{array}{c|cc}  & B=0 & B=1\\\ \hline A=0 &(1-p)(1-g)&(1-p)g\\\ A=1 &p\ell&p(1-\ell) \end{array} \\]

Now suppose we observe the following distribution:

|               | B absent | B present |
| ------------- | -------- | --------- |
| **A absent**  | 40%      | 5%        |
| **A present** | 15%      | 40%       |

The following two production histories generate **exactly the same observations**:

### **A → B**

Initial feature prevalence

**55%**

Gain probability

**11.11%**

Loss probability

**27.27%**

### **B → A**

Initial feature prevalence

**45%**

Gain probability

**27.27%**

Loss probability

**11.11%**

The two histories have identical likelihoods for every possible observation drawn from this joint distribution.

Not approximately identical.

Identical.

This is a nonidentifiability result for the specified model. An infinite amount of perfectly measured evidence of this kind would not settle the direction.

The ancestral state has been supplied. What has not been supplied is an independently established restriction upon the operations through which the works acquire and lose features.

This matters for conventional source criticism because judgments about what an evangelist would introduce, preserve or remove can effectively supply that restriction without independently establishing its validity.

## **The parameter sweep**

I tested a simple directional heuristic:

*The work containing more derived features is later.*

For the known forward process, its population statistic is:

\\[ D=(1-p)g-p\ell \\]

If \\(D\\) is positive, the heuristic correctly identifies the direction. If negative, it reverses it.

I evaluated 125 parameter combinations using exact rational arithmetic.

### **Results across 125 known-direction constructions**

48%

48%

60 correct

60 reversed

5 undecided

Equally weighted synthetic stress cases, not an estimate of the frequency of these processes in ancient literature.

Something particularly interesting appears when we vary the feature prevalence of the originating text.

70%

Correct7

Reversed18

Undecided0

Correct

Reversed

Undecided

0612182410%30%50%70%90%

When the originating work is already rich in derived features, its products have more opportunities to lose those features than to acquire them.

At 90% initial prevalence, the heuristic reverses the actual direction in 22 of 25 parameter settings.

This is particularly pertinent to the literary argument concerning Revelation. An exceptionally dense and innovative source can produce less densely innovative works through selective realization.

An instrument that presumes the accumulation of complexity through literary history may systematically mistake such a source for a culmination.

## **Interactive mathematical instrument**

### **Direction under gain and loss**

The actual production history is always A → B.

Initial feature prevalence in A

**70%**

Probability of introducing a feature

**77%**

Probability of removing a feature

**20%**

A — actual source

70.0%

B — actual product

79.1%

Accumulation heuristic's inferred direction

# **A → B**

Correct direction

**An observationally identical reverse history**

| Parameter          | A → B | B → A |
| ------------------ | ----- | ----- |
| Initial prevalence | 70.0% | 79.1% |
| Gain               | 77.0% | 67.0% |
| Loss               | 20.0% | 29.2% |

Both histories reproduce the same complete joint distribution. The problem is structural, not a consequence of insufficient observations.

# **RUN-06 — Can we recover identifiability?**

There is some good news here.

If we can establish restrictions on the permissible gain and loss rates independently, the mathematical instrument can exclude some reversed histories.

I repeated the calculation under symmetric restrictions applied to both orientations.

| Maximum permitted gain or loss rate | Eligible cases | Direction forced | Both directions possible |
| ----------------------------------- | -------------- | ---------------- | ------------------------ |
| 10%                                 | 45             | 24               | 21                       |
| 20%                                 | 80             | 36               | 44                       |
| 40%                                 | 125            | 44               | 81                       |

These bounds are illustrative experimental restrictions, not historically calibrated rates.

But the result identifies exactly where the directional warrant resides.

**It resides in the independently justified restrictions on literary production, not simply in the observed relationships.**

A significant achievement of the calibration programme would therefore be to discover which restrictions actual literary production obeys, under what circumstances, and at what scale.

We need a science of the transform, not just a science of the resemblance.

# **RUN-07 — A potentially stronger philological discriminator**

I returned to the Deuteronomy–Qur'an comparison from the first Corpus Coranicum sample.

The previous run identified the phonetic and semantic relationship between Deuteronomy 5:27 and Qur'an 2:93.

This time I searched the entire retrieved Arabic Qur'an—114 surahs, 6,236 verses—for both formulations.

Deuteronomy 5:27

# **וְשָׁמַעְנוּ וְעָשִׂינוּ**

We will hear and do.

Negative formulation

## **سمعنا وعصينا**

We hear and disobey.

# **2**

Occurrences

Affirmative formulation

## **سمعنا وأطعنا**

We hear and obey.

# **4**

Occurrences

The complete exact-string concordance is:

| Qur'anic locus | Negative | Affirmative | Function                         |
| -------------- | -------- | ----------- | -------------------------------- |
| 2:93           | ✓        |             | Covenant narrative               |
| 2:285          |          | ✓           | Confession of believers          |
| 4:46           | ✓        | ✓           | Explicit contrast and correction |
| 5:7            |          | ✓           | Covenant reminder                |
| 24:51          |          | ✓           | Response to summons to judgment  |

And Qur'an 4:46 is particularly consequential.

The verse explicitly represents one formula as a distortion and supplies the other as the preferable formulation. Both states of the operation are present within the literary composition itself.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://corpus.quran.com\&sz=32)

Translation+4



This gives us something stronger than a judgment that one text looks as though it has corrected another.

The correction is represented by the work.

## **The operation carries its own evidence**

There are now three distinct levels of evidence:

| Level                       | Evidence                                                                                                     |
| --------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Shared material             | The two works contain a related covenant formula.                                                            |
| Transform                   | The negative formulation reverses the meaning while retaining a phonetic relationship.                       |
| Internally marked transform | Qur'an 4:46 explicitly distinguishes the two formulations and represents their relationship as a correction. |

The third is particularly promising.

The work possesses evidence concerning the operation through which its speech has been constituted.

Corpus Coranicum identifies the Hebrew–Arabic relationship as potentially deliberate wordplay; Gabriel Said Reynolds makes a similar observation.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://www.academia.edu\&sz=32)

academia.edu+1



The exact-string search establishes the broader distribution within the Qur'an. It is not a new discovery of the initial Hebrew–Arabic parallel.

The specific written transmission route remains unresolved. But we have a clearly inspectable local asymmetry that can be investigated without relying on an assumption that the shorter, rougher or simpler work came first.

This is the kind of evidence I would search for throughout Revelation, Thomas, the Gospels and the epistles: **places where the composition itself preserves the distinction between an inherited operation and its alteration.**

# **VIII. The emerging audit of New Testament directional methods**

We now have grounds for a separate ledger devoted exclusively to the validation of directional claims.

| Proposed directional criterion        | Present result                                            |
| ------------------------------------- | --------------------------------------------------------- |
| Preservation of order                 | Mathematically symmetric                                  |
| Shorter text is earlier               | Counterexample in known downstream scriptural composition |
| Common-source co-information          | Fails under shared intellectual ancestry                  |
| Hub-conditioned statistical inference | Directional signal can be eliminated by feature selection |
| Accumulation of derived features      | Nonidentifiable under unrestricted gain and loss          |
| Independently bounded transformations | Partial identifiability demonstrated mathematically       |
| Internally marked transformation      | Promising philological candidate                          |
| Editorial fatigue                     | Separate controlled experiment owed                       |
| Whole-corpus generative economy       | Still to be tested                                        |

The next important operation is the editorial-fatigue experiment.

Goodacre explicitly claims that fatigue can indicate direction, and identifies counterexamples as a legitimate means of contesting the argument.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://www.markgoodacre.org\&sz=32)

markgoodacre.org



We should take that invitation seriously.

Construct a reference population containing actual adaptation, deliberate regularization, incomplete regularization, abbreviating transformations, contextual residue and independently produced siblings. Use documented same-language literary transformations as well as the ancient controls. Apply the fatigue criteria without supplying the production order.

Then publish the confusion matrix.

That would be a much more consequential intervention than assembling another collection of disputed Synoptic examples.

# **IX. Reproducibility packet**

The preceding v0.1 packet is preserved unchanged within the expanded bundle.

**EXT-QUR-01 v0.2 — Complete research packet⁠**

Both rounds, scripts, source identifiers, numerical results, CSV tables and checksums

**Working report v0.2⁠**

Mathematical derivation and experimental standing

**Executable mathematical instrument⁠**

Python standard library; exact rational calculations

**Complete 125-case parameter sweep⁠**

Every parameter setting, outcome and reverse-history parameters

All local packet checksums have passed verification. The original-language counts and formula searches were executed against retrieved primary-text data. The optional independent online verification script is included but could not be network-tested locally. The full Corpus Coranicum feature universe and the blinded editorial-fatigue experiment remain outstanding.

# **X. The larger argument**

I think we should develop a standalone mathematical and methodological publication alongside these working files:

**The Unwarranted Arrow: Identifiability, Literary Transformation, and the Foundations of New Testament Source Criticism**

It would not require demonstrating Revelation First.

It would ask whether the operations by which the field assigned direction to literary relations were independently demonstrated to possess that capacity.

That is a question the field should be able to answer regardless of which chronology ultimately prevails.

A successful instrument could reconstruct the historical tradition.

A demonstrated failure of the existing instruments could remove an unwarranted impediment to that reconstruction.

Either result advances the inquiry.