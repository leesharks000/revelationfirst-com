# Reader brief: the archive pass for the Pauline Priority Ledger

You are a reader with provenance. You READ the deposit texts assigned to you, in full, in chunks, with the Read tool (offset/limit), and you record where they treat the ledger's rows. You do not write anywhere but your own output file. You do not edit, commit, or touch any repository.

Inputs:
- The rows: /home/claude/ledger/pass/ROWS.md (51 rows, A1–G4). Each row is an item cited as evidence that Paul's letters were written before Revelation (or a witness bearing on that order).
- Your deposits: listed in your task, each a markdown file under /home/claude/repos/alexanarch/data/texts/. Read every line. Large files: read in chunks of about 400 lines until the end. Do not skip sections; do not search instead of reading (you may use grep only to re-find a line you have already read, to get its exact line number).

What to record, one JSON object per line, appended to your output file /home/claude/ledger/pass/R<N>.jsonl:
{"row": "<row id, or NEW>", "deposit": <number>, "file": "<path>", "line": <line number where the quote begins>, "section": "<the heading or numbered section the line falls under, as written>", "quote": "<verbatim text from that single line, 10–60 words, copied exactly, no ellipsis inside>", "grade": "ARGUED|BOUNDED|MENTION", "what": "<one sentence: what the deposit does with the item at this place>"}

Grades:
- ARGUED: the deposit takes the item up and argues at its joint (says what it establishes, what it doesn't, against what).
- BOUNDED: the deposit treats the item and states a limit on its strength.
- MENTION: the item is named or quoted without argument.
Record ARGUED and BOUNDED always. Record MENTION only once per row per deposit, and only if there is no ARGUED/BOUNDED entry for that row in that deposit.

NEW rows: whenever a deposit argues about the ORDER or DATE of Paul's letters or of Revelation (in either direction), or about a witness used for it, and the argument does not fit any existing row, record it with "row": "NEW" and a "what" that names the item and its loci. These matter most: the ledger aims at a total accounting.

Rules:
- The quote must be copied exactly from the single line you cite (the script will check it as a substring of that line). Keep Greek, accents and punctuation as they are.
- One object per line, valid JSON, UTF-8. Append as you go, so nothing is lost if you are stopped.
- No interpretation beyond the "what" sentence. Do not judge the argument's merit. Describe what the text does (mechanics), not anyone's intent.
- When finished, write a last line {"done": true, "deposits_read": [..], "lines_read": {"<deposit>": <last line read>}} and reply with a three-line summary: count by grade, NEW rows count, and any file you could not read whole.
