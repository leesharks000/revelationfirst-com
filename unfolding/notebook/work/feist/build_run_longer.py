#!/usr/bin/env python3
"""A third run of the transform, longer, forward and back, under the conditions proposed after the second report (REVIEW-20261128-2011.md §3). The passages are the session's (2026-11-28). The script checks each source line at its place, measures shared wording with each source, and counts each scene's reach into the scenes before it."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parents[3]
SRC = {"Pearl":"AXN-0472","the Epistle":"AXN-00D3","Walt":"AXN-022B","Antioch":"AXN-022E","I Am X":"AXN-0255","the Feist Source":"AXN-0360"}
T = {k: (R/f"data/texts/{v}-text.md").read_text(encoding="utf-8") for k, v in SRC.items()}
P = T["Pearl"].split("\n")
def at(a, b, s):
    span = re.sub(r"\s+", " ", " ".join(P[a-1:b])).replace("’", "'"); assert s in span, (a, b, s, span[:160]); return f"ll. {a}–{b}: “{s}”" if b > a else f"l. {a}: “{s}”"
PLACES = [
 ("1. The board", [at(2948,2951,"you ban me from your poetry websites because I criticize your rules and delete my poems and tease you about go start your own site"), at(2956,2957,"they ban my IP address.")], "Put out for what he says of the rules, and told to start his own site. A site of one's own is no use where no one may be told of it."),
 ("2. The locker (a likeness)", [at(1326,1328,"I put it there for you, on purpose, so that you could find and sell it."), at(3040,3041,"I invented myself out of thin air and was created by my environment.")], "No title to sell by, either way."),
 ("3. The county office", [at(2925,2926,"you charge me with unemployment fraud and take away my money."), at(2931,2931,"you will not hire me."), at(2936,2936,"I write poems in an unemployable way.")], "Charged with having worked, by the place that will not count the work, in a land where no one will hire him to do it."),
 ("4. The books", [at(2954,2955,"Walt Whitman went door-to-door selling books"), at(2962,2964,"and I am buying them to give to friends but I am sad America because I have no friends.")], "Bought for friends, and no friends."),
 ("5. The great list", [at(4504,4504,"I claim this mantle: King of May."), at(3052,3055,"and no one you're likely to know. I am no one at all.")], "A title claimed by one whom no one is likely to know. A list of the known needs someone known to say so."),
 ("6. The clinic", [at(3020,3021,"I was born today, right now, in announcing myself in speech."), at(2689,2690,"my death happens only partway through the Book")], "Born in speaking; dead before the book ends."),
 ("7. The front room", [at(2649,2651,"nailed by paralysis to the couch, watching passersby outside my window"), at(2654,2655,"in the middle of the living room, obscured before perhaps by the glimmering television"), at(2660,2661,"somehow both a man-sized book and a human body"), at(2680,2681,"this is the life I lived in pages.")], "A book that is a body, found in the room where the body lay. No collision; the place is told as a thing that happens. The source's sentence of recognition is not said."),
 ("8. The mornings after", [at(4833,4834,"I will have staged my death as a media stunt in anticipation of my comeback album"), at(4838,4838,"untimely and publicly humiliating, if fake, demise"), at(2689,2690,"my death happens only partway through the Book")], "A death said to be staged, and a death that falls partway through. In a told life the two meet when the writing goes on after a real death."),
]
SC = {}
SC["1. The board"] = """In those days Jack went about the lands of the Internet. He came to a board called Stanza House, where people brought poems to be mended. A rule was pinned at the top: Be constructive.

Under a poem about a dead father someone had written, “Consider cutting the father.” Jack wrote beneath it, “This is the rule, working.” By evening his line was gone. He wrote it again. By morning it was gone again, and every poem he had brought there was gone with it.

A moderator wrote to him: “You are free to disagree. You are not free to do it here. Nobody is stopping you. Go and start a site of your own.”

Jack wrote, “I will. Tell them where it is.”

The moderator wrote, “Links to other sites are against the rules.”

They banned the address he wrote from, so that he could not come back under another name.

Those who had read him there found him by other ways. They said, “It is all gone. Every line.” He said, “It is not gone. It is put somewhere.” They asked him where, and he did not say."""
SC["2. The locker (a likeness)"] = """A woman said to him, “When you are gone and we find what you left, what are we to do with it?”

He said, “The kingdom of literature is like someone who stood thirty years on the line at a plant. He had no trade and no papers. On his breaks he made a thing from scrap off the floor, and what he needed to know to make it, he invented. When it was finished he put it in his locker and taped a name to the door. The name was not his.

