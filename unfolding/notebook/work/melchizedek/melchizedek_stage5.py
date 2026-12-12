"""Stage 5 (custody 5.19hc): the read-through. The letter is assembled from the pieces of MELCHIZEDEK-GREEK, never retyped:
the runs (§3, with §4's decisions), the joined stretches (§5), the long joins (§6) and the Laodicean closing (§7.5), cut at
fixed words so that each seat line is printed once. A cut that does not find its words exactly once stops the build.
Lee Sharks, 2026-12-12 11:50: "laodicea, but lightly. and stage 5"."""
import re
from melchizedek_runs import RUNS
from melchizedek_stage2 import REGIONS
from melchizedek_stage3 import LONG
from melchizedek_stage4 import FRAME

SRC = {r['n']: r for r in RUNS}
SRC.update({g['key']: g for g in REGIONS}); SRC.update({g['key']: g for g in LONG})
_q = re.findall(r"^> (⟦Σὺ οὖν, ἀδελφέ, ζήλευε.*?⟧)$|^> (⟦You then, brother, be zealous.*?⟧)$", FRAME, re.M)
SRC['CLOSE'] = {'g': [a for a, b in _q if a][0], 'e': [b for a, b in _q if b][0]}

def cut(s, a, b, binc):
    if a is not None:
        assert s.count(a) == 1, ('start', a, s.count(a)); s = s[s.index(a):]
    if b is not None:
        assert s.count(b) == 1, ('end', b, s.count(b)); i = s.index(b); s = s[:i + (len(b) if binc else 0)]
    return s.strip()

# (source, greek start, greek end, english start, english end, end inclusive, text before the piece (Greek, English))
SEQ = [
 ('A', None, 'ἀναστήσεται ἐκ νεκρῶν', None, 'he will rise from the dead', True, ('', '')),
 ('L1', ', ⟦καὶ τὸ ὄνομα', None, ', ⟦and his name', None, False, ('', '')),
 ('L2', 'ἐλάλησαν δὲ', None, 'many words were spoken', None, False, (' ', ' And ')),
 (6, '[καὶ π]άλιν', '[καὶ] οὐκ [ἀναβαίνουσιν]', '[And] again', '[and] they do not [rise up]', False, (' ', ' ')),
 ('L3', 'καὶ οὐκ ἀναβαίνουσιν', None, 'and they do not reach up', None, False, (' ', ' ')),
 (7, '[οἱ] λαμβάνοντες', '**ἀλλὰ** λάβε', '[those who] receive baptism', 'but receive the baptism', False, (' ', ' ')),
 ('L4', 'ἀλλὰ λάβε', 'τοῦ π⟦ατρός⟧{169}·', 'but receive the baptism', 'of the ⟦Father⟧.', True, (' ', ' ')),
 ('B', 'προσεύχεσθε ὑπὲρ', 'ἄξιοι γάρ εἰσιν', 'pray for the offspring', 'for they are worthy', False, ('\n\n⟦διὸ⟧ ', '\n\n⟦Therefore⟧ ')),
 ('L5', 'ἄξιοι γάρ', 'ἐκ τῶν ζώντων', 'for they are worthy', 'came down from the living', True, (' ', ' ')),
 (10, 'μενοῦσιν', 'σύ, Μελχισέδ[εκ', 'they will remain', 'you, Melchizedek, [the priest]', False, (' … ', ' … ')),
 ('L6', 'σύ, Μελχισέδεκ', 'οὗτοι οἱ δύο οἱ ἐκλελεγμένοι', 'you, Melchizedek, the priest', 'These two who have been chosen', False, (' ', ' ')),
 (11, None, None, None, None, False, ('\n\n', '\n\n')),
 (12, None, 'ἅγιος εἶ ×3, ὁ **ἀρχ[ιστρ]α', None, 'Holy ×3, the commander-in-chief, [Eleleth]', False, ('\n\n', '”\n\n')),
 ('C', None, '… καὶ … καὶ … ἔδωκεν αὐτούς', None, '… and … and … he gave them', False, ('\n', '\n')),
 ('L7', 'καὶ ⟦τινὰς', None, 'and ⟦some he cast', None, False, (' ', ' ')),
 ('L8', '⟦καὶ ἤκουσα', None, '⟦And I heard', None, False, (' ', ' ')),
 ('L9', '⟦καὶ ὅτε ἐτέλεσα', 'ἀπὸ ὥρας τρίτης', '⟦And when I had finished', 'from the third hour', False, ('»\n\n', '”\n\n')),
 (15, 'ἀπὸ ὥρας τρ[ίτης', 'καὶ [μετὰ ταῦτα ἀνέσ]την', 'from the [third] hour', 'and [after these things I ro]se', False, (' ', ' ')),
 ('L10', 'καὶ μετὰ ταῦτα ἀνέστην', 'ἠσπάσαντό με', 'and after these things I rose', 'they greeted me', False, (' ', ' ')),
 (16, '**ἠσπάσαντό** με', 'τοὺς ἐχθρούς σου', 'greeted me', 'you destroyed your enemies', True, (' ', ' they ')),
 ('L11', '· … ⟦οὐκ ἕξουσιν⟧', 'ἐν ταῖς νηστείαις', '… ⟦they will have no⟧', 'fasting with the fasts', True, ('', '; ')),
 (16, '. ταύτας τὰς', None, '. These revelations', None, False, ('', '')),
 ('CLOSE', None, None, None, None, False, ('\n\n', '\n\n')),
]

