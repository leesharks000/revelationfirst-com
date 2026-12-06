# SEAL-MAP-TS-01: Thomas and the scrolls against every text

Sealed before any count was taken, 5 December 2026, about 23:40. Instrument: mapts01.py. Not committed.

## 1. The ruling

The author, 22:38: "we were attempting to establish relations across the whole, so that dependencies could be examined from the total relation map". 22:52: "lets map thomas and scroll relations." And: "isnt there a partial greek thomas somewhere?" (There is: nh-greek-witnesses, EA-CORPORA-02/05.)

Thomas and the scrolls are the texts no symmetric instrument has read (WHOLE-MAP §2). This run reads each against every seated Greek text: the 27 NT books, the Septuagint (Swete), Philo and Josephus. It has no direction field.

## 2. The scrolls (part S)

2.1 **Space.** The scrolls' own lexemes (ETCBC dss 1.9, Abegg–Bowley–Cook; `dss/dss_words.pkl`, consonants as `hcons`). A Greek unit reaches the scroll lexemes that `dss/bridge.py` (bridge.json, unchanged) gives for its words' stems.

2.2 **Units.**
- **Scroll side:** windows of four consecutive lines of one fragment, built from non-biblical words, as dss/search.py does.
- **Greek side:** one verse (NT: Nestle 1904 text; Septuagint: Swete) or one section (Philo, Josephus).

2.3 **Rare lexeme.** A lexeme in at most 1.5% of scroll windows, of at least two letters (search.py's rule).

2.4 **Link.** A Greek unit and a scroll window share at least **3** distinct rare lexemes. For a pair (Greek text X, scroll Y), **obs = the number of X's units linked to at least one window of Y.** Counting units, not window pairs, keeps overlapping windows from multiplying a single match.

2.5 **Null.** Each scroll keeps its own vocabulary, and only its passages are broken. Every window of scroll Y is rebuilt from four lines drawn at random from Y's own lines. The Greek side is fixed. 5 realizations, seed 20261205. exp = mean obs. The null keeps what a scroll says and breaks where it says it together. A one-word or vocabulary-level likeness is expected under it, so what stands above it is local co-occurrence: a passage of the scroll meeting a passage of the Greek.

2.6 **Calibration run (biblical scrolls).** The same instrument, with windows built from biblical words, for each biblical scroll whose words are at least 80% one Masoretic book and which has at least 20 windows. The bridge was learned partly from these scrolls (step 2 of bridge.py), so the calibration tests the instrument's placement at passage level, not the bridge's vocabulary.

## 3. Thomas (part T)

3.1 **Space.** Greek roots, as tagged by `cfg_multi.tag` (MACULA roots for the NT; lem.py for the rest; unseen forms keyed `~` + six letters). The Greek side is exactly CFG-02's units (`cfg_multi.books`).

3.2 **Thomas units.**
- **T-C, Coptic** (Coptic SCRIPTORIUM, NHC II,2, TEI): one unit per saying (`div1` 0–114, plus the subtitle). A unit holds the lemmas of words tagged `xml:lang="Greek"`, transliterated letter for letter from Coptic to Greek: ϩ is dropped as the rough breathing, and the six Coptic-only letters do not occur in Greek loans. They are then tagged by `tag`. This reads only the Greek words of a Coptic text.
- **T-G, Greek papyri** (nh-greek-witnesses, P.Oxy. 654, 1, 655): windows of three consecutive lines of one papyrus. **Decisive: the letters on the papyrus only.** Text in [ ] (supplied by editors) is removed. ( ) expansions are kept, { } surplus is removed, and words broken at a bracket or line end are joined across the window where the papyrus has them.
- **Beside it, reported:** the edited text with supplied letters kept. Editors restored the papyri partly from the Coptic and from Synoptic parallels, so this run is not evidence.

3.3 **Rare root.** In 2 to 200 of CFG-02's units. The limit is wider than CFG-02's 80 because Greek loans in Coptic are mostly ordinary words.

3.4 **Link.** A Thomas unit and a Greek unit share at least **2** distinct rare roots. For a pair (Thomas, X), **obs = the number of Thomas units linked to at least one unit of X.** The number of X's units linked is reported beside it.

3.5 **Null.** Thomas keeps its vocabulary and loses its sayings. The rare roots of all Thomas units (T-C and T-G separately) are pooled and redealt at random to units of the same sizes. 200 realizations, seed 20261205.

## 4. Predictions (calibration on known relations; no direction)

S1. **Placement.** In the calibration run (2.6), for at least 70% of the qualifying biblical scrolls, the Septuagint book with the largest excess is the scroll's own book. Daniel's Greek forms count as one book, and so do Psalms with Odes.

S2. **The Temple Scroll (11Q19).** At least two of Exodus, Leviticus, Numbers and Deuteronomy are among its three largest Greek partners by excess.

S3. **The Habakkuk pesher (1QpHab).** Habakkuk is its largest Septuagint partner by excess.

T1. **The papyri find their sayings.** Among the links from the preserved Greek windows (T-G) to Coptic sayings (T-C), taken in the same root space, at least half fall within the papyrus's own scope, and that share stands above its null (p ≤ 0.05; null as 3.5, applied to T-C). Scope, from the seat's record: P.Oxy. 654, sayings 0–7; P.Oxy. 1, 26–33 and 77; P.Oxy. 655, 24 and 36–39.

T2. **The Synoptics.** For T-C, Matthew and Luke are both among the three NT books with the largest excess.

## 5. Reported without prediction

5.1 Every pair, with obs, exp and excess, in both parts. These enter the whole map as layers SCR and THO.
5.2 For each NT book, its largest scroll partners; for each scroll with at least 20 windows, its largest Greek partners.
5.3 Thomas's partners in rank, T-C and T-G, with the edited-text run beside T-G.
5.4 The programme's existing scroll and Thomas relations (R1): which of their text pairs stand above expectation here.

## 6. What it can and cannot say

Relation, not direction: a scroll or Thomas linked to a Greek text says they share local configurations of rare vocabulary beyond what their own vocabularies give, not which came first. Part S reads Greek through a learned bridge, which is noisy (a Greek stem reaches up to four lexemes). Part T reads Coptic Thomas through its loanwords alone, a few per saying. A cell with no excess means the instrument did not see a relation, not that none exists.
