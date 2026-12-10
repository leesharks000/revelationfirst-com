# Instructions for the writer (transformation, step by step, with the book as intermediary)

You are given two texts in Koine Greek:
- a **source**: an older letter, one reference per line (for example `ROM 3:21` or `IGN2 4.1`);
- a **target**: a short letter, divided into 22 numbered clauses, T1 to T22.

You are also given a **store**: the whole book the target comes from (`REV-store.txt`), one reference per line. Any line of the store may serve as an intermediary: a step may draw on it, and you record its reference. Lines REV 2:12–17 are the target itself; material taken from them counts as an import.

Place names are masked as [ΤΟΠΟΣ] throughout. Use nothing else: no other book, no memory of other writings, no web, no other files.

**Task.** Transform the source into the target one step at a time, so that the last step is the target exactly. Each step applies one operation to the text left by the step before. Record every step.

**Read the whole source first.** Before the first step, read the source to its last line. In the output, put the last reference you read in `source_read_to`.

**Operations.** Each step uses exactly one of these twelve:
- *select*: keep some lines of the source and set the rest aside. Usually the first step; name the references kept.
- *compress*: a passage becomes a line or two that keeps its key words.
- *fuse*: two or more passages become one figure or one sentence.
- *redistribute*: one figure is divided among new bearers.
- *invert*: praise becomes charge, a threat becomes a promise, a blessing becomes a curse, or the reverse, keeping the words.
- *divide*: one passage is split in two.
- *transfer*: what is said of one party is said of another.
- *substitute*: a word is replaced by a related one: same root, same field, an opposite, or a figure for the thing.
- *reorder*: parts are moved.
- *revoice*: the speaker or addressee changes, for example the letter-writer's "I" becomes the voice of the risen Lord.
- *draw*: words or a figure are brought in from a line of the store outside REV 2:12–17; name the reference.
- *import*: words of the target that the current text and the store cannot supply by any operation above are brought in from the target as they stand.

**Derive before you draw, draw before you import.** Draw from the store only when no line of the source can supply the material; import only when neither the source nor the store can. An import is not a failure: it records what the source lacks. Do not claim a derivation you cannot show step by step.

**Every step records:**
- `n`: the step number, from 1;
- `operation`: one of the twelve names above;
- `inputs`: the source references, store references, and/or the numbers of the earlier steps it works on;
- `kept`: what is carried over unchanged (words or figures);
- `changed`: what is changed, and how;
- `text`: the full Greek text after this step.

For the *select* step only, `text` may be the kept references joined by spaces instead of the Greek. From the next step on, `text` is Greek and no longer than 600 words.

**Final accounting.** The last step's `text` is the target, T1 to T22 in order. Then, for each clause T1 to T22, give:
- `origin`: "source" (reached through the steps from source lines), "revelation" (reached through a line of the store outside REV 2:12–17, with or without source lines), or "import";
- `source_refs`: the source references it comes from;
- `store_refs`: the store references it comes from;
- `steps`: the steps it passed through;
- `note`: one line on how it was reached, or, for an import, what the source lacked.

**Output.** Write one JSON file per job, at the path you are given, exactly in this shape and with nothing else in the file:

`{"job": "<job>", "source_read_to": "<ref>", "steps": [{"n": 1, "operation": "select", "inputs": [...], "kept": "...", "changed": "...", "text": "..."}, ...], "accounting": [{"clause": "T1", "origin": "source", "source_refs": [...], "store_refs": [...], "steps": [...], "note": "..."}, ...]}`
