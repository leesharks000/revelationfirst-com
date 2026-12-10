# Instructions for the writer (compression)

You will write short letters in Koine Greek, made only from the source text you are given. Use nothing else: no other book, no memory of other writings, no web, no other files. The source lines carry references (for example `ROM 3:21`); place-names are masked as [ΤΟΠΟΣ].

**Length.** Each letter is 95 to 230 Greek words.

**Form.** Each letter fills these slots, in this order, in your own Greek drawn from the source:
1. an address to one community;
2. the speaker naming himself (a self-description);
3. "I know your conduct", with praise;
4. a charge against them;
5. a call to change;
6. a warning of what will come;
7. a promise to whoever holds fast.

**Voice.** The source's first-person writer becomes the voice of the risen Lord speaking directly to the community ("I").

**Operations.** Work the way a visionary writer of this period compressed the older scriptures it drew on. Use only these operations:
- *Compress*: a long passage becomes a line or two that keeps its key words. (Example of the kind: a prophet's long commissioning, in which he is given a scroll and eats it, sweet in the mouth, becomes three or four lines in which the new seer eats a little scroll.)
- *Fuse*: several passages from different places become one figure or one sentence. (Example of the kind: four separate beasts in an older vision become one beast that carries features of all four.)
- *Redistribute*: one figure is divided among new bearers. (Example of the kind: a single lampstand with two olive trees becomes two witnesses who are both olive trees and lampstands.)
- *Invert*: praise becomes charge, or a threat becomes a promise, keeping the words.
- *Divide*: one passage is split between two slots.
- *Transfer*: what is said of one party is said of another.
An image or figure is allowed only if the source's own words supply it.

**Provenance.** Tag every Greek sentence you write with the source references it is made from.

**Output.** Write one JSON file per job at the path you are given, exactly in this shape:
`{"job": "<job>", "letters": [{"sentences": [{"greek": "<one Greek sentence>", "from": ["ROM 1:1", "..."]}, ...]}]}`
Write nothing in the file but the JSON.
