# Reading brief: Septuagint uses in Galatians and Revelation that the received lists missed

The author, 2026-12-05 20:47: "lets first read galatians and revelation ourselves for septuagint uses they missed. im sure there are more"

The received lists already in the map: Westcott–Hort 1881 (whole NT), Swete 1906 and Charles 1920 (Revelation), Swete 1900 (formal
citations), Burton 1920 and Lightfoot 1890 (Galatians). Your task is to read your range of the New Testament text verse by verse, in Greek,
and find the Septuagint places it uses that those lists do NOT give.

## Tools (run from this folder: /home/claude/repos/revelationfirst-com/unfolding/notebook/work/ledger/map/reading)
  python3 lxx.py nt   REV 4           the NT text of a chapter (or REV 4:6-8)
  python3 lxx.py had  REV 4:6         what the received lists already give for that verse
  python3 lxx.py find θαλασσ υαλιν    Septuagint verses holding all the words (accent-free prefixes)
  python3 lxx.py show Ezek 1:22-26    a Septuagint passage (English abbreviations: Gen Ex Lev Num Deut Josh Judg 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr 2Esd
                                      Esth Job Ps Prov Cant Isa Jer Lam Ezek DanOG DanTh Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal
                                      Wis Sir Tob Jdt Bar 1Macc 2Macc 4Macc; Psalms and Kingdoms are numbered as in the Greek)

## How to read
1. Read every verse of your range in order. For each verse run `had` and keep what the lists give in mind.
2. Ask of each verse: what Septuagint passage do these words, this image, this scene, this sequence or this name come from or answer to?
   Use what you know of the Septuagint, then confirm in the seat with `find` and `show`. Kinds:
     verbal     two or more words shared in the same sense and setting
     figure     the same image or scene, carried in common words (a sea of glass before a throne; a woman in labour; a scroll eaten)
     sequence   the same order of events or items as a Septuagint passage
     name       a name or title that only the Septuagint passage supplies
   Galatians also: argument from a Septuagint narrative or law not quoted (e.g. a phrase of Gen 17, Deut 10, Jer 1).
3. Record only what you have confirmed in the seat's text. Quote both sides EXACTLY as the tools print them (copy, do not retype).
4. Record a use only if it is NOT already given by `had` for that verse at the same Septuagint chapter. A different chapter is new.
5. Be exhaustive, not loose: a single common word is not a use. If a reader with the Septuagint open would not see it, leave it out.
   Mark each: certain / probable / possible.
6. Do not use the web. Do not edit any file but your own output.

## Output
Write one TSV file, reader-<RANGE>.tsv in this folder, header line first, one row per use:
  nt	lxx	kind	confidence	nt_words	lxx_words	note
  nt: as `nt` prints it (REV 4:6). lxx: the seat's reference exactly as `show` prints it (Ἰεζεκιήλ 1:22). nt_words / lxx_words: the exact
  words copied from the tool output (a phrase, not the whole verse). note: one line, plain English, what the use is.
Then reply with: how many verses you read, how many rows you wrote, and the five uses you judge most important, each in one line.