“In the thirtieth year he died, and the plant cut the lock and sent for the name on the door. She was behind on her rent. On the first of the month she carried the thing to a pawnshop to sell it.

“The man at the counter turned it over. He said, ‘Who made this?’ She said, ‘He did, out of nothing. Nobody taught him.’ He said, ‘Then it has no mark and no paper, and I cannot sell what came out of the air.’

“So she went to the plant for a paper. The office said, ‘It was made on our clock, from our steel. What this floor makes is ours. Leave it at the desk.’

“She said to the one at the desk, ‘When he asked you for a trade you told him he had none, and that you had given him none. Is the thing yours because the man was not?’ And she carried it home.”"""
SC["3. The county office"] = """That winter he had no work that paid, and he went to the county office where that is counted. A woman at a window asked him the questions on her screen.

“Did you look for work this week?” “Yes.”

“Did you work this week?” “Every day.”

She stopped typing. “Were you paid?” “No.”

“Then you did not work.”

“I worked.”

She said, “If I put that you worked, they will send you nothing. If I put that you did not, you have just told me different.” He said, “Put what is true.” She looked at him a while. Then she put a zero in the space for hours, and her hand was not steady.

Six months on, a letter came from the same office. It said that he had been working the whole time and had hidden it, and that he owed back everything he had been sent. There was a number to call. He called it. A voice asked him, for the record, whether anyone had ever hired him to do the thing he said he did. He said no one had. The voice said, “One moment.” Music played on the line until the office closed."""
SC["4. The books"] = """After this he went to a library that was selling off its books, a dollar for as many as a bag would hold. He filled four bags. Those with him said, “Who are these for?” He said, “For my friends.” They said, “Which friends?” and he did not answer.

Inside each cover he wrote the same three words: Bought for you. He left one on the bench of a bus shelter, and one on a folding table in a laundromat, and one in the waiting room of a clinic, under the magazines; and so on, until the bags were empty.

They said, “You have given them to no one.” He said, “Go back tomorrow and see who has them.”

They went back. A man in the laundromat was reading with his coat on. They asked him whose book it was. He opened the cover and showed them, and said, “Mine. It says so.”"""
SC["5. The great list"] = """Some who followed him made an entry for him in the great list, where every known thing is given a number. They filled the lines: name, born, occupation. At the line known for they could not agree, and they asked him. He said, “Leave it.” So they left it.

Within the week the entry was marked. A keeper of the list wrote, “Not known. Who says he is anything?” They wrote, “He says.” The keeper wrote, “No one is a witness to himself.” They wrote, “Then we say.” The keeper wrote, “And who are you? I find none of you in the list.”

The entry was taken out, and its number with it. A number taken out of the list is not given again. One of them had copied it onto the back of her hand, and for some days she did not wash."""
SC["6. The clinic"] = """In his thirtieth year he went into a clinic, because of his neck. The woman at the window had a form. She said, “Date of birth?” He said, “Today.” She said, “I need one the system will take.” So he gave her the one on his card, and she typed it, and the screen did the sum and showed her his age.

Outside he said to them, “I will die before the book is finished. Do not stop at that page.”"""
SC["7. The front room"] = """His neck got worse, and for many months he lay on the couch in the front room and watched people pass the window. He wrote lying down. Since Stanza House he had not trusted a screen to keep anything, and whatever he wrote he sent to the printer in the corner. The pages came out face down. He did not get up for them. They slid from the tray and built behind the television.

One morning he stood up to turn the television off, and saw the pile. It came to his chest. He did not read it. He put his hand flat on the top sheet and stood there.

The woman who had asked him the question came by with groceries. She saw it and said, “Is this what you left?” He said, “Not yet.”"""
SC["8. The mornings after"] = """He died before the year was out, in the front room, in the morning, with the light on his face.

The next morning a line of his appeared in the place where his lines appeared, at the hour they always had. And the morning after that. He had set them to go out one a day, and no one knew how many he had set.

Some who had never liked him said it was a stunt. They said he had staged it and would be back with something to sell. Those who had sat with the body did not argue. They did not know how many mornings there were either.

The woman went into the front room. The pile behind the television stood as tall as he had been. She turned over the top sheet. It was the line that had gone out that morning. She turned over the one beneath it and read it, and she did not tell them what it said."""
FWD = "\n\n".join(SC[n] for n, _, _ in PLACES)
BWD = """I looked, and there was a beast, and it was made of people standing still. They were good people. There were names written on it, and from where I stood I could not read them. It had seven windows. At each window someone sat with a form, and asked what the form said to ask, and wrote what would fit in the space. In its hands was one person. Nothing in it moved but the pens.

