# COMP-AUDIT-01 v0.1 — Independent audit of complementarity, role selection and evidence grain
Exploratory post-result reanalysis | LABOR | source snapshot 36fd2e274cb449dc3ade8bc81e18cd9c1e2d66eb
All data taken from the already examined Revelation–Galatians development population. No new NT books read, no claim of prospective validation. Original seals, results and coding left unchanged.

## Source review and limits
Read SEAL-COMP-02/03/06, COMP-02 through COMP-06 results, comp03.py and comp06.py relevant scoring, COMP-05 saved attachments, both 600-row coder files and verse key. Read methods NOTEBOOK.md index/log and COMMON-01 and MAP-TS results. Original work separates received-list layers and own blind reading; the observed fields are chapters, punctuation clauses or Hebrew paragraphs mapped to Greek verse numbers. COMP-06 codes antecedent verse function, not target operation. Original weighted overlap null preserves each text's count per field and samples without replacement weighted by salience (external lexical links); role permutation preserves shared verses and per-episode counts. C2 comparator OTHERS is union of other books' WH attachments, restricted to episodes also entered by comparator, not symmetric book-against-book or a significance test of contrast. Different index density, comparator cardinality and field coverage remain possible confounds. C3 enrichment against all 600 verses does not exclude ordinary genre-specific preferences. The specific claim that C3 controls genre should be narrowed. No independent historical orientation follows from these tests.
Source snapshot pins original inputs in results.json; comp05.json blob 67c948c6422db159547ff5f6ad5900563914ee23; verse-key 4e91ce563938cbeb3bed240336530512a5c39190; coder-A e1be42fe46b7bfcc8f55c8c76f1b7eeefe8eef0d; coder-B 61bc2f29695615f5b72b6eede5db8e4ef39201fb.

## Audit 1 — Exact COMP-06 main permutation
Join saved COMP-05 E1 main rows to key by episode string and verse pair, verify each pool's size and all codes present. Each episode fixes shared verses on both sides. Among exclusive taken verses let counts of IMAGE, PROPOSITION, other be p,q,r, and a be number assigned to Revelation. Assign uniformly among combinations. Assign score +1 IMAGE, -1 PROPOSITION, 0 other. Distribution of exclusive score for Revelation is multivariate hypergeometric, sum i-j with weight C(p,i)C(q,j)C(r,a-i-j)/C(p+q+r,a). Convolve per-episode distributions. Because total exclusive score and both denominators fixed, S is increasing in sum of Revelation exclusive scores. Exact tail P(sum>=observed), subject to floating-point arithmetic. Exact analytical counterpart of original main permutation, not complete end-to-end extraction rerun. Original OTHERS attachments not reconstructed; no independent C2 reproduction here.
|attachment|coder|S|exact p|original p|
|---|---|---:|---:|---:|
|decisive|A|.083916|.086111|.0860|
|decisive|B|.192308|.013580|.0141|
|all|A|.108333|.203525|.2021|
|all|B|.187500|.037032|.0358|
C1 still fails two-coder criterion.

## Audit 2 — Dependence-block sensitivity
Leave out each episode and each LXX book (one at a time), recompute exact score and permutation tail. This is influence analysis, not correction for inter-episode dependence and not new significance tests to select favourable subsets.
Decisive A: p range .035185–.189815 (1/15 below .05). B: .003704–.043210 (15/15 below .05). Leave out Isaiah: A .208333, B .055556; omit Hosea: A .035185, B .024691. Both coders' contrast remains positive under every decisive leave-one-book-out, but significance sensitive. All-confidence A: .114481–.331636 (0/27); B .014707–.079321 (19/27). Removing Genesis from all-confidence A gives S=.002616. Not a reason to remove a book. Preserve full data.

