# CFG-01: the configuration finder, New Testament internal: results

5 December 2026. The seal is `SEAL-CFG-01.md` (sha256 0c36816f…). The script is `cfg.py`. Outputs are `cfg03.json`, `cfg03-links.jsonl`, `cfg03-lnn.json` and `cfg01-as-sealed.json`.

**The author, 15:24:** "i'd like to map relations more substantially across epistles, gospels, Septuagint, scrolls, etc, prior to attempting direction. and our tools have to be flexible enough to detect ordered transforms: curse + bless is just as informative as curse + curse".

## What it is

- **Members.** Content lemmas (MACULA, Nestle 1904) mapped to ROOT (rel.py).
- **Match types between two books.**
  - SAME: one root.
  - OPP: opposed roots. These are rel.py's privative rule plus its 39 hand pairs, lifted to 75 root pairs.
  - LNN: different roots whose Louw–Nida entries are neighbours.
- **A configuration link.** Two or more member matches, distinct roots, all within 3 consecutive verses on each side, with summed rarity of at least 14 (each member's df ≤ 60 verses of 7,943).
- **Undirected.** No direction is computed. Member order (kept, reversed, flat) is recorded as data.

## History, reported as it fell

1. **v0.1, run as sealed: everything at null.** Matthew–Mark obs 1,729, exp 1,730. There were two defects, both mine.
   - Links chained by union-find with no limit on span, so dense pairs became single giant components.
   - The null shifted verse indices. That moves a parallel passage without breaking it. The debug shows Mark 1:1–3 against Luke 3:4–6 found at the same score after the shift.
   - Output kept as `cfg01-as-sealed.json`.
2. **v0.2: the span fixed, the null still wrong.** Still at null. Not kept.
3. **v0.3: the null replaced.** For each book separately, the rare roots are permuted within bins of like frequency. A book keeps its own internal structure, and what it shares with another book becomes chance. The predictions were not changed. They are scored below against v0.3, and the two repairs are disclosed here as repairs of defects, not as tuning.

## v0.3 results against the seal

| | Prediction | Result |
|---|---|---|
| P1 | among pairs ≥ 100 verses each (2 Peter–Jude admitted by name), the top five ratios include ≥ 4 of Matthew–Mark, Matthew–Luke, Mark–Luke, Ephesians–Colossians, 2 Peter–Jude | **held.** Top by ratio over all pairs: Matthew–Mark 24.4; Ephesians–Colossians 18.3; Galatians–Colossians 15.0; Mark–Luke 13.1; Matthew–Luke 11.5; Romans–Galatians 9.5; 2 Peter–Jude 9.4; 1 Timothy–Titus 9.4; Mark–John 8.0; 1 Timothy–2 Timothy 7.5 |
| P2 | Jude 4–18 against 2 Peter 2:1–3:3: ≥ 5 links | **held: 7.** Among them 2 Pet 2:15–17 / Jude 11–13 (Balaam, wage, waterless, gloom, wandering; score 38.8) and 2 Pet 3:2–3 / Jude 17–18 (scoffers, last, remember) |
| P3 | links with an OPP member above null by a ratio ≥ 2 | **failed.** 60 observed against 66.6 expected. As a class, OPP adds nothing over chance at this grain and with this list |
| P4 | links with LNN members only, at a ratio under 1.5 | **held.** 32,929 against 32,158 (1.02). The Louw–Nida neighbour level is noise, and it swamps everything else when it is allowed to form links, as FIELD did in 4.17.2 |
| P5 | in links above null, member order kept more often than reversed | **held.** Kept 623 (null 220), reversed 333 (null 224), flat 481 (null 183) |

Overall: 1,437 links observed against 626.9 expected. SAME-only links: 1,377 against 560.2.

## The OPP links, read

The class failed (P3), but the strongest individual OPP links are, on reading, the kind the author means. They are listed as readings, with no count behind them as a class:
- Matt 25:41–43 / 1 Cor 4:11–12: hunger, thirst, naked, with **curse against bless**.
- Matt 24:27–29 / Rev 21:23: sun, moon, shining, with **darkness against light**.
- Matt 10:8–9 / Rev 9:18–20: gold, silver, bronze, with **heal against plague**.
- Eph 3:2–5 / Col 1:25–27 / Rom 16:25–26: mystery, made known, stewardship, with **hidden against revealed**.
- Rom 1:23 / 1 Cor 15:49–51: exchange, image, with **perishable against imperishable**.
- Matt 13:57–58 and 17:18–20 / Mark 6:4–5 and 9:23–25: **little faith against unbelief**, **able against unable**.

**Why the class fails while its best members read well.** I have one reading, not tested. The 75 opposed root pairs include common pairs (life and death, light and darkness, first and last). Those pairs meet by chance as often as anything else, so any configuration that picks one up looks like an OPP link. An opposition is informative when the *rest of the configuration matches*, so it has to be measured conditionally: given a link anchored by SAME members, is an opposed member present more often than in null links of the same SAME strength? That test was not sealed, and it is the next one.

## What this gives the ledger

- **The instrument recovers the known relations of the New Testament** with no list given to it: the Synoptics, Ephesians–Colossians, the Pastorals, 2 Peter–Jude, Romans–Galatians. That is the calibration the symmetric search needed (Ledger v0.2 §2). It is a relational calibration only, not a directional one.
- **For the first time, every book has been searched against every other on one instrument.** `cfg03.json` holds all 351 book pairs with their observed and expected counts.
- **Opposition needs a richer source and a conditional test.** The hand list of 39 pairs is too small and too common.

## Next

1. **OPP conditional on SAME anchors** (sealed first). Widen the opposition source from Louw–Nida: entries within the same section flagged as antonyms by gloss (μή-/ἀ- privatives, and pairs the glosses give as opposites). Then check by reading.
2. **Frames** (4.17.5): who does what to whom, from MACULA's A0/A1/A2. A change of holder with the verb kept is the ordered transform the author describes.
3. **Beyond the New Testament: the Septuagint, Philo, Josephus, the scrolls.** This needs lemmas for texts whose seats have none. Where those lemmas come from is still open.
