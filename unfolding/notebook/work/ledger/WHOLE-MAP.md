# The whole map: working file v0.2

Opened 5 December 2026, about 23:15. A working file beside the Relations Ledger. It is not a deposit.

**v0.2 (6 December, about 00:30).** The author, 22:52: "lets map thomas and scroll relations." Two sealed runs, MAP-TS-01 and MAP-TS-02 (`configs/MAP-TS-RESULTS.md`), read Thomas (Coptic loans; the Greek papyri, nh-greek-witnesses) and the scrolls (through dss/bridge.py) against every Greek text. **Neither calibrates**, so §2's gap stands: Thomas and the scrolls are still in the map only through the programme's rows. The diagnoses and the routes are in §4.

**The author, 22:38:** "weve gotten sidetracked here - we were attempting to establish relations across the whole, so that dependencies could be examined from the total relation map". The ruling of 14:50 governs: relations only, with no direction field, and "the order to emerge as necessity among the relations without presuming a single hypothetical text".

## 1. What it is

The whole map is one table of every pair of texts. Each cell holds every layer that relates the pair, as counts with their expectation where the layer has a null. Nothing in it says which text came first. Built by `build_whole.py` (inputs read, never written). Output: `whole/nodes.json`, `whole/cells.jsonl`, `whole/coverage.json`.

**Nodes: 145.** NT 27, Thomas 1, Septuagint 51 (Daniel's Old Greek, Theodotion, Susanna and Bel folded into one), scrolls 28 (by manuscript), Philo 31 treatises, Josephus 4 works, and three others (the Testaments, the Sibyllines, Plato's *Republic*).

**Layers.**

| Layer | What | Symmetric? | Cells |
|---|---|---|---|
| R1 | the programme's rows (Ledger R1, 1,135), each resolved to its text by its own locus where the label was a group ("Catholic letters" by "Jas 2:24", "LXX:4" by "4 Macc 18:24", Philo by treatise) | no: searched outward from Revelation, Matthew, Galatians, Thomas | 240 |
| RCV | received Septuagint–NT maps: WH 1881 and Swete 1900 (every NT book, one standard each); Swete 1906 and Charles 1920 (Revelation); Burton/Lightfoot (Galatians) | WH and Swete 1900 yes, over NT × Septuagint | 249 |
| OURS | our reading of Galatians and Revelation for Septuagint use, by confidence | no | 69 |
| CFG | CFG-02, configuration grain (rare-root boxes), every pair of 114 seated texts, observed and expected under its null | yes | 2,761 |
| PHR | PHR-02, phrase grain (ordered roots), every pair, observed and expected | yes | 583 |
| REL | REL-02, frame grain (who does what to whom; KEEP, EXCHANGE, TURN, INVERT), every pair of NT books, observed and expected | yes, within the NT | 351 |

Unplaced: 19 received rows whose Septuagint locus has no verse in the seat, and 5 R1 labels with no text at all ("Philo passim" and the like). Listed in `coverage.json`.

## 2. Coverage: what no symmetric instrument has read

**Thomas, all 28 scrolls, the Testaments, the Sibyllines and the *Republic*** are in the map only through the programme's rows. Every relation they have was found by looking from Revelation, Matthew, Galatians or John toward them. None was found by an instrument reading them against everything. So for Thomas and the scrolls the map cannot yet say what they relate to more than to anything else. That is the precondition of the statistical argument (DIRECTION-METHODS §3.2), and it is the gap to close first (§4).

The Septuagint, Philo and Josephus are read symmetrically by CFG and PHR, and the NT books by all three instruments and by WH.

## 3. What the folding already shows

3.1 **Where the programme looked and where the instruments find relations are different maps.**
- **Acts is the clearest case.** Acts–Matthew, Acts–Luke, Acts–Mark and Acts–John stand high on PHR and REL (Acts–Luke REL 375 over expectation; Acts–John 178), and the programme has no row for any of them.
- **The same holds for** 1 John–John (REL 176), 1 Corinthians–Acts, 1 Corinthians–John, 1 Peter–James and 2 Peter–Jude.
- These are relations the instruments see and the ledger has never read.

