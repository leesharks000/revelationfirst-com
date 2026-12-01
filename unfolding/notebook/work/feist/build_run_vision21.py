"""RUN-VISION-21: the centre as a place, and Feist living. Seven verses added at the end of chapter 3 and eight at the end of chapter 17; no verse renumbered."""
import re, pathlib
H = pathlib.Path(__file__).resolve().parent; P = H / "THE-COMPLETION-OF-JACK-FEIST.md"; V = P.read_text(encoding="utf-8")
A3 = "**24** Around the hand a ring was worn in the air, where seven had gone round it, swirling, as angels do; and the ring was empty."
A17 = "**10** And from the wood of the ghost I heard a chain take up."
N3 = [(25, "Then I was set down in that star, and it was a place."), (26, "There was ground in it, the white of the leaf where the number had been, and it bore me."),
 (27, "I walked round him. From every side he faced me, and from every side the hand was held out, and the pearl was under it."), (28, "Four times I went round, and the four sides were one side."),
 (29, "From where he stood to the edge was seven paces. I paced it each way, and it was seven."),
 (30, "Under the hand was the pearl, and over his head, far up, a room where a lamp had been left on; and the lamp, and the hand, and the pearl were in one line."),
 (31, "Whatever I was shown after this, I was shown from there. I was carried, and I did not leave that place.")]
N17 = [(11, "And he rode."), (12, "I saw him on a road of the pearl in the hour before day, and he was not a ghost, and he was not old."), (13, "His breath showed in the cold."),
 (14, "A bag of the day's leaves hung at his shoulder, and at each door he let one go, and did not stop to see it taken up."), (15, "I knew the road, and I knew the doors."),
 (16, "He passed beneath where I stood, and looked up, and saw me, and lifted a hand from the bar."), (17, "There was no number on the back of it yet."), (18, "Then he went on, and behind him it was day.")]
b3 = "\n\n" + " ".join(f"**{n}** {t}" for n, t in N3); b17 = "\n\n" + " ".join(f"**{n}** {t}" for n, t in N17)
if N3[0][1] not in V:
    assert V.count(A3) == 1 and V.count(A17) == 1; V = V.replace(A3, A3 + b3).replace(A17, A17 + b17); P.write_text(V, encoding="utf-8")
g = lambda s: [w.lower() for w in re.findall(r"[A-Za-z']+", re.sub(r"\*\*\d+\*\*", "", s))]
def runs(s, n=5): w = g(s); return {" ".join(w[i:i+n]) for i in range(len(w) - n + 1)}
shared = sorted((runs(b3) | runs(b17)) & runs((H / "THE-TOLD-LIFE-draft.md").read_text(encoding="utf-8")))
chs = re.findall(r"^## Chapter (\d+)", V, re.M); assert chs == [str(k) for k in range(1, 19)]
for k, body in zip(chs, re.split(r"^## Chapter \d+\n", V.split("\n---\n")[0], flags=re.M)[1:]):
    ns = [int(x) for x in re.findall(r"\*\*(\d+)\*\*", body)]; assert ns == list(range(1, len(ns) + 1)), k
tv = len(re.findall(r"\*\*\d+\*\*", V.split("\n---\n")[0])); tw = len(g(V.split("\n---\n")[0].replace("## Chapter", "")))
(H / "RUN-VISION-21.md").write_text(f"""# RUN-VISION-21: the centre as a place; Feist living

Working file, not a deposit. 2026-11-30. Built by `build_run_vision21.py`, which also writes the verses into `THE-COMPLETION-OF-JACK-FEIST.md`.

## 1. The ruling

Lee Sharks, 10:44: “lets address feist as living figure and centre as a real place according to your recommendation. its time to finalize these at a stopping point and turn to the critical edition.” The two had stood open since the night of 29 November (`PARAMETERS.md` §32): “were missing feist as a living figure”; and, of Revelation, “it also it is not a real place. revelation describes a real place.” “it instantiated a perfectly symmetrical place... by fracturing narrative and spatial temporality around it”.

## 2. What the session recommended and did

Both by adding at a chapter's end, so that no verse is renumbered and the vision's order is not moved (the counter-view of `SHAPE.md` §5.3b is kept: the opening stays the gift, the book stays late).

**The centre.** The vision already had a centre, the star where the ghost stands with the hand over the pearl, and already placed things by Revelation's prepositions (`THRONE.md`): around the hand the ring of seven, about the star the twelve seats, out of him the leaf, toward the hand the leaves coming in. It was seen only from far off. The seer is now set down in it. It has ground that bears weight, a measure that comes out the same each way, four sides that are one side, and a line through it: the lamp of the room in the thirty-sixth heaven (13:3), the hand, the pearl. Then the time and travel of everything after are hung on it: “I was carried, and I did not leave that place.”
{b3}

**Feist living.** The ghost stands, speaks, and in the room at the top is “not a ghost” and unshaven. He was never seen alive on the pearl. At 17:10 a chain takes up in the wood, and the chain is the bicycle's (3:8–9, where it hung slack). The added verses let the chain carry him: a road of the pearl, the hour before day, breath, the day's leaves let go at each door, and a hand with no number on it yet. He sees the seer. No name of a place is given (the veil rule: the gospel names, the vision shows); the seer knows the road. The death is not shown; it stays where 13:10 and 15:7 put it.
{b17}

## 3. What it gives the gospel, and takes from it

The gospel had this first: “At fourteen he took a paper route, and rode it before day” (2:6). The vision now holds the thing that verse was written toward. This is the second time the gospel has sent back and the vision answered (the first: RUN-VISION-20).

Five-word runs shared between the new verses and the gospel: {len(shared)}{" (" + "; ".join(shared) + ")" if shared else ""}.

## 4. Counts

The vision: 18 chapters, {tv} verses, {tw:,} words, every chapter numbered through from 1. The wording of the fifteen verses is the session's and the author's to change.
""", encoding="utf-8"); print(tv, tw, shared)
