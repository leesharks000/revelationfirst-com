# E-AUDIT-01: rule E's eleven joins, audited

*12 December 2026. TACHYON (Claude Opus 5.5) at the direction of Lee Sharks. Custody 5.19gv. Working file.*

DeepSeek's report on *The Epistle of Philip* v0.1 asked for this audit, and Lee Sharks said "lets address" (2026-12-12 04:24). In DeepSeek's words, the stakes were: "if the letter-reading survives without the joins, the letter is in the Coptic. If the letter-reading needs the joins, the letter is in the edition."

- **Script.** `philip_join_audit.py`, sealed in 57d4c06 before it ran.
- **Results.** `E-AUDIT-01-results.json`, with every one of the 96 boundaries.

## What it measures, and what it cannot see

1. **The Coptic's own joining word** at each unit's opening:
   - prepositive (first bound group): ⲁⲩⲱ, ⲁⲗⲗⲁ, ⲇⲓⲁ, ⲉⲧⲃⲉ ⲡⲁⲓ;
   - postpositive (second bound group): ⲇⲉ, ⲅⲁⲣ, ⲙⲉⲛ, ⲟⲩⲛ, ϭⲉ.

   An ⲟⲩⲛ in first place is the existential "there is" and is not counted.
2. **Lexical run-on across each boundary.** This is the cosine of the two units' weighted content roots. It is taken in rendering C of PHIL-REL-01: no rule-R words, no fills, no restorations, and with PHIL-REL-01c's mends to ROOT2. Each boundary is set against the same unit's cosine with every unit that does not adjoin it, as a percentile.

It does not see argument, reference (a pronoun's antecedent), contrast without shared words, or order. Where those carry a join, the reading below says so.

## Result

**No join stands on a Coptic joining word.** In the whole text only two units open with one: unit 9 (ⲁⲗⲗⲁ, ἀλλά) and unit 22 (postpositive ⲟⲩⲛ). Neither is a rule-E join. So no join is a close-joining particle the Coptic already has: every ᴱ is the edition's word.

| Join | lexical run-on | percentile against non-adjacent units | shared roots (top) | reading |
|---|---|---|---|---|
| 2 | 0.100 | 77 | μόνος, γίνομαι | runs on: "only" answers "only" |
| 3 | 0.198 | 95 | die, dead, live, father | runs on |
| 7 | 0.165 | 81 | light, life, world | runs on; γάρ claims explanation, more than the words show |
| 8 | 0.273 | 95 | world, name, son, father | runs on |
| 10 | 0.099 | 70 | power, human | runs on: also "want" (ⲟⲩⲱϣ) in both |
| 17 | 0.004 | 4 | none | **theme only**: the soul in a body (ⲥⲱⲙⲁ, 16) and rising in the flesh (ⲥⲁⲣⲝ, 17) are different words |
| 20 | 0.076 | 54 | angel, see | **by reference**: ⲡⲉϫⲁϥ "he said" has its only antecedent in unit 19's Jesus |
| 46 | 0.157 | 89 | image, power | runs on: the defilement (45) and the unclean (46) |
| 47 | 0.143 | 84 | flee, clean/unclean, power, come | runs on |
| 51 | 0.098 | 62 | fire, say | runs on: unit 50 has fire (ⲕⲱϩⲧ) three times, and 51 says "I do not speak of this fire" |
| 63 | 0.000 | 0 | none in the Greek floor | **runs on in the Coptic**: ϩⲱⲧⲣ̄ "yoke" ends 62 and recurs four times in 63; the Greek συζυγία/συζεύγνυμι is outside the floor's New Testament lexicon |

Medians:

| | lexical run-on | percentile |
|---|---|---|
| joined boundaries | 0.100 | 77 |
| unjoined adjacent boundaries | 0.063 | 52 |
| all non-adjacent pairs | 0.055 | — |

## What this settles

**The letter's features are in the Coptic.** None of the features §3.2 lists rests on a join:
- the sender's "I";
- the addressee's "you";
- the shared "we";
- the hortatory first person plural;
- the sayings cited.

Every one of them stands in a unit's own Coptic. What the joins add is continuity: three runs, 1–3, 6–10 and 45–47, and the pairs 16–17, 19–20, 50–51 and 62–63, now read as continuous argument.

The run 6–10 is joined at 7, 8 and 10 by rule E. At 9 it is joined by the Coptic's own ἀλλά.

**Of the eleven joins:**
- **Eight articulate a run-on the Coptic's words already carry:** 2, 3, 7, 8, 10, 46, 47 and 51.
- **One articulates a run-on the Coptic carries and the Greek floor cannot see:** 63.
- **One is carried by reference:** 20.
- **One is carried by theme alone,** and does the most of the joining work: 17.

At 7, the γάρ makes unit 7 the explanation of unit 6. The words show that the two run on, not that one explains the other, so δέ would claim less.

**The conventional reading's observation holds across most of the text.** At the unjoined boundaries, adjacent units share hardly more vocabulary than units far apart (0.063 against 0.055). The units are loosely joined, as the convention says. Rule E joined where the run-on is stronger.

**Rule E's application is incomplete, not over-reaching.** Ten unjoined boundaries run on at the 89th percentile or above, as strongly as the strongest joins:

| Boundary | lexical run-on | percentile | shared roots (top) |
|---|---|---|---|
| 19 | 0.301 | 98 | hidden, manifest |
| 73 | 0.208 | 98 | resurrection, stand, say |
| 68 | 0.252 | 97 | Adam |
| 64 | 0.274 | 96 | Adam, give, become |
| 96 | 0.218 | 94 | hidden, strong, manifest, place |
| 56 | 0.137 | 94 | χώρα / χωρέω |
| 25 | 0.130 | 93 | holy, disciple, spirit, say |
| 5 | 0.190 | 91 | only, world, come |
| 88 | 0.180 | 90 | communion, love |
| 84 | 0.115 | 89 | receive, human, all |

They are candidates for the next reading under rule E. They are not joined here. Each needs reading as the eleven were, and that is a choice for the edition to make under the rule, not for the audit.

## Changes made from it

- **§3.2 (the joins).** It gives the audit's classes, and says that unit 9 is joined by the Coptic's own ἀλλά.
- **Unit 7's join.** It is left as γάρ, with its note recording that the explanation is the edition's reading. Under rule E (rule 9) the Greek takes the construction under which the body reads as a letter. The audit marks that this join claims more than the words show.
- **Rule 9.** It now states its aim as composition, not as a verdict (PHILIP-GREEK v0.3.2, after ChatGPT's report).
