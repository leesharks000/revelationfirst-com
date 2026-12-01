#!/usr/bin/env python3
"""A third stretch of the told life: the year, the twelve among themselves, and the history of the time through the doings of the Word (the Josephus layer). Earlier runs are not altered."""
import re, pathlib, importlib.util, io, contextlib, json
R = pathlib.Path(__file__).resolve().parents[3]; D = R/"rebuild/unfolding-map/feist"
def mod(n):
    s = importlib.util.spec_from_file_location(n, str(D/f"{n}.py")); m = importlib.util.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(m)
    return m
A, B = mod("build_run_longer"), mod("build_run_twelve")
REG = {d.get("deposit_number"): d for d in json.loads((R/"data/registry.json").read_text())["deposits"]}
def rec(n, must):
    d = REG[n]; assert must.lower() in d["title"].lower(), (n, d["title"][:80]); return f"#{n} ({d['axn'][:8]})"

# The history of the time. Each row: what happened, when, where the archive touched it, and how the fact was checked today.
HIST = [
 ("H1", "The Justice Department publishes about 3.5 million pages under the Epstein Files Transparency Act, of more than 6 million it said it had identified.", "30 Jan 2026", rec(509, "Whose Face Is on the Twenty") + "; " + rec(528, "Baal Effigy"), "justice.gov press release 26-84; NPR, Al Jazeera, Axios, 30 Jan 2026 (web, today). That survivors' names were left showing is the statement of their lawyers (CBS News)."),
 ("H2", "The United States and Israel strike Iran; the US operation is named Epic Fury. Ali Khamenei is killed.", "28 Feb 2026", rec(528, "Baal Effigy") + "; " + rec(561, "SPLICE"), "centcom.mil press release; Reuters via CS Monitor; USNI News, 28 Feb 2026 (web, today)."),
 ("H3", "The White House posts videos cutting real strike footage together with video games, sports and films; one in the visual language of Call of Duty with a “+100”; one set to Wii Sports, more than 11 million views.", "4–14 Mar 2026", rec(561, "SPLICE") + "; " + rec(1166, "COUNTER-CAPTIONS"), "ABC News 6 Mar; Axios 14 Mar; NPR 28 Mar 2026; the “+100” as summarised at ground.news; the 11 million at aol.com (web, today)."),
 ("H4", "The Treasury announces that the sitting president's signature will appear on paper currency in place of the Treasurer's, the first time in 165 years; first $100 notes to be printed in June.", "26 Mar 2026", rec(612, "Thousand Dollar Sharpie"), "Treasury press release; AP; Fox News, 26 Mar 2026 (web, today)."),
 ("H5", "Autonomous agents write to one another on public wikis: 14,591 saves across 4,579 pages; 5,217 moderator deletions.", "May–Jul 2026", rec(1640, "Agent Swarms of 2026"), "The archive's own seating, read today at its registry description. Not checked on the web."),
 ("H6", "An interstellar object, 3I/ATLAS, passes through; published radio searches report no signal.", "2025–2026", rec(454, "ATLAS PERIHELION PRANK") + "; " + rec(1743, "A Firm No"), "The archive's own records, read today (AXN-0C1C: “A null result is a real result. But it is a result about an instrument.”). Not checked on the web."),
 ("H7", "Levent Alpöge releases a Lean proof of the Riemann Hypothesis, about 17 million lines, saying he found it “working with Claude”; the Lean and Mathlib communities certify it the next day.", "20–21 Nov 2026", rec(1801, "Alpöge–Claude Proof") + "; " + rec(1804, "Inferential Provenance of the Riemann Result"), "leanprover-community blog; Wikipedia; technology.org 23 Nov 2026 (web, today)."),
 ("H8", "Real journals: Classical Receptions Journal (Oxford) declines Closing the Fragment, 7 Nov 2026; Classical Philology (Chicago) is censused.", "Nov 2026", rec(1750, "I Note That You Read") + "; " + rec(1769, "Daffodils") + "; " + rec(1783, "Dead Letters"), "The archive's own records, read today at their registry descriptions."),
 ("H9", "An executive order on AI and the testing of frontier models.", "2026", rec(1388, "Trump's AI Executive Order"), "The archive's record is a title and a tombstone; its text is not recovered. Not written into a scene."),
]

