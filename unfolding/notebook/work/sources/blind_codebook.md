# Codebook for the second reader

You code each row of blind_sample.json. A row is one place in a source set against one place in Matthew.

## 1. Operations (each yes or no per row)

| # | Operation | Taken from | Test |
|---|---|---|---|
| O1 | Phrase kept | S.2 | A run of two or more lemmas carried in order, with the person or referent changed. |
| O2 | Saying staged as event | S.3; ep. "oracle → realized event" | Source speech, oracle or figure becomes a narrated act with agents on a day. |
| O3 | Inverse staging | ep. "event → vision or future" | A source event becomes a sign, vision or prediction. |
| O4 | Retold with another bearer | S.4 | The source's roles are kept and the persons in them are exchanged. |
| O5 | Conflation | S.5; ep. "fuses" | Two or more sources are joined in one line, figure or scene. |
| O6 | Spread | ep. | One source place is used at two or more Matthew places. |
| O7 | Compressed | ep. | The Matthew place is shorter than the source place, in words. |
| O8 | Expanded | ep. (the converse) | The Matthew place is longer than the source place, in words. |
| O9 | Numbers or series added | ep. | |
| O10 | Numbers kept | ep. | |
| O11 | Numbers dropped | ep. | |
| O12 | Persons added | ep. | |
| O13 | Proper names added | ep. | |
| O14 | Source's names kept | ep. | |
| O15 | Scope widened | ep. | For example, a nation becomes the earth. |
| O16 | Scope narrowed | ep. | For example, a nation becomes one family or one child. |
| O17 | Open turn | S.6 | The source is invoked and reversed in the open ("you have heard … but I say"). |

O7 and O8 split the single episodes row "target shorter than source". That row counted compression only, and the expanding transforms (ruling 2026-11-26) need their own count.

## 2. Measures (one value per row)

| # | Measure | Values |
|---|---|---|
| M1 | Order kept | Computed per source block: rank correlation of source order against Matthew order (S.7). Not coded per row. |
| M2 | Stems shared | A count of lemmas, on the transform-tolerant lemmas (merciful → giving mercy), not surface stems. S.7's five-letter stems are redone. |
| M3 | Source's judgment | kept / reversed / none |
| M4 | Source named | formula / named without formula / not named |
| M5 | Voice at source | the figure's own voice / a prophet or narrator / another speaker |
| M6 | Voice in Matthew | Jesus's speech / narration / another speaker |

## 3. What the row supplies (one value per row; the function axis)

| # | Function | What it covers |
|---|---|---|
| F1 | Speech of the figure | sayings and discourse |
| F2 | Cast | persons, followers, companions, adversaries as persons |
| F3 | Circumstance | place, ruler, date, institution of state, the land |
| F4 | Practice | rite, meal, order of a community, rule, discipline |
| F5 | Fulfilment and authority | what is said to be fulfilled, the warrant |
| F6 | Offices of the figure | titles and roles: shepherd, judge, priest, Logos, Son of Man |
| F7 | Plot event | something that happens and moves the story |


## Operational note

CODING NOTE, written before the first row was coded (an operational reading of SCHEME.md §3, recorded here because §4 freezes the definitions):
code the function of the material the source contributes, not where it lands. Shared material that is a rule or rite of a community is F4
even inside a saying; a title or role of the figure, or an office conferred by him, is F6; a person or group of persons is F2; a place,
ruler, date or institution of state or temple is F3; a narrated happening is F7; a citation offered as warrant or fulfilment is F5; any
other saying or discourse, of the figure or of another speaker (the Baptist), is F1. Laws cited in order to be revised (the antitheses)
are F4, since what they supply is the rule. Parables and their furniture are F1.


## What to code

For each row: F (one of 1-7), M3 (kept / reversed / none), and yes/no for O2, O3, O4, O12, O15, O16, O17.
