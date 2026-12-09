# Philo books and Scrolls native addresses

9 December 2026 · v0.12.18

[Native passage reader](native/) · [Book map](api/v1/philo-book-map.json) · [Scrolls address index](api/v1/scrolls-native-index.json) · [Input audit](api/v1/native-mapping-audit.json) · [Retrieval controls](api/v1/native-mapping-controls.json) · [Workplan](WORKPLAN-PROGRESS.md)

## Philo: book identity recovered within the source edition

All 31 original TEI XML files and 31 repaired text files match the pinned corpus manifest at alexanarch commit `bb9ae0e293d08e107b0f12eb0b51258dabebc863`. Every one of the 7,901 flat rows matches its XML section's number and text. The comparison excludes notes, joins retained XML text chunks with spaces, and collapses whitespace; it does not alter the seated text.

| Multi-book file | Explicit XML books | Sections by book |
|---|---|---|
| Allegorical Interpretation | I–III | 108 / 108 / 253 |
| On Dreams | I–II | 256 / 302 |
| Life of Moses | I–II | 334 / 292 |
| Special Laws | I–IV | 345 / 262 / 209 / 238 |

The source's book ancestors establish the identities of these 11 books; the 27 other files have no book ancestor and retain section-only addresses. Together these map all 38 previously audited physical segments. For example, *On Dreams* I.229 and II.229 now resolve separately, with edition-qualified CTS addresses ending `:1.229` and `:2.229`. A bare section in a multi-book file is rejected in the new reader rather than silently choosing a book.

This is an edition-qualified source mapping. Printed pages and other editions have not been independently collated. Historical relation citations that omitted a book still require interpretation; successful retrieval does not decide which book a historical writer intended. The earlier physical-segment selector and audit are retained unchanged.

Attribution: Cohn–Wendland, *Philonis Alexandrini Opera*, via OpenGreekAndLatin/First1KGreek. The original source and book maps carry edition, editor/date/volume metadata, scan links, SHA256, Git blobs and CC BY-SA 4.0 attribution. The underlying printed edition is public domain; the digital source terms remain attached.

## Scrolls: exact document and source-unit labels

Both manifest-verified flat collections are indexed: 16,286 biblical-witness rows and 36,592 non-biblical rows. They contain 1,000 collection/document entries, 997 distinct raw document labels and 11,179 source units. Three document labels occur in both collections; those collection-specific witnesses remain distinct. These are emitted-flat-layer counts, not a new manuscript census. The source metadata's 1,001 scroll nodes and 11,182 fragments measure a different layer; original-node coverage has not been reconciled here.

The index retains each document label, opaque source-unit label and native line, including 2,219 complex unit labels with joins or letters. It stores compact runs of physical file line, native line and length. There are no duplicate full addresses within either collection. No source-unit label is converted into a biblical chapter or verse, and a joined fragment is never treated as its first numeric member. Native line zero is valid where present. Requested missing lines are reported explicitly; absence in the flat source is not a finding that the manuscript has no text there.

The reader supports exact selections such as **1QS, unit 6, lines 4–5**. It keeps reconstruction brackets and other characters as seated. Uncertainty, correction, alternate and removal annotations beyond that flat text remain in the original Text-Fabric features. The flat labels do not establish a separate parent-fragment/column hierarchy; that original-node mapping is still open.

Attribution: Martin G. Abegg, Jr., James E. Bowley and Edward M. Cook; Text-Fabric conversion by Jarod Jacobs, Martijn Naaijer and Dirk Roorda, ETCBC/CACCHT. Payload and derived address-index terms: **CC BY-NC 4.0**; the repository's software/record license does not replace the payload license. The reader fetches source text only after the user enables noncommercial research access. The access flag is checked before a network request and before returning cached text. This is a client-side research-use choice, not authentication or technical prevention of other uses. No new transcription mirror is published by this tranche.

## Verification and remaining checks

The core controls verify all 38 full Philo book/section-only selections, 76 endpoints and all 7,901 rows; all 11,179 Scrolls units, 22,358 endpoints and all 52,878 rows; rejection of ambiguous Philo books, wrong editions, malformed ranges and nonexistent/composite-mismatched Scrolls units; and both cold-cache and warm-cache noncommercial gates. All 33 fetched text inputs pass SHA256 and Git-blob verification through the actual loader. A tiny synthetic gap fixture tests line zero and missing-line reporting; it is not literary evidence.

The browser page and responsive layout are implemented. A local Chromium smoke test could not launch: the installed browser wrapper points to a missing executable and Playwright has no installed browser binary. Consequently local/deployed browser behavior, mobile interactions and remote-source CORS remain unverified; see [browser check status](api/v1/native-browser-controls.json). The existing broad text catalog keeps the Scrolls disabled; this new route requires explicit opt-in. No native text row is counted as a new literary relation or methods observation.

## Reproduce

The preparation script fetches only pinned public input files and verifies their hashes; the explicit flag enables the Scrolls' noncommercial inputs. Source XML and corpus bytes need not be committed again.

```sh
python relations/api/v1/prepare-native-inputs.py --directory /tmp/rf-native-inputs --noncommercial
python relations/api/v1/build-native-mapping.py --input-dir /tmp/rf-native-inputs --philo-text-dir /tmp/rf-native-inputs/philo-text --check
node relations/api/v1/check-native-mapping.mjs --input-dir /tmp/rf-native-inputs --philo-text-dir /tmp/rf-native-inputs/philo-text --check
```