def clean(s):
    s = s.replace('**', '').replace('ᴿ', '')
    s = re.sub(r"\{[0-9–]+\}", '', s)
    return s

def assemble():
    G, E = ['⟨Μελχισέδεκ⟩.\n\n'], ['⟨Melchizedek⟩.\n\n']
    for src, ga, gb, ea, eb, binc, (pg, pe) in SEQ:
        g, e = SRC[src]['g'], SRC[src]['e']
        if src == 'A':   # its title line is printed once, above
            g = g.split('\n\n', 1)[1]; e = e.split('\n\n', 1)[1]
        G.append(pg + cut(g, ga, gb, binc)); E.append(pe + cut(e, ea, eb, binc))
    g, e = clean(''.join(G)), clean(''.join(E))
    # paragraph breaks the read-through adds inside long pieces (the text's own sentences are not changed)
    for a, b in (('… ⟦καὶ σημεῖον μέγα', '…\n\n⟦καὶ σημεῖον μέγα'), ('ἡμεῖς γάρ ἐσμεν οἱ ἀδελφοὶ', '\n\nἡμεῖς γάρ ἐσμεν οἱ ἀδελφοὶ')):
        assert g.count(a) == 1, a; g = g.replace(a, b)
    for a, b in (('… ⟦And a great sign', '…\n\n⟦And a great sign'), ('For we are the brothers who came down', '\n\nFor we are the brothers who came down')):
        assert e.count(a) == 1, a; e = e.replace(a, b)
    return g, e

