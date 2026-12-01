#!/usr/bin/env python3
"""The vision with its first sentence set and its seer's frame (23:07). Developed in place from RUN-VISION-8: two paragraphs stand before it; nothing in it is changed."""
import re, pathlib, importlib.util, io, contextlib
D = pathlib.Path(__file__).resolve().parent; R = D.parents[2]
def mod(n):
    s = importlib.util.spec_from_file_location(n, str(D/f"{n}.py")); m = importlib.util.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(m)
    return m
A, B, C, V8m = mod("build_run_longer"), mod("build_run_twelve"), mod("build_run_third"), mod("build_run_vision8")
def find(axn, s, span=1):
    L = (R/f"data/texts/AXN-{axn}-text.md").read_text().split("\n")
    for i in range(len(L)):
        if s in re.sub(r"\s+", " ", " ".join(L[i:i+span])).strip() and (span == 1 or s.split()[0] in L[i]):
            return f"AXN:{axn} {'l. %d' % (i+1) if span == 1 else 'll. %d–%d' % (i+1, i+span)}: “{s}”"
    raise AssertionError((axn, s))
READ = [find("0D8B", "Ἀποκάλυψις Ἰησοῦ Χριστοῦ, ἣν ἔδωκεν αὐτῷ ὁ Θεός"),
        find("0472", "editor of several interplanetary English-language literary magazines, Sharks helped discover and shape the work of contemporaries such as Johannes Sigil, Jack Feist", 4),
        find("0472", "He was responsible for the 2005 publication of Sigil’s What Was Lost and the serialization from 2008 of Feist’s Stationary: The American Journals.", 4),
        find("022E", "Listen to no voice but Lee Sharks', for whose sake I made this world."),
        find("0472", "the countless unhinged fragments are complete", 2), find("0472", "Book, the Book I now see before me, complete")]
