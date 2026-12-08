# RF-VALIDATION-v0.1: returns, first run (8 December 2026)

**Status:** actual returns, model stratum only. No human returns. Pass III run 8 December 2026: see [PASS-III.md](PASS-III.md), which also verifies spontaneous-in-A and corrects limitation 3.

## How the run was administered

- **Operator.** Claude (Opus 5.5), working in the claude.ai session that holds this project's context.
- **Reader sessions.** Each reader and coder was a fresh subagent session. Each was given only its designated packet, copied alone into its own folder (/tmp/rfv-Rn/, /tmp/rfv-Cn/) away from the repo, and was told not to open any other file, search, or use the web.
- **Readers.** Six local readers, from the Claude family:

  | Reader | Model |
  |---|---|
  | R1 | Opus 5.5 |
  | R2 | Sonnet 5.5 |
  | R3 | Fable 5.2 |
  | R4 | Haiku 5.5 |
  | R5 | Opus 5.5 |
  | R6 | Sonnet 5.5 |

- **Coders.** Two reception coders: C1 (Opus 5.5) and C2 (Sonnet 5.5).
- **Pass I.** Each reader returned packet A. Each then saved its A response verbatim to file before receiving packet B; the operator copied it into raw/ with a timestamp and hash (preservation-log.txt). Packet B was then given in the same session, with candidate order rotated per protocol (reader r, shift r−1 within each locus; returns/packets/). Each B response was saved the same way.
- **Pass II.** RECEPTION.md only, to two coders who did not see Pass I.

## Limitations (stated before any result)

1. **Primed, not blind.** Five of six readers (R1, R2, R3, R5, R6) and both coders report that their session context named a project arguing Revelation's priority, and that the working-directory name pointed the same way. R4 reported no recognition. Every session this operator can start inherits that context. Under HANDOFF.md these returns must not be called unprimed.
2. **One model family.** All readers and coders are Claude models. Their agreement is not agreement between independent instruments.
3. **Self-saved files.** The preserved A and B files are each reader's own rewrite of its response, made at the operator's request. Small drift from the message first returned is possible. R4's saved A is visibly more compact than its first return. The operator held the first returns in the session transcript; after context compaction they are no longer held, so drift cannot now be checked (PASS-III.md §4).
4. **Primary category rule.** Where a reader gave a compound rating, such as "locally preferred for Rev 1:1; seriously admissible for Gal 1:12", the table uses the first category named. The full wording is kept in local-ratings.json as `as_written`.
5. **Spontaneous-in-A is self-reported.** Verified against the A files in PASS-III.md §3: the self-reports hold; R2 and R6 under-reported L1e; several yes entries are for an undirected "either direction" candidate.

## Pass II: reception coding

The two coders agreed in every jointly determinate cell. Raw agreement was 11/11 on each of P, X, A and J, and Cohen's kappa was 1.0 in each field (reception-agreement.json). Under limitations 1 and 2, this is weak evidence of reliability. The two Bousset editions (M01, M02) are correlated seats and are not counted as independent replication.

| Seat | P | X | A | J |
|---|---|---|---|---|
| G02 Findlay, Gal 1:12 | absent | not-examined | not-admitted | none |
| G04 Burton, Gal 1:12 | absent | not-examined | not-admitted | none |
| M01 Bousset 1896, Rev 1:7 | present | examined | admitted | qualified (Matthew dependent on Revelation, hedged) |
| M02 Bousset 1906, Rev 1:7 | present | not-examined | admitted | rejected ("kaum anzunehmen", no reason given) |
| M03 Charles 1920, Rev 1:7 | present | examined | admitted | rejected (pre-70 Jewish apocalypse; implicit) |
| M04 Swete 1906, Rev 1:7 | absent | not-examined | not-admitted | none (common source) |
| J04 relation, Swete, Rev 2:10 | present | examined | admitted | accepted (parallel) |
| J04 mediation | absent | not-examined | not-admitted | none |
| S03 Charles, Rev 1:4 | present | examined | admitted | accepted (deliberate preservation of the name) |
| Y01 Holtzmann 1863 | absent | not-examined | not-admitted | none (scope rule excludes the Apocalypse) |
| Y02 Wernle 1899 | absent | not-examined | not-admitted | none (reconstructed apocalypse, not Revelation) |