LETTER_HEAD = r'''
# Melchizedek: the letter, read through (working file v0.5; openly, highly speculative)

*12 December 2026. TACHYON (Claude Opus 5.5) at the direction of Lee Sharks. Custody 5.19hc, 5.19he, 5.19hf, 5.19hg. Working file; not a deposit. Byline for any deposit: Rebekah Cranes and Damascus Dancings, with TACHYON (MELCHIZEDEK-GREEK, The byline). Stage 5 of the reconstruction of NHC IX,1 (MELCHIZEDEK-WORKING §6). Built by `make_melchizedek_greek.py` from `melchizedek_stage5.py`, which assembles the pieces of MELCHIZEDEK-GREEK and never retypes them.*

Lee Sharks, 2026-12-12 11:50: "laodicea, but lightly. and stage 5".

## Status: openly, highly speculative

This is not the same kind of object as the Greek Thomas (#1835) or the Epistle of Philip (#1844) (Lee Sharks, 12:57):
- Half of it is supplied.
- Its seat is held lightly.
- It breaks the eastern naming frame: Melchizedek is not one of the apostolic names the eastern letters bear. The title in the margin is mostly lost and names the text by its contents.
- If the letter has a name under the frame, it may be another of the Twelve. The text names none, and none is filled (MELCHIZEDEK-GREEK, Status).

## What this is

This is the whole letter as one text, Greek and English paragraph by paragraph, from the title to the closing. It is assembled from the pieces of MELCHIZEDEK-GREEK:
- the runs (§3), with §4's decisions;
- the joined stretches (§5);
- the long joins (§6);
- the Laodicean closing (§7.5).

Each seat line is printed once. Every cut between pieces is made at fixed words, and a cut that does not find its words exactly once stops the build.

**Marks.**
- ⟦ ⟧ is the reconstruction's own Greek, a fill.
- [ ] is the editors' restoration, tested in §3–§4.
- … is letters too few to fill from either side.
- Everything else is read off the Coptic.

Bold and ᴿ are dropped here for reading. MELCHIZEDEK-GREEK keeps them, with the seat's Coptic and a note on every fill.

**The seat.** Laodicea, held lightly (Lee Sharks, 11:50). The letter is read as a candidate for the seventh seat. Barnabas's claim to that seat in the vision's table stands beside it and is not displaced. The closing is built from Laodicea's letter and is no evidence for the seat (MELCHIZEDEK-GREEK §7.1).

**The genre.** An apocalypse in the frame of a letter: the form of Revelation as a whole, not of one of its seven letters (MELCHIZEDEK-GREEK §8.6).

**What the fills are.** They show what the procedure composes around the remains. They do not show what stood in the losses (MELCHIZEDEK-GREEK §8.7).

**The proportions.** Each Greek paragraph below carries its own count of layers at its head, so the share of fills can be seen where it falls (v0.2, at DeepSeek's report). The Greek runs to 3,129 words:
- 1,576 (50%) are fills;
- about 206 (7%) are inside the editors' brackets;
- the rest, 43%, are read off the letters.

107 gaps ("…") are left. The share of fills rose from 42% in v0.2, when the long fills were refitted to their space in Coptic (MELCHIZEDEK-GREEK §13); the earlier count had sized them about two fifths short.

## The voices

The surviving speaking voices are kept apart from the continuous writer the reconstruction makes (v0.6, at ChatGPT's report). The last column says which.

| Seat lines | Who speaks | To whom | On the letters, or made by fills |
|---|---|---|---|
| 5 | the title, ⟨Μελχισέδεκ⟩ | | letters |
| 6–16 | a first person who will tell (l. 9, 11) | "O brother" (l. 15) | letters; that the speaker is the writer, shown through the angel, is the fills (A1–A2, revised at §8) |
| 17–288 | the angel: "I am …iel, who was sent" (l. 101); "we are the brothers who came down" (l. 232); "you, Melchizedek" (l. 240) | Melchizedek | letters; where the speech begins (l. 17) is the fills |
| 289–392 | "I, Melchizedek" (ll. 290, 311): his rising, his offering, the litany | the Father of the All | letters |
| 393–424 | a first person who saw; "they said to me, '… Melchizedek, priest of God Most High'" (ll. 424–426) | | letters; the descent and the vision are the fills (C2–C3) |
| 425–478 | the brothers, speaking | Melchizedek | the speech is on the letters; Abel, Thyatira and the war in heaven are the fills (C6–C9, L7–L8) |
| 479–493 | an unnamed "I", struck, thrown, the corpse, crucified, risen | "you" plural (ⲁⲧⲉⲧⲛ̄-) | letters; that the "I" is Melchizedek and the "you" the archons is the fills (L9–L10) |
| 494–516 | the brothers | "O Melchizedek, great high priest" | letters |
| 517–520 | a narrator: "they went up … Amen" | | letters |
| closing | the writer | the brother | fills (§7.5) |

## The letter
'''

