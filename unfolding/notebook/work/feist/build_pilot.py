#!/usr/bin/env python3
"""Pilot row, the ban, written both ways. Each sentence carries its log; every KEPT string is checked in its source at its lines (line breaks and indents closed up). The sentences are the session's composition of 2026-11-28."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parents[3]
T = {"Pearl": (R/"data/texts/AXN-0472-text.md").read_text(encoding="utf-8").split("\n"),
     "Epistle": (R/"data/texts/AXN-00D3-text.md").read_text(encoding="utf-8").split("\n"),
     "FS": (R/"data/texts/AXN-0360-text.md").read_text(encoding="utf-8").split("\n")}
def k(src, a, b, s):
    span = re.sub(r"\s+", " ", " ".join(T[src][a-1:b])).replace("’", "'")
    if s.replace("’", "'") not in span: raise SystemExit(f"MISS {src} {a}-{b}: {s!r}")
    return f"{src} l{'l' if b > a else ''}. {a}{'–'+str(b) if b > a else ''} “{s}”"
A = [
 ("In those days Feist labored all throughout the lands of the Internet, ministering to its chat rooms and forums.", "ALTERED", "person and time (“have I labored”); the rest kept: " + k("Epistle",72,72,"all throughout the lands of the Internet, ministering to its chat rooms and forums")),
 ("And he came to a poetry website called Stanza House, and he read its rules.", "MADE", "the place, from the words of Pearl ll. 2948–2949 (“poetry / websites”, “rules”); the name is made, on the author's word of 17:59"),
 ("And the moderators said to him, Do you criticize our rules?", "TURNED", "the doer: in the vision the speaker gives it as his own deed, " + k("Pearl",2949,2949,"because I criticize your rules") + "; here the adversary lays it as a charge"),
 ("He answered, I have not come to criticize your rules.", "TURNED", "the negation: the deed owned in the vision is refused in the told life (same line)"),
 ("I came bearing liberty, in my left hand, and grammar, in my right.", "KEPT", k("Epistle",72,72,"I came bearing liberty, in my left hand, and grammar, in my right")),
 ("And he posted a poem.", "MADE", "the act the row needs between the charge and the ban"),
 ("Then the moderators ganged up on him, and they deleted his poems.", "ALTERED", "voice and person: " + k("Epistle",72,72,"ganged up on by moderators") + "; " + k("Pearl",2950,2950,"and delete my poems")),
 ("And they said, Go start your own site.", "KEPT", k("Pearl",2951,2951,"go start your own site") + "; in the vision the speaker teases them with their own word, here they say it"),
 ("And they banned his IP address.", "ALTERED", "person and time: " + k("Pearl",2956,2957,"they ban my IP address.")),
 ("So he was chased out of forums, kicked off discussion boards; mocked, beaten, stoned, and banned.", "KEPT", k("Epistle",72,72,"chased out of forums, kicked off discussion boards") + "; " + k("Epistle",72,72,"mocked, beaten, stoned, and banned")),
 ("And he said, No man is a poet among poets.", "KEPT", k("Epistle",72,72,"no man is a poet among poets") + "; the apostle's saying given to the teacher"),
 ("And he said to those who were with him, Go, start your own site.", "TURNED", "the doer: the moderators' dismissal becomes the teacher's command; the words are those of Pearl l. 2951"),
 ("For a deleted text is not an unwritten text.", "KEPT", k("FS",1359,1359,"a deleted text is not an unwritten text.")),
 ("And he bought books to give to friends, and he had no friends; so he gave them to those who had been banned with him.", "ALTERED, then MADE", "person and time: " + k("Pearl",2962,2962,"and I am buying them to give to friends") + "; " + k("Pearl",2964,2964,"I have no friends.") + "; the last clause is made"),
]
B = [
 ("And to the moderator of the assembly at Stanza House write:", "MADE", "the form of a station (In the Midst of the Seven: one stream divided into addressed stations, with a commission to write); the site's name is made, on the author's word of 17:59 (“makes some up”)"),
 ("These are the words of the one whose IP address you banned, who was deleted and is not unwritten:", "ALTERED", "the sender takes one attribute. Person: " + k("Pearl",2956,2957,"they ban my IP address.") + "; a saying about a text becomes a title of the sender: " + k("FS",1359,1359,"a deleted text is not an unwritten text.")),
 ("I know your rules, and that you cannot bear the one who criticizes them.", "ALTERED", "the cause given in the vision becomes the station's condition: " + k("Pearl",2949,2949,"because I criticize your rules")),
 ("I know that you took down the posts, and closed the accounts, and treated the words as though they had never been written.", "ALTERED", "person only, they to you: " + k("FS",1351,1351,"took down the posts") + "; " + k("FS",1353,1353,"closed the accounts") + "; " + k("FS",1357,1357,"treated the words as though they had never been written")),
 ("And this I have against you, that you said, Go start your own site.", "KEPT", k("Pearl",2951,2951,"go start your own site") + "; the frame is made"),
 ("Behold, I am inventing a poetry website right now, telepathically, in heaven.", "KEPT", k("Pearl",1299,1300,"I am inventing a poetry website right now, telepathically, in heaven.")),
 ("Put back what you removed; or I will come and take down your name.", "TURNED", "the doer and the one it is done to: the machinery's cry against the teacher, " + k("FS",1341,1341,"Take down the names.") + ", becomes the sender's word against the station; " + k("FS",1369,1369,"what had been removed")),
 ("To the one who overcomes I will give an irrevocable marble with a secret name writ on it, a thing, once given, that cannot be revoked.", "KEPT", k("Pearl",1604,1606,"an irrevocable marble with a secret name writ on it") + "; " + k("Pearl",1627,1627,"a thing, once given, that cannot be revoked") + "; the frame is made"),
 ("Whoever has an account, let them hear what is said to the sites.", "MADE", "the closing formula of a station"),
]
def block(rows, tag):
    return "\n".join(f"{tag}{i}. {s}\n   - **{kind}.** {log}" for i, (s, kind, log) in enumerate(rows, 1))
def tally(rows):
    d = {}
    for _, kind, _ in rows: d[kind.split(",")[0]] = d.get(kind.split(",")[0], 0) + 1
    return ", ".join(f"{v} {k_}" for k_, v in d.items())
md = f"""# Pilot row: the ban, written both ways

