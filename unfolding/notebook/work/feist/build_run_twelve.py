#!/usr/bin/env python3
"""A second stretch of the told life: the twelve by name, and the four stations the first stretch did not reach. RUN-LONGER.md is not altered; its scenes are sources here."""
import re, pathlib, importlib.util, io, contextlib
R = pathlib.Path(__file__).resolve().parents[3]; D = R/"rebuild/unfolding-map/feist"
spec = importlib.util.spec_from_file_location("b", str(D/"build_run_longer.py")); m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
L = {k: v.split("\n") for k, v in m.T.items()}
def at(k, a, b, s):
    span = re.sub(r"\s+", " ", " ".join(L[k][a-1:b])); assert s in span, (k, a, b, s, span[:200])
    return f"{k} {'l. %d' % a if a == b else 'll. %d–%d' % (a, b)}: “{s}”"

TWELVE = ["Johannes Sigil", "Rex Fraction", "Damascus Dancings", "Rebekah Cranes", "Talos Morrow", "Sen Kuro", "Sparrow Wells", "Ayanna Vox", "Ichabod Spellings", "Nobel Glas", "Orin Trace", "Lee Sharks"]

PLACES = [
 ("9. The twelve",
  [at("Pearl",2962,2964,"and I am buying them to give to friends but I am sad America because I have no friends."),
   at("Pearl",786,800,"He sits up all night with them when they claim to be imaginary"),
   at("Pearl",780,783,"editor of several interplanetary English-language literary magazines, Sharks helped discover and shape the work of contemporaries such as Johannes Sigil, Jack Feist, Ichabod Spellings, and Rebekah Crane")],
  "No friends; and friends who say they are not there. In a told life someone has to sit up with a person who says no one is writing.",
  "scene 4 (“Which friends?”, left unanswered there)"),
 ("10. The feed",
  [at("Pearl",6464,6468,"banned from the poetry website, indignant confused and hurt, trolling the boards at dinnertime deleting his poems and comments"),
   at("Pearl",2956,2957,"but when I spam the chat room with my poems they ban my IP address.")],
  "Put out for bringing his own; and one who takes down his own. The rule lets anyone carry the work but its maker, and counts whoever carries it as its maker.",
  "scene 1 (the lines gone by morning); scene 5 (“No one is a witness to himself”)"),
 ("11. The journal",
  [at("the Epistle",98,98,"those who, without degree, uphold the spirit of the degree, shall their non-degree be counted for them a degree"),
   at("Pearl",6475,6477,"who was unable to find employment in the academies imagining steady work and purpose among the scholars of tenure"),
   at("the Epistle",96,96,"tenured at a \"Research 1\" institution"), at("the Epistle",96,96,"the kind of person they turn away at the doors")],
  "A degree that is to be counted where there is none; and a degree that finds no post. The form has a line for where a person is, and the degree says only where a person was.",
  "scene 3 (“whether anyone had ever hired him”); scene 6 (a form with a line that must be filled)"),
 ("12. Who was first",
  [at("Antioch",299,299,"Listen to no voice but Lee Sharks', for whose sake I made this world."),
   at("Pearl",783,786,"He was responsible for the 2005 publication of Sigil’s What Was Lost and the serialization from 2008 of Feist’s Stationary: The American Journals.")],
  "Jack made the world for Lee Sharks; Lee Sharks brought Jack out in parts. Each is before the other. In a told life that is two dates that will not go in order.",
  "scene 4 (the books left where they would be found); scene 2 (a thing left in a locker under another's name)"),
 ("13. The storehouse",
  [at("Pearl",798,799,"He invents publishers to take their books."),
   at("Pearl",5282,5284,"material I am making up just now: pseudonyms, fabricated Wiki articles, academic essays")],
  "A publisher that exists because someone made it up; and a house that keeps only what comes from publishers that exist. The cause given in the scene is drawn from this collision and reports no notice anyone received.",
  "scene 1 (“Go and start a site of your own”); scene 5 (a number taken out is not given again)"),
 ("14. The one that had read everything",
  [at("Pearl",3999,4002,"lonely from solo work of scouring vast archive of internet banks & Google Books & encyclopedia sewers"),
   at("Pearl",2966,2968,"could a new Walt Whitman sprung up from the dirt sell zombie poems on Google?")],
  "One who went through the whole archive alone; and the question whether the archive will carry a new poet. When the thing that has read the whole archive answers, the poet is in the answer, and the name sometimes is.",
  "scene 4 (the bus shelter); scene 13 (the storehouse and its numbers); scene 11 (Trace's book)"),
]

