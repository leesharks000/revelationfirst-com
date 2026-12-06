# SEAL-COMP-05 — complementarity at the grain of the episode

Sealed before any paragraph was mapped, 5 December 2026, 21:49. Instrument: comp05.py. Not committed.

## 1. The ruling

The author, 21:36: "beyond verse and clause: episodes. if galatians is citing verses of a chapter, and revelation citing others, not overmapping, that also seems to me a relevant split". 21:49: "let's stash this and run comp 5".

## 2. The episode

2.1 **Segmentation.** The Masoretic open and closed paragraphs (פ petuhah, ס setumah) of the Westminster Leningrad Codex, as seated (alexanarch corpora `hebrew-wlc/original/*.xml`, OSHB markup `<seg type="x-pe">`, `<seg type="x-samekh">`).
- A paragraph runs from the verse after one mark to the verse that carries the next mark, within a book.
- It may cross chapters.
- Neither we nor the hypothesis made this segmentation, and it was not looked at, beyond counting the marks in Genesis, before this seal.

2.2 **Books.** Only books whose chapter and verse in Swete's seat follow the Hebrew closely enough for identity mapping:
- **Included** (fixed list): Genesis, Leviticus, Numbers, Deuteronomy, Joshua, Judges, Ruth, 1–2 Samuel (1–2 Kingdoms), Isaiah, Ezekiel, Hosea, Amos, Obadiah, Jonah, Micah, Nahum, Habakkuk, Zephaniah, Haggai, Zechariah, Lamentations, Song of Songs.
- **Psalms**, separately: one psalm is one paragraph-field (the psalm, Swete's numbering); its inner marks are not used.
- **Excluded:**
  - with a reason: Exodus (Swete's chs. 35–40 reordered), Jeremiah (LXX order), 1–2 Kings (3–4 Kingdoms, rearranged), Job, Proverbs, Daniel, Esther, Joel and Malachi (chapter divisions differ), Ezra–Nehemiah, Chronicles, Ecclesiastes;
  - books without a Hebrew paragraphing in the seat (Wisdom, Sirach, Tobit, Judith, Baruch, Maccabees).
- Excluded books are reported (how many rows fall in them), not tested.

2.3 **Mapping.** A seat verse (book, chapter, verse) belongs to the paragraph of the Hebrew verse with the same chapter and verse. A seat verse with no Hebrew counterpart belongs to the paragraph of the nearest preceding seat verse that has one.

## 3. Instrument

Attachment as SEAL-COMP-03 (decisive: received + ours at probable and certain; beside it: all confidences, ours alone, received alone). Salience, the weighted null without replacement, 10,000 draws and seed 20261205 are as before. Two tests:

**E1 (within the episode).** Field = paragraph; unit = verse. Statistic: verses both texts take, summed over paragraphs both enter. This asks whether two texts that enter the same episode take different verses of it.

**E2 (across episodes).** Field = book; unit = paragraph (weight: the mean salience of its verses). Statistic: paragraphs both texts take, summed over books both enter. This asks whether two texts that use the same book take different episodes of it.

## 4. Predictions

C1-E1. Revelation–Galatians overlap in E1 stands below the null, one-sided p ≤ 0.05.

C1-E2. Revelation–Galatians overlap in E2 stands below the null, one-sided p ≤ 0.05.

C2 (both tests). Revelation's z against Galatians is lower than against OTHERS (WH rows of every other NT book) in the same fields.

## 5. Reported without prediction

5.1 Each test on each attachment.
5.2 The shared paragraphs: their extent, and the verses each text takes.
5.3 Rows falling in excluded books.
5.4 What was already seen. COMP-03 and COMP-04 have shown, at chapter grain, which chapters the two texts share and five verses both take. E1 subdivides chapters already seen. E2 is new in its unit but runs over the same attachments. Neither test can be called blind to the attachment data. What is new and unseen is the segmentation.
