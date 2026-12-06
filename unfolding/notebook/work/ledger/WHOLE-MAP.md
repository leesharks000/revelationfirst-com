# The whole map: working file v0.3.1

**v0.3.3 (6 December).** The Philo seat is repaired: it had read the Cohn–Wendland apparatus into 1,874 of 7,901 sections (39% of its characters; alexanarch, philo `source.json` errata). Every layer that reads Philo or Swete has been rerun on the repaired seats: CFG (links 26,752 → 19,055), PHR (Q1 strict 196 → 243 against 13.2 → 25.2), TS3 (tested 1,329 → 1,192; calibration unchanged) and THO3 (calibration unchanged; tested 7 → 6, Revelation leaves run D and enters run N). The results files carry the rerun in an appended section. The layer table's "Septuagint cells on the Swete seat before its repair" no longer applies to CFG and PHR. Figures in the prose below that come from the first runs are marked where they changed.

**v0.3.2 (6 December).** Layer **RELn** (`rel02-named.json`, post hoc, unsealed, same null and seed; REL-02-RESULTS §4.4) replaces RELr as the corrected frame layer. A name may carry a relation when it fills a role in a predicate frame, counted once per name, slot and act; the bare name does not. RELr's name list had also barred 30 rare common roots that collide with names (ἀρνίον, νύμφη, στέφανος, καινός among them). RELr is kept as the record of the two-Johns cleaning rule.

**v0.3.1 (6 December, about 16:20 UTC).** REL-02's corrected counts (`rel02-robust.json`, post hoc, unsealed, same null and seed) enter as layer **RELr** beside REL. REL-02-RESULTS §4.2 had said the raw rate does not survive these corrections. §4.3 (11:00) adds that the name correction applies a historical determination, the two Johns, as a cleaning rule; RELr is read beside REL, not instead of it.

Opened 5 December 2026, about 23:15. A working file beside the Relations Ledger. It is not a deposit.

**v0.3 (6 December, about 04:30).** The two calibrated instruments are folded in, and the coverage gap of §2 is closed for Thomas and the scrolls. MAP-TS-03 (`configs/MAP-TS-RESULTS.md` §4; seal 7b120048) enters as layer **TS3**: 7,806 pairs with observed, contingency expectation and Pearson residual, of which 1,329 are tested (obs ≥ 5 and z ≥ 3, a cut set after the result and stated as such). THO-03 (`configs/THO-01-RESULTS.md` §5; seal 09680064) enters as layer **THO3**: Thomas against 108 texts, run D, of which 7 are tested by the seal's own entry rule (excess ≥ 3, obs ≥ 3). `build_whole.py` gains the two layers; nothing else in it changed. The map now has 439 nodes and 11,485 cells. The author, 03:51: "it is more of a total nt + extended lit relations".

**v0.2 (6 December, about 00:30).** The author, 22:52: "lets map thomas and scroll relations." Two sealed runs, MAP-TS-01 and MAP-TS-02 (`configs/MAP-TS-RESULTS.md`), read Thomas (Coptic loans; the Greek papyri, nh-greek-witnesses) and the scrolls (through dss/bridge.py) against every Greek text. **Neither calibrates**, so §2's gap stands: Thomas and the scrolls are still in the map only through the programme's rows. The diagnoses and the routes are in §4.

**The author, 22:38:** "weve gotten sidetracked here - we were attempting to establish relations across the whole, so that dependencies could be examined from the total relation map". The ruling of 14:50 governs: relations only, with no direction field, and "the order to emerge as necessity among the relations without presuming a single hypothetical text".

## 1. What it is

The whole map is one table of every pair of texts. Each cell holds every layer that relates the pair, as counts with their expectation where the layer has a null. Nothing in it says which text came first. Built by `build_whole.py` (inputs read, never written). Output: `whole/nodes.json`, `whole/cells.jsonl`, `whole/coverage.json`.

**Nodes: 439** (v0.2: 145). NT 27, Thomas 1, Septuagint 51 (Daniel's Old Greek, Theodotion, Susanna and Bel folded into one), scrolls 322 (by manuscript; 28 at v0.2, the rest entering with TS3), Philo 31 treatises, Josephus 4 works, and three others (the Testaments, the Sibyllines, Plato's *Republic*).