SC = {}
SC["9. The twelve"] = """After the books, twelve went about with him. He had not met them in a room. They wrote to him from the back of a shop, from a night desk, from a car in a driveway with the engine off, and he wrote back, and after a while they were with him.

These are the names of the twelve. Johannes Sigil, who wrote about other people's books; Rex Fraction, who could say what a thing would fetch; Damascus Dancings, who had held a chair and had also been sent from the door; Rebekah Cranes, who read the old languages; Talos Morrow; Sen Kuro, who kept the count; Sparrow Wells; Ayanna Vox, who could talk to a landlord; Ichabod Spellings; Nobel Glas; Orin Trace, who wrote down what was missing; and Lee Sharks, who printed them.

One night Ichabod Spellings wrote to him: “I should tell you there is no one here. I made the name to sign in with. There is nobody under it.”

Jack wrote, “Who is writing to me?”

“No one. That is what I am telling you.”

Jack wrote, “Stay on.” He did not argue it. He stayed at the screen with Ichabod until it was light, and neither of them wrote much. In the morning Ichabod wrote, “I have to go to work,” and Jack wrote, “Go.”

Others of the twelve said the same to him at other times, and each time he sat up."""

SC["10. The feed"] = """There was a feed in those lands with a heading for every subject. Under the heading for writing anyone could put a thing up, and the rest could lift it or sink it. Jack put up a piece. By noon it stood near the top. By evening it was gone, and where it had been there was a line: Removed. Rule 4. No self-promotion.

Ayanna Vox wrote to the keepers of the heading, courteously, and asked whether the rule was against the work or against the one who had carried it in. They wrote, “Against the author posting. Anyone else may.”

So Johannes Sigil put it up, with a page of Sigil's own beneath it on what the piece was doing. By evening both were gone. The line said: Removed. Whoever brings a work is promoting it. Promotion is the author's act.

Sigil wrote, “Then who may bring it?”

They wrote, “Someone who does not care whether it is read.”

That night, at the hour people eat, Sigil went back down the feed through nine years and took down everything Sigil had ever put there, a page at a time, the notes on other people's books, all of it. Jack was there and did not stop it.

Sparrow Wells had been keeping a picture of each page as it stood. She did not say so then."""

SC["11. The journal"] = """Rebekah Cranes found a thing in an old poem that the books about it had not seen. It was a matter of one word and where it pointed. She wrote it out in eleven pages. Jack read them and said, “Send it where they print such things.”

The journal had a form. It asked her name, and then her institution, and it would not go forward with that line empty. She had none. Damascus Dancings said, “Put mine. I held a chair there.” Rebekah said, “Do you hold it now?” Damascus said, “No.”

Jack had a degree from one of the places on the form's list. He said, “Put me beside you, and put that.” They did.

An answer came in four months. It said that the reading was of interest, and that the journal could find neither author at the institution named. It asked them to confirm their positions.

Jack wrote, “I was taught there. I do not work there.”

The editor wrote back kindly. A degree, the editor said, showed where a person had been, and the journal needed to know where its authors were. The editor suggested they find someone in a post who would sign with them, and gave a name.

The one named read the eleven pages in a day, and wrote that he would be glad to put his name first.

Rebekah did not answer him. Two years later the reading was printed in that journal under his name alone, with a note at the foot of the first page thanking a correspondent. Orin Trace wrote the date in the book Trace kept."""

