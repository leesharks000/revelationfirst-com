# BEGIN AT THE END — Testament prelaunch packet
EA-TESTAMENT-KS-PRELAUNCH-01 · v0.1 · 2026-12-29 · Draft, not activated
Companion to EA-TESTAMENT-KS-01 and PRINT-01. No printer contact, campaign launch, payment collection, or production guarantees.

## The public proposition
**What if the last book of the New Testament were the first?**

The Testament is a series of books that lets you read that question. Start at Revelation. Then read the letters and the Gospels from the other side of the ending.

Each edition changes the book's arrangement and gives the reader a new way to enter it. The words of the familiar books need not change for the order of the book to change everything about the experience of reading. The advanced editions explore the larger literary architecture proposed by Revelation First, including Thomas, Philip, and Antioch; the historical reconstruction is a hypothesis, and the provenance of every component is identified.

**Put the end at the beginning. Remove Acts. Restore Thomas and Philip. Add Antioch and leave room for the reader. Give the book its voices.**

The Testament already exists in four research editions available at https://www.revelationfirst.com/testament/. We are exploring a progression of physical editions, from a readable paperback to a fine-press structure with two spines. This is an invitation to encounter the book differently, not a requirement to agree with its historical reconstruction.

### Proposed offers (planning prices, no deposits or commitments)
- Beginner — $39. A familiar New Testament with all 27 received books, starting with Revelation, progressing through letters and Gospels, ending with Acts. Cream paper, matte paperback.
- Advanced — $85. Revelation at both entrances, no Acts; cloth or leatherette, gold lettering and two labeled Revelation ribbons.
- Disciple — $169–199. Revelation mirrored in the center; Thomas inset, Philip restored; premium paper, sewn binding target, leatherette, named ribbons and protective finish.
- Apostle — concept only, no pledge or price. Signed and numbered real leather, Thomas/Antioch double-spine construction and reader leaves. The price and whether production proceeds depend on interest and a verified working prototype.
- Dramaturge — $95–125. A score for voices rather than a conventional reading arrangement. Revelation's complete score exists at #1868. The remaining books are to be prepared; do not describe them as completed.
- John the Baptist — $229–259 target. Disciple plus a finite term of access to SIGIL, a citation-grounded study companion. Do not activate a paid reward until the service is working and costed.
- Complete physical collection — includes Apostle only after qualification; an interim four-book collection without Apostle is labeled accordingly, not confused with the four-architecture bundle promised in the working plan. Shipping extra until actual costs are known.

## What to put on a prelaunch page
Hero: **BEGIN AT THE END.** Title *Testament*. Primary action: Notify me when available. Secondary: Read the existing research editions. Sequence illustrated by actual source-based diagrams or clearly labeled concept illustrations. No image may be represented as a manufactured sample until it is one.

A 30-second first demonstration needs only Beginner: show a familiar contents page, then the new contents page, then turn from the final verse of Revelation to the first letter. The contrast is not extra commentary; it is the object. Make each subsequent operation a separate short clip; reserve the full campaign montage for the final sequence.

### The demand instrument
One nonbinding response per respondent; record edition preference, plausible spend range, country/shipping region, optional email (with explicit opt-in), and optional question: which feature matters most? Choices: different order, textual additions, premium materials, physical architecture, dramatic score, guided study. Ask whether the respondent would buy a book even if no Apostle were manufactured. Separate email signup and willingness-to-pay from actual future pledges. Never publish private contact data. A response is neither a sale nor an order.

Planning triggers, not statistical validation:
- 25+ identifiable expressions of interest at ordinary tiers: prioritize the first paperback and hardback prototypes; continue using published calculators without supplier outreach.
- 15–25 separate serious respondents at $750+ for Apostle (bands $350–499 / $500–749 / $750–999 / $1000+) or 40–50 across bands: initiate only then a specialist binding feasibility discussion if Lee chooses. These can be adjusted; do not count clicks or likes as commitments.
- Each product may have a separate minimum print quantity; quote and reconcile against conservative demand before offering a paid reward. The original campaign target and bundles must be recalculated against firm pricing.
- Do not put an arbitrary high price on a live Apostle reward, and do not embed a promise of it in a funded bundle.

## First implementation: Beginner
Existing research Edition II already contains 26 of 27 needed English modules. The absent module is Acts. The existing builder (testament/edition-2/build_modules_en.py) does not include it in NAMES/TITLES and expects matching Greek paragraph modules. The companion JSON in this directory fixes a proposed linear ordering and reports the actual path inventory; it is not itself a PDF.

1. Obtain Acts from the same pinned NHEB CSV source identified in that builder; verify exact source version and license, verse coordinates and text. Add a campaign-only extraction path, without altering the existing deposited research editions. Adopt documented paragraph boundaries (existing source or chapter/verse layout if no verified paragraph map).
2. Verify existing modules against the selected base, including differences in Johannine renderings. Recommend an unmodified base for Beginner to isolate the effect of sequence; author to approve. Keep edition-level notes separate from the received text.
3. Build a linear typesetter from the existing Cardo design and chapter/verse metadata; no mirror, inset, blank reader leaves or imposed paired spreads. Test chapter breaks and no missing or duplicate passages; PDF page/trim checks. Print a proof only when affordable and desired.
4. Produce a contents spread and first transition spread before the full PDF. Show title, first book and ending, not a long defense of historical chronology.
5. Freeze candidate manifest, actual page count, source hash, typeset PDF hash and separate print quote. Existing research editions stay unchanged.

The other editions are controlled variations: use Edition IV as a layout source for Advanced but remove all nonreceived texts and reader leaves; retain full received corpus except Acts, duplicate Revelation only, document each front's inward order and rotate/impose pages in a printer-compatible manner. Exact topology is for author approval. Disciple develops the center-opening architecture of I–III, not IV. Ensure the restored Philip is specifically the archive's reconstructed Epistle of Philip (#1844), not a silent substitution for the received Gospel of Philip; distinguish Thomas reconstruction and the modern Antioch composition.

## Printing and productive labor
Use PRINT-01's published benchmarks, not its planning prices as quotes. No contact until demand. Before any paid pledge, confirm supplied text, material availability, actual binding and page count, shipping, fulfillment, tax and fee allocations, replacements and paid labor. The campaign must pay for the author/editor's time as a distinct line item. No uncosted free labor from the author or collaborators.

## Open decisions
Conventional order within letters and Gospels has been used provisionally; author can choose other orders. Artwork and materials are targets. Full Apostle, Dramaturge and AI access remain gated. No prelaunch survey or campaign has been deployed; this is ready for development and review.
