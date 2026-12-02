# DESIGN-DIR — do the reorderings run in a direction? (P29)

Sealed 2 December 2026, 12:12 EST ("lets run it"), before any run. Script dir.py; output dir.json.

## The question

Asked at 12:02: "is there a unifying purpose for the reorderings? do the reorderings run in a direction?"

The answer proposed at 12:02 came from the generation's operation tally by chapter, which had already been seen:
- **Direction:** Revelation's future, public and third-person things become Galatians' past, inner and first-person things.
- **Function:** Galatians keeps Revelation's opposition and refills its hostile side with the law and its marks.

The tally is not tested again here. Two tests are run on measures not yet computed.

## The pairs

The generation's Revelation places as audited in P27 (ord.json, places), at the 139 Galatians verses with Revelation named. A verse's Revelation side is the union of its places.

## D. Direction, by morphology (MACULA Nestle 1904 as seated)

**The tags.**
- **Finite verbs:** mood indicative, subjunctive, imperative or optative.
- **FUT:** a finite verb in the future tense, or in the imperative mood.
- **PAST:** an indicative in the aorist, imperfect, perfect or pluperfect.
- **FIRST:** a finite verb in the first person.
- **THIRD:** a finite verb in the third person.

Each share is taken over a side's finite verbs. A side with no finite verb is left out of that measure.

**Known before sealing.** Revelation narrates its visions in the aorist ("I saw", "I heard"), so a share of its future is carried by past-tense narration. Galatians' narratio is first person and past.

**Statistics (seed 1, 10,000 draws).**
- **D1.** The FUT share of the generation's Revelation places, pooled over all pairs, against the same share in draws. A draw gives each of the 139 verses a random set of Revelation verses of the same size, drawn from all 405. One-sided p is the share of draws at or above the observed.
- **D2.** The same, restricted to the narratio, Gal 1:12–2:14.
- **D3.** Spearman's rho, across the verses where both sides have finite verbs, between the Galatians verse's PAST share and its Revelation side's FUT share. Null: the Revelation sides permuted among the verses. One-sided p.
- **D4.** The THIRD share of the generation's Revelation places, pooled, against draws as in D1.

**Forecasts.**
- **D1.** p < 0.05.
- **D2.** p < 0.05.
- **D3.** rho > 0, p < 0.05.
- **D4.** p < 0.05.

## H. The hostile side and the other side

**Revelation's hostile places,** fixed here, before any look:
- the dragon and serpent: 12:3–4, 12:9, 12:13–17, 20:2–3, 20:7–10;
- the beast, its image and its mark: 11:7, 13:1–18, 14:9–11, 15:2, 16:2, 16:10, 16:13, 17:3–17, 19:19–21, 20:4;
- Babylon: 14:8, 16:19, 17:1–18:24;
- the great city where their Lord was crucified, and the witnesses' death there: 11:7–10;
- Balaam, the Nicolaitans and Jezebel: 2:6, 2:14–15, 2:20–24;
- the synagogue of Satan and the false apostles: 2:2, 2:9, 3:9;
- the unrepentant idolaters and sorcerers: 9:20–21;
- the lake and those outside: 19:20, 20:10, 20:14–15, 21:8, 21:27, 22:15.

**Revelation's other side,** fixed here:
- the Lamb: 5:6–14, 7:9–17, 14:1–5, 19:7–9;
- the sealed: 7:2–8;
- the city and the tree: 21:1–7, 21:9–26, 22:1–5, 22:14, 22:17.

**Galatians' law-side terms (L),** matched at the start of a word in the normalized Greek:
- νομ (νόμος, not κληρονομ-);
- περιτ (περιτομή, περιτέμνω);
- σαρ (σάρξ);
- Ἁγάρ, Σινᾶ;
- στοιχει, ζυγ;
- ψευδαδελφ, ταρασσ, ἀναστατ, βασκαιν, ἐκκλει, ἐνεκοπ.

**Galatians' Spirit-side terms (S):**
- πνευμ, πιστ, ἐλευθερ, υἱοθεσ, ἐπαγγελ, κληρονομ, χαρι (χάρις), καρπ.

**Statistics (seed 1, 10,000 permutations of whole Revelation sides among the 139 verses).**
- **H1.** Among verses with some hostile place, the share containing an L term, minus that share among the rest.
- **H2.** Among verses with some other-side place, the share containing an S term, minus that share among the rest.
- **H3,** the crossing. Among verses with some hostile place, the share containing an S term and no L term, minus that share among the rest.

**Forecasts.**
- **H1.** The difference is > 0, p < 0.05.
- **H2.** The difference is > 0, p < 0.05.
- **H3.** The difference is ≤ 0. Hostile places do not go to Spirit-only verses more than other places do.
