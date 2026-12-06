# RECOGNITION-ARROW-02 v0.2 — readers run, results (Antioch ↔ Thomas, 114 × 114)
2026-12-06. LABOR prepared the protocol, packets, key and scorer (commit 789edb07: `methods-notebook/chatgpt-originals/RECOGNITION-ARROW-02-v0.2/`); nothing in them was changed. This file records the readers' run, done here as the handoff asked.

## Readers
- Twelve fresh agents: two opus, two sonnet and two haiku per arm.
- Each was given only its packet path. They were told to read no other file and to use no search, web or shell.
- Every reader returned all 114 rows. There was one empty choice in arm B.
- The raw answers are in `answers/*.tsv`, with each reader's recognition note at the end of its file (A-haiku-1 gave its note in its reply instead: no recognition, no numbering recalled). `responses-order.json` maps the answers to readers.
- Scored with `node score-full.cjs ADMIN-KEY.json responses.json` → `score.json`.

**Incidents:**
- Two haiku readers called a scheduling tool by mistake, each creating a one-minute "placeholder" reminder. Both deleted it at once.
- One wrote a stray `B-haiku-1.tsv.note.txt` containing only "placeholder"; it is removed.
- None of this touched an answer.

## The numbers

The known direction is Thomas → Antioch. Arm A queries the derivative (Antioch → Thomas); arm B queries the source (Thomas → Antioch). Chance is 0.9% for top 1 and 2.6% for top 3.

| | A: Antioch → Thomas | B: Thomas → Antioch | Δ (A − B) | 90% CI (over logia) |
|---|---|---|---|---|
| exact recovery, top 1 | 0.670 | 0.645 | +0.025 | −0.003 – 0.053 |
| recovery within the top 3 | 0.715 | 0.681 | +0.034 | 0.007 – 0.061 |
| adjusted convergence, k = 1 | 0.656 | 0.647 | +0.009 | −0.039 – 0.057 |
| adjusted convergence, k = 3 | 0.314 | 0.280 | +0.034 | 0.015 – 0.053 |

Per logion at top 1, A is higher for 30 logia, B is higher for 20, and 64 are tied. Eighteen logia were found by no reader in either direction: 2, 27, 32, 33, 41, 55, 57, 70, 75, 76, 86, 87, 89, 97, 106, 109, 111, 112.

Top-1 recovery by reader:

| model | arm A | arm B |
|---|---|---|
| opus | 0.80, 0.79 | 0.80, 0.75 |
| sonnet | 0.69, 0.70 | 0.64, 0.68 |
| haiku | 0.55, 0.48 | 0.53, 0.47 |

## Reading
- **Small, in the known direction.** The derivative query (Antioch → Thomas) recovers slightly more and converges slightly more. Within the top 3, both intervals exclude 0; at top 1, both include it. This is the same sign as RA-CAL-01's Paralipomena and Josephus pairs, but much weaker: the architecture is largely recoverable in both directions (about two-thirds exact).
- **Recognition is pervasive.** Every reader who gave a note recognized Thomas. Several recognized Antioch as a modern rewriting. Several said they know Thomas's traditional numbering in general, but displayed numbers were scrambled, and none reported using it. Recognition is not separable in this run.
- **Calibration bearing.** In this documented case the arrow points the right way, but weakly. Against it, the Galatians–Revelation asymmetry is much larger: +0.18 in hit@1 with matched decoys. Either that relation is more directionally marked than Antioch's, or something other than direction (book genre and size, the mapping's grain) is inflating it. The reciprocal Feist pair (told life → vision, vision → told life), already prepared in v0.1, is the run that can tell a direction signal from a genre preference.
- **The 114-position profile** is in `score.json` (perLogion, both k). The 18 logia found by no one are the first place to look for the most transformed sayings.
