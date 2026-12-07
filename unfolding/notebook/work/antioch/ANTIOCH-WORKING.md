# How to Write the Gospel of Antioch from Thomas — working file

v0.1, 7 December 2026. Working file; not a draft of the paper. Byline not ruled.

## A0. The question and the maker's account

**Opened** 2026-12-07 05:51: "we should probably write How to Write the Gospel of Antioch from Thomas."

**What makes this paper different from Matthew (#1812) and John (EA-REVFIRST-JOHN-01, #1833).** The direction, the maker and the source are known independently of any instrument. The Gospel of Antioch (#71, research edition #1185) is a 114-logion sayings gospel made through the Gospel of Thomas, 114 to 114, by the present author under the name Jack Feist. The construction grammar of the series can therefore be run where the answer is known, and the paper can show where the grammar recovers the transform and where it does not. The Unwarranted Arrow (#1834, §12) already uses the pair as its calibration object. This paper is the construction that §12 does not attempt.

**The maker's account, verbatim** (2026-12-07 06:19), given before any construction was run:

> its hard to say how i made it. i worked directly from the text, logion by logion, sometimes bringing in earlier material - the one who was within me, failed gospel attempts, this is the machine, i am the ghost, etc... but only when the transform fully governed by the constraint. read hadith with teeth. the same words again. completely new.

The account was given before the construction, so the construction is not blind to it. It is blind to nothing per logion: the account states a procedure and a rule of admission, not which logion answers which.

**The account read as claims the construction can test:**

1. **Logion by logion, directly from the text.** Each Antioch n is made from Thomas n. Test: for each n, does the strongest transform relation of Antioch n run to Thomas n, or elsewhere?
2. **Earlier material admitted only under the constraint.** Material from earlier work enters only where the transform of Thomas n still governs it. Test: for every logion carrying earlier material, is the relation to Thomas n intact?
3. **"The same words again. completely new."** This is the work's own statement of method. Antioch 16: "I have come to rehearse each word of scripture, exactly as they are: repetition, sameness, newness ... wherever ears have heard the words, they will hear the same words again." The account's last sentence is inside the gospel, at the logion where Thomas announces division.
4. **"read hadith with teeth."** Entered as said. *Hadith* names a sayings tradition carried by its chain of transmitters. In Antioch, teeth occur once: 78, the businessmen's "degrees caged in their teeth", against Thomas 78's reed and fine clothes. What the phrase directs is the maker's to gloss; the construction does not assume it.

## A1. What the archive already holds

- **The texts.** Thomas, Mattison's public-domain English (gospels.net/thomas), and Antioch's 114 logia as the author supplied them on 23 April 2026, both in `methods-notebook/chatgpt-originals/RECOGNITION-ARROW-02-v0.2/ADMIN-CORPUS.json`. The Coptic and the Greek fragments are in the Thomas work (`work/thomas/`; the Greek Thomas by rule, THO-03). The edition's bibliography names Lambdin's translation (Robinson 1990), which is not public. This paper works from Mattison and the Coptic and does not assume which English the maker had open.
- **The edition's concordance** (#71, Appendix A). Each logion is given a Thomas parallel, a relation and a "key departure". The table and its own summary disagree. The table, as parsed for #1834, gives Reworked 65, Direct 29, Original 7, Expanded 7, Inverted 5, with row 114 unparsed. The summary gives 14 direct, 37 reworked, 7 inverted, 4 expanded and 52 original, "approximately 62" with parallels. The construction tests the table.
- **The blind trial** (`ledger/arrow/antioch/RA02-ANTIOCH-RESULTS.md`). Twelve model readers matched logia in both directions: top-1 recovery 0.670 Antioch→Thomas and 0.645 Thomas→Antioch. Eighteen positions were found by no reader as first choice: 2, 27, 32, 33, 41, 55, 57, 70, 75, 76, 86, 87, 89, 97, 106, 109, 111, 112.
- **#1834 §13, a poetics of the departure.** Worked pairs at 4, 7, 9–10, 15 and 57. Every one of them is a logion the concordance's table calls Original (its seven: 4, 7, 9, 10, 15, 57, 66). §13 shows a relation to Thomas at each, so "Original" is where the apparatus and the construction part.

## A2. The paper's shape (proposed)

On #1812's model, and as in The Johannine Aperture:

1. **The field and the challenge.** The series asks how a book could be written from a source. Here the answer is known, which turns the question around: does the method find what is known to be there?
2. **The grammar, run on 114.** Every logion gets a row: the Thomas address, the operators in the order the moves are made (KEEP, EXCHANGE, INVERT, TURN and the rest, as in the John paper), and the class.
3. **The admitted material.** Every logion that carries earlier work, with the test of claim 2.
4. **The unfound eighteen.** Where readers saw nothing and the maker made something. This is the paper's centre: the measure of what recognition misses in a transform known to be there.
5. **What it calibrates.** What the grammar recovers here sets its standing for Matthew and John: its hit rate on a known transform, and the kinds of move it misses.
6. **The reading.** The gospel read as a gospel, through the transforms.

## A3. A worked transform: Thomas 16 → Antioch 16

**Thomas 16** (Mattison): "Maybe people think that I've come to cast peace on the world, and they don't know that I've come to cast divisions on the earth: fire, sword, and war. Where there are five in a house, there'll be three against two and two against three, father against [son] and son against father. They'll stand up and be one." (Mattison as transcribed; "[son]" restores a word the transcription dropped.)

**Antioch 16:** "People say that I have come to bowdlerize scripture, and set myself up as a prophet. They do not know that I have come to rehearse each word of scripture, exactly as they are: repetition, sameness, newness. Where there are ten in an assembly, one will be mine. One will come from two, and one will come from ten, and wherever ears have heard the words, they will hear the same words again. If you have ears, hear."

| # | Thomas 16 | Antioch 16 | Move |
|---|---|---|---|
| 1 | "people think that I've come to" | "People say that I have come to" | KEEP, the frame of the mistaken opinion |
| 2 | "cast peace" | "bowdlerize scripture, and set myself up as a prophet" | EXCHANGE: the mistaken object moves from the world to the text |
| 3 | "they don't know that I've come to" | "They do not know that I have come to" | KEEP, the correction frame |
| 4 | "cast divisions: fire, sword, and war" | "rehearse each word of scripture, exactly as they are: repetition, sameness, newness" | EXCHANGE the field (world → scripture), keeping the three-member list; INVERT division to exact repetition |
| 5 | "five in a house" | "ten in an assembly" | EXCHANGE (house → assembly), the number doubled |
| 6 | "three against two and two against three" | "one will be mine" | INVERT: partition becomes election |
| 7 | "father against [son] and son against father" | "One will come from two, and one will come from ten" | TURN: the reciprocal pair becomes a generation of one out of many |
| 8 | "They'll stand up and be one." | "they will hear the same words again" | KEEP Thomas's close (the many become one), realized as hearing |
| 9 | — | "If you have ears, hear." | Antioch's formula, carried from Thomas's own ear-sayings (8, 21, 24 and others) |

**What the transform does.** Every structural joint of Thomas 16 is kept: the mistaken opinion, the correction, the triad, the number in a group, the reciprocal pair, the becoming one. Every content slot is exchanged, and the exchanges are governed. The world becomes scripture. Division becomes repetition. Strife within the house becomes election within the assembly. Thomas's ending already contains the inversion Antioch makes: a saying about division closes in unity, and Antioch moves that close to the centre. The logion states the method it performs: Thomas's words are rehearsed "exactly as they are", in the joints, and the content is new. That is the maker's "the same words again. completely new."

**The concordance's row:** "Reworked: Fire on the world → rehearsing scripture; 'one will come from two'". That is right as far as it goes. The construction finds nine moves, six of which keep Thomas's frame exactly.

## A4. Admitted material: Thomas 66 → Antioch 66

**Thomas 66:** "Show me the stone the builders rejected; that's the cornerstone."
**Antioch 66:** "This is the machine. I am a ghost."

The maker names "this is the machine" and "i am the ghost" as earlier material. The construction checks claim 2: is the transform of Thomas 66 intact? Thomas's saying is a deixis ("Show me", "that's") over a pair: the rejected thing and the thing it becomes in the structure. Antioch keeps the deixis ("This is") and the pair, and exchanges the terms. The building becomes the machine. The rejected stone becomes the ghost in it: the part the structure cannot account for and stands on. The admitted line is governed by the constraint. Thomas's two-clause demonstrative is kept, and the rejected-but-structural relation passes to the earlier line's machine and ghost. This is claim 2 holding at one logion. The concordance's table classes 66 Original, with no Thomas parallel: the admitted material hid the transform from the apparatus. Every logion carrying earlier material gets the same test.

## A5. Next

1. Run the 114 rows: address, operators, class. The concordance is held aside during the run and compared after.
2. List the earlier material per logion. Sources to read: Antioch: A Volume of Poems (#331, which carries 16 and 66 in the volume's text), The Secret Book of Walt (#683, "the one who was within me"), and the failed gospel attempts the maker names. Ask the maker which these are only if the archive does not show them.
3. Read the eighteen unfound positions first, as the paper's centre.

## Versions

- v0.1, 2026-12-07: opened. The maker's account recorded verbatim and read as four claims. The archive's holdings listed. Shape proposed. Worked transforms at 16 and 66.
