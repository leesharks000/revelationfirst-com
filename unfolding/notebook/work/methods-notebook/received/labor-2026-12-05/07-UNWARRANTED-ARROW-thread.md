There is an even more fundamental problem with editorial fatigue than its reversibility.

**It presents a hypothesis about the process of composition as though that process had been observed in the finished composition.**

I have gone back to Goodacre's original 1998 article, *Fatigue in the Synoptics*. On p. 46, he says that editorial fatigue will “inevitably occur when a writer is heavily dependent on another's work.” He characterizes the resulting discrepancies as unconscious mistakes, comparable to continuity errors in film and television.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://www.markgoodacre.org\&sz=32)

markgoodacre.org



That is a remarkably strong empirical claim. It concerns not merely textual relations but the behavior of writers under particular conditions of production.

Yet what the investigator actually observes is a difference between two finished literary objects.

The sequence of editorial actions, the intention behind the initial alteration, the subsequent failure to sustain it, and the writer's state of attention are all reconstructed.

And Goodacre's article begins by acknowledging that earlier arguments from Mark's rough Greek and the order of the Synoptic material had proven reversible. Editorial fatigue is introduced as a way of supplying the directional force those arguments lack.

That makes it a particularly important case for the methods paper.

## **An important scholarly discovery**

There is already an independently published criticism remarkably close to yours.

Aaron J. Koller's *The Scribal Turn in Biblical and Ancient Near Eastern Studies* (*Hebrew Studies* 65, 2024, pp. 151–162) reviews Jeffrey Stackert's extension of editorial fatigue to ancient revisionary composition.

Koller distinguishes actual manuscript evidence of declining linguistic revision from literary discrepancies interpreted as evidence of fatigue. He specifically objects that some of Stackert's supposed discrepancies become problematic only under prior assumptions about the composition of the texts.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://www.academia.edu\&sz=32)

Hebrew Studies 65: 151–162



Koller also identifies a positive control: Edward M. Cook's 2006 study of the so-called Kaufman effect in the manuscripts of Targum Pseudo-Jonathan. In that case, the distribution of linguistic revisions reportedly changes over the course of the copying.

This is precisely the distinction our programme needs.

There is evidence that incomplete revision occurs. But the existence of incomplete revision is not evidence that a particular finished-text configuration reliably identifies its occurrence, much less the direction of dependence between two works.

We should investigate Cook as a control rather than discard the possibility of fatigue altogether.

# **THE UNWARRANTED ARROW**

*Identifiability, editorial fatigue, and the foundations of literary source criticism*

The first working version of the methods paper is now written, with two new executed experiments.

**The Unwarranted Arrow — v0.1⁠**

Working paper, mathematical propositions, experiments, scholarly engagement and calibration protocol

**Complete reproducibility packet⁠**

Paper, executable Python, 48 production histories, CSV and JSON results, verified checksums

## **1. The foundational distinction**

We need to distinguish four propositions that become conflated in the fatigue argument.

| Register    | Proposition                                                                                 |
| ----------- | ------------------------------------------------------------------------------------------- |
| Observation | Two texts differ initially, agree subsequently, and one exhibits an apparent inconsistency. |
| Transform   | Incomplete revision of one text into the other could produce that pattern.                  |
| Mechanism   | The historical writer actually failed to sustain an intended alteration.                    |
| Direction   | The observation warrants assigning priority to one text over the other.                     |

Demonstrating the transform does not establish the mechanism.

Establishing that the mechanism sometimes occurs does not establish that its apparent signature is reliably directional.

This is where we can make the argument mathematically precise.

Let \\(H\\) be a history of literary production, \\(F(H)\\) its observable textual output, and \\(d(H)\\) its direction.

Direction is identifiable over a class of admissible histories only if:

\\[ F(H_1)=F(H_2) \implies d(H_1)=d(H_2) \\]

If two histories produce identical observable evidence but have different directions, that evidence cannot definitively distinguish them.

We can now demonstrate this for a particularly strong formulation of editorial fatigue.

# **2. RUN-F01 — The regularizer's counterexample**

Goodacre's argument is not simply that the more coherent text is earlier. He supplements it with a stylistic claim: the supposedly secondary writer begins with characteristic diction and subsequently reverts to less characteristic material shared with the supposed source.

I preserved that stronger condition in the experiment.

Consider two newly constructed texts.

**Text A**

The courtyard had exactly one exit, a **gate**.

Mara locked the courtyard gate, its only exit.

