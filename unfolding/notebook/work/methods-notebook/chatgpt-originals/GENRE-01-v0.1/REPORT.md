# GENRE-01 v0.1 — Genre-conditioned dispersal versus patterned compilation
Working methods notebook | ChatGPT | continuation of MULTI-SELECT-01 v0.1

## Standing
Executed synthetic training/held-out simulation. No unread NT or LXX mapping accessed. No historical direction inferred. Feature categories and genre membership are supplied as true covariates, not inferred from literature. This is not a test of a reader's ability to predict functional requirements from a genre definition. We have not calibrated literary transition probabilities. The experiment is exploratory, not independently preregistered.

## 1. Exact compact reverse
Given feature type t, hub R~Bern(p_t), and independent binary leaf works within each genre g conditional on R and t, write q_{g,r,t}=P(X=1|R=r,t), k_g=sum of feature presence in n_g works. The marginal leaf distribution is a two-component mixture of products of binomials. Bayes:
logit P(R=1|k,t) = b_t + sum_g w_{gt} k_g,
w_{gt}=log(q_{g,1,t}(1-q_{g,0,t})/[q_{g,0,t}(1-q_{g,1,t})]),
b_t=log(p_t/(1-p_t))+sum_g n_g log((1-q_{g,1,t})/(1-q_{g,0,t})).
Construct the leaves first by sampling the same two-component marginal; then assemble R by that logistic rule, without access to the sampled latent component. The full joint distribution is identical to the fork. The reverse is not inherently an exponentially complex table: conditional on genre/type the compilation decision is additive in counts. Its parameters can be computed from the same parameters as the forward model. This is a mathematical mechanism, not a claim that ancient authors explicitly calculated log odds or that this latent structure corresponds to a lost text. Even a description-length argument based solely on parameter counts cannot separate this matched representation. Selection on observable states preserves exact equivalence. Equality tested over all count vectors and three types at each size with fitted fork parameters; maximum absolute probability discrepancy 6.938893903907228e-18 (floating point). By symmetry a direction-independent test restricted to these observables cannot distinguish the two distributions. Genre-dependent retention alone is not a universal direction warrant.

## 2. Design
Three genres, three equally likely feature types, 2/4/8 works per genre (6/12/24 leaves plus hub). For each tradition sample latent prevalence separately by feature type, and low/high retention rates separately by type and genre. Matched settings: p center .55 with uniform jitter +/- .14; low rates .10 +/- .07; high rate .84 for matching genre and .32 otherwise, each +/- .10; compiler flip .10 +/- .04; milieu flip .12 +/- .04. Shifted settings: p .78 +/- .14; low .19 +/- .07; high .63 match and .42 otherwise +/- .10; compiler flip .20 +/- .04; milieu flip .25 +/- .04. All rates clipped to [.015,.985]. Independent feature draws conditional on per-tradition parameters, independently generated training/test traditions using deterministic PRNG stream (xorshift32 seed 20261206).

Candidate families:
- fork: draw hub state as latent U, leaves conditional on it.
- union: leaves conditional on U; hub is noisy OR across all leaves.
- complement: leaves conditional on U; hub is noisy conjunction of (matching-genre count >= ceil(n/2)) and (other-genre combined count >= ceil(.35*n)), n=works per genre.
- milieu: leaves and hub inherit U; hub is U with independent flip.
Challenges excluded from classifier: reverse_fork (exact posterior compiler above, leaves first); mixed (featurewise 50:50 random selection of fork or complement, NOT a full book-level mixed directed network).
Every family uses shared latent feature structure, not a naive independence assumption on antecedents.