3.2 **Revelation's partners differ by grain.**
- **Configuration and phrase grains:** its partners are Septuagint and Josephus, as CFG-02 and PHR-02 reported. PHR: Daniel 20, Joshua 16, Numbers 16, Ezekiel 14; CFG: *Antiquities* 7.8, Exodus 5.
- **Frame grain:** within the NT its largest partner by excess is **John**, ahead of Matthew. John–Revelation stands at 514 observed against 173 expected (3.0×), mostly EXCHANGE (491 against 165) and TURN (16 against 6.9). Matthew–Revelation stands at 276 against 122, Acts–Revelation at 205 against 70.
- **Galatians–Revelation, the programme's largest pair (296 rows), is invisible at every symmetric grain:** REL 2 against 3.2, nothing in PHR, nothing in CFG. Its relation lives where REV-01 and REL-02 put it: in single words in changed senses, carried collectively (REV-01 §3.5) or by reproduction (REL-02 §5.4), not in shared phrases, frames or configurations.

3.3 **Size-adjusted, the small letters lead every frame-grain table**: 2 Thessalonians 11× with Revelation, Titus 10× with John, 1 Thessalonians 7.6× with Matthew. A dozen relations against one or two expected. These are ratios on small numbers, and none is a finding until tested against a null of its own size.

## 4. Next: closing the coverage gap

**After MAP-TS-01/02:**
- **The scrolls.** The bridge places the large biblical scrolls by raw count, but a null that keeps each scroll's vocabulary removes that signal. MAP-TS-03 is to use the contingency expectation and a fresh calibration on the pesharim.
- **Thomas.** Its loans are too few and too common, and the papyri share almost no words with the Coptic loans, because the Coptic translates them. A Coptic–Greek bridge needs a Sahidic NT seat. The rest of this section is as written at v0.1.

4.1 **The scrolls into the symmetric instruments.** Use the Greek–Hebrew bridge already built (`dss/bridge.py`: Septuagint aligned with the Masoretic text, then the Masoretic text with the biblical scrolls). Each scroll is read against every Greek text at the configuration and phrase grains through the bridge, on the same nulls. Calibration first: the biblical scrolls against the Septuagint books they carry must come out on top, as Daniel OG–Theodotion did for CFG-02. Seal before the run.

4.2 **Thomas into the symmetric instruments.** Thomas is seated in Coptic: Coptic SCRIPTORIUM's NHC II,2 with word-level annotation, which marks Greek loanwords, and the Marcion transcription. There are two routes:
- **Loanwords alone.** These can be done now, with what is seated: Thomas's Greek loanwords are Greek roots, and they can enter CFG and PHR as they stand. It is a partial reading: only the Greek words of a Coptic text.
- **A full bridge.** The full route is a Coptic–Greek bridge learned the way dss/bridge.py learns Greek–Hebrew: from a Sahidic New Testament aligned verse by verse with the Greek. No Sahidic NT is seated. Coptic SCRIPTORIUM publishes one under CC-BY, so it would be a new seating in the originals library, and that is the author's to rule.

The Greek Oxyrhynchus fragments (P.Oxy. 1, 654, 655) are not seated either. They would let about twenty sayings be read in Greek directly.

4.3 **The rest of the stated corpus, by the same means:** the Testaments, the Sibyllines and 1 Enoch (seated: second-temple-pseudepigrapha, ethiopic-enoch) enter as their seats allow. Greek goes straight in. Ethiopic needs a bridge the archive does not have.

4.4 **Then the cells get tests of their own size.** Every cell gets the same per-pair null in every layer, so that the small-letter ratios (§3.3) and the unread Acts relations (§3.1) stand or fall as tested relations. After that, DIRECTION-METHODS §7 operates on the whole map instead of on the four texts the programme searched from.
