# SEAL-COMP-06 — what each text makes of a shared episode

Sealed before any verse was coded, 5 December 2026, 22:17. Instruments: the coding sheet and codebook in `map/coding/`, comp06.py. Not committed.

## 1. The ruling and the question

The author, 18:34: "each taking a part the other left". 22:17: "let's test it" (the partition sought in what each text makes of a shared episode, COMP-05-RESULTS §3).

COMP-05 found that Revelation and Galatians enter the same Masoretic episodes more than chance, and within them take verses at chance overlap. COMP-02 observed, in three fields, image against proposition: Revelation takes the image, Galatians the proposition. That observation prompted this test and is not counted in it.

## 2. The coding

2.1 **Verses.** Every seat verse of the 27 Masoretic episodes both texts enter on COMP-05's decisive or widest attachment: 600 verses. Sheet `map/coding/verses-to-code.tsv` (id and Greek text only, no reference, shuffled with seed 20261205), sha256 in §6. Key, held back from the coders: `verse-key.json`.

2.2 **Coders.** Two, independently, each blind to which verses any NT text takes. They are not told that any NT text is involved; they see no references.

2.3 **Codebook.** One primary code per verse, for what the verse chiefly is:
- **IMAGE**: it presents something that can be pictured, an object, creature, body, place, light, garment, structure or scene, described for what it looks like or is.
- **PROPOSITION**: it states something general and lasting: a law, statute, principle, promise, blessing or curse formula, maxim, or a statement of what God or a people is or must do.
- **EVENT**: it narrates what particular persons did or what happened at a particular time.
- **ADDRESS**: a speech act to an addressee (command, summons, oracle, lament, praise, prayer) that is not chiefly one of the three above.
Coders give one code and a few words of reason.

## 3. The test

3.1 **Units:** each (text, taken verse) within the shared episodes of the attachment. Taken verses come from COMP-05's attachments, with no change.

3.2 **Statistic S.** Revelation's share of IMAGE among its taken verses minus Galatians' share, plus Galatians' share of PROPOSITION minus Revelation's share.

3.3 **Null.** Within each episode, the verses taken by either text are pooled. They are reassigned to the two texts at random, each text keeping its count within the episode; a verse both take stays with both. 10,000 permutations, seed 20261205. One-sided p = P(null S ≥ observed).

3.4 **Run** separately on each coder's codes.

## 4. Predictions (decisive attachment)

C1 (role partition). S > 0 with one-sided p ≤ 0.05, on both coders' codes.

C2 (specificity). Within the same episodes, S for Revelation against Galatians exceeds S for Revelation against OTHERS (WH rows of every other NT book). Same statistic; Galatians' side is replaced by OTHERS.

C3 (genre is not enough). Revelation's IMAGE share among its taken verses exceeds the IMAGE share of all 600 verses, and Galatians' PROPOSITION share exceeds the PROPOSITION share of all 600. Reported with exact binomial p against the base rate.

## 5. Reported without prediction

Agreement between coders (raw and Cohen's κ). The full four-code tables for each text. The widest attachment. Each shared episode's taken verses with both codes.

## 6. Hashes of the instruments, fixed before coding

verses-to-code.tsv and verse-key.json: see the line under this section, written by the sealing command.
    79def2f7d9a5121abe01e39ae4ad5b86cfe60616fd540f9ea2a9ac9a1fb58a2e  verses-to-code.tsv
    bdf91c3716e5c9648db4347125e78307dc4ba1cc3e7bc3dcb922803caf55212d  verse-key.json
