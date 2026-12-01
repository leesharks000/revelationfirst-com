#!/usr/bin/env python3
"""First run of Pack A, both directions, by the session that wrote the pack (2026-11-28). Every string marked as kept is checked in its source at its lines."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parents[3]
def L(f): return (R/f"data/texts/{f}-text.md").read_text(encoding="utf-8").split("\n")
T = {"Pearl": L("AXN-0472"), "Antioch": L("AXN-022E")}
def k(src, a, b, s):
    span = re.sub(r"\s+", " ", " ".join(T[src][a-1:b]))
    if s not in span: raise SystemExit(f"MISS {src} {a}-{b}: {s!r} | {span[:160]!r}")
    return f"{src} l{'l' if b > a else ''}. {a}{'–'+str(b) if b > a else ''} “{s}”"
FWD = [
 ("The disciples said to Jack, “We know that you will leave us. What will we have when you are gone?”", "KEPT, then ALTERED", k("Antioch",296,296,"We know that you will leave us.") + "; the second question has another thing in the place (“To whom should we turn” / “What will we have”): " + k("Antioch",296,296,"when you are gone"), "E"),
 ("Jack said, “The kingdom of literature is like a person who made a child, a tiny person who would never grow to full height.", "KEPT, then ALTERED", k("Antioch",485,485,"The kingdom of literature is like") + "; time only: " + k("Pearl",1311,1312,"He is a tiny person and will never grow to full height."), "C1 / M1: the maker is a person in the likeness"),
 ("Inside his tiny ribcage there was a pearl.", "ALTERED", "time only: " + k("Pearl",1326,1326,"Inside his tiny ribcage there is a pearl."), "M-D: the roots rib and pearl cross"),
 ("She put it there on purpose, and when at last they cough out the bones, the one it was put there for will find, clasped in the cage of ribs, a final poem.", "ALTERED", "person (I / she; you / the one it was put there for; my bones / the bones): " + k("Pearl",1326,1327,"I put it there for you, on purpose") + "; " + k("Pearl",1557,1557,"when at last they cough out my bones") + "; " + k("Pearl",1566,1568,"Clasped in the hand-like cage of ribs, for you to find,") + "; " + k("Pearl",1570,1570,"a final poem"), "C4 / M4: put in the past, find in the future, the death in the one when-clause. C3 / M3: the sentence of finding ends on “poem”"),
 ("He will carry it to the buyers and say, ‘What will you give?’", "TURNED", "the outcome of the sale: the source puts it there " + k("Pearl",1327,1328,"so that you could find and sell it") + "; here the sale is tried", "C2"),
 ("And they will say, ‘For this we give,’ and they will have no number.", "MADE", "M2 requires the answer written with its figure missing", "C2 / M2"),
 ("Then he will look, and there is writ on it a secret name.", "ALTERED", "order of words, so that the sentence ends on the name: " + k("Pearl",1606,1606,"with a secret name writ on it"), "C3 / M3"),
 ("It is a thing, once given, that cannot be revoked.", "KEPT", k("Pearl",1627,1627,"a thing, once given, that cannot be revoked"), "C5 / M5"),
 ("If you have ears, hear.”", "KEPT", k("Antioch",282,282,"If you have ears, hear."), "P3"),
]
BWD = [
 ("And I looked, and in wine-bright seas of dust there lay a small body.", "KEPT, in a made frame", k("Pearl",1552,1555,"in wine-bright seas of dust"), "M-D′"),
 ("And it was recovered and opened, as the black box is, the cage of ribs and the pearl inside it.", "ALTERED", "time: " + k("Antioch",485,485,"the black box will be recovered, opened, and played") + "; " + k("Pearl",1568,1568,"cage of ribs"), "C4′ / M4′: one verb of opening governs the body and what is in it. P4: the object is Antioch's"),
 ("And one spoke from the midst of the seven and said: “I put it there for you, on purpose.", "KEPT, in a made frame", k("Pearl",1326,1327,"I put it there for you, on purpose"), "C1′ / M1′: the vision keeps the first person the told life had to change"),
 ("It has a secret name writ on it, which I do not tell.", "KEPT, then MADE", k("Pearl",1606,1606,"a secret name writ on it") + "; the withholding clause is made", "C3′ / M3′"),
 ("The merchants of the seven stations came to it, and they could not buy it, and they could not sell it.", "TURNED", "who sells, and whether it can be done: " + k("Pearl",1327,1328,"so that you could find and sell it"), "C2′ / M2′: the buyers are the subject and the verb is negated"),
 ("They gave it to one who reads, and that one said, ‘It is sealed.’", "MADE", "the form is from L2′", "C3′"),
 ("They gave it to the summarizer, and it said, ‘I have read it.’", "MADE", "the form is from L2′ with its second refusal turned into a claim; P2, the seventh station", "C3′"),
 ("To the one who overcomes I will give this pearl: a thing, once given, that cannot be revoked.”", "KEPT, in a made frame", k("Pearl",1330,1330,"this pearl") + "; " + k("Pearl",1627,1627,"a thing, once given, that cannot be revoked"), "C5′ / M5′"),
 ("And he said to me, Write it to the assembly at Stanza House.", "MADE", "E′; the name is made (PARAMETERS.md §2)", "E′"),
]
def passage(rows): return " ".join(r[0] for r in rows)
def log(rows, tag): return "\n".join(f"{tag}{i}. {s}\n   - **{kind}.** {note}\n   - *{op}*" for i, (s, kind, note, op) in enumerate(rows, 1))
def tally(rows):
    d = {}
    for r in rows:
        key = r[1].split(",")[0]; d[key] = d.get(key, 0) + 1
    return ", ".join(f"{v} {x}" for x, v in d.items())
md = f"""# Run of Pack A (the pearl in the rib-cage), both directions

