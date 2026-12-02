# DESIGN-GALSRC — every extant source against Galatians, on one instrument, with an outside control (sealed before any count)

Sealed 2 December 2026, before any count. Working file PAUL-WORKING.md, P15. Script galsrc.py, bound to this hash.

The author, 01:24: "no no no - we need to check other sources first. unless rev covers the whole letter? still we need to check. and we need a map of operations performed across loci and relations". This is the step of #1812's procedure (P0.2) that admits the other extant sources in turn, done before the generation of Galatians and before any coding.

## The instrument (as #1812 built it, applied unchanged)

- **Greek families.** The family of a Greek word is its first five letters after a preverb is taken off (dss/thorough.py, gkey), with the stop words of dss/bridge.py (GSTOP) dropped and words under three letters dropped.
- **Units and windows.** Galatians: windows of three verses centred on each verse (149 windows), Nestle 1904 as seated.
- **Source corpora**, each cut into windows of three consecutive units:
  - Revelation, verses;
  - the Septuagint (Swete as seated), verses, read before Swete's apparatus where the line separates it by a double space;
  - the catholic letters (James, 1–2 Peter, 1–3 John, Jude), verses;
  - Philo (Cohn–Wendland as seated), sections;
  - Josephus (Niese as seated), sections.
- **The scrolls.** The non-biblical scrolls, Hebrew and Aramaic, through the bridge (dss/bridge.json), in four-line windows, by thorough.py's calibrated measure unchanged.
- **OCR corpora.** The Testaments of the Twelve Patriarchs and the Sibylline Oracles, as seated in OCR, are cut into windows of 55 Greek words (only Greek-letter words, so the English and the apparatus fall away as far as they can). They are noisy, and are reported apart.
- **Score of a Galatians window against a source window.** Over the distinct families they share, the sum of log(N/df) + log(NV/(1+NTDF)): N the source's windows and df the source windows holding the family; NV the New Testament verses and NTDF those holding the family. At least three shared families, or the score is 0. For the scrolls, the bridge links count as thorough.py counts them.
- **The best place** of a Galatians window in a source is the source window with the highest score.

## The control and the reach

The control is Epictetus's Discourses (Schenkl, as seated), in windows of 55 words, as in #1812: Koine Greek outside the Jewish world, which no one proposes as a source of Paul. For each source, the control windows are scored against it exactly as Galatians is. A Galatians window is **reached** by a source when its best score there exceeds the 95th percentile of the control's best scores against that same source. This makes the bar fair to a large corpus, since the control meets the same corpus.

## Predictions

G1 (calibration). Galatians names or cites the Septuagint at nine places: 3:6 (Gen 15:6), 3:8 (Gen 12:3), 3:10 (Deut 27:26), 3:11 (Hab 2:4), 3:12 (Lev 18:5), 3:13 (Deut 21:23), 4:27 (Isa 54:1), 4:30 (Gen 21:10), 5:14 (Lev 19:18). At at least seven of the nine, the instrument's best Septuagint place lies in the cited book, within two verses of the cited verse.
G2. Revelation reaches at least 30 of the 149 windows.
G3. The Septuagint reaches more windows than Revelation.
G4. The extant sources together (Revelation, the Septuagint, the catholic letters, Philo, Josephus, the scrolls; the OCR corpora apart) reach at least 75% of the windows.
G5. Revelation alone reaches at least ten windows that no other source reaches.
G6 (described). For every Galatians verse, the best place and score in each source and whether it is reached. This is the source matrix from which the operations map (P15) is built. Reaches by source; unique reaches; the windows no source reaches (the residue).

## Rulings carried from #1812 (sources/SCHEME.md §4)

Philo is coded only where it comes through a place Revelation holds (ruling 2026-11-27): it is surveyed here like the rest, and its reach is reported both alone and jointly with Revelation. Josephus is read as a source, never as a control (ruling 2026-11-27).

The instrument counts shared words; it does not see configurations. A window it does not reach may still be reached by reading (P11). A window it reaches is a candidate relation, to be read in the seat before it is coded. Nothing here bears on direction. Counts are reported as they fall.
