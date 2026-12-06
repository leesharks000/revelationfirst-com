# COMMON-01: results. Does Revelation's entering an episode predict that others enter it?

Seal: SEAL-COMMON-01.md (sha256 6818d09d9b35a5f5…), sealed before any count was taken. Script: common01.py (head: comp05.py lines 1–189, unchanged). Output: common01.json. Two post-seal explorations follow in §3, written after the sealed result was seen and marked as such. Not committed.

## 1. The sealed test (WH only; salience weights; books entering ≥ 10 episodes)

| Book | Episodes entered | Others per episode (H) | Null | z |
|---|---|---|---|---|
| Luke | 68 | 2.29 | 0.61 | 12.21 |
| Mark | 41 | 2.93 | 0.65 | 12.17 |
| Matthew | 72 | 2.24 | 0.62 | 12.11 |
| John | 23 | 3.26 | 0.66 | 9.91 |
| 1 Peter | 20 | 2.90 | 0.67 | 7.78 |
| Romans | 55 | 1.82 | 0.62 | 7.54 |
| Acts | 64 | 1.67 | 0.61 | 7.26 |
| Hebrews | 60 | 1.72 | 0.62 | 7.20 |
| Ephesians | 19 | 2.53 | 0.68 | 6.23 |
| 1 Corinthians | 23 | 2.30 | 0.67 | 6.17 |
| **Revelation** | **154** | **0.97** | **0.51** | **5.60** |
| James | 14 | 2.50 | 0.68 | 5.23 |
| Galatians | 17 | 2.18 | 0.66 | 4.81 |
| 2 Thessalonians | 10 | 2.40 | 0.68 | 4.11 |
| 2 Corinthians | 19 | 1.74 | 0.68 | 3.56 |

- **P1 holds.** Revelation's episodes are entered by other books well beyond chance (p < 0.0001). Under the uniform and verse-count weightings it holds too (z 9.73; 4.32).
- **P2 fails.** Revelation ranks 11th of 15 (12th under verse-count weights).
- **Every book holds P1's kind of result.** All fifteen stand far above their nulls. The NT books, as WH lists them, use one common stock of episodes. Revelation is not singular in standing on it.

## 2. What sets Revelation apart is breadth

Revelation enters 154 episodes, more than twice any other book (Matthew 72, Luke 68, Acts 64). It enters most of the episodes the others use, and many that no other book enters. So its episodes are, on average, less common than any Gospel's (H 0.97 against 2.2–3.3).

Revelation's lift on each other book, P(C enters | Revelation enters) ÷ P(C enters | Revelation does not), is above 1 for all fourteen. The largest are 2 Thessalonians 16.0, John 9.8, 2 Corinthians 6.2, Acts 4.9, 1 Corinthians 4.7, 1 Peter 4.6 and Hebrews 4.2. The Synoptics are 2.8–3.6, and the smallest are Galatians 1.4 and James 1.8.

The most-entered episodes, and whether Revelation is among the takers:

| Episode | Books | Revelation |
|---|---|---|
| Ps 109(110) | 10 | no |
| Ps 68(69) | 9 | yes |
| Ps 117(118); Zech 9:9–10:2 | 8; 7 | no |
| Ps 21(22); Isa 52:13–53:12 | 8 each | yes |
| Gen 18–19; Ps 88(89) | 7 each | yes |
| Lev 19:1–19 | 7 | no |
| Gen 15; Gen 2:4–3:15; Isa 33:13–34:17; Isa 6 | 6 each | yes |
| Isa 49:1–6 | 6 | no |

**Revelation is under-measured here.** 105 of its 320 WH verses fall in books the episode grain excludes: Daniel 38, Jeremiah 26, Exodus 18, Joel 8, 4 Kingdoms 4. For Matthew it is 31 of 111, for Romans 16 of 80. Daniel, the book Revelation uses most outside the grain, carries no Masoretic paragraphing that maps to the seat.

## 3. Post-seal, exploratory

3.1 **Coverage of the commons** (`common01_recall.py`). The sealed statistic asks how common Revelation's episodes are. The author's words ("the common episodes are predicted by revelation") fit the converse at least as well: how much of the common ground Revelation covers. Here a common episode is one entered by at least t other books.

| t | Matthew | Luke | Revelation | Mark | the next book |
|---|---|---|---|---|---|
| ≥ 3 others | 23/59 (0.39) | 22/61 (0.36) | **19/61 (0.31)** | 17/62 (0.27) | Hebrews 0.22 |
| ≥ 4 others | 12/26 (0.46) | 15/30 (0.50) | **13/31 (0.42)** | 11/31 (0.35) | Hebrews 0.31 |
| ≥ 5 others | 11/19 (0.58) | 12/17 (0.71) | **9/16 (0.56)** | 10/19 (0.53) | Acts 0.44 |

On coverage, Revelation is third, behind Matthew and Luke, at every threshold. Against its own null (holding its 154 episodes fixed) it is above chance, z 3.6–3.8, the weakest of the high-coverage books, because a text entering that many episodes covers much by breadth alone.

3.2 **Synoptic parallels counted once** (`common01_syn.py`). Matthew, Mark and Luke enter each other's episodes through their parallels, and the sealed count takes one telling as three takers. Merged into one taker (SYN), the ranking is John 8.75, SYN 8.68, Acts 7.53, 1 Peter 7.49, Romans 7.45, Hebrews 7.35, Ephesians 6.19, **Revelation 6.09** (8th of 13), 1 Corinthians 5.51. Revelation rises, but does not stand out.

## 4. What it shows

4.1 **On the received map, Revelation is the widest user of the Septuagint field, not its most concentrated.** It stands on the common episodes (P1; it covers about a third to a half of them, third of all books), and it ranges much further than anyone into episodes no other book enters. Its singular feature here is its reach, not a selection of the commons.

4.2 **The test cannot show what the author asked about, and would not have shown it if it had held.** The seal says why (§6.1): a text that selected the common episodes and a text that gathered them give the same counts. That is the hub nonidentifiability, and GENRE-01's reverse compiler (methods notebook §3e). A Revelation that set the commons would sit on them; so would a Revelation that collected them. What the counts do rule out is a particular shape: Revelation as a narrow text whose few places became everyone's places. Its places are many, and most of them were not taken up by the other books as WH lists them.

4.3 **The received selection** (seal §6.2) remains. WH lists Revelation mostly by allusion, and the excluded books (Daniel, Jeremiah, Exodus) hold a third of its rows.
