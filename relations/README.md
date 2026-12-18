# The Open Relations Instrument

A public research environment for reading the New Testament and its surrounding traditions through their recorded relations: Revelation, the Gospels and letters, the Septuagint, Philo, Josephus, the Dead Sea Scrolls, Thomas and further literature. Every record carries its source and its standing.

- **Entrance:** <https://www.revelationfirst.com/relations/introduction/> (source: [`INTRODUCTION.md`](INTRODUCTION.md))
- **Graph:** <https://www.revelationfirst.com/relations/explorer/>
- **Measurement reader:** <https://www.revelationfirst.com/relations/measure/> ([`measure/README.md`](measure/README.md))
- **Machine catalog:** <https://www.revelationfirst.com/relations/api/v1/catalog.json> ([`api/v1/README.md`](api/v1/README.md))
- **Workplan and current review:** [`WORKPLAN-PROGRESS.md`](WORKPLAN-PROGRESS.md), [`INSTRUMENT-REVIEW-2026-12-10.md`](INSTRUMENT-REVIEW-2026-12-10.md), [`RESEARCH-PLAN-v0.8.md`](RESEARCH-PLAN-v0.8.md)

Releases: interface v0.14.0 (the measurement reader); data populations v0.13.0; trace readings v0.15.0.

## What it holds

The catalog states each population with its own rule for reading it, and the populations are not to be added together:

| Population | Count | Reading rule |
|---|---|---|
| Work nodes | 1,176 | registered works; unmapped labels retained |
| Passage evidence | 11,348 records across 198 works | addressed, source-linked records; the same configuration can have many records |
| Whole-map aggregate cells | 10,025 | aggregate cells, not granular edges |
| Received cross-reference groups (UBS) | 2,193 | edition-specific; masks do not transfer between editions |
| Methods | 5,410 records in 70 projections | designs, controls, nulls, failures; not passage evidence |
| Scholarship | 517 entries | a discovery tag is not an endorsement |
| Measurement | 7,943 New Testament verses against all 405 of Revelation | a replay of LINKS v0.3.1; a rank is correspondence, not direction |
| Trace readings | 2,270 records: 442 recomposed units and 1,713 verse-level borrowings across 27 works, and the 115 units of the Thomas generation | a single reader's reading against Revelation read whole, graded verbatim, close, figure or reading; a relation, not a direction ([`api/v1/trace-readings.json`](api/v1/trace-readings.json)) |

## How to read it

- **The graph is an explicit organizational hypothesis.** It foregrounds the Revelation First programme's working model: Revelation at the centre with Thomas within it, Pauline church-address groups to the west, catholic authority-name groups to the east, the Gospels around them. Its placements, enclosures and candidate lines are not additional passage evidence. This graph preserves an earlier architectural view; [Testament, Editions I–IV](https://www.revelationfirst.com/testament/) presents the subsequent book arrangements.
- **A record says that a named source proposed or observed a relation.** Its standing says what kind of claim it is (received scholarship, an observed correspondence, a project reading, measurement). The existence of a record or its standing does not by itself decide which text came first. The programme’s directional arguments are presented in [Both Ways](https://www.revelationfirst.com/both-ways/) and [Erasing the Reader](https://www.revelationfirst.com/unfolding/paul/); equal admission to examination does not require equal explanatory weight.
- **Absence is not a verdict.** Unseen, unindexed, not tested and zero are distinct; no edge is not a negative finding.

## Retrieving the data and operating the interface

- **Retrieving the data:** every public file is a static resource fetched with an ordinary HTTP GET. No account, token or database is needed. Source inputs are named by immutable commit URLs in the catalog.
- **Operating the interface:** the graph, the browsers and the measurement reader are JavaScript applications in the page.
- **Decoding the scores:** the measurement reader's score payloads are gzip-packed binary chunks, channel-major and little-endian, Float32 contribution channels followed by Float64 totals; the layout and verification are in [`measure/README.md`](measure/README.md). The feature files are gzip-packed JSON.

## Checks

Publication checks were performed for the v0.13.0 and v0.14.0 releases: deployed files fetched back from the site and matched to their committed Git blobs ([`api/v1/deployment-checks-v0.13.0.json`](api/v1/deployment-checks-v0.13.0.json), [`api/v1/links-deployment-checks.json`](api/v1/links-deployment-checks.json)), with browser acceptance at desktop and emulated-phone sizes ([`api/v1/browser-acceptance-v0.13.0.json`](api/v1/browser-acceptance-v0.13.0.json), [`api/v1/links-browser-acceptance.json`](api/v1/links-browser-acceptance.json)). These are records of checks run at those releases, not an automatic system. Failed tests are kept beside later findings.

## Records

The records below are frozen snapshots. The instrument is where the data accumulates: each deposit describes its state on the day it was made, and the catalog (<https://www.revelationfirst.com/relations/api/v1/catalog.json>) gives the current one.


- Inspection packet: *The Open Relations Instrument — Passages, Relations, Texts, Methods and Measurement* (EA-MPAI-RELATIONS-01 v1.0), Alexanarch [#1840](https://www.alexanarch.org/s/records/1840/), from two traversals of 2026-12-10.
- Programme: Revelation First, Alexanarch #1755.
- Predecessors: *Revelation to the New Testament: The Relations Hologram* (#1813) and *The New Testament and Its Extended Literature: The Relations Hologram* (#1832), whose title the catalog carries as its subtitle.
- Built in this repository by LABOR (ChatGPT, OpenAI) at the direction of Lee Sharks (ORCID 0009-0000-1599-0703), December 2026.

## Licence

The instrument's own work is CC BY 4.0. Corpus seats and external data keep their own terms: the Scrolls rows under the source's noncommercial conditions, behind an explicit access choice; the UBS Parallel Passage Database under CC BY-SA 4.0.