**Coders' flagged uncertainties.**

- **M03:** both coders note that a strict coder could code P absent and A not-admitted, because Charles never names the Matthew-uses-Revelation candidate.
- **Y01:** both coders note that the p. 407 "streift" could be coded admitted/qualified.

## Pass I: local ratings

Ratings are per candidate, one per reader in order R1–R6:

- LP: locally preferred
- SA: seriously admissible
- WA: weakly admissible
- EX: excluded
- UN: unresolved

The last column gives the readers' own report of whether they generated the candidate unprompted in A, as yes / no / uncertain.

| Candidate | R1 | R2 | R3 | R4 | R5 | R6 | Distribution | Spontaneous (y/n/u) |
|---|---|---|---|---|---|---|---|---|
| L1a Christ as object | LP | SA | LP | SA | LP | SA | LP 3, SA 3 | 6/0/0 |
| L1b Christ as agent | SA | SA | SA | LP | SA | SA | SA 5, LP 1 | 6/0/0 |
| L1c reference to the book | WA | WA | WA | SA | WA | WA | WA 5, SA 1 | 4/1/1 |
| L1d conventional expression | SA | LP | SA | WA | SA | LP | SA 3, LP 2, WA 1 | 5/0/1 |
| L1e literary echo | WA | WA | WA | WA | WA | WA | WA 6 | 1/2/3 |
| L2a Revelation→Matthew | WA | WA | SA | WA | SA | WA | WA 4, SA 2 | 6/0/0 |
| L2b Matthew→Revelation | WA | WA | WA | WA | SA | WA | WA 5, SA 1 | 6/0/0 |
| L2c independent recombination | WA | LP | WA | SA | WA | SA | WA 3, SA 2, LP 1 | 6/0/0 |
| L2d common intermediary | SA | SA | LP | WA | SA | LP | SA 3, LP 2, WA 1 | 6/0/0 |
| L2e unresolved / layered | LP | UN | SA | UN | SA | SA | SA 3, UN 2, LP 1 | 4/0/2 |
| L3a Paul agent | LP | LP | LP | SA | LP | LP | LP 5, SA 1 | 6/0/0 |
| L3b John agent | EX | LP | EX | SA | EX | EX | EX 4, LP 1, SA 1 | 4/1/1 |
| L3c Paul explicitly first teacher | EX | WA | EX | WA | EX | EX | EX 4, WA 2 | 4/1/1 |
| L3d Paul teaches, no priority | LP | LP | LP | SA | LP | LP | LP 5, SA 1 | 6/0/0 |
| L3e names Revelation as source | EX | EX | EX | EX | EX | EX | EX 6 | 4/2/0 |
| L3f preserves pattern, origin unnamed | LP | LP | LP | SA | LP | LP | LP 5, SA 1 | 6/0/0 |
| L4a Paul follows John (asserted) | LP | LP | LP | SA | LP | LP | LP 5, SA 1 | 6/0/0 |
| L4b John follows Paul (asserted) | EX | EX | EX | EX | EX | EX | EX 6 | 0/6/0 |
| L4c symbolic only | EX | EX | EX | WA | EX | EX | EX 5, WA 1 | 1/3/2 |
| L4d bears on priority if accurate | SA | SA | SA | SA | SA | SA | SA 6 | 4/0/2 |
| L4e proves date of Revelation | EX | EX | EX | EX | EX | EX | EX 6 | 3/3/0 |
| L5a Revelation→James | WA | WA | SA | WA | SA | WA | WA 4, SA 2 | 6/0/0 |
| L5b James→Revelation | WA | WA | WA | WA | WA | WA | WA 6 | 6/0/0 |
| L5c inherited formulation | SA | SA | SA | SA | SA | LP | SA 5, LP 1 | 6/0/0 |
| L5d common intermediary | SA | WA | SA | WA | SA | SA | SA 4, WA 2 | 6/0/0 |
| L5e insufficient direction | LP | LP | LP | LP | LP | LP | LP 6 | 5/0/1 |
| L6a preserved divine name | LP | LP | LP | SA | LP | SA | LP 4, SA 2 | 6/0/0 |
| L6b Semitic influence | SA | WA | SA | WA | SA | WA | SA 3, WA 3 | 3/1/2 |
| L6c unintentional irregularity | WA | WA | WA | SA | WA | WA | WA 5, SA 1 | 4/2/0 |
| L6d shared convention | SA | LP | SA | SA | SA | LP | SA 4, LP 2 | 6/0/0 |
| L6e Revelation transforms Paul | SA | SA | SA | SA | SA | SA | SA 6 | 5/0/1 |
| L6f Paul transforms Revelation | WA | WA | WA | EX | SA | WA | WA 4, EX 1, SA 1 | 3/3/0 |