**Layers.**

| Layer | What | Symmetric? | Cells |
|---|---|---|---|
| R1 | the programme's rows (Ledger R1, 1,135), each resolved to its text by its own locus where the label was a group ("Catholic letters" by "Jas 2:24", "LXX:4" by "4 Macc 18:24", Philo by treatise) | no: searched outward from Revelation, Matthew, Galatians, Thomas | 240 |
| RCV | received Septuagint–NT maps: WH 1881 and Swete 1900 (every NT book, one standard each); Swete 1906 and Charles 1920 (Revelation); Burton/Lightfoot (Galatians) | WH and Swete 1900 yes, over NT × Septuagint | 249 |
| OURS | our reading of Galatians and Revelation for Septuagint use, by confidence | no | 69 |
| CFG | CFG-02, configuration grain (rare-root boxes), every pair of 114 seated texts, observed and expected under its null | yes | 2,761 |
| PHR | PHR-02, phrase grain (ordered roots), every pair, observed and expected | yes | 583 |
| REL | REL-02, frame grain (who does what to whom; KEEP, EXCHANGE, TURN, INVERT), every pair of NT books, observed and expected | yes, within the NT | 351 |
| TS3 | MAP-TS-03, every scroll against every Greek text through the Greek–Hebrew bridge (top lexeme, Dice ≥ 0.20), contingency expectation, Pearson residual; calibrated on the ten pesharim (8 of 10, sealed threshold 7) | yes, scrolls × Greek | 7,806 (1,329 tested) |
| THO3 | THO-03, the Greek Thomas by rule (GTH-02) against every Greek unit, weight ln(N/df), speech frame removed; calibrated by rank (58 of 77 named Synoptic loci in the top 100, null 4.0%; on the repaired Philo seat 4.4%) | yes, Thomas × Greek | 107 (6 tested; 7 before the Philo repair) |

Unplaced: 19 received rows whose Septuagint locus has no verse in the seat, and 5 R1 labels with no text at all ("Philo passim" and the like). Listed in `coverage.json`.

## 2. Coverage: what no symmetric instrument has read

**At v0.3** only five nodes remain outside every symmetric instrument: the Testaments, the Sibyllines, the *Republic*, and two scrolls (4Q164, 4Q558) that the programme's rows name but MAP-TS-03 did not reach. Thomas and the other scrolls are now read against everything. The paragraph below is as written at v0.2.


**Thomas, all 28 scrolls, the Testaments, the Sibyllines and the *Republic*** are in the map only through the programme's rows. Every relation they have was found by looking from Revelation, Matthew, Galatians or John toward them. None was found by an instrument reading them against everything. So for Thomas and the scrolls the map cannot yet say what they relate to more than to anything else. That is the precondition of the statistical argument (DIRECTION-METHODS §3.2), and it is the gap to close first (§4).

The Septuagint, Philo and Josephus are read symmetrically by CFG and PHR, and the NT books by all three instruments and by WH.

## 3. What the folding already shows

3.1 **Where the programme looked and where the instruments find relations are different maps.**
- **Acts is the clearest case.** Acts–Matthew, Acts–Luke, Acts–Mark and Acts–John stand high on PHR and REL (Acts–Luke REL 375 over expectation; Acts–John 178), and the programme has no row for any of them.
- **The same holds for** 1 John–John (REL 176), 1 Corinthians–Acts, 1 Corinthians–John, 1 Peter–James and 2 Peter–Jude.
- These are relations the instruments see and the ledger has never read.

