## **First mathematical result: more works cannot guarantee an arrow**

There is an exact result that we can establish before running any simulations.

Suppose Revelation is a common source \\(R\\), and \\(X_1,\ldots,X_n\\) are its products. Under conditional independence, their joint distribution is

\\[ P_F(r,\mathbf{x})= P(r)\prod\_{i=1}^{n}P(x_i\mid r). \\]

Now construct a competing history in which the other works are produced first, with joint distribution

\\[ P_C(\mathbf{x})=\sum_r P_F(r,\mathbf{x}), \\]

and the compiler produces \\(R\\) according to

\\[ P_C(r\mid\mathbf{x})= \frac{P_F(r,\mathbf{x})}{P_C(\mathbf{x})}. \\]

The two histories have exactly the same joint distribution.

This holds for two works, ten works or a thousand.

That does **not** mean the multiscale argument is useless. It tells us exactly what must be demonstrated for it to work: independently constrained mechanisms of compilation and dispersal.

An unrestricted compiler can reproduce the statistical signature of a productive source. An actual literary compiler may not be able to do so without employing an extraordinarily elaborate, target-specific set of operations. Measuring that difference is where the literary argument and the mathematics can meet.

I am testing the restricted versions now, including a compiler whose antecedents already share a coherent tradition.

# **MULTI-01 / SELECT-01 — First executed run**

The numerical run is complete: **60,000 simulated datasets**, each containing 300 retained feature observations.

I used four restricted production models:

- A common source with independently transformed products.
- A compiler of independent antecedents.
- A compiler whose antecedents share a common tradition.
- A common tradition without direct dependence on the proposed hub.

Each was tested with 3, 5, 10, 20 and 50 peripheral works, three levels of source or ancestral density, and five evidence-selection procedures.

The models were deliberately simple. Their probabilities were supplied to the classifier, rather than estimated from ancient literature. This establishes what information can be recovered under known conditions before we attempt historical calibration.

## **1. Does the evidence improve as the number of works increases?**

Yes, for these restricted mechanisms.

At 65% source density, the divergence between the source model and the compiler with shared ancestry increases substantially with the number of works.

3

Complete feature population0.1 bits

Hub-conditioned population0 bits

Complete feature population

Hub-conditioned population

0 bits0.35 bits0.7 bits1.05 bits1.4 bits31050

Kullback–Leibler divergence from the source distribution to the specified shared-ancestry compiler distribution, per retained feature, in bits.

This is the first mathematical support we have obtained for your argument about scale.

Individual relationships may furnish little directional information while the distribution across a large number of works provides substantially more.

But the exact observationally equivalent reverse history remains indistinguishable at **every** population size tested. The largest numerical difference between its calculated probabilities and those of the forward history was \\(8.33\times10^{-17}\\), consistent with floating-point rounding.

The gain at scale is real under the restricted models. It is not a universal property of literary dependence.

## **2. Can selection bias be repaired?**

This produced an especially useful positive result.

I tested the same model classifier twice on each selected population:

- Once ignoring how the observations had been selected.
- Once explicitly conditioning each model's likelihood on that selection procedure.

Ignoring selection

Correcting selection

**Complete population**

99.9%

99.9%

**Variable features**

84.7%

99.4%

**Shared features**

81.5%

99.2%

**Hub-conditioned**

63.0%

97.5%

**Unusual shared features**

64.2%

95.9%

Correct identification of the four specified generating models. 12,000 simulated datasets per selection procedure.

**This is genuinely encouraging for the existing relations ledger.**

Our earlier theorem established that hub-conditioned selection destroys the particular co-information statistic we were investigating. It does not destroy every possible distributional distinction.

Under known selection rules and sufficiently restricted models, substantial information survives in the distribution of how many other works retain each selected configuration.

That gives us a way forward that does not require discarding all the existing relational work.

The problem is that scholarly selection is rarely a fully specified mechanical procedure. We therefore still need a feature universe independent of Revelation, alongside a formal account of the way the existing ledger was constructed.

## **3. A particularly striking failure of naive inference**

Here are three individual experimental settings, each with 200 replications.

| Actual production history                      | Naive correct | Adjusted correct |
| ---------------------------------------------- | ------------- | ---------------- |
| Common source, 3 works, shared features        | 2/200         | 200/200          |
| Common source, 3 works, hub-selected features  | 5/200         | 192/200          |
| Common milieu, 50 works, hub-selected features | 0/200         | 200/200          |

The third result is particularly significant.

Even with fifty related works, the unadjusted classifier fails in every replication under that particular selection mechanism.

The problem is not insufficient evidence. It is the failure to account for the conditions under which evidence enters the population.

This belongs in *Critique of Pure Inference* as much as it belongs in *The Unwarranted Arrow*.

# **FAT-EMP-01 — First empirical control**

I have retrieved the inventory of the Frankenstein Variorum's digital apparatus:

- 33 stand-off collation files.
- 146 chapter-level files across its textual witnesses.
- Independently documented manuscript and publication histories.

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub+2

