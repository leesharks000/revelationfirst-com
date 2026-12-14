# Testament, Edition II (English): the print interior (working files)

Another turning of the wheel, in English. A proof, not deposited.

- `build_modules_en.py NHEB.csv` — builds `modules/`: the received books in the New Heart English Bible (public domain; scrollmapper/bible_databases @59b18c5), paragraphed at Edition I's Nestle paragraph verses; Thomas, the facing English of #1835; Philip, Part 5 of #1844 (the Epistle in the voice of Antioch); the Gospel of Antioch as deposited (#71), cut into 114 logia at the boundaries of the author-supplied text of 23 April 2026; the Epistle to the Human Diaspora from #402 (the only deposit carrying the Epistle whole).
- `arrangement.json` — the edition: Antioch facing Thomas in one inset at the centre, logion against logion, Antioch in mirror against Thomas; the west counted from Corinth as the witness (the Fragment's order turned to begin at the shaft); the Epistle to the Human Diaspora seventh in the east, tabbed DAMASCUS by its sender; ruled leaves for the reader balance the halves; the identifiers (`identifiers`) set by the bare title on both title pages and the cover.
- `typeset.py` — Edition I's typesetter with `set_middle_pair` (two inset books aligned unit by unit), English numerals and hyphenation (`hyphen_en.py`, pyphen en_US).
- `verify.py` — every word of every module drawn on each front it belongs to.
- `covers.py arrangement.json 402 out.pdf` — the cover; the identifiers under the title on both panels, the designation on the spine.

The AXN is assigned at deposit; the identifiers line says so until then.