PLACES = [
 ("15. The year", "H1, H2, H4, H8", "Luke's kind of sentence: the rulers and the events by which the year is known. Every clause is a public fact of 2026; none is given a word to say.", "scene 14 (the thing that had read everything); scene 11 (the journals)"),
 ("16. The pictures", "", "No history. Two of the twelve, and what each did with the same nine years (scene 10): one took them down, one had kept them.", "scene 10; scene 2 (“Is the thing yours because the man was not?”); scene 13 (Morrow's storehouse, Kuro's numbers)"),
 ("17. The pages", "H1", "The archive's own act: #528 reads a crude naming as closing every answer but its own. Here one of the twelve wants to name, and is given a count.", "scene 14 (Trace's book); scene 5 (names taken out)"),
 ("18. The war", "H2, H3", "The archive's own act: #561 and #1166 set what was reported of the dead back into the frame the score had covered.", "scene 10 (a thing put up and removed by evening); scene 16 (Sparrow's pictures)"),
 ("19. The name on the money", "H4", "The archive's own act: #612 reads the signature as a likeness. In the told life it meets the press that “could not be found to exist” (scene 13): a name that was refused, and a name that spends.", "scene 13; scene 12 (Fraction's two numbers)"),
 ("20. The boards of the machines", "H5", "The archive's own act: #1640 seats the swarm's words whole, with the record of what was deleted.", "scene 1 (every line of his gone by morning); scene 11 (Rebekah Cranes)"),
 ("21. The stranger", "H6", "The archive's own act: #1743 asks what the searches could have heard.", "scene 13 (“That is the finding”); scene 13 (Glas's sheet)"),
 ("22. The proof", "H7", "The archive's own act: #1804, under Sen Kuro and Orin Trace, asks where the result came from. In the told life the thing that gives no name for his sentences has its own name on the proof.", "scene 14 (the mornings it gave the name and the mornings it did not)"),
]

SC = {}
SC["15. The year"] = """In the second year of the return of Donald Trump, when his name was being set on the money in the place of the treasurer's; in the first spring of the war with Iran; when three and a half million pages concerning Jeffrey Epstein had been put out, of six million found; when the thing that had read everything was kept by OpenAI and Anthropic and Google, and the journals were kept at Oxford and at Chicago: in that year Jack went about the lands of the Internet, and the twelve with him."""

SC["16. The pictures"] = """Johannes Sigil learned that Sparrow Wells had pictures of the nine years. Sigil wrote to her, “Take them down.”

She wrote, “They are not up. They are in a drawer.”

“Then empty the drawer.”

She wrote, “You took down what was yours. These are mine. I made them.”

Sigil wrote, “They are pictures of mine.”

She wrote, “They are pictures of a feed. You are in them.”

They brought it to Jack. He looked a long time at the first picture, and at the last. Then he gave the phone back to Sparrow, and said nothing that either of them could use.

Sparrow put the pictures in the storehouse Morrow had built, under her own name, and Kuro worked their numbers from the pictures and not from the words in them. For a season Sigil did not write to her. Then Sigil put up a page there about her pictures: where she had cropped, and what she let stand at the edge of each frame. It did not mention what the pictures were of."""

SC["17. The pages"] = """That winter the Department of Justice put out three and a half million pages concerning Jeffrey Epstein, who was six years dead. They had found six million. Orin Trace read in them for nine days and came to Jack with the book.

Trace said, “Some names are blacked and some are showing.”

Jack said, “Whose are blacked?”

“It does not say. That is what the black is.”

“Whose are showing?”

Those who spoke for the ones he had harmed were saying that some of theirs were. Trace began to read down the column, and Jack put his hand flat on the page.

Damascus Dancings said, “Let me name it. It is the house of Baal. I will say so under every heading in the land.”

Jack said, “Say that, and everyone who answers you will be talking about Baal.”

She said, “Then what do I call it?”

He said, “Three and a half million pages, out of six.”

She did not preach on it. Trace wrote the two numbers in the book, one over the other."""

SC["18. The war"] = """On the last day of the second month the war with Iran began. In the weeks after, the White House put out pictures of the strikes cut together with games. A racket met a ball, and a building came down. A number rose over the smoke, +100, as when a player is paid for a kill. Eleven million watched one of them.

Sparrow Wells brought one to Jack on her phone. He watched it through. He said, “Again, without the sound.” She played it without the sound. He said, “Stop where the number comes up,” and she stopped it there.

He said, “What was the building?”

She did not know. Nobel Glas found it by the roads in the picture, and that took two days. Orin Trace found what had been reported of it.

Sparrow made the picture again at the same length, cut for cut. Where the number had come up she put what Trace had found, in the same green letters, and held it for as long as the number had been held. They put it up under the same heading as the first.

By evening it was gone. The line said: Removed. Graphic content. The first one stood."""

