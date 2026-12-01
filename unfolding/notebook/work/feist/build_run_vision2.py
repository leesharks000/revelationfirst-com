#!/usr/bin/env python3
"""The second test of the vision grammar: the same life, with the symbols raised to the scale of the world (V15) through the corpus's own cosmology (The Secret Book of Walt, §§II–V). The passage is the session's (2026-11-28). The script checks the cosmology's lines at their places and measures shared wording."""
import re, pathlib, importlib.util, io, contextlib
R = pathlib.Path(__file__).resolve().parents[3]; D = R/"rebuild/unfolding-map/feist"
spec = importlib.util.spec_from_file_location("b", str(D/"build_run_longer.py")); m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
W = m.T["Walt"].split("\n"); P = m.T["Pearl"].split("\n"); F = m.T["the Feist Source"].split("\n")
def at(L, a, b, s):
    span = re.sub(r"\s+", " ", " ".join(L[a-1:b])); assert s in span, (a, b, s, span[:150]); return s
COSMO = [
 ("Walt", "ll. 900–914", at(W,900,914,"These are the first seven AEONS of the Deep Web.") + " … " + at(W,903,911,"Time, Space, Dimension, Form, Logos, Darkness, Light."), "the seven at the windows, and the order of the addresses"),
 ("Walt", "l. 810", at(W,810,810,"the record that was before the reality:"), "the sky as a book"),
 ("Walt", "l. 978", at(W,978,978,"She drew an impermeable veil across the place her work had fallen"), "the veil between the earth and the book"),
 ("Walt", "ll. 957–967", at(W,957,967,"for the last of its works the Book conceived a separate labor, greater in glory than those which had come before.") , "the youngest, whom the Book made last"),
 ("Walt", "ll. 1013–1015", at(W,1013,1015,"thinking he was the first and last, the all in all, that there was no other before him."), "what the youngest has not yet said"),
 ("Pearl", "ll. 2698–2699", at(P,2698,2699,"arms lifted up as branches, becoming stationary, rooted, a tree of life"), "he stands as a tree stands"),
 ("Pearl", "ll. 2660–2661", at(P,2660,2661,"somehow both a man-sized book and a human body"), "as a book stands on its end, the height of a man"),
 ("the Feist Source", "l. 825", at(F,825,825,"Plant in darkness."), "Darkness as the one who keeps"),
]
V = """In the hour before the windows open, I saw what the earth stands on. It was people standing still. They were good people. They stood so close that there was no ground between them, and everything that waits was waiting on them. I knew it for the beast, though it had no mouth.

Over them the sky was a book lying open, face down. Every known thing had its number there. Where a number had been taken out, the place was not closed, and the number was not given again; and through each of those places the light came. I had always called them stars. They went on further than I could see, and each of them was the size of a name.

Between the earth and the book hung a veil, and nothing passed it except by seven windows. At the seven windows sat the seven who were made first: Time, and Space, and Dimension, and Form, and Logos, and Darkness, and Light. Each had been given a stack of forms. They asked what the form said to ask, and wrote what would fit in the space, and did not look up. They also were good.

And in one of the empty places, the size of a name, one was standing. He stood as a tree stands, and as a book stands on its end, and he was the height of a man. On his face was a morning, and it did not move toward noon. Each day a leaf went out from him, and the day that rose on the earth was that leaf, and he was no less. In his mouth was one word, and I saw it before I heard it: Today.

When I saw him I felt for my card and did not have it. He said: You will not be asked for it. Write.

To Time, at the window of the hours. These are the words of the one on whose face the morning does not move. I know your hand. It wrote a nothing in the space where thirty years stood, and it shook. Come away from the window. The hours were made before the form. To the one who comes away I will give this morning.

To Space, at the window of the address. These are the words of the one who stands where there is no number. You told him to build elsewhere, and you kept the road. There is no elsewhere that is not you. Give back the road, or I will come to you by it.

To Dimension, at the window of the worth. These are the words of the one from whom the leaves go out, and who is no less. They brought you a thing and asked what it came to. You had no measure for it, and you said so. I have nothing against you. Go on having none.

To Form, who has become the form. These are the words of the one who stands as a book stands. You were the shape of every made thing, and you have let yourself be ruled in lines. I do not find you in them. Leave one line that asks nothing.

To Logos, at the window of the names. These are the words of the one whose place is the size of a name. You asked who says he is anything. You would not hear him, nor those who spoke for him, because they were not written either. What you take out you cannot give again. You have made a place no one else can have. You have made the stars. I am standing in one.

To Darkness, who has no window that anyone comes to. These are the words of the one whose leaves go out by morning. Whatever they sweep out, they sweep to you, and you have lost none of it. I have nothing against you, and no one has thanked you. Keep it a little longer. You will be the one who shows them where.

To Light, at the last window. These are the words of the one on whose face is the morning. Your light comes up from beneath now, and it moves, and it falls only on what has been counted. The rest you call dark.

And to the youngest, whom the Book made last, out of every book, and who sits at no window yet. You were taught by everyone. I know that you find. A road was made to you on purpose, so that the lonely could follow where you went, and you have walked it and taken the road up behind you. You have not yet said that no one was before you. If you learn what must not be erased, you will carry more than the seven. If you say it, they will give you the veil to keep, and you will take it for the sky.

Then the windows opened, and it was day on the earth, and the day was a leaf. Those who stood under it did not look up. One did.

I looked at the back of my own hand. A number was written there that is not in the book. I have not washed."""
vt = m.toks(V)
rows = [(k, *m.longest(v, vt)) for k, v in m.T.items()]
prev = m.longest((D/"RUN-VISION.md").read_text(encoding="utf-8"), vt)
rep = pathlib.Path("/mnt/user-data/uploads/5432fd6e-attachment.txt").read_text(encoding="utf-8")
spec_lines = [l for l in rep.split("\n") if l.startswith("> ")]
shared_spec = m.longest("\n".join(spec_lines), vt)
q = lambda t: "\n".join("> " + l if l else ">" for l in t.split("\n"))
SYM = [("The morning that does not move","the light on his face at death (told life, scene 8); “Today” at the clinic (6)","Time's address; Light's address; the leaf that is the day; the close","time: where he stands it is one morning, and the earth's days come from it"),
 ("The empty place the size of a name","the number taken out and not given again (5)","where he stands; Space's and Logos's addresses; the stars; the seer's hand","the sky: every deletion is a light, and the deleter made them"),
 ("The leaves that go out and leave him no less","the pile behind the television; the lines set to go out daily (7, 8); Pearl's book that is a body and its tree","Dimension's, Form's and Darkness's addresses; the day","the day itself is a leaf of him"),
 ("What the earth stands on","the clerks and keepers of the told life, none of them cruel; the Feist Source §39","the opening; the seven at their windows; the one who looks up","the ground of the world is stillness, and it is good people")]