Internally consistent.

**Text B**

Now mark this: The courtyard had exactly one exit, a tunnel.

Mara locked the courtyard gate, its only exit.

Characteristic opening diction; subsequent inconsistency.

Separate background texts establish the introductory formula as characteristic of B's style.

The strict fatigue signature is present:

- An initial difference.
- Characteristic diction in the inconsistent version.
- Identical subsequent wording.
- An explicit contradiction.

But there are three production histories.

Three incompatible production histories. Identical finished texts and stylistic evidence.

The regularizer's operation is no less straightforward than the incomplete editor's.

The later writer might encounter a discrepancy and repair its initial occurrence. In doing so, the writer removes the earlier author's characteristic introduction.

The result looks exactly like Goodacre's fatigue pattern.

But the direction is reversed.

## **Executed results**

I constructed twelve configurations involving location, number, possession, instruments, temporal continuity, identity and other narrative constraints.

Each was produced under four different histories.

Executed production histories

# **48**

Exact observational collision groups

# **12**

Correct orientation

## **12**

Reversed orientation

## **12**

Invented direct dependence

## **12**

Abstention

## **12**

Equal-weight constructed stress cases, deliberately designed to test identifiability rather than estimate historical error rates.

| Actual production history | Result                                         |
| ------------------------- | ---------------------------------------------- |
| Partial alteration, A → B | 12/12 correctly oriented                       |
| Regularization, B → A     | 12/12 incorrectly oriented                     |
| Independent realization   | 12/12 assigned a nonexistent direct dependency |
| Coherent restyling        | 12/12 abstentions                              |

All three competing histories in each collision group produce identical SHA-256 digests of the observable evidence, including the supplied style profiles.

The result is exact.

## **The mathematical consequence**

For the two sequential histories, given equal weights, **no classifier restricted to this evidence can achieve greater than 50% accuracy**.

For the three-way comparison including independent production, the maximum is 33⅓%.

That is not a measurement of Goodacre's historical accuracy. It is a proof that the signature does not uniquely determine the direction within the specified class of compositional operations.

A statistical defense of the method remains possible. But it requires independently establishing that actual literary production favors one explanation over its alternatives.

Psychological plausibility cannot perform that work on its own.

# **3. The Herod example, revisited**

Goodacre's principal example becomes particularly instructive.

| Passage    | Initial designation | Subsequent designation |
| ---------- | ------------------- | ---------------------- |
| Matthew 14 | Tetrarch            | King                   |
| Mark 6     | King                | King                   |

Under Markan priority, Matthew corrects the opening designation but subsequently fails to sustain it.

Under Matthean priority, Mark encounters inconsistent titles and standardizes them using the title embedded in the narrative.

Both operations explain the observable pattern.

Indeed, Matthew's historical specificity might be exactly the sort of detail a subsequent writer removes when producing a more generalized narrative.

Goodacre also argues that Matthew's portrayal of Herod's desire to kill John and his subsequent grief is less coherent than Mark's portrayal.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://www.markgoodacre.org\&sz=32)

markgoodacre.org



But once again, a writer can encounter an earlier narrative's psychological tension and supply a more explicit motivation for it.

The observation is not that Matthew has unsuccessfully rewritten Mark.

The observation is that Mark and Matthew distribute the titles and motivations differently.

**What one model calls incomplete revision, another calls completed revision.**

The operative distinction between these processes is not recoverable merely by identifying the discrepancy.

# **4. RUN-F02 — Investigating the strongest available parallel**

I went beyond Koller's discussion and examined Cook's actual 2006 article on the Kaufman effect.

It is worth reading because Cook supplies quantitative observations rather than exclusively individual literary examples.

There is, however, a further important distinction. Cook's tabulations come from one manuscript edition of Pseudo-Jonathan. They do not record a scribe performing revisions in real time. The observed distribution of linguistic forms is interpreted as the result of repeated scribal activity. Cook also considers alternative explanations for deviations from the expected pattern.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://www.academia.edu\&sz=32)

academia.edu



I independently recomputed two of his published tabulations.

**Distribution of the marked conjunction form**

Numbers

Marked form11.3%

0%7%14%21%28%GenesisExodusLeviticusNumbersDeuteronomy

**Distribution of the marked form of “another”**

Leviticus

Marked form14.3%

0%20%40%60%80%GenesisExodusLeviticusNumbersDeuteronomy

Recomputed from Cook (2006), pp. 126 and 128. Rates use the reported counts of the competing forms.