## Audit 3 — Independent selection allowing functional preferences
For each shared episode and each coder, fix A and B counts within each role. Draw subsets independently and uniformly within each role. Given N role verses and a,b selected by each text, intersection K has hypergeom PMF C(a,K)C(N-a,b-K)/C(N,b). Convolve across roles and episodes. Compare to simpler uniform whole-episode model with only total counts fixed. Both assume independent selection across episodes; both replace, rather than reproduce, the original salience-weighted null. Salience and role can be correlated, so neither uniform null dominates the original as a historical model. Conditioning on realized margins removes any signal in the margins, including potentially real partition. It specifically asks whether the *identities of verses* are avoided beyond the observed role preferences.
|population|coder|observed overlap|uniform expectation|uniform lower tail|role-conditioned expectation|role-conditioned lower tail|
|---|---|---:|---:|---:|---:|---:|---:|
|decisive|A|5|3.3450|.92342|2.72858|.97586|
|decisive|B|5|3.3450|.92342|2.75724|.97718|
|all|A|8|5.44585|.93772|5.86535|.91330|
|all|B|8|5.44585|.93772|5.67454|.92715|
In contrast the original salience-weighted null expects 5.59 (decisive) and 9.83 (all). Conclusion: even sign of overlap excess/deficit sensitive to selection baseline. No extra avoidance detected under role-conditioned uniform draws; upper-tail p ~.096 decisive, not evidence for excess at .05. Not a calibrated genre model; observed role margins given rather than predicted from unseen literary examples.

## Audit 4 — Episode-conditioned role enrichment
Replace COMP-06 C3 global 600-verse base with per-episode role frequencies, keeping number taken per episode; exact hypergeometric convolution. Does not hold salience weights, control genre independently, or establish temporal direction. Report both original predicted roles and exploratory ADDRESS.
|attachment|coder|Rev IMAGE obs/exp/p upper|Gal PROPOSITION obs/exp/p upper|Gal ADDRESS obs/exp/p upper|
|---|---|---|---|---|
|decisive|A|4/2.008/.10719|12/9.042/.05351|7/6.397/.45191|
|decisive|B|7/3.137/.01152|11/8.439/.08741|8/7.606/.51431|
|all|A|6/3.613/.12200|21/15.867/.02157|12/10.971/.39368|
|all|B|10/6.372/.06851|22/15.729/.00609|12/12.106/.59419|
Role differences in shared episodes partly reflect the episodes' own composition. Rev image enrichment on decisive B only; Gal proposition enrichment on all-confidence both coders, neither decisive coder at .05. Address not enriched under this null. Exploratory tests; not multiple-testing adjusted.

## Interpretation of 18:34 ruling
A clean partition can indicate coordination, but a coordinated allocation with fixed quotas can be generated simultaneously or in either order. For a uniform field of N units, pick a-subset A then b-subset B from remaining: probability for each disjoint pair = 1/[C(N,a)C(N-a,b)]. Reverse = 1/[C(N,b)C(N-b,a)] exactly equal. Thus even perfect complementarity alone is not a direction certificate. Asymmetric independently established salience-selection rule or functional exclusion/constraint can break equivalence; actual C3 salience majority 9/14 p .212 is insufficient. An independent genre-filter model with zero overlap between eligible roles also yields a partition without coordination. The right test is a matched genre/episode/salience null learned from external/heldout materials, direct pairwise comparator (not union), and prospective semantic operator coding. The predicted joint functional use of the field is distinct from a count of shared verses. All of these results are about evidence in the existing map, not an adjudication of Revelation First.

## Additional programme review
COMMON-01: Revelation 154 episodes, widest, 11th/15 concentration; P1 holds for all 15. Synoptic merge and recall explorations acknowledged. MAP-TS-01/02: Thomas loanwords failed own Greek witnesses; scroll test 20/54 even scrolls under 70% seal. Both legitimately retained failures, no promotion. Notebook reports independent verification of earlier LABOR numerical outputs and Qur'an original-language counts, including OP-INHERIT collation through partial clone. Recommend separate next work on calibrated bilingual bridge, relation-level positive controls, and prospective genre/operation models; do not silently tune on already read book populations.

## Reproduction
Correct paths from repo root: node unfolding/notebook/work/methods-notebook/chatgpt-originals/COMP-AUDIT-01-v0.1/run-comp-audit.cjs unfolding/notebook/work/ledger/configs/comp05.json unfolding/notebook/work/ledger/map/coding/verse-key.json unfolding/notebook/work/ledger/map/coding/coder-A.tsv unfolding/notebook/work/ledger/map/coding/coder-B.tsv . The script returns the results array, while saved results.json wraps it with input provenance. node run-enrichment.cjs results.json in this directory. Both executed in JS; independent Node re-execution owed. Git object integrity manifest included. 