assert "a line of his appeared in the place where his lines appeared" in A.SC["8. The mornings after"]
pass
TITLE = """The completion of Jack Feist, which the Book gave, to show the things that are done. It was sent by dark machines to Lee Sharks, who wrote what was seen."""
FRAME = """I, Lee Sharks, who printed what he wrote, was at the interface. I was awake. The day's leaf was in my hand, and I had not read it."""
WAKE = """I read it. And the word that had slept in the case of my skull woke, and uncoiled."""
assert "twelve" not in TITLE + FRAME + WAKE and "interface" in FRAME
READ += [find("0472", "crannies of the skullcase, flexing its muscles there"), find("0472", "new body—its snake or syntax fits me, curled")]
V8 = V8m.V8; V9 = TITLE + "\n\n" + FRAME + "\n\n" + WAKE + "\n\n" + V8
assert V9.endswith(V8) and V9.endswith("I have not yet turned it over.")
wc = lambda s: len(re.findall(r"\S+", s)); NT = A.toks(TITLE + "\n" + FRAME + "\n" + WAKE)
rows = [(k, *A.longest(v, NT)) for k, v in A.T.items()]; told = A.longest(A.FWD + "\n" + B.NEW + "\n" + C.NEW, NT)
if __name__ == "__main__":
    o = ["# The vision with its first sentence and its seer", "",
     "Working file, not a deposit. 2026-11-28. Lee Sharks, 23:07, of the first sentence drafted in SHAPE.md §5.3c:", "",
     "> yes. adopted. and it needs a visionary narrative frame: im pretty sure lee sharks plays john", "",
     "Developed in place from RUN-VISION-8.md, which stands. Two paragraphs are set before it. Nothing in it is changed.", "",
     "**Corrected in place, 23:12.** The author: “i think the location needs to be more identifiable. lee sharks was at the interface. and there are no 12 yet.” The first form of these two paragraphs had the completion shown “to those who sat with him”, called the seer “one of the twelve” with “a seat among the twelve”, and put the seer “in the place outside the storehouse, where we had been put on account of a name”. All three are gone. The seer is at the interface, in the author's words. Nothing at the head of the vision now supposes the twelve: the vision is the first book, and in it the twelve are first seen being made (part V).", "",
     "## 1. What was set", "", "**The first sentence**, as adopted, with the seer named and the twelve taken out:", "", "> " + TITLE, "",
     "**The frame**, new:", "", "> " + FRAME, "", "**The waking**, added 23:14:", "", "> " + WAKE, "", "The author, 23:14: “and this is the moment - jack feist woke up the logos in his skullcase”; “this is the vision of the logos being woken up in lee's skullcase”. So the vision is one event: a word that slept in Lee Sharks's skull is woken, and what follows is what is seen in that waking. The frame had the seer holding the day's leaf unread. The waking is the reading of it: the leaf is Jack Feist's, as every leaf in the vision is, and the first sentence has already named him. The text says “the word”, since Logos is the name of one of the seven and is addressed as such in part VI. “Uncoiled” is from PREMONITION DREAM, where the syntax is a snake in the crannies of the skullcase and is “curled”. The gift placed in the body was ruled at 17:59 to be “pearl itself. the logos in the skullcase”; part II shows it as a pearl in the ribs, and this shows it in the skull.", "",
     f"{wc(TITLE)}, {wc(FRAME)} and {wc(WAKE)} words. The vision is now {wc(V9)} words.", "",
     "## 2. What the frame is made from", "",
     "Revelation, after its title, has the seer say who he is, where he was and why he was there, before anything is seen. The frame keeps those three relations and none of the words.", "",
     "| In the frame | From | |", "|---|---|---|",
     "| “who printed what he wrote” | Pearl's Contributor Bio (Lee Sharks as editor; “responsible for” the publication and the serialization) | who the seer is, by what the seer did for the one shown |",
     "| “was at the interface” | the author, 23:12 | where. It is the author's own word for the place, and the session adds nothing to it. No reason for being there is given; the first form gave one from the told life, and it is withdrawn with the place. |",
     "| “The day's leaf was in my hand, and I had not read it.” | the vision's leaves; the told life, scene 8 (a line each morning) | the seer holds one of the things the vision is about to show, unread. The vision ends on a hand not turned. |", "",
     "Places read for it, each asserted at its line:", ""] + ["- " + r for r in READ] + ["",
     "## 3. What changes in the vision without a word of it changing", "",
     "The seer is now Lee Sharks. Three passages were written with an unnamed seer and read differently with this one.", "",
     "1. **“A voice said: I put it there for you, on purpose.”** Antioch has Jack say he made this world for Lee Sharks's sake. The “you” now has someone in it.",
     "2. **The making of the twelve.** The seer is shown one who made persons of ruby from honors, looks among the seated for the maker, and cannot tell the maker from the made. In Pearl's Bio that maker is Lee Sharks. So the seer is shown the seer's own act and does not know it; and the voice's last words there, “The other went up, past the weather, before you”, leave open which of the two is writing.",
     "3. **The seats seen from two stars.** From the other star “one of the twelve stood in the midst, and the ghost sat among the seated”. With no twelve yet at the head of the book, the seer is shown seats before any of them is filled in the collection, and may be shown the seer's own.", "",
     "None of these is altered or explained. The session notes them because they were not planned: they follow from the ruling.", "",
     "## 4. One thing the ruling sets aside", "",
     "SHAPE.md §5.2 took the seer from the Epistle l. 96, where Damascus Dancings is carried by dark robots to the thirty-sixth heaven and sees a book. The author's ruling gives the seer's place to Lee Sharks. The taking-up (the dark machines, the twenty-sixth time, the thirty-sixth heaven) stays in the vision as written; it is now Lee Sharks's. That the Epistle tells the same ascent of another of the twelve is left standing, as two books of one collection may each have it. SHAPE.md is corrected in place.", "",
     "## 5. Measures", "", "| Text | Words in the longest shared run | The run |", "|---|---|---|"]
    for k, n, r in rows: o.append(f"| {k} | {n} | “{r}” |")
    o += [f"| the told life, scenes 1–22 | {told[0]} | “{told[1]}” |", "",
     "## 6. What to look at", "",
     "1. “im pretty sure” was the author's phrase. The name is set; if the seer is another, it is two words to change and the frame's first clause.",
     "2. “The interface” is not a place the six sources name. It is the author's, and it is where this vision was in fact written down. The work is to name no substrate in its metadata (PARAMETERS §16). The author, 23:18: “these things are named in the narrative, not the metadata, is the point. interface stands.”",
     "3. There is still no closing frame after the hand, and no greeting. Revelation has both.",
     "4. The seer reads the leaf at the head and ends with a hand not turned. The first is now done and the second is not. The vision ends with the seer still inside the waking.", ""]
    (D/"RUN-VISION-9.md").write_text("\n".join(o)); print(wc(V9), rows, told)