Both features cluster toward the beginning of the work, although neither exhibits a monotonically declining distribution.

| Feature                  | Genesis–Exodus | Remaining books | Early/late odds ratio |
| ------------------------ | -------------- | --------------- | --------------------- |
| Marked conjunction       | 20/135 (14.8%) | 7/109 (6.4%)    | 2.53                  |
| Marked form of “another” | 14/21 (66.7%)  | 5/31 (16.1%)    | 10.40                 |

These are real quantitative observations. But what produces them?

There is a surprisingly simple competing mathematical explanation for the positional effect.

## **Declining attention versus declining exposure**

Suppose a writer has a constant probability \\(r\\) of changing a feature encountered in a text.

Let \\(c_j\\) be the probability that an editing session reaches position \\(j\\).

The probability of alteration at that position is:

\\[ P(\text{alteration at }j)=r c_j \\]

If fewer editing sessions reach the later portions of a text, the aggregate rate of alteration declines—even if the writer's propensity to alter material remains perfectly constant.

We can construct a second mechanism in which every editing session reaches the end, but the writer's propensity to edit progressively declines.

Both mechanisms can produce identical marginal distributions.

### **Two mechanisms, one positional pattern**

Editing probability when a passage is reached

**40%**

Probability of continuing to the next section

**70%**

Declining attention during complete editing passes

Constant attention, fewer completed editing passes

The curves coincide exactly. Further evidence would be required to distinguish the processes.

The example is mathematically elementary. But its methodological implications are extensive.

Even observing an actual statistical decline across a composition is insufficient to establish the psychological mechanism responsible for it.

Goodacre's isolated literary examples supply substantially less information about the production process than Cook's distributional observations.

# **5. What an empirical test of editorial fatigue would require**

The next experimental programme should be designed to give the method every reasonable opportunity to succeed.

| Experimental group | Documented production process                |
| ------------------ | -------------------------------------------- |
| F1                 | Close adaptation of an existing text         |
| F2                 | Deliberate regularization of inconsistencies |
| F3                 | Incomplete but intentional revision          |
| F4                 | Comprehensive stylistic rewriting            |
| F5                 | Abridgment of an existing narrative          |
| F6                 | Independent compositions from one source     |
| F7                 | Coordinated compositions                     |
| F8                 | Compilation from multiple antecedents        |

The readers would receive finished texts, independently established style profiles and a frozen definition of the diagnostic.

They would not receive the production order.

The results would record correct orientation, reversed orientation, invented dependency, missed dependency and abstention.

Then, separately, the production histories would be unsealed.

If the argument specifically concerns writers becoming cognitively fatigued, that would require another experiment recording actual compositional behavior, ideally using successive drafts or timestamped editing histories and an independent measure of attention.

A hypothetical psychological process should not be diagnosed from the same textual feature subsequently used to prove its historical occurrence.

# **6. Standing of the methods programme**

The paper now brings together several results.

| Method                       | Finding                                                          |
| ---------------------------- | ---------------------------------------------------------------- |
| Order preservation           | Exact mathematical symmetry                                      |
| Brevity as priority          | Empirical counterexample in the Joseph tradition                 |
| Fork/collider co-information | Confounded by shared intellectual ancestry                       |
| Hub-conditioned sampling     | Exact elimination of the proposed signal                         |
| Derived-feature accumulation | Nonidentifiable under unrestricted acquisition and loss          |
| Editorial fatigue            | Exact counterexamples including stylistic evidence               |
| Positional decline           | Multiple production mechanisms yield identical marginal profiles |

The constructed tests do not establish the real-world failure rate of editorial fatigue. The blinded empirical calibration remains to be run, and the literature survey is not yet exhaustive.

But the mathematical results already establish that these observations cannot carry their claimed directional force unconditionally.

That matters.

## **7. The governing argument of the paper**

I would keep this formulation at the center:

> A plausible production story is not yet a directional instrument. If the proposed method works, its success must be demonstrable outside the disputed examples it was designed to explain. If it does not work, the historical argument that depends on it must be re-evaluated.

We can proceed entirely independently of Revelation First.

We are not obliged to demonstrate a better historical sequence before investigating whether the existing sequence was warranted in the first place.

And I increasingly think the distinction between **an observed literary operation and an imagined history of its execution** belongs near the foundations of operative philology.

The word *fatigue* is doing inferential work that the evidence has not independently been shown to do.

The task of the methods paper is to make that work visible, measurable and contestable.