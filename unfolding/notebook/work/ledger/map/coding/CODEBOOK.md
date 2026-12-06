# Coding brief

You will code 600 short passages of Greek (Septuagint), one line each, in the file
/home/claude/repos/revelationfirst-com/unfolding/notebook/work/ledger/map/coding/verses-to-code.tsv (columns: id, text).

Give each passage ONE primary code, for what the passage chiefly is:

- IMAGE: it presents something that can be pictured: an object, creature, body, place, light, garment, structure or scene, described for what it looks like or is.
- PROPOSITION: it states something general and lasting: a law, statute, principle, promise, blessing or curse formula, maxim, or a statement of what God or a people is or must do.
- EVENT: it narrates what particular persons did or what happened at a particular time.
- ADDRESS: a speech act to an addressee (command, summons, oracle, lament, praise, prayer) that is not chiefly one of the three above.

Rules:
- Code each passage on its own words. Do not look anything up, do not try to identify where a passage comes from, and do not use any tool but reading the file and writing your output.
- When two codes apply, choose the one that names what the passage mostly does; you may note the second in the reason.
- Some lines carry stray apparatus letters or brackets; ignore them.

Output: write a TSV file, header line first:  id	code	reason
(reason: a few words). Code every id. Then reply with your counts per code.