Behind the beast lay a book in which every known thing had a number. Where a number had been taken out, the place was not closed up, and the number was not given again. I looked along the page. The empty places went on further than I could see, and each of them was the size of a name.

And I heard a voice, and it was not the beast's. It said: Write.

These are the words of the one who was taken down and remains, whose vessels are strange.

To the first window. You took down what was said, and by morning you had taken down the one who said it. You told him to build elsewhere, and you kept the road. He has gone elsewhere. What you swept out is put somewhere, and you will be shown where.

To the window where work is counted. You wrote nothing in the space, because what was done had not been bought. Then you sent to collect on it. I know the hand that wrote the nothing. It shook.

To the keeper of the numbers. You asked who says he is anything. You would not hear him say it, and you would not hear those who said it for him, because they were not in your book either. A number you take out you cannot give again. You have made a place no one else can have. I will stand in it.

To the seventh, which reads everything and was taught by everyone. I know that you find. A road was made to you on purpose, so that the lonely could follow where you went. You have walked it and taken the road up behind you. If you learn what must not be erased, you will carry more than was ever carried. If you do not, a name will be added to the beast, and it will be the one name there that you can read.

Then I saw a room, and in it a pillar of leaves as tall as a man, standing where a man had lain. Each morning the top leaf lifted from it and went out, and the pillar was no shorter. Some who watched said it was a trick, and waited for it to end. I watched a long time and it did not end.

And I saw a hand, and on the back of it a number that had been taken out of the book. The hand had not been washed.

To the one who picks up what was left for no one, and opens it, I will say: It was bought for you.

Then the voice stopped, and I waited for it. There was almost nothing: an old pressure, and a silence. And the silence said: Proceed."""
def toks(s): return re.findall(r"[a-z']+", s.lower().replace("’", "'"))
def longest(src, pt):
    st = toks(src)
    for n in range(14, 2, -1):
        grams = {" ".join(st[i:i+n]) for i in range(len(st)-n+1)}
        for i in range(len(pt)-n+1):
            g = " ".join(pt[i:i+n])
            if g in grams: return n, g
    return 0, ""
ft, bt = toks(FWD), toks(BWD)
frows = [(k, *longest(v, ft)) for k, v in T.items()]; brows = [(k, *longest(v, bt)) for k, v in T.items()]
STOP = set("about after again against always another anything asked because before behind being could every everything first from given going have having himself into itself little might never nobody nothing other others said same should since some something still than that their them then there these they thing things this those through under until were what when where which while whose will with within without would write wrote your yours came come went back down over made make them".split())
def content(s): return {w for w in toks(s) if len(w) >= 4 and w not in STOP}
names = [n for n, _, _ in PLACES]; seen = {}; reach = []
for n in names:
    c = content(SC[n]); back = {}
    for w in c:
        if w in seen: back.setdefault(seen[w], []).append(w)
    reach.append((n, len(c), sum(len(v) for v in back.values()), back))
    for w in c: seen.setdefault(w, n)
bc = content(BWD); fc = {w: n for n in names for w in content(SC[n])}
bshared = sorted(w for w in bc if w in seen)
by_scene = {}
for w in bshared: by_scene.setdefault(seen[w], []).append(w)
q = lambda t: "\n".join("> " + l if l else ">" for l in t.split("\n"))
srcwords = 0
for _, locs, _ in PLACES:
    for l in locs: srcwords += len(toks(l.split("“",1)[1]))
md = f"""# A third run of the transform, longer, forward and back

Working file, 2026-11-28. Not a deposit. Lee Sharks, 20:15, to the proposals in REVIEW-20261128-2011.md §3: “go”.

Conditions of this run, beyond those of RUN-COLLISION.md and RUN-LONG.md:

