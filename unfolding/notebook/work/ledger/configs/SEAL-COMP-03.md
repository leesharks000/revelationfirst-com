# SEAL-COMP-03 — complementarity on the full map: received lists and our reading

Sealed before the run, 5 December 2026, 21:16. Instrument: comp03.py. Not committed.

## 1. The ruling and the record

The author, 18:34: "if galatians and revelation each drew on the septuagint independently, each taking a part the other left, that shows definite direction..one part of the field must be colonized to cleanly separate the other taking the other part". 21:16: "and yes, let's run comp 03".

COMP-02 (SEAL-COMP-02, sha256 2a3faafd…) found the partition in every shared field but had three fields (WH) or four (received union); C1 failed for power. MAP-LXX-NT v0.7 §8 adds our own reading of both texts (484 audited rows). Counted before this seal, by chapter only, with no overlap test: the two texts share 45 Septuagint chapters on received ∪ ours, 25 if the possible rows are set aside. That count was seen; no null, salience or per-field result was computed before this seal.

## 2. Instrument

Everything in SEAL-COMP-01 §2 and SEAL-COMP-02 §2.3 stands (field = one chapter of one Septuagint book, versions merged; salience w(u) = 1 + attachments from Philo, Josephus and other Septuagint books by the sealed word rule; statistic = verses both take, summed over shared fields, ±1 beside it; null = each text's verse count per field kept, verses drawn without replacement with probability ∝ w; one-sided p; seed 20261205). Attachment is replaced:

2.1 **Attachment (decisive):** received ∪ ours at probable and certain. Received: WH, Swete 1906, Charles 1920, Swete 1900, Burton/Lightfoot, as in COMP-02 2.2. Ours: map/reading/audit.json, rows of confidence certain or probable. A row whose Septuagint reference is not chapter:verse (Greek Esther's prologue, Dan OG 4:14a) is dropped.

2.2 **Reported beside it, not decisive:** (a) received ∪ ours at every confidence; (b) ours alone (probable and certain); (c) received alone (COMP-02's union, for comparison).

2.3 **Draws:** 10,000 for every Revelation–Galatians test; 10,000 for the specificity comparison.

## 3. Predictions

C1 (dependence). Across shared fields, Revelation–Galatians overlap stands below the null: one-sided p ≤ 0.05.

C2 (specificity, against the rival that Revelation avoids cited verses as such, or that any two lists avoid each other in big chapters). In the same shared fields, build OTHERS: the verses the WH layer gives for any NT book other than Revelation and Galatians. Revelation's z against Galatians is lower than Revelation's z against OTHERS, computed in exactly the same fields with the same null. (Our reading covers only Galatians and Revelation, so a book-against-book comparison on the same footing is not possible; this compares within the fields.)

C3 (orientation: Revelation colonized first, Galatians took the remainder). Where the two texts' mean salience differs, Revelation's verses are the more salient in more than half the fields. Sign-test p reported; the prediction is the majority, as in COMP-01.

## 4. Reported without prediction

4.1 Every shared field: the verses each text takes, from which layers, salience, and whether each verse is in the record's own fields.
4.2 The verses both take, with the rows that give them.
4.3 C1 to C3 under each attachment in 2.2.
4.4 The limit, stated before the run: the readers were not told the hypothesis and no reader read both texts. But each reader recorded only uses no received list gives at that verse and Septuagint chapter. This takes out repeats at a given NT verse, not between the two texts. Our layer is one reading, by one model family. A result that holds on (b) and (c) separately holds without either source's habits alone.
