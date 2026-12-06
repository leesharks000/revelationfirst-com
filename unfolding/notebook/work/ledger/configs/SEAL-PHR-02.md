# SEAL-PHR-02 — the phrase grain, repaired, calibrated across modes of use

Sealed before the run. Instrument: phr2.py (PHR-01's finder with the changes in §2). Not committed.

## 1. Why this run

1.1 PHR-01 was calibrated on one kind of known relation: Matthew's named Septuagint citations. The Septuagint is one control whose priority is known, and quotation is one way a source is used. Revelation's relation to the scrolls, and much of the ledger, is use of another kind: a source turned, re-staged, partitioned or given to another speaker, with little shared wording. An instrument tuned to quotation recall will rank partners by how much they are quoted, and call that relation.

1.2 So this run is scored against the relations ledger (relations.jsonl, 1,135 relations, sha256 d6baafe5e165…) by **mode of use**, across every corpus the instrument holds (NT, Septuagint, Philo, Josephus). The Matthew citations are kept as one control among several, not as the target.

1.3 Circularity, stated: the ledger's relations were found mostly by earlier rare-word instruments. Recall here measures agreement with that record, by mode. It does not measure truth, and it says nothing of direction.

## 2. Changes from PHR-01

2.1 **OPP, strict.** A slot is OPP only when X has root a, Y has o ∈ opp(a) at the matched place, a does not occur anywhere in Y's box, and o does not occur anywhere in X's box. A slot matched SAME by any hit is SAME. (PHR-01 let OPP overwrite SAME and flagged any box holding both members of an opposed pair; PHR-01-RESULTS §4.)

2.2 **Coverage.** Each pair also reports distinct X units and distinct Y units covered, observed and null. One list (Rev 7:5–8, the tribes) matched sixteen Joshua verses in PHR-01; link counts reward that fan-out.

2.3 **Label.** Swete file tlg006, titled "The_Old_Testament_in_Greek", is Joshua (24 chapters, opening at Josh 1:1). The instrument reads it as LXX:Joshua. The corpus file is not touched; the mislabel is noted as a repair for a ruling.

2.4 Everything else is PHR-01's: span 8, ≥3 slots, ≥2 SAME, min df ≤ 200, summed idf ≥ 16, bigram df ≤ 300, 6 relabel nulls, seed 20261205.

## 3. Scoring against the ledger

3.1 A ledger relation is **located** when both its texts are books of the instrument and both carry a chapter:verse or section locus. Thomas, the scrolls, "Catholic letters", the Testaments, and loci given only as a book (e.g. Josephus "AJ") are unlocated and reported as counts.

3.2 A located relation is **recovered** when a PHR-02 link joins the two books with both spans within two units of a locus on each side.

3.3 **Mode classes**, by keyword in the relation's `operation` field, first match wins:
- TURN: invert, turn, revers, oppos, negat, contrar
- KEEP: keep, kept, cite, citation, verbatim, words
- RESTRUCTURE: any other operation (exchange, partition, split, transfer, reorder, position, speaker, allegorize, interiorize, liken, expand, enact, stage, frame…)
- NONE: empty operation

3.4 Relations with fewer than three listed members are reported apart: the grain needs three slots.

## 4. Predictions

Q1 (repair). Strict OPP links are at most half of PHR-01's 225, and at least 3× their own null.

Q2 (does OPP see turning). Among recovered relations, the share carrying at least one strict OPP slot is higher for TURN than for KEEP.

Q3 (what the grain sees). Recall for KEEP exceeds recall for RESTRUCTURE.

Q4 (the ledger's own failures). Recall for the `failed` bucket is below recall for the `tested` bucket.

Q5 (partners by coverage). By distinct Revelation verses covered, Revelation's top five Septuagint partners include Ezekiel, Daniel (either version) and Isaiah, and do not include Joshua.

Q6 (the limit, sealed as a negative). Mt 2:6 / Mic 5:1 and Mt 27:9–10 / Zech 11:13 are **not** recovered. The instrument has opposition between roots but no negation operator and no recombination; if either is recovered, the recovery is read in place before it is credited.

## 5. What follows either way

5.1 The modes the phrase grain does not see (RESTRUCTURE, and the scrolls' use in general) go to the frame grain and the Greek–Hebrew bridge, each scored by the same mode classes, so that no grain is judged by quotation alone.
