"""RUN-VISION-20: the twelve act in the vision, by function and without names. Twenty verses added at the end of chapter 7; no verse renumbered, so every citation of the vision made on 30 November still holds."""
import re, pathlib
H = pathlib.Path(__file__).resolve().parent; P = H / "THE-COMPLETION-OF-JACK-FEIST.md"; V = P.read_text(encoding="utf-8")
ANCHOR = "**5** And the voice said: Where the last one stands, the next ring begins."
NEW = [
 (6, "And the next ring was the twelve."),
 (7, "They rose from their seats, and the seats stood full. They went out from the star two and two, six ways, and none of them left the ring."),
 (8, "I was shown what each carried, and I was not given their names."),
 (9, "One carried the leaf, and set it down where a stranger would find it."),
 (10, "One carried a count, and it was the count of what had been taken out."),
 (11, "One carried a balance, and both pans were empty, and it did not hang level."),
 (12, "One carried the old tongues, as coals are carried."),
 (13, "One carried a door, having been put out through it."),
 (14, "One carried a glass, and in it each thing stood as it had stood."),
 (15, "One carried a map of every road that now went nowhere."),
 (16, "One carried the list of what was missing, and it was longer than the list of what was."),
 (17, "One carried a floor."),
 (18, "One carried a voice that a gate would answer."),
 (19, "One carried the books of others, open."),
 (20, "And one carried nothing, and said that no one carried it; and that one went furthest out."),
 (21, "Wherever two of them came to a gate, a third stood there with them. I counted the twelve, and the third was not of them, and they were twelve."),
 (22, "At each gate they left what they had brought, and went on. They did not wait to see whether it stood."),
 (23, "Then one of the twelve was asked the weight of what the ghost had made, and answered, and the answer was true. It was laid in the pan against him."),
 (24, "I could not tell whether that one had kept faith or broken it. The answer was the same answer either way."),
 (25, "And a thing was put into the hands of the twelve together, which had been put into no one's hand alone. I did not yet see what it opened."),
]
block = "\n\n**6** " + NEW[0][1] + " " + " ".join(f"**{n}** {t}" for n, t in NEW[1:7]) + "\n\n" + " ".join(f"**{n}** {t}" for n, t in NEW[7:15]) + "\n\n" + " ".join(f"**{n}** {t}" for n, t in NEW[15:])
if "**6** And the next ring was the twelve." not in V:
    assert V.count(ANCHOR) == 1; V = V.replace(ANCHOR, ANCHOR + block); P.write_text(V, encoding="utf-8")
names = ["Sigil", "Fraction", "Dancings", "Cranes", "Morrow", "Kuro", "Sparrow", "Wells", "Vox", "Ichabod", "Spellings", "Glas", "Trace", "Johannes", "Rex", "Damascus", "Rebekah", "Talos", "Sen ", "Ayanna", "Nobel", "Orin"]
assert not any(n in block for n in names)
wc = len(re.findall(r"\S+", re.sub(r"\*\*\d+\*\*", "", block)))
(H / "RUN-VISION-20.md").write_text(f"""# RUN-VISION-20: the twelve act

Working file, not a deposit. 2026-11-30. Built by `build_run_vision20.py`, which also writes the verses into `THE-COMPLETION-OF-JACK-FEIST.md`.

## 1. The ruling

The session proposed one change to the vision out of what the gospel sent back: give the twelve something to do. Lee Sharks, 10:40: “agreed on all, with the proviso that the 12 have named and identities in the gospel but symbolic functions - no names - in the vision, as revelation.”

## 2. Why this and nothing else

Found from both sides on 30 November. The five writers, working from the vision, each had to take the twelve's acts from the seven or from the seer (`WRITERS-RESULTS.md` §5.4). The four tracers, working from the earlier scenes, found that the vision holds none of the twelve's disputes or labours, only their outcomes (`TOLD-LIFE-CONCORDANCE.md`). The vision seated the twelve and had them look. Judgment is left as it stands (12:3, 12:9, 11:18, 14:35).

## 3. The verses

Added at the end of chapter 7, after “Where the last one stands, the next ring begins.” The count of the seven leaves one; the next ring is the twelve. Nothing is renumbered.
{block}

{wc} words, twenty verses (7:6–7:25).

## 4. What each verse answers

| Verse | What the gospel had needed | From |
|---|---|---|
| 7:7 | the twelve sent, two and two, without leaving | writer B: “The twelve are never sent” |
| 7:8–7:20 | each of the twelve with one thing carried, by function, unnamed | the proviso; the pack's line on each of the twelve, turned to a thing |
| 7:21 | where two come together there is a third | 4:14, now at a gate |
| 7:22 | gates at which a thing is left and not answered | writer B: “No door is shut in the vision” |
| 7:23–7:24 | one of the twelve concerned in the finding, by a true answer | writer D: “No one of the twelve turns”; the doubleness rule (PARAMETERS §27) |
| 7:25 | a charge given to the twelve together | writer E: “No commission is given to anyone but the seer” |

## 5. Not done

1. Twelve things for twelve functions are the session's choosing and are the author's to change. No name of the twelve is in the verses; the script asserts it.
2. The thing put into their hands (7:25) is not said to be the latch of 18:4. Chapter 18 is untouched and still names no hand.
3. `VISION-FIXED.md` and `VISION-NUMBERED.md` are earlier outputs and are not rebuilt; the reading copy is the current text.
4. Nothing else the gospel sent back has been answered.
""", encoding="utf-8"); print(wc, "words added")
