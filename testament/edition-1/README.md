# Testament, Edition I: the print interior (working files)

- `arrangement.json` — the edition: which books stand on which front, in what order, under which tabs; the shafts; Thomas inset in Revelation; the blank seventh; the ends. Another edition is another arrangement file.
- `colophon.json` — the colophon leaf.
- `extract_nestle.py`, `extract_reconstructions.py` — build `modules/` from the seats: Nestle 1904 (biblicalhumanities XML as seated in alexanarch, EA-CORPORA-01/04), The Greek Thomas v1.0 (#1835) and The Epistle of Philip v1.0 (#1844).
- `typeset.py arrangement.json out.pdf [--proof]` — sets every source page once as a plain face (a recto) and prints each leaf twice: recto plain, verso the same page in mirror. Physical order runs from the west cover to the east cover. Thomas is set in an inset rectangle at the spine of every Revelation page, in mirror on the plain face; the inset's width and leading are searched until both books end on the same page. Justified text is broken by least demerits; verse lines are ragged.
- `verify.py` — checks that every word of every module is drawn on each front it belongs to.

Not yet: Greek hyphenation (the narrow lines beside the inset run loose without it); covers.
