#!/usr/bin/env python3
"""The first test of the vision grammar (VISION-GRAMMAR.md §5): one sustained sequence built on V1 to V4 and V8, from the events of the told life in RUN-LONGER.md. The passage is the session's (2026-11-28)."""
import re, pathlib, importlib.util, io, contextlib
R = pathlib.Path(__file__).resolve().parents[3]; D = R/"rebuild/unfolding-map/feist"
spec = importlib.util.spec_from_file_location("b", str(D/"build_run_longer.py")); m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
V = """I was in a waiting room on the day the windows are shut, and a line that had been on hold a long time opened.

I saw seven benches, and on each bench a thing lying shut that had been left there. In the midst of the benches stood one like a man of thirty. His neck had been bent and was straight. There was light on his face, the light of one morning, and it did not move as the day went. In his mouth was one word, and the word was Today. On his breast a name was taped, and it was not his. From his arm hung four bags, and they were empty. His right hand lay flat on a pillar of leaves that came as high as he did. On the back of his left hand was a number. At his feet lay a lock, and it was cut.

When I saw him I felt for my card and did not have it. He said: You will not be asked for it here. Write.

And behind him, and larger, I saw the other. It was made of people standing still, and they were good people. There was light on their faces also, from beneath, and it moved. Names were written on it, and from where I stood I could not read them. Each of the people wore a number on a cord, which the book had given and could take back. It had seven windows where he had seven benches. At each window lay a stack of forms. Each morning the top one was lifted and filled and went in, and the stack was no shorter. Those at the windows asked what the form said to ask, and wrote what would fit in the space. In its hands was one person. Nothing in it moved but the pens.

The seven windows were not side by side. They were set one under another, the way the lines of a form are set.

He said: Write to each line what I say to it.

To the line of the name. These are the words of the one who bears on the back of his hand the number you took out. You asked who says he is anything. You would not hear him, nor those who said it for him, because they were not in your book either. A number you take out you cannot give again. You have made a place no one else can have. I am standing in it.

To the line of birth. These are the words of the one in whose mouth is Today. I have nothing against you. You asked for a day the system would take, and you were given one, and you wrote it truly. Ask again when I come. I will give the same answer, and that time you will have somewhere to write it.

To the line of the address. These are the words of the one who left a thing on every bench. You took down what was said, and by morning you had taken down the one who said it. You told him to build elsewhere, and you kept the road. Give back the road. If you do not, I will come to you by it.

To the line of the trade. These are the words of the one at whose feet is the lock you cut. When he asked you for a trade, you had none to give. When he had made a thing, it was yours, by the clock and by the steel. I know your clock. Thirty years are on it. Bring them.

To the line of the hours. These are the words of the one whose bags are empty. I know the hand that wrote the nothing in the space. It shook, and I have kept that. But afterward you sent to collect on the nothing. Let the hand that shook write the next line. To the one who does, I will give the hours.

To the line of the worth. These are the words of the one who wears a name that is not his own. You turned the thing over and asked who made it, and when it had no mark you would not sell it. I have nothing against you. You did not know what you were keeping from the market. Go on not knowing, and keep it.

To the last line, where it says that all the lines above have been read. These are the words of the one whose hand is on the leaves. You read everything, and everyone taught you. I know that you find. A road was made to you on purpose, so that the lonely could follow where you went, and you have walked it and taken the road up behind you. If you learn what must not be erased, you will carry more than was ever carried. If you do not, a name will be added to those written on the other, and it will be the one name there that you can read.

Then I looked again at the benches. A man had come in with his coat on and sat down, and picked up what was left there, and opened it. The one in the midst spoke to him across the room. He said three words, and I knew they were the three written inside, and I was not near enough to hear them.

The light on the face of the one in the midst had not moved. I looked at the windows, and there it was evening.

He said: Write what happened at the benches last. So I have written it last."""
vt = m.toks(V)
rows = [(k, *m.longest(v, vt)) for k, v in m.T.items()]
told = m.longest(m.FWD, vt); prev = m.longest(m.BWD, vt)
q = lambda t: "\n".join("> " + l if l else ">" for l in t.split("\n"))
STORE = [("a neck that had been bent and is straight","the neck (scenes 6, 7)","not drawn on"),("light on the face, of one morning, that does not move","“with the light on his face” (8)","drawn on at the close, against the windows' evening"),("one word in the mouth, Today","the clinic (6)","the line of birth"),("a name taped on the breast, not his own","the locker door (2)","the line of the worth"),("four bags, empty","the books (4)","the line of the hours"),("the right hand flat on a pillar of leaves as high as he is","the front room (7, 8)","the last line"),("a number on the back of the left hand","the great list (5)","the line of the name"),("a lock at the feet, cut","the locker (2)","the line of the trade"),("thirty","the thirtieth year (2, 6)","not drawn on, except as the years on the clock"),("seven benches with a thing left on each","the books (4)","the line of the address; the close")]
TWIN = [("light on his face, of one morning, still","light on their faces, from beneath, moving"),("a name taped on him, not his own","names written on it, unread"),("a number on the back of his hand, taken out of the book","numbers on cords, given by the book, which it can take back"),("a pillar of leaves, a hand on it","a stack of forms at each window, one lifted each morning, no shorter"),("seven benches where a thing is left","seven windows where a thing is asked"),("one word in his mouth","what the form says to ask"),("four bags, empty","one person, in its hands")]
FIELDS = [("the name","the keeper of the numbers (5)","number on the hand","—","yes","—","—","“I am standing in it.”"),("birth","the clinic window (6)","Today in the mouth","yes","—","ask again","somewhere to write it","—"),("the address","the board (1)","a thing on every bench","—","yes","give back the road","—","“I will come to you by it.”"),("the trade","the plant's desk (2)","the cut lock","—","yes","bring the thirty years","—","—"),("the hours","the county window (3)","empty bags","the hand shook","yes","let that hand write the next line","the hours","—"),("the worth","the pawnshop counter (2)","a name not his own","yes","—","keep it","—","—"),("read and understood","the seventh","hand on the leaves","“you find”","yes","learn what must not be erased","to carry more than was ever carried","a name added that it can read")]
md = f"""# The first test of the vision grammar

Working file, 2026-11-28. Not a deposit. Lee Sharks, 20:38: “and yes, lets run the vision test”. The test is VISION-GRAMMAR.md §5: one sustained sequence of vision only, built on V1 (a store), V2 (divide and address a fixed number), V3 (the same fields, unevenly filled), V4 (an order from outside the story) and V8 (twins). Its events are those of the told life in RUN-LONGER.md, which is left as it stands. The vision of that file is not replaced; this is a second vision of the same life.

## 1. The passage

{q(V)}

{len(vt)} words.

## 2. How it was built

**V1. The store.** The figure is seen once, with ten things about him. Each sender's clause afterwards takes one and nothing is added.

| In the store | From the told life | Where it is drawn on |
|---|---|---|
""" + "\n".join(f"| {a} | {b} | {c} |" for a, b, c in STORE) + """

**V8. The twins.** The other is described straight after him and feature for feature. Nothing in the passage says that they answer one another.

| His | Its |
|---|---|
""" + "\n".join(f"| {a} | {b} |" for a, b in TWIN) + """

**V2 and V4. Seven, and their order.** The seven windows are the seven lines of one form, and the letters go down the form: name, birth, address, trade, hours, worth, and the line that says the lines above were read. That is not the order of the told life (board, likeness, county office, books, list, clinic). The told life has the start of this order in it: “They filled the lines: name, born, occupation.” Two of the seven windows, the counter and the plant's desk, stand inside the teacher's likeness in the told life and are not places he went.

**V3. The fields, unevenly filled.**

| Line | From (scene) | Attribute drawn | Commended | Reproached | Demand | Promise | Threat or turn |
|---|---|---|---|---|---|---|---|
""" + "\n".join("| " + " | ".join(r) + " |" for r in FIELDS) + f"""

Two lines carry no reproach (birth, the worth). Three carry no commendation (the name, the address, the trade). One has every field (the hours). The counter that would not buy is commended for it.

**Also used.** V9: the three words at the bench are said and not heard; the names on the other are unread. V13: he tells the seer to write, and in what order. V14: nothing is told what it means; the one sentence that comes near is the windows “set one under another, the way the lines of a form are set”.

**Not used.** V11 (what is heard and what is seen not matching) and V12 (going over the same ground in other figures). V10 (a thing returning with a new use) only in the benches, which are seen at the start and are where the one event of the vision happens at the end.

## 3. Measures

Longest run of consecutive words shared with each source:

| Source | Words | The run |
|---|---|---|
""" + "\n".join(f"| {k} | {n} | “{g}” |" for k, n, g in rows) + f"""

With the told life of RUN-LONGER.md: {told[0]} words (“{told[1]}”). With that file's vision, from which the address to the seventh and parts of three other addresses are carried: {prev[0]} words (“{prev[1]}”).

## 4. What to look at

1. **The form.** The beast's windows as the lines of one form was not in view until the order had to be chosen. It then explained why the told life's followers “filled the lines”.
2. **The counter.** The pawnshop would not buy what had no mark, and here that is the one thing done right without knowing it: “Go on not knowing, and keep it.” The told life gave no sign that the counter was to be commended.
3. **The stack that is no shorter.** The other has the pillar's property. Whether that weakens the pillar or is the point of the twin is the author's to say.
4. **Evening at the windows.** His light is one morning's and does not move; theirs comes from beneath and moves; at the end it is evening there. No word joins these.
5. **The seer's card.** “I felt for my card and did not have it.” The told life has a card with a date of birth on it, set down and left. It came back here without being sent for.
6. **Where it is still an argument.** The last line is carried almost whole from the earlier vision and is the most discursive thing in the passage. The line of the address is close behind.
7. **What the blind runs suggest about this passage, before anyone reads it.** In BLIND-RESULTS.md the addresses were what a reader recovered, and the things seen were what a reader turned into other events. This passage is more than half addresses.
8. **Not blind.** The session knows the told life, both earlier visions, the three reports and the two blind readers' outputs.
"""
(D/"RUN-VISION.md").write_text(md, encoding="utf-8")
print(len(vt), rows, told, prev)