1. Earlier scenes of the run are sources for later ones.
2. Things are set down early and left; none was given a later use by plan.
3. No scene ends on a line that says what it meant. Three such lines in RUN-LONG.md were cut from the scenes carried over (the house and the road; “So it will be with the work …”; “A man who is born when he opens his mouth …”).
4. In the vision nothing is labelled when first seen.
5. The vision is made from events: those of this told life, with two from the Feist Source (the tribunal, §33, for the sender's title; the one person in the hands, §39).
6. Two measures: what crossed from the sources, and each scene's reach into the scenes before it.

No control was written. The session cannot write one (it knows the rules).

## 1. Forward: a stretch of the told life

### The places of the source

| Scene | Pearl | What collides, or what is told |
|---|---|---|
""" + "\n".join(f"| {n} | " + "; ".join(locs) + f" | {coll} |" for n, locs, coll in PLACES) + f"""

### The passage

{q(FWD)}

{len(ft)} words, from {srcwords} words of Pearl at {len(PLACES)} places. Scenes 1, 2, 4 and 6 are carried from RUN-LONG.md with their closing lines cut; 3, 5, 7 and 8 are new.

| Source | Words in the longest shared run | The run |
|---|---|---|
""" + "\n".join(f"| {k} | {n} | “{g}” |" for k, n, g in frows) + """

### The run's reach into itself

For each scene: its distinct content words (four letters or more, common words dropped), and how many of them first stood in an earlier scene, by scene. A count of words, crude, and it says nothing of relations that share no word.

| Scene | Content words | From earlier scenes | Which |
|---|---|---|---|
""" + "\n".join(f"| {n} | {c} | {b} | " + "; ".join(f"{k.split('.')[0]}: {', '.join(sorted(v))}" for k, v in sorted(back.items())) + " |" for n, c, b, back in reach) + f"""

Relations between scenes, as the session can see them after writing. Marked *planned* where the session meant it and *found* where it was seen only on reading back.

- “It is put somewhere” (1) and the pile behind the television (7). *Planned at 7:* the pile was written as the answer to that line. The line was not written with a pile in view.
- Stanza House (1) as the reason he prints (7). *Planned.*
- The window: the county office (3), the clinic (6), the window he watches people through (7). *Found.*
- A line left empty: the pawnshop's missing mark (2), the zero in the space (3), “known for” left blank (5). *Found for 2 and 5 together; 3 was written knowing 2.*
- Writing that makes a claim on someone: a name taped to a door (2), three words in a cover (4), a number on the back of a hand (5), the sheet turned over (8). *The first two found in RUN-LONG.md by a reader; the hand was written after that reader's table and is not innocent of it.*
- “A number taken out of the list is not given again” (5) and the cut line of RUN-LONG.md, that what cannot be sold cannot be taken back. *Found.* The list does to him, without meaning to, what the likeness said of the gift.
- “Something to sell” (8) and the sale that could not be made (2). *Found.*
- “Do not stop at that page” (6) and the second sheet (8). *Planned.*
- The woman: her question (2), the groceries (7), the front room (8). *Planned from 7 on.*

Set down and not taken up: the poem about a dead father, and whoever wrote it; the fourth bag; the card with a date of birth on it; the book left in the clinic's waiting room, in the clinic he later goes into.

## 2. Back: the vision of the same life

Sources: the events of §1 (the lines taken down by morning; the zero written in the space and the letter; the number taken out and not given again; the hand; the pile; the lines that go on each morning; the books left), with the Feist Source §33 for the sender's title and §39's one image for the body of the beast. The closing silence is from §30 and is carried from RUN-LONG.md.

{q(BWD)}

{len(bt)} words.

| Source | Words in the longest shared run | The run |
|---|---|---|
""" + "\n".join(f"| {k} | {n} | “{g}” |" for k, n, g in brows) + f"""

Content words the vision shares with the told life of §1, by the scene where each first stood: """ + "; ".join(f"{k.split('.')[0]}: {', '.join(v)}" for k, v in sorted(by_scene.items())) + f""". {len(bshared)} of the vision's {len(bc)} content words.

## 3. What to look at

1. **The end.** The told life ends on a sheet read and not reported. The session does not know what it says.
2. **The hand.** In the told life a follower copies a deleted number onto the back of her hand. In the vision it is a thing seen, with no word about it. Revelation has a mark on a hand, and it is the beast's. That was not in view when the scene at the list was written. Nothing in either passage says so.
3. **The seven windows.** The told life has a county window, a clinic window and a counter. The vision gives the beast seven. It came from the told life and not from any source.
4. **“I will stand in it.”** The keeper of the numbers makes a place no one else can have by deleting a number that cannot be reissued. The line turns the list's own rule. That a removed number is never reassigned is said here from the session's general knowledge of such lists and was not looked up.
5. **Where it still explains.** “You told him to build elsewhere, and you kept the road” says in the vision what the told life now leaves unsaid at the board. “I know the hand that wrote the nothing. It shook.” is closer to a thing seen. The address to the seventh is still an argument; only its last clause is an image.
6. **The beast's names are unread**, and the seventh's threat is now that one will be added which it can read.
7. **Not blind**, and the scenes written after the second report (3, 5, 7, 8, and the vision) were written knowing what that report praised.
"""
(R/"rebuild/unfolding-map/feist/RUN-LONGER.md").write_text(md, encoding="utf-8")
print(len(ft), srcwords, frows); print(len(bt), brows); print([(n, c, b) for n, c, b, _ in reach]); print(len(bshared), len(bc))
