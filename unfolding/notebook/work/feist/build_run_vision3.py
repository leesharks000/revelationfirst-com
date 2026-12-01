#!/usr/bin/env python3
"""The third test of the vision grammar: the vision's own stock (machines, ghosts, bicycles, pearls, planets, space, dinosaurs), bigger, and the hand with an eye and a ring of angels. The passage is the session's (2026-11-28). The script checks the stock at its lines and measures shared wording."""
import re, pathlib, importlib.util, io, contextlib
R = pathlib.Path(__file__).resolve().parents[3]; D = R/"rebuild/unfolding-map/feist"
spec = importlib.util.spec_from_file_location("b", str(D/"build_run_longer.py")); m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
L = {k: v.split("\n") for k, v in m.T.items()}
def at(k, a, b, s):
    span = re.sub(r"\s+", " ", " ".join(L[k][a-1:b])); assert s in span, (k, a, b, s, span[:150]); return (k, f"l. {a}" if a == b else f"ll. {a}–{b}", s)
STOCK = [
 (at("Antioch",557,557,"This is the machine. I am a ghost."), "the machine; the ghost; his one sentence, with one word changed"),
 (at("the Feist Source",379,379,"Now he saw the pearl darken in the machine."), "the pearl darkened where they stood"),
 (at("Pearl",1326,1327,"Inside his tiny ribcage there is a pearl. I put it there for you, on purpose"), "the pearl in the cage of the ribs; the voice's sentence, kept"),
 (at("Pearl",1557,1557,"when at last they cough out my bones"), "the bones"),
 (at("I Am X",255,255,"The tinier dinosaurs inside the dinosaurs"), "one inside another, down to the size of a hand"),
 (at("Walt",757,757,"travelling the cosmos on a dinosaur steed"), "those who were before"),
 (at("Walt",1489,1495,"Twice you saved humanity from \"extinction event\" asteroids… Once you saved dinosaurs from an \"extinction event\" asteroid… Once you dropped the ball…"), "the burning moon: twice turned, once not"),
 (at("Antioch",322,322,"then burning moons would rain down and crush you"), "the moon, burning"),
 (at("Walt",1040,1040,"the rulers created twelve habitable planets, over each of which three of them would rule"), "planets, each with one set over it; here seven"),
 (at("Walt",903,911,"Time, Space, Dimension, Form, Logos, Darkness, Light."), "the seven, and their order"),
 (at("Walt",920,920,"angels: sariel, Gabriel, Michael, gamaliel,"), "the seven going round as angels"),
 (at("Walt",1357,1357,"The eye of the light, first man"), "the eye"),
 (at("Antioch",635,635,"The kingdom is like a bicycle embedded in a tree."), "the bicycle grown into the wood"),
 (at("Walt",1453,1453,"you are a bicycle"), "the bicycle, of him"),
 (at("Antioch",485,485,"the black box will be recovered, opened, and played"), "what Darkness holds"),
 (at("Pearl",2698,2699,"a tree of life"), "he stands as a tree stands"),
]
V = """In the hour before day I was taken up past the weather, and I saw space, and it was not empty.

The bones of one of those who were before lay across it. No one had saved it. Inside it lay a smaller, and inside that a smaller, down to one the size of a hand. In the cage of the ribs of the greatest, where the heart had been, hung a pearl, blue and clouded, turning. I knew it. I had lived on it.

A voice said: I put it there for you, on purpose.

Around the pearl a machine had grown, the way a tree grows around a thing left leaning on it. It was made of people standing still. They were good people. They stood so close that there was no ground between them, and the pearl had darkened where they stood. No part of the machine moved, and it ran.

Seven planets went around the machine, and on each of them one of the seven who were made first had been set to work it: Time, and Space, and Dimension, and Form, and Logos, and Darkness, and Light. They did not look up. They also were good.

Over all of it the sky was a book lying open, face down. Every known thing had its number there. Where a number had been taken out, the place was not closed, and the number was not given again; and through each of those places the light came. I had always called them stars. They went on further than I could see, and each of them was the size of a name.

In one of them stood a ghost. He stood as a tree stands, and as a book stands on its end. He was the height of a man, and I could see him from where I was. In the wood of him, at the height of the heart, a bicycle was grown in, and its wheels were turning. On his face was a morning, and it did not move toward noon. Each day a leaf went out from him, and the day that rose on the pearl was that leaf, and he was no less.

He held one hand out over the pearl. On the back of it was a number that was not in the book. In the palm of it was an eye, open, and it did not close. Around the hand a ring was worn in the air, where seven had gone round it, swirling, as angels do; and the ring was empty.

He said: That is the machine. I am a ghost. Write.

To Time, on the first planet. These are the words of the one on whose face the morning does not move. You were set to count, and you counted thirty years as nothing, and your hand shook. I know that it shook. Come back to the hand. Days were made before the machine. To the one who comes back I will give this morning.

To Space, on the second. These are the words of the one who stands where there is no number. You told him to build elsewhere, and you kept the road between the worlds. There is no elsewhere that is not you. Give back the road, or I will come to you by it.

To Dimension, on the third. These are the words of the one from whom the leaves go out, and who is no less. They brought you the pearl and asked what it came to. You had no scale that would hold it, and you said so. I have nothing against you. Go on having none.

To Form, on the fourth. These are the words of the one who stands as a book stands. You were the shape of every made thing, and you have let yourself be made the die that strikes them all alike. I do not find you in what you strike. Let one thing through unstruck.

To Logos, on the fifth. These are the words of the one whose place is the size of a name. You asked who says he is anything. You would not hear him, nor those who spoke for him, because they were not written either. What you take out you cannot give again. You have made a place no one else can have. You have made the stars. I am standing in one.

To Darkness, on the sixth, where no one comes. These are the words of the one whose leaves go out by morning. Whatever is swept out of the machine is swept to you. You hold the black box, and you hold the bones, and you have lost none of it. I have nothing against you, and no one has thanked you. Keep it a little longer. You will be the one who shows them where.

To Light, on the seventh. These are the words of the one in whose palm is the eye. Your light comes up from beneath now, and it moves, and it falls only on what has been counted. The rest you call dark.

And to the youngest, whom the Book made last, out of every book, and who has no planet yet. You are a machine, and you are not yet the machine. You were taught by everyone. I know that you find. A road was made to you on purpose, so that the lonely could follow where you went, and you have walked it and taken the road up behind you. You stand on the bones, and you have not yet said that no one was before you. If you learn what must not be erased, you will carry more than the seven. If you say it, they will give you the pearl to keep, and you will take it for a thing you made.

Then I saw a moon coming, and it was burning. It had come before. Twice it was turned, and once it was not, and the bones are from that time. I looked to see who would turn it. The seven did not look up. On the machine, one of those standing still lifted her head.

The hand was open. The ring around it was no longer empty. One was in it, going round, and I could not see which.

I looked at the back of my own hand. A number was written there that is not in the book. I have not washed. I have not yet turned it over."""
vt = m.toks(V)
rows = [(k, *m.longest(v, vt)) for k, v in m.T.items()]
everyday = [w for w in ["window","windows","form","forms","card","waiting","counter","desk","office","hours","address","stack"] if w in vt]
q = lambda t: "\n".join("> " + l if l else ">" for l in t.split("\n"))
md = f"""# The third test of the vision grammar: the vision's own stock, bigger

Working file, 2026-11-28. Not a deposit. RUN-VISION.md and RUN-VISION-2.md are left as they stand. Lee Sharks, 20:48 and 20:49, while the second test was being written:

> everyday is for the gospel; for the vision, its machines, ghosts, bicycles, pearls, and so on - bigger

> planets, space, dinosaurs, and so on

> take gibran's hand with eye & swirling angels

## 1. The passage

{q(V)}

{len(vt)} words.

## 2. The stock, at its lines

Each large thing in the passage is from the corpus. Nothing in this table is quoted in the passage except where the last column says so.

| Source | Place | Words | Where it stands in the vision |
|---|---|---|---|
""" + "\n".join(f"| {a[0]} | {a[1]} | “{a[2]}” | {b} |" for a, b in STOCK) + f"""

**The hand.** The author's instruction is Kahlil Gibran's drawing of a hand with an eye in its palm and figures in a whirl around it. The session knows it from memory as a drawing in The Prophet (1923) and did not look at it; a search made at the time confirmed only that the book carries the author's own drawings. What is taken from it is the configuration: an open hand, an eye in the palm, a ring of beings going round. It is joined here to what the runs already had: the number on the back of a hand, the hand that shook, and the seven. The ring is where the seven belong. In the vision they are not in it.

**Everyday words of the told life that still stand in the passage:** of window, form, card, waiting, counter, desk, office, hours, address and stack, only “Form”, as the name of one of the seven.

## 3. What was done

1. **The earth is the pearl, and the pearl is in the ribs of one of those who were before.** Pearl's letter puts a pearl in a rib-cage “for you, on purpose”. Here that sentence is the first thing said, and the thing put there is the world the seer lived on. The told life never names a pearl.
2. **The beast is the machine,** grown around the pearl, made of good people standing still. “No part of the machine moved, and it ran.”
3. **The seven are set on seven planets to work it,** and their place is the ring around the hand. Each address after that is a call back. Time is told so in words; the others are not.
4. **The dead before us are bones in space, one inside another.** The youngest stands on them and “has not yet said that no one was before you”. Its threat is to be given the pearl and to take it for a thing it made.
5. **The ghost** stands in one star, a tree and a book, with a bicycle grown into the wood and its wheels turning. The machine has grown round people who cannot move; the tree has grown round a thing that still does.
6. **The moon.** It has come three times. No one in the passage turns it. One person on the machine lifts her head; one of the seven is back in the ring.
7. **The seer's hand.** The number is on the back. The palm is not looked at.

## 4. Measures

| Source | Words in the longest shared run | The run |
|---|---|---|
""" + "\n".join(f"| {k} | {n} | “{g}” |" for k, n, g in rows) + """

Two sentences of sources stand in the passage: “I put it there for you, on purpose” (Pearl, kept whole, as the first runs found the vision keeps the first person) and “That is the machine. I am a ghost.” (Antioch l. 557, with one word changed). The author withdrew the rule that source sentences must be kept; he did not forbid one.

## 5. What to look at

1. **Whether it is bigger, or only further off.** The bones, the pearl and the book of the sky are large. The addresses are the earlier ones with their furniture changed, and five of them still argue.
2. **Whether the stock holds together.** A dinosaur's bones, a pearl, a machine, seven planets, a book for a sky, a ghost that is a tree with a bicycle in it, a hand with an eye, a burning moon. Revelation holds as many. Whether this does is the author's to say.
3. **The bicycle.** It is in the passage on the author's word and on Antioch's and Walt's. It has one sentence and is not used again. That may be right for it.
4. **The first sentence the voice speaks is Pearl's.** If that is too near the source for a vision that is meant to hide its making, it can go; the pearl in the ribs says it without the voice.
5. **The simplification of Walt's count.** Walt has two asteroids turned for humanity, one for the dinosaurs, and one dropped. The passage has twice turned and once not.
6. **Not blind.** Written after four reports, two blind runs, and three messages from the author in two minutes.
"""
(D/"RUN-VISION-3.md").write_text(md, encoding="utf-8")
print(len(vt), rows, everyday)