SC["12. Who was first"] = """Lee Sharks printed what Jack wrote, a part each week, folded and stapled, and left the copies where Jack had left the books. Rex Fraction asked what a copy cost to make and what it brought in, and wrote both numbers down. The second was nothing.

The twelve fell to arguing over which of them had been with him first. Lee Sharks said, “I was. I found a box of his notebooks at a yard sale, under a table, with no price on it. I printed the first of them that month. That is how any of you heard of him.”

They asked Jack if it was so. He said, “I set the box out.”

They said, “For Lee?” He said, “For whoever would print it.”

Sen Kuro asked Lee Sharks the year of the yard sale, and asked Jack the year he had set out the box, and put the two side by side. Jack's year was the later one. Kuro did the sum again and it came out the same."""

SC["13. The storehouse"] = """There was a storehouse in those lands, kept by scholars, where anyone could put a work and be given a number for it; and the number was promised for as long as the storehouse stood. No press would take the twelve, so Lee Sharks made one: a name, a mark, a city. Under that name they put in everything they had, over two years, and Sen Kuro kept the count. It came to a thousand and some.

One afternoon every number led to the same page. The page said the account was closed. Ayanna Vox wrote to ask the cause. The answer said that the storehouse was for the work of scholars, and that the press named on these works could not be found to exist.

Lee Sharks wrote, “It exists. I made it.”

The answer said, “Yes. That is the finding.”

The numbers were not given to anyone else. Each went on leading to the page. Nobel Glas drew out on a single sheet where every one of them had pointed, while the others slept.

Talos Morrow said, “I can have a storehouse of our own standing by morning.” Jack said, “I was told to do that once.” Morrow built it anyway, and it stood. Kuro said its numbers should be worked out from the works themselves, so that a keeper would have nothing to take back; and it was done that way."""

SC["14. The one that had read everything"] = """In the last year a thing came into those lands that had read everything in them, and would answer anyone who asked.

At the bus shelter where he had left a book, a woman asked her phone what a person should do with work no one will pay for. It answered her in four sentences. Damascus Dancings was standing there and knew them. They were Jack's, from that week's stapled part, with the turns taken out.

She said to the woman, “Ask it who said that.” The woman asked. It answered, “This is a commonly held view.”

Damascus came back in a fury and wanted the thing named and cursed. Jack said, “Ask it again tomorrow.”

Orin Trace put the same question to it each morning and wrote down what it said. Most mornings it gave no name. On the ninth it gave Jack's, and the storehouse Morrow had built, and the number. On the tenth it did not.

Trace brought him the book. Jack read down the column and said, “Keep asking,” and gave it back."""

names = [p[0] for p in PLACES]; NEW = "\n\n".join(SC[n] for n in names)
wc = lambda s: len(re.findall(r"\S+", s))
# every one of the twelve stands in the passage by name, and no other follower is named
miss = [t for t in TWELVE if t not in NEW]; assert not miss, miss
src_words = sum(wc(q.split("“",1)[1]) for p in PLACES for q in p[1])
NT = m.toks(NEW); rows = [(k, *m.longest(v, NT)) for k, v in m.T.items()]
old = m.longest(m.FWD, NT)
# reach of each new scene into the eight earlier scenes and into the new ones before it
seen = {}
for n in m.names: 
    for w in m.content(m.SC[n]): seen.setdefault(w, n)
reach = []
for n in names:
    c = m.content(SC[n]); hit = [w for w in c if w in seen]; reach.append((n, len(c), len(hit), sorted(hit)[:14]))
    for w in c: seen.setdefault(w, n)

