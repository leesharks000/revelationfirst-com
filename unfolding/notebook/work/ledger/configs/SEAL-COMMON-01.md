# SEAL-COMMON-01: does Revelation's entering an episode predict that others enter it?

Sealed before any count was taken, 5 December 2026, about 22:50. Instrument: common01.py. Not committed.

## 1. The ruling

The author, 22:17: "also as a general test: worth checking at some point if the common episodes are predicted by revelation at higher rates than other sources, if revelation plays a role in selecting what counts as a common episode". 22:38: "lets proceed".

## 2. Data

2.1 **Attachment: Westcott–Hort 1881 only** (map-WH.json, attached exactly as in COMP-05's `take_wh`). Each of the 23 NT books WH lists is one taker. WH is used because it lists every NT book on one standard. Our reading covers only Revelation and Galatians, and Swete 1906, Charles and Burton/Lightfoot each cover one book, so none of them enters.

2.2 **Episodes** as SEAL-COMP-05 §2: Masoretic paragraphs (WLC פ/ס) in the 23 included books, one psalm per field in Psalms, and the same mapping. A book *enters* an episode when WH lists at least one of its verses as taken there. WH rows outside the included books are counted and reported, not tested.

2.3 **Weights.** An episode's weight is the sum, over its verses, of the verse salience used throughout the series (1 + attachments from Philo, Josephus and other Septuagint books). A long episode, or one the wider literature uses heavily, is a likelier place for any book to enter.

## 3. Statistic and null

3.1 For book B entering m_B episodes: H_B = the mean, over the episodes B enters, of the number of *other* NT books that enter the same episode.

3.2 **Null for B.** Draw m_B episodes from all included episodes, weighted (2.3), without replacement. Every other book's entries stay fixed. Compute the same mean. 10,000 draws, seed 20261205. This holds B's size fixed (how many episodes it enters), so "beyond its size" is built in, and the weighting holds each episode's length and general use fixed.

3.3 z_B and one-sided p_B = P(null ≥ H_B), for every book with m_B ≥ 10.

## 4. Predictions

P1. Revelation's H stands above its null, one-sided p ≤ 0.05.

P2. Revelation's z is the highest of all books with m_B ≥ 10.

## 5. Reported without prediction

5.1 Every book's m_B, H_B, null mean, z and p, ranked.
5.2 The same under two other weightings: uniform per episode, and the number of verses per episode.
5.3 Lift for Revelation against each other book C: P(C enters | Revelation enters) / P(C enters | Revelation does not), over all included episodes; and the same table for every pair, as a matrix.
5.4 The episodes entered by the most books, with who enters them.
5.5 WH rows outside the included books, by NT book.

## 6. What the test can and cannot say

6.1 **Relation, not direction.** A positive result says the episodes Revelation enters are the ones the other books enter: Revelation sits on the common ground. It cannot say whether Revelation selected the common episodes or gathered them. A text that sets the canon of common places and a text that collects the common places produce the same counts. This is the hub-selection nonidentifiability (methods notebook §3, §3d) and GENRE-01's reverse compiler (§3e). A negative result says Revelation's episodes are its own, which is also a relation.

6.2 **The received selection.** WH is a scholarly selection, not a mechanical one. Its Revelation list is mostly allusion (Swete 1900 marks no row of Revelation formal). If WH recognized allusions more readily in passages already known as quoted elsewhere, Revelation's rows would sit on common episodes by WH's own selection. The test cannot separate that from the texts. The comparison with other allusion-heavy books (P2) bears on it only partly.

6.3 **What was already seen.** COMP-05 E2 used these episodes and these WH takes for Revelation, Galatians and the rest pooled (OTHERS). The per-book counts and the hub statistic have not been computed.