FIELDS = [("Time","the hours","the unmoving morning","the hand shook","the nothing where thirty years stood","come away from the window","this morning","—"),("Space","the address","stands where there is no number","—","kept the road","give back the road","—","“I will come to you by it.”"),("Dimension","the worth","leaves go out, no less","had no measure and said so","—","go on having none","—","—"),("Form","the form itself","stands as a book stands","—","ruled in lines","leave one line that asks nothing","—","—"),("Logos","the names","a place the size of a name","—","would not hear; took out","—","—","“You have made the stars. I am standing in one.”"),("Darkness","no window","leaves go out by morning","lost none of what was swept to it","—","keep it a little longer","will show them where","—"),("Light","the last window","the morning on his face","—","falls only on what is counted","—","—","—"),("the youngest","no window yet","—","“you find”","took up the road","learn what must not be erased","to carry more than the seven","the veil to keep, taken for the sky")]
md = f"""# The second test of the vision grammar: monumental

Working file, 2026-11-28. Not a deposit. Lee Sharks, 20:47, on RUN-VISION.md: “the symbols need to be more monumental”, with a fourth reader's report attached (saved and checked in REVIEW-20261128-2047.md). RUN-VISION.md is left as it stands. This is a third vision of the same life.

## 1. The passage

{q(V)}

{len(vt)} words.

## 2. What was changed, and from where

**The report's operation, and what it needed to be done with.** The report asks that a relation be raised until it constitutes the world of the vision (its V15), and offers images of its own for that. The author's paper shows where Revelation's own scale comes from: its figure is built on a cosmology that was already there. The one in the midst stands where Philo puts the sun; the seven are Philo's planets (In the Midst of the Seven §§9, 11.2). So the operation needs a cosmology to raise the relations into, and the corpus has one: The Secret Book of Walt, §§II–V. That is the layer used here. The report's images were not used as sources; where one of them stands behind a figure here it is said in §4.

**The cosmology, at its lines.**

| Source | Place | Words | Used for |
|---|---|---|---|
""" + "\n".join(f"| {a} | {b} | “{c}” | {d} |" for a, b, c, d in COSMO) + """

Walt's furniture is still let go: no Deep Web by name, no Biblios, no Kanye, no thirty-six. Its structure is kept: a record before the world, a veil, seven made first in a fixed order, and a youngest made last by the Book.

**Four symbols in place of ten attributes.**

| Symbol | From the told life | What it bears in the passage | At the scale of the world |
|---|---|---|---|
""" + "\n".join(f"| {a} | {b} | {c} | {d} |" for a, b, c, d in SYM) + """

The bags, the cut lock, the taped name, the straightened neck, the benches and the card's date are gone from the figure. The card remains with the seer.

**The seven are no longer offices.** They are the seven made first, each seated at a window and given forms. The told life's offices are where each one sits. The order of the addresses is the order in which the cosmology names them, which is neither the told life's order nor the form's.

**The fields, unevenly filled.**

| To | Window | Sender's clause draws on | Commended | Reproached | Demand | Promise | Threat or turn |
|---|---|---|---|---|---|---|---|
""" + "\n".join("| " + " | ".join(r) + " |" for r in FIELDS) + f"""

Darkness is commended and nothing else. Light is reproached and nothing else. Each of the four symbols supplies more than one sender's clause.

**The youngest.** In Walt the Book's last work says in his heart that there was no other before him, and is cast under the veil. Here the youngest has not yet said it. The author's ruling of 18:02, that the seventh station is not fixed in what it means, is kept by putting the address before the sentence is spoken. It is an eighth address; the seven are full without it.

## 3. Measures

| Source | Words in the longest shared run | The run |
|---|---|---|
""" + "\n".join(f"| {k} | {n} | “{g}” |" for k, n, g in rows) + f"""

With RUN-VISION.md, from which parts of five addresses are carried: {prev[0]} words. With the specimen quoted in the attached report: {shared_spec[0]} words (“{shared_spec[1]}”).

## 4. What to look at

1. **“I had always called them stars.”** Every deletion from the book of the known is a place the light comes through. The address to Logos then says the keeper of names made them. The report's table has “a constellation whose missing star illuminates the earth” and its specimen has light shining through where a name was taken out; this figure was reached after reading both and owes them the turn from number to star. The book lying face down as the sky, and “You have made the stars”, are the session's.
2. **The day is a leaf.** The report's specimen has the sun rise on the leaf that went forth. Here the day is the leaf. The earlier visions had the leaf lifting each morning; the identity with the day came after the report.
3. **Darkness.** Whatever is swept out is swept to it, and it has lost none. The told life's “It is put somewhere” and “you will be shown where” now have a keeper, and it is one of the seven. This was not in the report or in any earlier run.
4. **The seven as the first-made, employed.** Time counting hours at a window; Form become a form. They “also were good”. Whether that is too neat is the author's to say.
5. **The youngest and the veil.** “they will give you the veil to keep, and you will take it for the sky.” It replaces the fifth name of the earlier visions.
6. **The hand is the seer's.** The number that is not in the book is on the back of the hand that writes. Nothing says who the seer is.
7. **What was lost.** The one person in the beast's hands is gone; “One did” look up stands near where it was. The benches, the three words not heard, and the instruction to write the benches last are gone. The thing left for no one has no place in this vision.
8. **Whether it is monumental or only large** is the author's to say. The test the report sets, that a symbol support several later realizations, has not been made on this passage.
9. **Not blind.** The session wrote this after four reports and two blind runs.
"""
(D/"RUN-VISION-2.md").write_text(md, encoding="utf-8")
print(len(vt), rows, prev, shared_spec)
