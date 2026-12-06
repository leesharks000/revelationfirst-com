# SEAL-FRAME-01: a relation extractor (who does what to whom), measured before use

Sealed before the extractor was run, 6 December 2026, about 03:10. Instrument: frames.py. Not committed.

## 1. The ruling

The author, 00:08: "our instruments are still checking words rather than transforms and relations." 00:14: "and y lets rextract relations".

## 2. What is extracted

A **relation** is (relation, bearer, object):
- **relation:** the root of a finite verb;
- **bearer:** its agent (A0);
- **object:** its patient (A1).

Each is a root, tagged as everywhere in the ledger.

## 3. Ground truth: the NT, from MACULA

Every verb with a `frame` gives its A0 and A1 by word id. The truth relation takes the root of each argument's lemma; where the argument is a pronoun with a `referent`, the referent's lemma. Only finite verbs count (indicative, subjunctive, imperative, optative). Relations with neither argument are not counted.

## 4. The extractor (sees only words and punctuation)

4.1 **The form table.** Normalized form (accents and case removed) → the most frequent analysis in MACULA: class, case, number, person, mood, voice, lemma root. It is built from every NT book except the one being read.

4.2 **Clauses** run between punctuation marks (. · ; and the comma).

4.3 **For each finite verb in a clause:**
- **Active or middle voice:**
  - bearer = the nearest nominative noun or pronoun in the clause that agrees with it in number (third person). Where none is found, there is no bearer.
  - object = the nearest accusative noun or pronoun in the clause.
- **Passive voice:**
  - object = the nearest nominative;
  - bearer = the genitive after ὑπό, if present.

4.4 **Forms not in the table** stay unanalyzed. They cannot serve as relation, bearer or object.

## 5. Measure

Each NT book is held out in turn. On it, precision and recall are computed for:
- **(relation, bearer) pairs**, and
- **(relation, object) pairs**,

against the truth, per verse, pooled over all books.

Reported beside them:
- **Form-table coverage** of tokens on held-out NT books and on the cleaned Septuagint. It shows how far held-out NT performance can stand for the Septuagint.
- **Performance by book**, and for Revelation and Galatians separately.

## 6. Acceptance

**F1.** Pooled precision ≥ 0.60 for both pair types.

**F2.** Pooled recall ≥ 0.40 for both pair types.

**If either fails, the extractor is not used** on any other corpus until repaired under a new seal.

## 7. The Septuagint

The cleaned working copy (frames/lxx-clean.json; Swete's apparatus removed by clean_lxx.py). The 545 verses flagged with accented-apparatus sigla are excluded. The seat itself is unchanged.
