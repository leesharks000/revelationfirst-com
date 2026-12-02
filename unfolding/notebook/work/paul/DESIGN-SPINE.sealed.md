# DESIGN-SPINE — each church of Paul against each letter of Revelation (sealed before any count)

Sealed 2026-12-01, before any count was run. Working file PAUL-WORKING.md, P4.2. Script spine.py, bound to this hash.

The question: with the seven as a spine, does each of Paul's seven churches take one of Revelation's seven letters as its skeleton, and is it the church the Unfolding Map's reading of 4.7.2 assigned?

## Rows, columns, instrument

Rows: Revelation's seven letters, by their verses (Ephesus 2:1–7, Smyrna 2:8–11, Pergamum 2:12–17, Thyatira 2:18–29, Sardis 3:1–6, Philadelphia 3:7–13, Laodicea 3:14–22).
Columns: Paul's seven churches in the Muratorian list: Corinthians (1–2 Cor), Ephesians, Philippians, Colossians, Galatians, Thessalonians (1–2 Thess), Romans.

Instrument A (primary), the hook of the Unfolding Map 4.7.6.3: a pair of lemma families, each family in 60 or fewer verses of the New Testament, standing together in one verse of each text and together in 8 or fewer verses in all (MACULA Nestle 1904 lemmas; the family rule of `scripts/rel.py`).
Instrument B (secondary): a single family in 8 or fewer verses of the New Testament, standing in both texts.
Measure: for each cell, the count over its expectation from the row and column totals (ratio), with 0.5 added to every cell before the ratio is taken (so empty rows do not divide by zero).

The reading under test (4.7.2, inner column): Ephesus→Ephesians, Smyrna→Philippians, Pergamum→Corinthians, Thyatira→Romans, Sardis→Thessalonians, Philadelphia→Galatians, Laodicea→Colossians.

## Predictions

S1. Under A, for at least three of the seven letters, the 4.7.2 church is first or second of seven by ratio.
S2. Under A, the 4.7.2 assignment, scored as the sum over the seven of log(ratio), stands in the top 10 per cent of all 5,040 one-to-one assignments of letters to churches.
S3. Under A, the best one-to-one assignment is reported, and at least four of its seven pairs are the 4.7.2 pairs.
S4. Under B, S2 holds as well (top 10 per cent).
S5 (described only). For each church, which letter it stands nearest, and whether those nearest letters are seven different letters.

## What failure means

If S1 and S2 fail, the inner column of 4.7.2 is not supported at the grain of vocabulary shared between a letter of Revelation and a church of Paul; the spine, if there is one, would have to be sought in the order of the letter's parts or in the rest of Revelation, not in the church letter's own words. Nothing here bears on direction. Counts are reported as they fall.