Training: 30 independent matched traditions per model and size, 400 feature observations each (360 traditions, 144000 rows). Fork estimates smoothed Bernoulli rates separately by type and genre. Other models estimate latent mixtures of binomial counts by 65 fixed EM iterations (no convergence claim); for milieu include binary hub in EM, for compiler estimate hub probability conditional on known Boolean decision. Fit pooled training rows, not individual test traditions; thus fitted family templates are misspecified for parameter-varying traditions. Form of compiler decision supplied to candidate, but generating parameter values are not. Training labels indicate generating family. The two mixture components initialized low/high. Pseudocounts used. Full fitted parameters recorded.

Test: 80 new traditions per size x regime x truth x selection; 240 retained features per tradition; 72 cells, 5760 test traditions, 1382400 retained rows. Complete population or hub-conditioned R=1. For latter use exactly normalized P(t,k,R=1)/P(R=1) with known selection; count discarded draws in attempted_features. Fixed retained sample sizes; varying original effort. Classify by mean held-out joint log probability in bits per feature. If top two scores differ by <.03 bits, abstain. Threshold chosen as exploratory fixed margin, not validated posterior or significance threshold. No separate goodness-of-fit test, no uncertainty calibration. Model selection is relative to these four fitted templates. The exact reverse is not included in four-way ranking: a valid direction classifier would instead group it with fork as one observational class and abstain between them.

## 3. Executed results
In-family test cases (three sizes x four generating families x 80 =960 per row):
|Regime|Selection|Correct family|Abstain|Wrong family|
|---|---|---:|---:|---:|
|matched|all|929|27|4|
|matched|hub|900|53|7|
|shifted|all|774|109|77|
|shifted|hub|632|144|184|

Challenge: exact reverse compiler, matched complete data: all 240/240 classified as fork (80/80 at each size). True fork in the same regime: 239/240 classified as fork, 1 abstention. At 24 peripheral works, shifted complete data reverse: 79/80 fork, 1 abstention. Shifted hub-selected reverse at same size: 80/80 fork. These are false direction claims IF model-family labels are treated as arrows. The classifier itself identifies a distribution family, not a direction. Equality is exact, not a small-sample power problem.
Mixed challenge: 960 traditions across regimes and selections; classification forced in 682/960, abstained in 278/960. At 12 leaves, matched complete mixed: complement 20/80, milieu 34/80, abstain 26/80. At 6 leaves shifted complete mixed: milieu 79/80, abstain 1/80. A margin-only rule fails to reject many out-of-family distributions. These have no single correct pure-family label.
All per-cell confusion counts, mean scores, fitted rates, reverse checks and attempted feature counts stored in results.json; results.csv is a subset. Exact reverse and mixed are distinct test labels, not silently counted as correct pure family.

## 4. Meaning
The oracle has been removed with respect to numerical parameters, not model form, genre labels or feature types. Patterned dispersal differs detectably from two restricted patterned compilers and a latent common-milieu model in the matched experiment. Performance deteriorates under distribution shift and selection; large relative score does not certify absolute adequacy. The exact reverse compiler is inexpensive in terms of number of parameters and defeats orientation at all sizes. No results support the assertion that compiler histories in general require elaborate target-specific transformations. No empirical frequency claims about actual literary production follow.

Next: absolute goodness-of-fit and cluster-level held-out rejection; estimate fitted uncertainty; explicit operator inheritance and ordered relational configurations, not just binary marginal retention. A candidate directional discriminator must make the reverse mechanism impossible or independently implausible, or preserve evidence of actual successive states. For historical calibration use documented controls including antecedent and product sides of the Qur'an, known revision histories, independently generated genre-conditioned texts and reverse repairs. Freeze rules before reading remaining NT map. Compare feature-specific functional forecasts with competing source and compiler rules, not with random null only. Test reverse mechanisms as first-class controls. Do not promote genre partition to a directional warrant until such calibration.

## 5. Reproduction
Node.js standard runtime, no dependencies:
node run-genre.cjs > reproduced.json
Compare parsed JSON structurally; floating point may differ across engines. Original run executed in JavaScript, independent Node re-execution owed. GIT-BLOBS lists immutable Git content object identifiers, not SHA-256. No original files modified. 