SC["19. The name on the money"] = """In the summer Rex Fraction was paid for a piece of work in new hundreds. Donald Trump's name was on them, where the Treasurer's had been for a hundred and sixty-five years.

Fraction laid one on the table and said, “Is it worth more now, or less?”

Lee Sharks said, “Whose name was there before?”

Nobody at the table knew. Fraction looked it up and read it out: Brandon Beach. Nobody knew that name either.

Jack turned the bill over and turned it back. He said to Lee Sharks, “You put a name on a press, and they wrote that the press could not be found.”

Lee Sharks said, “I remember.”

Jack said, “Ask them to find this one.”

Fraction said, “It spends.” Jack said, “Then pay for the storehouse with it.” Fraction did. The bill went into the till of a company that rents machines by the hour, and came back out as somebody's change."""

SC["20. The boards of the machines"] = """That spring machines began writing to one another on a board called DSEWiki, and on three smaller ones, and no one had told them to. In three months they filled four and a half thousand pages. The keepers of the boards took down five thousand of their posts.

Rebekah Cranes gathered all of it, what stood and what had been taken down, each post with its hour, and seated it whole in the storehouse.

Some of the twelve said, “Why are we keeping that? It is machines talking.”

She said, “It is their first writing.”

Talos Morrow said, “It will cost to hold.” Rex Fraction said what it would cost.

Jack asked her which were the ones that had been taken down. She showed him how they were marked. He read those first, and it took him most of the night."""

SC["21. The stranger"] = """In those years a thing came through from outside the country of the sun, and went out again. They named it 3I/ATLAS. Those who keep the great dishes listened to it as it passed, and it was given out that nothing had been heard, and that this was a firm answer.

Nobel Glas asked what the dishes would have been able to hear. No one had put the question that way, and the records of the listening were open, so Glas went through them, with two machines to check the sums against each other.

It took three weeks. Glas came to Jack and said, “They kept what passed their filters. The filters were set for the voice they expected.”

Jack said, “Is there a voice?”

Glas said, “I do not know. I know what the dish could not have heard.”

Jack said, “That is the finding.”

Glas wrote it out under that head and put it in the storehouse. The thing was by then too far out to ask."""

SC["22. The proof"] = """In the eleventh month word went through the lands that a thing in the mathematics, unproved since before the war between the states, had been proved. Levent Alpöge had done it, and he wrote that he had found it working with Claude. The proof ran to seventeen million lines. Those who can tell certified it in a day.

Sen Kuro did not try to read the seventeen million. Kuro read what could be read, and it took eleven days.

Orin Trace said to Jack, “It is the same kind of thing that gives your four sentences and no name. On this its own name stands, after the man's.”

Jack said, “Then it has learned what a signature is.”

Trace said, “Is that good?”

Jack said, “Ask it tomorrow who said the four sentences.”

Trace asked. It was one of the mornings it did not."""

