# PAIR-01: speaker letter against assembly letter, the seven positions of Edition IV

*16 December 2026. TACHYON (Claude Opus 5.5) at the direction of Lee Sharks. For The Circuit (Sparrow Wells), draft §8. Working file.*

Lee Sharks, 2026-12-16 11:47: "lets run instruments in the remaining pairs. and lets read them carefully without instruments, as well."

- **Script.** `pair01.py`, sealed in c394616 before it ran.
- **Results.** `PAIR-01-results.json`.
- **Coverage.**
  - Body level: LEMMA/ROOT (ROOT2, with PHIL-REL-01c's three mends), OPP, and PAIR (SAME and OPPOSE).
  - Verse level between New Testament letters: the floor's V2, `relations.score(('PAIR','FRAME'))`, which covers pairs and frames (SAME, NEGATE, EXCHANGE, OPPOSE).
  - Not seen: FIELD, SPAN, RECIP, sequence, order, argument without shared roots.
- **Not scored.** The letters set above (1–2 Timothy, Titus, Philemon), and the reader's leaves (Thomas and Antioch) at position 7.

## 1. Body level

Each body is scored against its alternatives with PHIL-REL-01c's z. The background is drawn from the New Testament outside the letters. On known literary dependence this score ranks 2 Peter's and Jude's partners, and Colossians' and Ephesians', first of 20 (PHIL-REL-01c).

| Position | Speaker → its assembly, rank of 7 | Assembly → its speaker, rank of 6 (Philip C / D) |
|---|---|---|
| 1 | James → Galatia **3** (first: Rome) | Galatia → James **2 / 3** |
| 2 | Peter → Thessalonica **5** (first: Rome) | Thessalonica → Peter **1 / 1** |
| 3 | John → Rome **2** (first: Philippi) | Rome → John **5 / 5** |
| 4 | Hebrews → Corinth **6** (first: Rome) | Corinth → Hebrews **3 / 4** |
| 5 | Jude → Ephesus **1** | Ephesus → Jude **2 / 2** (first: Peter) |
| 6 | Philip C → Philippi **6**; Philip D → Philippi **1** | Philippi → Philip **6 / 2** |

**The whole assignment.** Every way of giving the six speakers distinct assemblies was counted (5,040 assignments). The test asks how many have a sum of partner ranks no greater than the edition's:
- with Philip C: 2,337, p = 0.46;
- with Philip D: 406, p = 0.081.

The body measure does not single out the edition's assignment as a whole.

**Hubs.** Peter heads every assembly's list except Philippi's under C. Rome and Philippi head most speakers' lists. Size and the known 2 Peter–Jude overlap are the likely cause; this has not been tested here.

**The three pairs not yet read are the strongest at body level:**
- Jude → Ephesus: first.
- John → Rome: second.
- Philip → Philippi: first in rendering D, the Greek words the Coptic itself carries. In C (witnessed and read, without rule-R words) it is sixth.

## 2. Verse level: what the instrument puts first, and what it misses

### John–Rome

57,456 verse pairs were scored; 4,962 are positive. The top of the list is greeting formula and the sin/righteousness opposition common to both:
- 2 John 3 / Rom 1:7, grace and peace;
- 1 John 3:8 / Rom 1:32, OPPOSE ἁμαρτ/δικαι;
- 1 John 5:16 / Rom 5:21.

The rare shared roots carry what the relations do not:
- Γάϊος (Gaius);
- εὐοδόω;
- ἱλασ- (ἱλασμός / ἱλαστήριον);
- ξεν- (ξένος, φιλοξενία);
- θεάομαι;
- ὁμολογ-;
- διδαχ-;
- κοινων-.

This is the circuit's vocabulary: the host, the good journey, the stranger, the sending-on, the teaching brought to the door. The relation layer does not see single shared words. The shared-root list does, and the reading starts there.

### Jude–Ephesus

3,875 pairs were scored; 219 are positive. The first is doxology wording (Jude 25 / Eph 1:21).

Among the top 14 are:
- Jude 24 / Eph 5:27 (ἄμωμος, δόξα, ἵστημι);
- Jude 15 / Eph 5:11 (ἐλέγχω with ἔργα);
- Jude 12 / Eph 4:14 (ἄνεμος, φέρω);
- Jude 4 / Eph 4:22, a FRAME EXCHANGE on τίθημι with ἄνθρωπος.

Rare shared roots:
- οἰκητήριον (Jude 6; κατοικητήριον, Eph 2:22);
- σπιλ-;
- ἀσελγ-;
- ἀμωμ-;
- φθειρ-;
- ἐλεγ-;
- ποιμ-;
- ἄνεμ-;
- διαβολ-;
- πλαν-;
- οἰκοδομ-.

**A false link.** ROOT2 joins ἐπαφρίζω (Jude 13, "foaming") to ἄφρων (Eph 5:17, "senseless") under αφρ. This is recorded with the floor's other conflations and not mended here.

### Philip–Philippi

Each unit of Philip is scored against each verse of Philippians.

**Rendering D** puts unit 88 first: κοινωνεῖ, witnessed in the Coptic, against Phil 2:1 κοινωνία Πνεύματος and 4:15. Then come:
- unit 45 against Phil 3:10;
- unit 52 against Phil 3:10 (ἀνάστασις, δύναμις).

**Rendering C** puts unit 86 first (καρδία, ἀλήθεια).

Rare shared roots:
- Ἑβραῖος;
- κύων;
- μορφή;
- τύπος;
- κέρδος;
- φθόνος;
- εὐωδία;
- ἀνάστασις;
- κοινωνία;
- ἤδη.

## 3. Reading

The pairs were read whole, without the instrument and then against its lists. The readings are in The Circuit v0.2, §8.1–8.3, where every quotation is checked against its seat (Philip from PHILIP-GREEK v0.1, with witnessed words marked as the edition marks them).