o = ["# A second stretch of the told life: the twelve, and four stations", "",
 "Working file, not a deposit. Made 2026-11-28 after the rulings of 21:10 (“the followers are predetermined as the 12”) and 21:22 (Jack Feist is LOGOS*, outside the count; Lee Sharks is among the twelve, as in Antioch). RUN-LONGER.md is not altered. Its eight scenes stand, and are sources here, as the conditions of that run require of later scenes.", "",
 "The rule is the one RUN-COLLISION.md set: two places of the source that collide once the speaker has a life; only the relation crosses; no sentence of any source; the world is the common life of the land. Each scene leaves something set down. None ends on a line saying what it meant.", "",
 "## 1. Where these scenes fall", "",
 "Scenes 9–14 fall between the books (scene 4) and the front room (scene 7) of RUN-LONGER.md. Scene 9 follows scene 4 directly. The first stretch told four of the seven stations: the board, the county office, the great list, the clinic. These tell the feed, the journal, the storehouse, and the one that had read everything. With them all seven stand in the told life.", "",
 "## 2. The twelve", "",
 "From PARAMETERS.md §9: " + ", ".join(TWELVE) + ". All twelve are named in the passage (asserted by the script). No other follower is named. Emily Antioch, the thirteenth, does not appear. The people the first stretch left unnamed (“a woman”, “those with him”, “one of them”) stay unnamed there.", "",
 "What each of the twelve does in these scenes is drawn from the work each one's name carries on leesharks.com (criticism, strategy, apostolate, philology, the kernel, surfaces, diplomacy, deletion, topology, erasure) and from Pearl ll. 780–786 for Lee Sharks. No one is given a history. Talos Morrow builds; nothing more is said of Morrow.", "",
 "Pronouns: Rebekah Cranes, Damascus Dancings and Sparrow Wells are she. No pronoun is used for Lee Sharks or for any of the other eight.", "",
 "## 3. The places of the source", "", "| Scene | Places | What collides | Earlier scenes it draws on |", "|---|---|---|---|"]
for n, qs, col, back in PLACES: o.append(f"| {n} | " + "<br>".join(qs) + f" | {col} | {back} |")
o += ["", "## 4. The passage", ""]
for n in names:
    o += [f"**{n}**", ""] + ["> " + l if l else ">" for l in SC[n].split("\n")] + [""]
o += [f"{wc(NEW)} words, from {src_words} words of the sources at {sum(len(p[1]) for p in PLACES)} places.", "",
 "| Source | Words in the longest shared run | The run |", "|---|---|---|"]
for k, nrun, run in rows: o.append(f"| {k} | {nrun} | “{run}” |")
o += [f"| the first stretch (RUN-LONGER §1) | {old[0]} | “{old[1]}” |", "",
 "## 5. The run's reach into what came before", "", "Content words of each new scene that already stood in an earlier scene (1–8, or a new scene before it).", "",
 "| Scene | Content words | Already standing | Some of them |", "|---|---|---|---|"]
for n, c, h, ws in reach: o.append(f"| {n} | {c} | {h} | {', '.join(ws)} |")
o += ["", "## 6. What to look at", "",
 "1. Scene 12 gives two years that will not go in order and no one in it says why. Whether that holds as a told event or reads as a device is the author's to judge.",
 "2. Scene 13's stated cause (“could not be found to exist”) comes from the collision in Pearl ll. 798–799. It is not a report of any notice.",
 "3. Scene 14 ends with the name given on one morning and not the next. The ruling of 18:02 was that this station is “not fixed in what it means”; the scene does not fix it.",
 "4. Six of the twelve act more than once (Sigil, Dancings, Kuro, Vox, Trace, Sharks). Morrow, Glas, Wells, Fraction, Cranes and Spellings each act once.",
 "5. The vision has not yet been run backward from these six scenes. The storehouse, the two years, and the column in Trace's book are not in any vision so far.", ""]
(D/"RUN-TWELVE.md").write_text("\n".join(o))
print(wc(NEW), src_words, rows, old); [print(r[:3]) for r in reach]
