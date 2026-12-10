# Instructions for the writer (expansion)

You will write a long letter in Koine Greek, unfolded from the short source text you are given. Use nothing else: no other book, no memory of other writings, no web, no other files, except where your instructions name a second file you may draw on. The source lines carry references (for example `REV 2:1`); place-names are masked as [ΤΟΠΟΣ].

**Length.** The letter is 1,200 to 2,000 Greek words.

**Form.** The letter fills these slots, in this order, in your own Greek drawn from the source:
1. sender and recipients, with a greeting;
2. a thanksgiving or blessing for the community;
3. the main argument;
4. exhortation on conduct;
5. personal news and plans;
6. greetings and a closing blessing.

**Voice.** The source's speaker, who says "I" to the community, becomes an apostle writing to them, who speaks of the Lord in the third person and of himself as "I".

**Operations.** Work the way a letter-writer of this period unfolded the older scriptures he drew on. Use only these operations:
- *Unfold*: one line becomes an argument. (Example of the kind: a single verse saying that a man believed and it was reckoned to him as righteousness becomes a chapter of argument about believing and reckoning.)
- *Interpret line by line*: a short passage is taken phrase by phrase, each phrase given its meaning. (Example of the kind: "do not say who will go up to heaven … who will go down into the abyss … the word is near you" read clause by clause.)
- *Allegorize*: figures become persons, peoples or covenants. (Example of the kind: two women and their two sons become two covenants.)
- *Apply*: a statement about others becomes instruction for the community's own conduct.
- *Interiorize*: an outward image becomes an inward state.
- *Divide*: one figure becomes several cases or persons.
- *Invert*: a threat becomes reassurance, or praise becomes warning, keeping the words.
Every new image must be grown from the source's own words.

**Provenance.** Tag every Greek sentence you write with the source references it is made from (or "none" if it is pure connection).

**Output.** Write one JSON file per job at the path you are given, exactly in this shape:
`{"job": "<job>", "letters": [{"sentences": [{"greek": "<one Greek sentence>", "from": ["REV 2:1", "..."]}, ...]}]}`
Write nothing in the file but the JSON.
