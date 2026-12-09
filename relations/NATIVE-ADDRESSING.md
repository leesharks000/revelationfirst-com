# Philo books and Scrolls native addresses

9 December 2026 · v0.12.19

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

Both manifest-verified flat collections are indexed: 16,286 biblical-witness rows and 36,592 non-biblical rows. They contain 1,000 collection/document entries, 997 distinct raw document labels and 11,179 source units. Three document labels occur in both collections; those collection-specific witnesses remain distinct. These are emitted-flat-layer counts, not a new manuscript census. The original-node bridge now reconciles the 1,001 scroll nodes and 11,182 fragment nodes, preserving distinct IDs behind reused raw labels. See the v0.12.19 section below.

The index retains each document label, opaque source-unit label and native line, including 2,219 complex unit labels with joins or letters. It stores compact runs of physical file line, native line and length. There are no duplicate full addresses within either collection. No source-unit label is converted into a biblical chapter or verse, and a joined fragment is never treated as its first numeric member. Native line zero is valid where present. Requested missing lines are reported explicitly; absence in the flat source is not a finding that the manuscript has no text there.

The reader supports exact selections such as **1QS, unit 6, lines 4–5**. It keeps reconstruction brackets and other characters as seated. The original-node bridge now links reconstruction, uncertainty, correction, alternate and removal flags to their exact sign slots. These slot positions are separate from readable-text character offsets. The original TF model has sign/line/fragment/scroll nodes and no separate column node type. Its labels do not independently verify physical joins or column reconstruction.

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


## v0.12.19 — Original nodes, annotations and Philo citation candidates

[TF bridge and reconciliation](api/v1/scrolls-tf-bridge.json) · [Bridge controls](api/v1/scrolls-tf-controls.json) · [Philo citation candidates](api/v1/philo-locus-resolution.json)

All 14 required original TF features plus the two flat source files are manifest-verified. Every one of the 52,878 emitted rows maps bijectively to its original line node; every original sign has a line, fragment and scroll parent verified by slot containment. The original model contains 52,895 line nodes. Its 17 whitespace-only lines were omitted by the flat export; the bridge retains their node IDs and addresses as not emitted, without manufacturing readable text. Every original scroll and fragment node has at least one emitted row.

Four raw scroll labels are reused across original nodes: 4Q88, 4Q483, 11Q5 and 11Q6. Three flat unit labels group separate original fragment nodes: biblical 4Q483 f1, 4Q29 f2ii+4 and 4Q34 f6_9. The bridge keeps those original identities distinct even when the user selects the shared flat address. This accounts for the difference between 11,182 original fragment nodes and 11,179 flat source units. It does not authenticate a physical join.

The linked direct-sign flags cover 661,789 reconstructed signs, 92,266 uncertain signs, 5,698 corrected signs, 577 alternate-reading signs and 2,264 removed signs. These are existing source annotations, not independent textual verdicts or new experimental samples. The original definitions and integer values are retained, including degrees of uncertainty and ancient/modern corrections. The reader offers optional source-node and flag details with exact absolute sign-slot runs.

Independent reconstruction concatenates source glyph, punctuation and after-sign values, brackets rec=1 runs, closes at line ends, removes empty bracket pairs and collapses whitespace. It reproduces all 52,878 emitted lines. The normalization rule was recovered through comparison; the original export script was not recovered. The bridge retains the original slot/feature information rather than treating normalized character positions as original coordinates.

For Philo, 1,371 participant citations already in the lexical projection were reviewed using exact reported raw work tokens. There are 946 unique compatible addresses in the mapped current edition and 425 citations compatible with multiple books. All candidates remain explicit. A unique current-edition address does not independently verify the historical quotation or its intended book, and no historical apparatus-contaminated experiment has been rerun. Other relation collections/nonstandard citation forms remain a separate coverage task.

The independent TF parser follows the published [file format](https://annotation.github.io/text-fabric/tf/about/fileformats.html); implicit-node/escape/range/edge-union behavior was checked against [the upstream reader](https://github.com/annotation/text-fabric/blob/4449aa4516a6e3324a1ac31862708e355c64b462/tf/core/data.py). Corpus-wide text reproduction and slot containment pass. Parser fixtures cover implicit nodes, reversed/overlapping ranges, escaped values, integer absence/zero, last assignment and edge union. Actual API controls join every emitted row, preserve all source text/references, reconcile annotation totals and reject missing rows, wrong sources, corrupt hashes, off-line annotation slots and missing noncommercial consent, including cached access.

Browser/mobile/deployed verification remains open for the reason recorded above. No evidence or experimental counts increase. Independent manuscript-image/printed-edition collation, historical Philo citation adjudication and physical joins remain open.

Reproduce the original-feature bridge (the explicit noncommercial flag is required):

```sh
python relations/api/v1/prepare-native-inputs.py --directory /tmp/rf-native-inputs --noncommercial --tf
python relations/api/v1/build-scrolls-tf-bridge.py --tf-dir /tmp/rf-native-inputs/tf --flat-dir /tmp/rf-native-inputs/dss --manifest /tmp/rf-native-inputs/dss-MANIFEST.sha256 --check
node relations/api/v1/check-scrolls-tf.mjs --flat-dir /tmp/rf-native-inputs/dss --check
```

The Philo resolver accepts the exact pinned `extended-lexical.json` identified in its output:

```sh
python relations/api/v1/build-philo-locus-resolution.py --projection /path/to/pinned/extended-lexical.json --check
```