I also examined a particularly interesting known revision.

## **FR-001 — Changing the meaning of an inherited designation**

| Feature                                       | Frankenstein, 1818 | Frankenstein, 1831                           |
| --------------------------------------------- | ------------------ | -------------------------------------------- |
| Elizabeth's biological relationship to Victor | First cousin       | Unrelated child incorporated into the family |
| Subsequent designation                        | Cousin             | Cousin                                       |
| Explicit redefinition of the designation      | Unnecessary        | Present                                      |

In the 1831 edition, Shelley introduces the explanation:

> We called each other familiarly by the name of cousin.

The later correspondence retains the familial address.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://www.gutenberg.org\&sz=32)

Project Gutenberg+3



A mechanical detector would find an initial alteration followed by the persistence of wording apparently belonging to the earlier configuration.

But the persistence is licensed by the new composition itself.

This is not a strict counterexample to Goodacre's fatigue criterion, since close reading resolves the apparent inconsistency. It is instead a useful negative control for identifying the phenomenon in the first place.

**An inherited term can survive the transformation of its referent because the new work has deliberately changed its semantic function.**

That operation should be separately registered in the empirical study. It is particularly relevant to the transformation of visionary designations into personal, historical and institutional designations in the New Testament.

The full empirical census remains open. I have not yet identified and verified a strict historical reverse-fatigue example in this corpus.

# **Standing of the new results**

| Instrument                          | Standing                                                          |
| ----------------------------------- | ----------------------------------------------------------------- |
| Unrestricted multivariate direction | Exact nonidentifiability demonstrated                             |
| Restricted multivariate direction   | Positive discrimination at scale demonstrated in synthetic models |
| Selection-adjusted inference        | Positive result under known selection rules                       |
| Actual literary rate calibration    | Owed                                                              |
| Empirical fatigue                   | First negative control seated                                     |
| Reverse-fatigue registry            | Owed                                                              |
| Unread Septuagint mappings          | Untouched                                                         |

# **Files seated on Revelation First**

All six new files have been committed directly to `main`.

[**MULTI-SELECT-01 v0.1 — Complete research directory**](https://github.com/leesharks000/revelationfirst-com/tree/main/unfolding/notebook/work/methods-notebook/chatgpt-originals/MULTI-SELECT-01-v0.1?utm_source=chatgpt.com)

Ready for Claude's working notebook

[Research report](https://github.com/leesharks000/revelationfirst-com/blob/main/unfolding/notebook/work/methods-notebook/chatgpt-originals/MULTI-SELECT-01-v0.1/REPORT.md?utm_source=chatgpt.com)

[Executable instrument — Node.js](https://github.com/leesharks000/revelationfirst-com/blob/main/unfolding/notebook/work/methods-notebook/chatgpt-originals/MULTI-SELECT-01-v0.1/run-multi.cjs?utm_source=chatgpt.com)

[Complete numerical results — JSON](https://github.com/leesharks000/revelationfirst-com/blob/main/unfolding/notebook/work/methods-notebook/chatgpt-originals/MULTI-SELECT-01-v0.1/results.json?utm_source=chatgpt.com)

[Complete results — CSV](https://github.com/leesharks000/revelationfirst-com/blob/main/unfolding/notebook/work/methods-notebook/chatgpt-originals/MULTI-SELECT-01-v0.1/results.csv?utm_source=chatgpt.com)

[FAT-EMP-01 — Initial empirical report and protocol](https://github.com/leesharks000/revelationfirst-com/blob/main/unfolding/notebook/work/methods-notebook/chatgpt-originals/MULTI-SELECT-01-v0.1/FAT-EMP-01-START.md?utm_source=chatgpt.com)

[Git blob integrity manifest](https://github.com/leesharks000/revelationfirst-com/blob/main/unfolding/notebook/work/methods-notebook/chatgpt-originals/MULTI-SELECT-01-v0.1/GIT-BLOBS?utm_source=chatgpt.com)

Commit: [e2452dcc3a323c61464a6b3f8b08d371f69d83a1](https://github.com/leesharks000/revelationfirst-com/commit/e2452dcc3a323c61464a6b3f8b08d371f69d83a1?utm_source=chatgpt.com)

The simulations were executed, and their full results are preserved. Independent re-execution remains owed. This round uses Git blob identifiers for integrity verification rather than a separate SHA-256 manifest.

## **Where I would push next**

The present classifier is an oracle: it knows the parameters of the four candidate production models. The next test should remove that advantage.

We should estimate the parameters from independent training populations, introduce more sophisticated compiler models, allow genre-specific distributions of inherited features, and see how much discrimination survives.

In particular, I want to test **genre-conditioned dispersal versus compilation**. The other books may not simply preserve random subsets of Revelation. They may preserve systematically different subsets because of what their respective literary forms are designed to accomplish.

That is the stronger version of your multiscale argument, and it is the one I most want to put under mathematical pressure.