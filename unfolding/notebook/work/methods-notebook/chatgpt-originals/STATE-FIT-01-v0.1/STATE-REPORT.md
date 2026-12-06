# STATE-01 — The necessary inscription, v0.1
Exploratory synthetic benchmark | no unread NT/LXX mapping consulted

## Exact limitation
Let a state A contain information that is not derivable from S under a specified rule library, and let B encode that information through a lossy transform. This may establish that B's production had access to information present in A (relative to an independently justified access and innovation model). It need not establish that A as a material document existed before B. A shared plan can carry the information; a reverse process can produce A conditional on B. For any positive joint distribution P(A,B|S), Bayes' factorization permits both orders. Distinguish material access, shared information, and chronology. A known post-inscription unpredictable alteration plus independently documented restricted access or a physically transferred fragment can change the admissible histories. No such access restrictions are inferred from the synthetic observations.

## Design
Each independent block: three candidate readings a,c,s independently uniform on integers 0..31. B emits y in 0..K-1. Forward channel maps x to x modulo K with probability 1-e, else resamples uniformly from K. K=2,8; e=.05,.25. Candidate states A,C,S observed. Truths: A_direct, C_direct, S_reactivation, independent (uniform output), shared_plan (latent marker U=a, both A and B produced from it, no document access), reverse_A (draw y first, then draw a uniformly among its modulo preimages with probability 1-e, otherwise uniformly among all 32), switch (per block choose A or C with probability .5). Reverse joint law exactly equals A_direct: P(a,y)=1/32 times [(1-e)1_{a mod K=y}+e/K]. Shared plan likewise observationally equal. No claim of actual textual practice. Each block repeated 1 or 4 times identically, with m=4,16,64 total manifestations. 500 datasets per cell, 168 cells, 84000 datasets. Xorshift32 seed 20261207 (arbitrary reproducibility identifier, not date of execution).
Scoring: supplied channel K,e, exact likelihood ratio vs uniform y; compare three candidate state scores. Naive counts every repeat; block count counts each independent block once. Highest state supported if BF>=20 vs null and >=3 vs next candidate. If top BF<3 return null label (no supported state, NOT positive proof of independence); otherwise abstain if support insufficient. Thresholds exploratory; parameters and block membership supplied, not inferred. No switch candidate available; never interpret a state label as proof of direct copying or direction.

## Results
For K=8,e=.25,m=64,block=1, each of A_direct, C_direct, S_reactivation and independent received expected state/null 500/500. Both shared_plan and reverse_A also labeled A 500/500. Switch labeled A 194, C 224, S 0, null 30, abstain 52. These are single-state compatibility scores, not a source-switch detector.
At K=8,e=.25,m=16,block=4: independent truth labeled A/C/S 103/500 naive and 11/500 block-corrected. True A selected 464/500 naive, 380/500 corrected (tradeoff in sensitivity).
Pooled independent truths, 6000 per block-size regime:
|block size|naive false state support|corrected false state support|
|---|---:|---:|
|1|38|38|
|4|637|37|
These are balanced synthetic design averages, not historical false-positive rates. Counting duplicate manifestations multiplies log likelihood evidence by block size, so cannot supply independent evidence. Real literary dependencies need independent grouping, clustered inference, and sensitivity to grouping uncertainty. The example demonstrates a failure under perfect duplication, not a calibrated correction for partial correlation.

## Physical positive control: Jefferson Bible
The Smithsonian object record and conservation account establish an actual cut-and-paste production from printed New Testament copies in four languages around 1820; two source volumes survive. Greek/Latin source: Wingrave 1794 edition of Leusden's Greek Testament; English: Jacob Johnson 1804 KJV NT; French: Ostervald 1802 NT. The source editions and physical clippings provide independent evidence of transfer beyond shared verbal content. Consult the museum's conservation documentation and surviving source volumes for actual matching cuts, paper and print evidence. No direct examination of the objects, forensic matching, or systematic coding of all pages performed here. A positive control for physical transfer, not for a purely textual direction classifier. Sources:
https://www.si.edu/object/thomas-jefferson-life-and-morals-jesus-nazareth-extracted-textually-gospels-greek-latin-french%3Anmah_213626
https://www.smithsonianmag.com/blogs/smithsonian-books/2024/04/11/how-the-smithsonian-conserved-jeffersons-bible/
https://www.si.edu/newsdesk/releases/national-museum-american-history-displays-thomas-jefferson-s-book-life-and-morals-jesus-naz
https://americanhistory.si.edu/explore/stories/peek-inside-conservation-jefferson-bible

## Next
Separate three tiers: compatibility with a reading; identification of shared otherwise unpredictable information; material/state direction with independent access evidence. Test real edition-specific variants against rival editions, including independently documented contamination and restoration. Explore translation-dependent transformations, but not assume unique source route from cross-language agreement. Introduce source-switch and dependence-block uncertainty. Freeze procedures before untouched biblical evidence. Node.js reproduction: node run-state.cjs > reproduced-state.json . Independent re-execution owed.
