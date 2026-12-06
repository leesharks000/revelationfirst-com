# The ledger: where the work stands (6 December 2026, about 00:45)

Working material, not a deposit. Landed for cross-reading with LABOR (ChatGPT), at the author's request (23:08): "lets stash our code and working files so far af revfirst, prep a release and bundle, so chatgpt can see where were at, cross pollinate".

Everything here is relation, not direction, under the author's ruling of 5 December, 14:50: "we presume no direction but revelation first - and even that is up for grabs under enough pressure - and we begin merely by mapping relations. i want the order to emerge as necessity among the relations without presuming a single hypothetical text."

## Read first

| File | What it is |
|---|---|
| `../../RELATIONS-LEDGER.md` | The ledger, v0.3: its layers (R1 rows, R2 prose statements, W the whole map), and the order of next steps |
| `WHOLE-MAP.md` | The whole map, v0.2: every pair of 145 texts, with every layer that relates them; the coverage gap (Thomas, the scrolls) and the route to close it |
| `DIRECTION-METHODS.md` | What could decide direction, and what has never been shown to (v0.4; reviews R1–R7 checked and taken in) |
| `../methods-notebook/NOTEBOOK.md` | The methods notebook: LABOR's packets received and verified here (§1.1, §1.1a, §3d, §3e), the threads, the reserved title, the log |

## Results, each sealed before its run (`configs/`)

Each has a seal (`SEAL-*.md`, hashed), a script, and a results file (`*-RESULTS.md`).
- **COMP-02 to COMP-06.** Complementarity of Revelation and Galatians on the Septuagint at the grains of verse, clause, episode (Masoretic paragraphs) and role (two blind coders). The dependence prediction (C1) fails at every grain. Specificity (C2) holds at every grain: the two stand apart more than Revelation and the rest of the NT do.
- **COMMON-01.** Does Revelation's entering an episode predict that others enter it? Every NT book stands on one common stock. Revelation is singular by breadth (154 episodes, twice any other book), not by selecting the commons.
- **CFG-02, PHR-02, REL-02, REV-01.** The symmetric instruments (configuration, phrase, frame, verse), every text against every text.
- **MAP-TS-01 and MAP-TS-02.** Thomas and the scrolls against every text. Neither calibrates. Both are kept as failed instruments, with their diagnoses.

## The received Septuagint–NT map (`map/`)

`MAP-LXX-NT.md` (v0.7). The layers are WH 1881, Swete 1906, Charles 1920, Burton 1920 and Lightfoot 1890, Swete 1900, and our own reading of Galatians and Revelation (`map/reading/`, 484 rows, every quotation checked verbatim against the seat). Transcriptions, build scripts and the page images they were read from are kept beside it.

## The whole map (`whole/`)

Built by `build_whole.py` from everything above: `nodes.json`, `cells.jsonl`, `coverage.json`. No cell carries a direction.

## Open, in order

1. **The scrolls (MAP-TS-03).** The contingency expectation, calibrated on the pesharim and their books, which no run has looked at yet.
2. **Thomas.** A Greek Thomas reconstructed mechanically, Coptic word to Greek word through a lexicon learned from the Sahidic New Testament (Coptic SCRIPTORIUM, CC-BY) aligned with the Greek. Every saying gets the same rule, whether or not it has a Synoptic parallel. Its accuracy is measured on held-out NT books and against the Oxyrhynchus papyri, the 20 sayings that survive in Greek.
3. **A null of each cell's own size** in every layer of the whole map.
