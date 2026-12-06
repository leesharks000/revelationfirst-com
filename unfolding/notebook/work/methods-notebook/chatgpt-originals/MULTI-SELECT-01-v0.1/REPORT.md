# MULTI-01 / SELECT-01 — Scale and ascertainment, v0.1
2026-12-05 | Working methods notebook | ChatGPT research run

## Status
Executed synthetic benchmark, not a calibrated historical orientation instrument. No unread Septuagint/NT map material accessed. Galatians and Revelation are already development material. All simulated features are independent by construction; books are exchangeable conditional on the latent state. No chronology enters scores. Model parameters are known to the classifier (oracle benchmark); no parameter estimation, real-genre specialization, correlated features, or unknown selection mechanism is tested. This is not a preregistered study. The models are deliberately restricted and must not be identified with all real compilers or sources.

## 1. Exact nonidentifiability
Let a fork generate joint P(r,x)=P(r) product_i P(x_i|r). A rival can generate x jointly from the marginal sum_r P(r,x), then generate r from P(r|x)=P(r,x)/P(x). Thus every observable joint distribution is identical for the two specified histories, at every n. This follows from the probability chain rule; no empirical claim about the plausibility or complexity of the unrestricted reverse mechanism follows. Under any fixed deterministic selection event with positive probability, both conditional distributions also coincide. More observations cannot distinguish them. A Bayes classifier with equal priors cannot exceed 50% on this two-history collision. The simulation's four-way classifier explicitly excludes the exact reverse model; it cannot be treated as an arrow classifier over unrestricted histories.

## 2. Restricted models
n=3,5,10,20,50 peripheral works plus hub. Latent/source density p=.25,.65,.90. Each feature is an independent draw. Fork: R~Bern(p); leaves independently Bern(.10) if R=0 and Bern(.70) if R=1. Independent compiler: leaves iid Bern(.10(1-p)+.70p); R is noisy OR of leaves (flip .10). Shared compiler: latent U~Bern(p); leaf draws as in fork conditional on U; R is noisy OR of leaves (flip .10). Common milieu: same latent U and leaves, but R=U with independent flip .15. The marginal leaf-vector distribution for shared compiler and fork is identical, making the joint hub pattern the distinguishing signal. The exact reverse compiler samples that same leaf-vector distribution then samples R from the fork posterior. The sufficient statistic under all four exchangeable models is (R,K), K=sum of leaves. Binomial probabilities computed directly. Analytic equality of reverse distribution checked numerically across all 15 settings: max absolute difference 8.326672684688674e-17 (floating-point rounding).

## 3. Selection
all: no exclusion. variable: exclude all-zero/all-one feature patterns. shared: K+R>=2. hub: R=1. unusual: 2<=K+R<=ceil((n+1)/2), a simple rarity proxy, NOT a model of actual scholarly judgment.
For model H and selection event S, adjusted likelihood uses P_H(R,K|S)=P_H(R,K)/P_H(S) for retained observations. Naive uses unconditional probabilities on the selected sample. The population KL divergence in bits is sum P_true(.|S) log2(P_true(.|S)/P_rival(.|S)). Score ties within 1e-9 abstain. The benchmark conditions on fixed retained sample size (not fixed original sampling effort); rejected counts are not provided. Neither conditioning nor more observations distinguishes the exact reverse.
Xorshift32 seed 20261205. 200 replications each, 300 retained feature rows per replicate, 5 n x 3 p x 5 selections x 4 truths = 300 cells, 60,000 datasets. Same sampled data scored twice. Source code has no dependencies besides Node.js. Run: node run-multi.cjs > reproduced.json. Compare results.json structurally; different runtimes may differ slightly in floating-point math. CSV is redundant convenience; confusion arrays follow order in results.json models.

## 4. Results
|Selection|Naive correct / 12000|Adjusted correct / 12000|
|---|---:|---:|
|all|11988|11988|
|variable|10165|11933|
|shared|9777|11904|
|hub|7554|11700|
|unusual|7706|11507|

At p=.65, KL(fork||shared compiler) per retained feature:
|n|complete|hub|
|---|---:|---:|
|3|.1473|.0349|
|10|.8250|.4167|
|50|1.2558|.6192|

At n=3,p=.65, shared selection and fork truth: naive 2/200 correct, adjusted 200/200. Hub selection and fork truth: naive 5/200, adjusted 192/200. Hub selection and common-milieu truth at n=50,p=.65: naive 0/200, adjusted 200/200. See full cell-wise confusion counts and retention probabilities in results.json.
These are model-family discrimination rates with known parameters and balanced synthetic cells, not estimates of historical error, power under clustered philological data, or evidence for Revelation First. Note that differing retention implies unequal original sampling costs. No comparison to actual ledger prevalence is justified.

## 5. Consequences
- A model-independent direction cannot follow solely from number of related works. Restricted source and compiler models CAN differ increasingly at scale, here in a specific parameter setting.
- The hub-only co-information theorem does not imply that all hub-conditioned information is gone. K conditional on R=1 can distinguish restricted models. Selection correction works here because the selection rule is exactly known, and true model is included.
- Next: vary unknown rates and fit on independent calibration traditions, validate on held-out traditions; compare realistic structured compiler rules rather than OR; allow genre-specific leaf classes, feature blocks, mixed hubs and correlated roots; model selection uncertainty and report abstentions. Extend to exact observational equivalence classes instead of forced orientation. Do not tune on unread biblical material.