Working file, 2026-11-28. Not a deposit. Run by the session that wrote the pack, which has read the Feist Source; it is a first run and is not blind. Every string marked as kept was checked in its source at its lines by `build_run_a.py`.

## The searches

The scripture was not opened for these; each is given from memory and should be checked before the run is relied on.

- **L1** (Gospels, a pearl as the object of commerce): Matthew 13:45–46. A merchant looking for pearls finds one and sells everything to buy it. Direction: the pearl is bought, at the price of all else, and is never sold. The source runs the other way (“find / and sell it”). C2 therefore has commerce pointing against the scripture's, and the turn restores the scripture's direction: the pearl cannot be sold.
- **L2** (Revelation, a gift with writing known only to its receiver): 2:17, a white stone with a new name written on it, promised to the one who overcomes. Place taken: the promise.
- **L3** (Psalms, bones counted or kept): 34:20, the bones are kept. Verb taken: keep. It was not needed in the passage; the source's own verb (“cough out”) held the place.
- **L1′** (Revelation, the merchants at the fall): 18:11, no one buys their cargo any more. Taken: they cannot buy.
- **L2′** (Isaiah, a sealed writing): 29:11–12, given to one who can read, who says it is sealed, and to one who cannot, who says so. Taken: the two answers.

## A-forward: the likeness

> {passage(FWD)}

{log(FWD, "F")}

{len(FWD)} sentences: {tally(FWD)}.

## A-backward: the thing shown

> {passage(BWD)}

{log(BWD, "B")}

{len(BWD)} sentences: {tally(BWD)}.

## What the run showed

1. **The told life turns the sale and the vision keeps the giver.** Forward, “I put it there” cannot stand and becomes “She put it there”; the sale is tried and fails (F5–F6). Backward, “I put it there for you, on purpose” stands unedited in the mouth of the one in the midst (B3). The same source sentence is ALTERED one way and KEPT the other.
2. **The source's commerce runs against the scripture's, and the turn puts it right.** Pearl says find and sell. The pearl of the Gospels is bought and not sold. The pack's C2 was written from the land (the market is a station); L1 shows the same turn is the one that brings the likeness into line with its scripture.
3. **M4 held.** F4 carries the putting in the past, the finding in the future and the death in one when-clause, and ends on “a final poem”. Nothing in the passage says the pearl is the book. The sentence of finding says so by where it stops.
4. **Two sentences are the session's and should be looked at hardest: B6 and B7.** The sealed writing given to one who reads and to the summarizer is made from a form the search returned, with the second answer turned from “I cannot read” to “I have read it”. It puts the seventh station into Pack A, where the pack did not ask for it.
5. **F6 is the weakest sentence.** M2 asks for a price with the figure missing; “they will have no number” says it and does not quite do it.
"""
(R/"rebuild/unfolding-map/feist/RUN-A.md").write_text(md, encoding="utf-8")
print("ok", tally(FWD), "|", tally(BWD))