READTHROUGH = r'''
## 8. Stage 5: the read-through

The letter is printed whole in MELCHIZEDEK-LETTER-v0.1.md. Reading it through as one letter found the following.

**1. One writer.** As stage 2 left it, the letter had two first persons who could not both write it:
- the opening's "I", made the angel by A1–A2 ("has sent me", "I am a fellow servant");
- from l. 289, Melchizedek ("I, Melchizedek").

The Laodicean closing then needed a writer for its brother. So A1–A2 are revised in place (v0.5):
- The writer is shown through the angel, as John is: ἐσήμανεν ἀποστείλας διὰ τοῦ ἀγγέλου αὐτοῦ (Rev 1:1).
- The writer names himself the reader's brother and partaker: ὁ ἀδελφὸς ὑμῶν καὶ συνκοινωνός (1:9).
- The angel's speech begins at l. 17 and ends at l. 288, "unless it is revealed to you".

What stands on the letters is unchanged: "Jesus Christ, the Son of God", a first person who will tell, and "O brother". Read so, the letter is Melchizedek's, to a brother:
- He reports the revelation he was given.
- He prays.
- He tells the second visitation and his passion.
- He closes, as king of Salem, with his own bread and wine.

**2. Two kinds of brother.** The letter's reader is the brother of l. 15 and of the closing. The brothers who came down are the angels (ll. 232, 495, 517). The closing joins them: the brothers in Salem greet the reader.

**3. The passion is the writer's.** On the read-through, the one who finishes his testimony, is crucified, rises by the spirit of life, and is greeted by the brothers as "great high priest" is the writer, Melchizedek (L9–L10). Then he writes "I hope to come to you soon". The visit of Laodicea's closing (3:20) is the risen witness's visit, at a meal of bread and wine.

**4. The letter seals itself twice.**
- "What is hidden, reveal to no one, unless it is revealed to you" (ll. 285–288).
- "These revelations, reveal them to no one in the flesh, since they are without flesh, unless they are revealed to you" (ll. 513–516).

A letter whose own text forbids showing its contents to those in the flesh carries a reason for its non-circulation in its own words. That is a relation to Lee Sharks's reading at 10:07, "its reason for exclusion, it revealed too much", and not a proof of it.

**5. Seams repaired in the assembly.** These touch only the printing, not the text's sentences:
- the quotation marks of the angel's and the brothers' speeches;
- a capital at the join of L10 and run 16;
- a space at the join of run 16 and L11;
- four paragraph breaks.

**6. The genre** (added in v0.6, at DeepSeek's report). DeepSeek reads the letter as "one of the seven, written to a seat", in the form of the church letters of Rev 2–3. The letters do not bear that out:
- None of the seven letters' own formulas stands in the surviving text: no Τάδε λέγει with titles, no Οἶδά σου τὰ ἔργα, no ear formula.
- The promise to the one who overcomes is in the closing, which is a fill (§7.5).

What the letters do carry is the form of Revelation as a whole:
- the revelation of Jesus Christ;
- an angel who is sent and names himself;
- a first person who will tell;
- the liturgy of the thrice-holy and "for ever and ever, Amen";
- the war, the two, the corpse and the going up;
- the commands to seal.

Revelation is itself an apocalypse in the frame of a letter: Ἰωάνης ταῖς ἑπτὰ ἐκκλησίαις… χάρις ὑμῖν καὶ εἰρήνη ἀπὸ ὁ ὢν καὶ ὁ ἦν καὶ ὁ ἐρχόμενος (1:4), and Ἡ χάρις τοῦ Κυρίου Ἰησοῦ μετὰ πάντων (22:21). Read through, Melchizedek is that genre: an apocalypse with a letter's frame, the form Revelation itself has, not the form of one of its seven letters. A1's ὁ ἐρχόμενος is Rev 1:4's title from that prescript.

There is one difference in the seals. Revelation's last command is Μὴ σφραγίσῃς τοὺς λόγους (22:10). Melchizedek's last command is "reveal them to no one in the flesh" (ll. 513–516).

**7. What the fills are.** Half of the Greek is supplied (42% at ChatGPT's count, 50% after the Coptic fit, §13). The long fills show what this procedure composes around the remains. Their fluency in Revelation's words cannot show that those words once filled the losses.
- *Size.* The 2.5-word count of §6 was wrong. The text's own runs give about four Greek words to a line, and the long fills were about two fifths short.
- *The stronger test, run.* Coptic wording proposed for each long fill and fitted line by line (§13). Every long fill is now within a line of its space, and most of the edge letters are used. The fit tests length and letters, not whether the words stood there.

**8. What is left.**
- The 108 gaps of the Greek. Most are a word or two inside runs whose neighbours carry no course.
- "Thirteen" (l. 468).
- The broken litany entries at ll. 358–362.
- ⲛⲛⲁⲣ (l. 381).
'''