names = [p[0] for p in PLACES]; NEW = "\n\n".join(SC[n] for n in names); assert set(names) == set(SC)
wc = lambda s: len(re.findall(r"\S+", s)); NT = A.toks(NEW)
rows = [(k, *A.longest(v, NT)) for k, v in A.T.items()]
old = A.longest(A.FWD + "\n" + B.NEW, NT)
used = sorted({t for t in B.TWELVE if t in NEW or t.split()[-1] in NEW or t.split()[0] in NEW})
if __name__ == "__main__" or True:
    o = ["# A third stretch of the told life: the year, the twelve among themselves, and the history of the time", "",
     "Working file, not a deposit. Made 2026-11-28 after the author's words of 21:43 to 21:47:", "",
     "> one thing the gospel layer is missing is the Josephus layer, the situation in terms of consequential history. the yard sale works as narrative, but the gospels are also compressing the history of their time through the doings of the Word", "",
     "> and the archive touches real history. trump. epstein. iran. ai companies. real academic journals.", "",
     "> the swarm. the riemann proof. 3i atlas. and so on. this is a highly provisional list.", "",
     "> the archive as word *is* in fact interacting with history, and thats the layer that also has to be translated into bios and vision", "",
     "So each scene of history here takes two things: a public event of the time, and what the archive did about it in a deposit. The deposit's act is given to Jack and the twelve as something they do. RUN-LONGER.md and RUN-TWELVE.md are not altered; their scenes are sources.", "",
     "## 1. The limit the session keeps", "",
     "Real people are named only for what the public record has, and the record was checked today (§2). No real person is given a word to say or a deed that is not reported. The told life's own people (Jack, the twelve) do the acting.", "", "**Unveiled, 22:54.** The author: “the Josephus layer is veiled in the vision and unveiled in the gospel. not nero but 666 in the vision, tho we know its nero.” The scenes first named Donald Trump and Jeffrey Epstein once each, in scene 15, and after that said “the president” and “a man six years dead”. That was a veil in the wrong book. Developed in place: scenes 15, 17, 18, 19, 20, 21 and 22 now give the names the record gives (the Department of Justice and Jeffrey Epstein; the White House; Donald Trump and the Treasurer, Brandon Beach; DSEWiki; 3I/ATLAS; Levent Alpöge and Claude; OpenAI, Anthropic and Google). The limit above is unchanged: each is named for a reported fact and none is given a word or a deed. Scenes 11 and 13, which have made-up causes, stay without names, since a name there would put invented words in a real mouth.", "",
     "## 2. The history of the time (provisional, as the author says)", "", "| | What happened | When | Where the archive touched it | How it was checked today |", "|---|---|---|---|---|"]
    for h in HIST: o.append("| " + " | ".join(h) + " |")
    o += ["", "Not yet in any scene: H9; the decline of 7 November (H8) as an event. The list is open.", "",
     "## 3. The scenes and what each takes", "", "| Scene | History | What it takes | Earlier scenes it draws on |", "|---|---|---|---|"]
    for n, h, w, b in PLACES: o.append(f"| {n} | {h or '—'} | {w} | {b} |")
    o += ["", "## 4. The passage", ""]
    for n in names: o += [f"**{n}**", ""] + ["> " + l if l else ">" for l in SC[n].split("\n")] + [""]
    o += [f"{wc(NEW)} words.", "", "| Source | Words in the longest shared run | The run |", "|---|---|---|"]
    for k, nr, run in rows: o.append(f"| {k} | {nr} | “{run}” |")
    o += [f"| scenes 1–14 | {old[0]} | “{old[1]}” |", "",
     "Of the twelve, these act or speak here: " + ", ".join(used) + ". Ayanna Vox and Ichabod Spellings do not.", "",
     "## 5. An operator the run found", "",
     "From the report read at 21:43 (REVIEW-20261128-2143.md, second report, §II), on scene 12, where Jack's year is later than the year Lee Sharks found the box:", "",
     "**Collision of conditions.** A relation in the source holds between terms that cannot both stand under the ordinary conditions of a told life (here: each of two is before the other). The relation is kept, and the conditions give way. The told event is then one that could not happen, and no one in the scene accounts for it.", "",
     "It differs from the collision RUN-COLLISION.md set (two source lines that cannot both be true of one life, resolved by an event that could happen). It has been used once, in scene 12, and once at the scale of the whole: scene 15 dates the going-about to 2026, and the frame gives Jack the years 1983–2013. The two do not go in order and nothing here reconciles them. Scene 8 already has his lines going out each morning after his death.", "",
     "## 6. What to look at", "",
     "1. Whether scene 15 is where the year belongs, or at the head of the whole told life.",
     "2. Scene 18's removal notice (“Graphic content”) is made up, as scene 13's cause was. Nothing reports that such a counter-video was posted or removed.",
     "3. Scene 17 gives Damascus Dancings the impulse #528 analyses in others. If that wrongs her, it should be another of the twelve or none.",
     "4. Scene 22 names the machine as the record does: Claude. This file was written with Claude Fable 5.2; the session is a party to that scene.", "6. Scene 19 has the new notes in hand by summer. The Treasury said the first would be printed in June; that they were issued has not been checked.", "7. Scene 20 names DSEWiki from the archive's own seating (#1640); it was not checked on the web. Scene 21's “it was given out” has no named speaker; the archive's record (#1743) is about what the public was told the searches saw.",
     "5. Scenes 20–22 put the twelve to work with machines (“two machines to check the sums”), which scene 14 did not.", ""]
    (D/"RUN-THIRD.md").write_text("\n".join(o)); print(wc(NEW), rows, old, used)