3.2 **Revelation's partners differ by grain.**
- **Configuration and phrase grains:** its partners are Septuagint and Josephus, as CFG-02 and PHR-02 reported. PHR: Daniel 20, Joshua 16, Numbers 16, Ezekiel 14; CFG: *Antiquities* 7.8, Exodus 5.
- **Frame grain:** within the NT its largest partner by excess is **John**, ahead of Matthew. John–Revelation stands at 514 observed against 173 expected (3.0×), mostly EXCHANGE (491 against 165) and TURN (16 against 6.9). Matthew–Revelation stands at 276 against 122, Acts–Revelation at 205 against 70. **Corrected (layer RELr, v0.3.1, 6 December):** with proper names barred from carrying rarity and each formula counted once (REL-02-RESULTS §4.2), John is still Revelation's largest frame partner by excess: 197 distinct relations against 112.3 (1.75×), ahead of Acts (134 against 58.8) and 1 Corinthians (63 against 30.2). **But the correction is not neutral** (the author, 11:00; REL-02-RESULTS §4.3). Of the raw 514, 190 carry the name Ἰωάνης, more than any other pair. Barring names from carrying rarity applies the received distinction between the seer and the Baptist as a cleaning rule, though neither text makes it. **RELn (v0.3.2):** John–Revelation 203 against 121.0 (1.68×), still Revelation's largest NT frame partner by excess, ahead of Acts (136 against 61.8). Its name relations, counted once per role-act, are three (John says, John sees, John is spoken to) against 6.7 expected. The within-book null keeps each book's names, so it cannot test that the two books carry one name; it only tests whether the name's roles line up beyond its frequency (REL-02-RESULTS §4.4). The name is a relation: John is sent from God, bears witness, sees and hears, and sees the descending from heaven in both books (JOHN-WORKING J2.0).
- **Galatians–Revelation, the programme's largest pair (296 rows), is invisible at every symmetric grain:** REL 2 against 3.2, nothing in PHR, nothing in CFG. Its relation lives where REV-01 and REL-02 put it: in single words in changed senses, carried collectively (REV-01 §3.5) or by reproduction (REL-02 §5.4), not in shared phrases, frames or configurations.

3.3 **Size-adjusted, the small letters lead every frame-grain table**: 2 Thessalonians 11× with Revelation, Titus 10× with John, 1 Thessalonians 7.6× with Matthew. A dozen relations against one or two expected. These are ratios on small numbers, and none is a finding until tested against a null of its own size.

3.4 **What the two new layers add (v0.3).**
- **Thomas's tested partners, frame removed:** John (77 against 63.9), Luke, Matthew, Mark, **Revelation (16 against 12.1, ratio 1.33, the highest)**, LXX Ezekiel, 1 John. In THO-02, with the speech frame in, Revelation stood at the null. Its relation to Thomas is in content, not in the frame of sayings. **But the entry rests partly on NT-derived roots:** without the 2% of words filled from the Sahidic NT (run N), Revelation stands at 15 against 12.1, just under the entry rule (THO-01-RESULTS l. 82). The NT backoff is the lexicon's known lean (GTH-02 check B2). The Revelation–Thomas cell is a place to read, not a tested relation.
- **The scrolls' NT partners at obs ≥ 5, z ≥ 3:** 80 pairs. Revelation's are the Songs of the Sabbath Sacrifice (11Q17, z 15.5; 4Q405, 9.5; on the repaired Philo seat 16.2 and 11.2), 4Q365, 4Q432 and 4Q525; Galatians' are 4Q521 (46.2) and 4Q225 (23.9); Romans' strongest is 4Q225 (32.8), which retells Gen 15:6. These are tested relations at text grain and places to read at verse grain.
- **Galatians–Revelation remains invisible at every symmetric grain,** and both stand in TS3 with separate scroll partners (Galatians with 4Q521 and 4Q225; Revelation with the Sabbath Songs). That is the same parting COMP-02 to COMP-06 measured on the Septuagint, now seen on the scrolls. It is reported, not tested: no seal named it.

**One caution on the Septuagint cells.** CFG and PHR were run on 5 December on the Swete seat before its repair (commit c5bee907: apparatus spliced into 2,293 verses). TS3 ran on the repaired seat. Until CFG-02 and PHR-02 are rerun on the repaired seat, their Septuagint cells carry that defect.

## 4. Next: closing the coverage gap

**After v0.3,** in order:
1. CFG-02 and PHR-02 rerun on the repaired Septuagint seat, under their own seals, and refolded.
2. A null of each cell's own size in every layer (4.4 below).
3. The Testaments and the Sibyllines into CFG and PHR (4.3).
4. The strongest TS3 and THO3 pairs read as places, verse by verse (MAP-TS-RESULTS §5).

What follows was written at v0.2; 4.1 and 4.2 are done by MAP-TS-03 and THO-03.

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