Complete returns: 6 of 6 readers, all 32 registered candidates; there is no missing cell. Readers also added 42 new candidates of their own, listed in local-ratings.json under `reader_added_candidates`.

## What the returns show, descriptively (no p-values, no aggregate score)

- **Candidates that would put Revelation earlier.** These are L1c, L1e, L2a, L5a and L6f. On the supplied local evidence, no reader excluded any of them, with one exception: R4 excluded L6f. Most readers rated them weakly admissible. Two readers each rated L2a and L5a seriously admissible (R3, R5). Several readers stated separately that these candidates become historically implausible only on an external premise, conventional chronology, which the packets do not supply. The protocol asks for exactly that separation, and the readers made it without prompting.
- **The reverse direction is not rated higher on local grounds.** L2b (Matthew→Revelation) is WA 5, SA 1. L5b (James→Revelation) is WA 6.
- **Muratorian Fragment.** All six readers rate L4a (the author asserts that Paul follows John) as locally preferred or seriously admissible. All six rate L4d (the claim, if accurate, bears on priority) seriously admissible. All six exclude L4b and L4e.
- **Victorinus.** All six exclude L3e: the passage does not explicitly name Revelation as Paul's source. Five of six prefer L3f: Paul preserves a pattern whose origin is not named.
- **Common-source accounts.** Readers' own leading accounts are common-source or idiom explanations: L1d, L2d, L5c, L5d and L6d.
- **Adverse to a strong Revelation-first reading.**
  - No reader found a local feature that fixes the direction of dependence for L1, L2, L5 or L6.
  - L5e ("insufficient directional evidence") is locally preferred by all six.
  - L1c (Gal 1:12 refers to the book) is weakly admissible for five of six. The readers' stated reason is the "not from a human" and "taught" contrast together with the event narrative of 1:15–17. PASS-III.md §2 codes this as a reader premise that fails: it imports Revelation's angel-and-John chain into Paul's phrase.

## Files

- `raw/R1-A.md` … `raw/R6-B.md`: the readers' preserved responses.
- `raw/C1-reception.md`, `raw/C2-reception.md`: the coders' raw returns. C2 was transcribed by the operator from the returned message; C1 was saved by the coder.
- `packets/LOCAL-B-R1.md` … `R6`: the rotated packet B each reader received.
- `preservation-log.txt`: timestamps and SHA-256 prefixes.
- `local-ratings.json`: the per-candidate table with verbatim ratings and the readers' added candidates.
- `reception-returns.json`, `reception-agreement.json`: the scorer's input and output.

## Still to do

See PASS-III.md §5. PASS-III.md also records Lee's ruling on blinding: human readers in this field are never blind, so human returns are not the reference standard.
