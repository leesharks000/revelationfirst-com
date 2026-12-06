# SEAL-COMP-01 — complementarity: do Revelation and Galatians part the Septuagint fields they share?

Sealed before the run. Instrument: comp01.py. Not committed.

## 1. The ruling

The author, 18:34: "incorrect. if galatians and revelation each drew on the septuagint independently, each taking a part the other left, that shows definite direction..one part of the field must be colonized to cleanly separate the other taking the other part". And 18:36: "yes lets run that."

Two texts drawing on one field independently overlap at the rate the field's size and the salience of its verses give. A clean partition, field after field, is a fact about the pair (DIRECTION-METHODS §10.4).

## 2. Instrument

2.1 **Units.** Verses: the NT with MACULA roots; Swete's Septuagint with roots from lem.py (cfg_multi.py, as in CFG-02). Philo and Josephus by section. Swete tlg006 is Joshua. The Odes (Ὠδαί), which copy whole songs of other books, are excluded throughout.

2.2 **Attachment.** An NT verse attaches to a Septuagint verse when they share at least two distinct roots, each standing in at most 100 units of the whole corpus. Reported beside it, not decisive: at least three.

2.3 **Field.** One chapter of one Septuagint book. The two versions of Daniel, Susanna, and Bel and the Dragon count as one book each (OG and Theodotion merged by chapter and verse). A field is shared by two NT books when each attaches at least one verse in it.

2.4 **Salience of a verse.** w(u) = 1 + the number of units that attach to u from users independent of the New Testament: Philo, Josephus, and other Septuagint books (not the same book or its other version), by the rule of 2.2.

2.5 **Statistic.** In each shared field, the number of verses both texts take (exact verse), summed over shared fields. Reported beside it: overlap within ±1 verse.

2.6 **Null.** In each shared field, each text's verse count is kept, and its verses are drawn independently without replacement from the field's verses, with probability ∝ w(u). 10,000 draws, seed 20261205. One-sided p = P(null overlap ≤ observed). z = (observed − mean) / sd.

2.7 **Remainder (orientation).** In each shared field, the mean salience of each text's verses. Count the fields where Revelation's verses are the more salient, against the fields where Galatians' are; ties are dropped. Sign test.

## 3. Predictions

C1 (dependence). Revelation–Galatians overlap across shared fields stands below the null: one-sided p ≤ 0.05.

C2 (specificity: the rival "Revelation never quotes"). Revelation–Galatians z is lower than the median z of Revelation against every other NT book with at least three shared fields. If Revelation parts every book's fields alike, C2 fails and C1 shows only that Revelation avoids cited verses.

C3 (the working model's orientation: Revelation colonized first, Galatians took the remainder). In fields where salience differs, Revelation's verses are the more salient in more than half.

## 4. Reported without prediction

4.1 The z of every NT book pair with at least three shared fields, so that Revelation's pairs and Galatians' pairs can be read against all.

4.2 Every shared Revelation–Galatians field: the verses each takes, their salience, and whether the record already reads the field (Deut 12–13, Isa 26/54, Gen 12/18, Zech 14, Isa 49, Deut 27–29, Joel 3 / Prov 22, Hab 2 / Lev 18).

4.3 The limit: attachment by two shared rare roots finds citations and dense allusions. It misses Revelation's figures carried in common words. The record's six fields were found by reading. Their place in this run is reported, and they are not counted twice.