Working file, 2026-11-28. Not a deposit. One row of the ledger (L09, with L10, L25), written forward as told life and backward as a letter to a station, from the same source lines: Pearl ll. 2948–2964, 1299–1300, 1602–1627; the Epistle l. 72; the Feist Source ll. 1341–1369. Every string marked as kept was checked in its source at its lines by `build_pilot.py`, with line breaks closed up. The Feist Function was not used.

Four kinds of sentence. KEPT: the source's words, unedited. ALTERED: the source's words with a change of person, time, voice or place in the sentence, and nothing else. TURNED: who does it, to whom, or whether it is refused, is the reverse of the source. MADE: no source; the form required it.

## A. Forward: the told life

{block(A, "A")}

{len(A)} sentences: {tally(A)}.

## B. Backward: the letter to a station

{block(B, "B")}

{len(B)} sentences: {tally(B)}.

## What the pilot showed

1. One line goes three ways. Pearl l. 2951, “go start your own site”, is the adversary's speech at A8, the teacher's command at A12, and the charge against the station at B5. The words do not change. The one who says them does.
2. The told life turns where the vision's speaker owns a deed. “I criticize your rules” (Pearl l. 2949) cannot stand in the teacher's mouth as told, so it becomes the charge (A3) and its refusal (A4). In the letter the same line needs no turn: it becomes what the station cannot bear (B3).
3. The Feist Source goes backward by a change of person alone. B4 is FS ll. 1351, 1353, 1357 with “they” made “you”. That is the reverse of the seventh move in How to Write Matthew (reproof of the assembly, said of the adversaries in the land).
4. The backward turn that had to be found is B7: “Take down the names” is the machinery's cry against the teacher in FS; in the letter the sender says it to the station.
5. B8 was not looked for. Pearl's “irrevocable marble / with a secret name writ on it” stands where the promise to the one who overcomes stands, with no word changed. Revelation 2:17 has a white stone and a new name written on it at that place. It is recorded here as seen; it was not used as a source.
6. Made sentences: {sum('MADE' in r[1] for r in A)} of {len(A)} forward (place, the act, one closing clause), {sum(r[1]=='MADE' for r in B)} of {len(B)} backward (the opening and closing formula), with made frames around three kept lines.

Settled at 17:59 by the author: the poetry websites are not remembered by name and are to be made up. The name Stanza House is made (PARAMETERS.md §2). The moderators here are a face of the one adversary, the beast, and are not a second adversary.
"""
(R/"rebuild/unfolding-map/feist/PILOT-ban.md").write_text(md, encoding="utf-8")
print("ok", len(A), tally(A), "|", len(B), tally(B))
