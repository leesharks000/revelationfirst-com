# SEAL-COMP-02 — complementarity on received fields: do Revelation and Galatians part the Septuagint fields they share?

Sealed before the run, 5 December 2026, before any shared field of the received map was looked at. Instrument: comp02.py. Not committed.

## 1. The ruling and the record

The author, 18:34: "incorrect. if galatians and revelation each drew on the septuagint independently, each taking a part the other left, that shows definite direction..one part of the field must be colonized to cleanly separate the other taking the other part". 18:36: "yes lets run that." 18:45: "we first need a comprehensive and accurate map of septuagint galatians and Septuagint revelation relations." 18:46: "but note the status, where those relations came from."

COMP-01 (sealed, SEAL-COMP-01.md) fell at attachment: no word rule finds Galatians' citations without admitting nearly every chapter. Its results (COMP-01-RESULTS §2) name the remedy: an index of each text's Septuagint places that neither we nor the hypothesis made, built the same way for both texts. That index is now MAP-LXX-NT (v0.6).

## 2. Instrument

Everything in SEAL-COMP-01 §2 stands except attachment (2.2 there), which is replaced:

2.1 **Attachment (decisive): Westcott–Hort 1881.** An NT book takes a Septuagint verse when a row of the WH layer (map/map-WH.json) joins a verse of that book to it, with the Septuagint locus as resolved in Swete's seat. Every status counts (verified, one word, no shared word); a row unresolved in the seat counts at its printed locus when the chapter is in the seat, and is dropped otherwise. WH is decisive because it is the one received index built the same way for every book.

2.2 **Attachment (reported beside it, not decisive): the received union.** WH ∪ Swete 1906 ∪ Charles 1920 (Revelation) ∪ Swete 1900 (all books) ∪ Burton and Lightfoot (Galatians). Not decisive, because the union is denser for Revelation (two layers of its own) than for any other book.

2.3 **Field, salience, statistic, null, remainder:** as SEAL-COMP-01 2.3–2.7 (chapter of one Septuagint book, versions merged; salience w(u) = 1 + attachments from Philo, Josephus and other Septuagint books by the sealed word rule; summed exact-verse overlap, with ±1 beside it; weighted draws without replacement, 10,000 for Revelation–Galatians and 2,000 for the other pairs, seed 20261205; sign test on mean salience).

2.4 **Floor.** If Revelation and Galatians share fewer than three fields under 2.1, C1–C3 are reported as not testable, and nothing is rerun with another rule.

## 3. Predictions (unchanged from COMP-01)

C1 (dependence). Revelation–Galatians overlap across shared fields stands below the null: one-sided p ≤ 0.05.

C2 (specificity, against the rival "Revelation never quotes"). Revelation–Galatians z is lower than the median z of Revelation against every other NT book sharing at least three fields with it.

C3 (orientation: Revelation colonized first, Galatians took the remainder). Where salience differs, Revelation's verses are the more salient in more than half the shared fields.

## 4. Reported without prediction

4.1 The z of every NT pair with at least three shared fields, so that Revelation's and Galatians' pairs read against all.

4.2 The rival made concrete. WH's list mixes formal citation and allusion; Swete 1900 marks the formal. Galatians' WH rows are half formal (9 of 18), Revelation's none. If formal citation as such avoids the verses allusion takes, every formal-heavy book will part Revelation's fields, not Galatians alone. So beside C2: Revelation's z against each book, set against that book's share of formal rows.

4.3 Every shared Revelation–Galatians field: the verses each takes, their salience, the layers each verse comes from, and whether the record already reads the field (Deut 12–13, Isa 26/54, Gen 12/18, Zech 14, Isa 49, Deut 27–29, Joel 3 / Prov 22, Hab 2 / Lev 18).

4.4 The limit: WH is one reader's list (two, with Hort). Its density differs by book, and a verse WH did not list is not a verse the book does not take. The test measures the partition in WH's reading of both texts.
