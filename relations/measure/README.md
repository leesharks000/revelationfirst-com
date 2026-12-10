# LINKS measurement reader · v0.14.0 integration

This public reader exposes **links2 v0.3.1 (5.19bl)**, the existing exploratory research engine, at `/relations/measure/`. The original Python scorer is replayed unchanged. The pinned dependency hashes and MACULA edition are recorded in `../api/v1/links-browser.json`. It is current to source commit `8d0386fcc41cfd0599a3bfc3bbdd6ed20ad0f891`, not a promise to auto-track future engine edits.

## Reading and exporting

Choose one NT work and a verse, closed range, chapter, comma-separated selection or `all`. Select any subset of Revelation as candidate scope, or leave it blank for all 405 verses. Ranks always refer to all Revelation. Direct and direct-plus-context views use the original score totals. Up to twenty positive candidates per anchor verse are retained; the reader displays eight before expansion. Each verse remains separately addressed, including within a whole-work selection. A fixed-pair form inspects any Revelation verse, including below the top twenty.

A reading URL restores work, unit, candidate scope, score mode and selected pair. Session JSON includes retrievals, selected-pair Greek and witnesses, all twelve kinds, weights, lambdas, source hashes, payload identities, precision and limits. A measurement does not create a graph edge automatically. The graph and comparative field link here; the wider-edition field retains its explicitly scoped surface-token measures.

## Detection and limits

Kinds: LEMMA, ROOT, OPP, FIELD, PAIR, SPAN, RECIP, F_SAME, F_NEGATE, F_EXCHANGE, F_VOICE and F_OPPOSE. Exact words, including names, remain in. FIELD is an annotation meaning-subdomain match, not contextual sense disambiguation. SPAN concerns adjacent feature verses. Negation is a four-token pre-verb window. Frames use MACULA argument/referent annotations and collapse middle into active. The source `witness()` labels are reproduced; source scoring and witness enumeration are not identical exhaustive analyses. Not every semantic or compositional transform is represented.

The direct score combines normalized, rarity-weighted channels with fixed emergent weights after five development rounds. The local term uses bounded context within two feature verses. The global term is zero: its source lift threshold failed. Dependent channels are not independent witnesses. Whole-book averaging, one-to-one church assignments, statistical significance and historical direction are not inferred here. Original failed gates and later corrections remain in the research/methods browsers. Thomas, Philo, Scrolls, Josephus and other traditions are outside this replay and retain their existing readers and discovery routes.

## Binary contract

There are 27 per-book feature files and 75 score chunks (102 files; 73,965,627 packed bytes). A single reading requests only the needed work features, Revelation features, and the score chunk(s) containing its verses. Every packed and decoded payload has byte length and SHA256 verification.

Each score chunk is channel-major, little-endian, row × 405 columns. Fourteen Float32 channels appear first: the twelve weighted-kind contributions divided by the median positive direct score, local contribution and global contribution. Two Float64 channels follow: unscaled original direct D and original context S. Each Float64 block is aligned to eight bytes. Ranking uses these Float64 totals, never a sum of rounded channels. Maximum observed error when summing the Float32 direct contributions versus the source Float64 direct total: 7.30042691543531e-6.

Features preserve original Greek, lexical/root/domain sets, Greek forms, verb frames, reciprocal flags and all source text addresses. Root pairs and adjacent-verse spans are rebuilt from these exact exported sets by the source witness rules. All-NT feature frequencies are retained for original witness rarity. Edition omissions and featureless addresses are exposed rather than silently filled.

## Reproduction and acceptance

Run the command in `../api/v1/README.md` using the exact MACULA file. `build-links-browser.py` adapts paths only before importing original code; it does not change scoring, parameters or annotations. The package records the six scoring/dependency hashes, fixed weights and their history. Stable build settings are recorded in the example command; other numerical-library builds can have floating rounding differences and should publish their own manifest.

`check-links-browser.py` exercises real Chromium desktop and emulated phone views. Eight source fixtures reproduce original Float64 totals/ranks, rounded contributions and full witness objects, including polarity and role/voice transforms. It also checks unit retrieval, restricted candidate scope, exact names, reading URLs, exports, invalid ranges and corrupted-hash rejection. This is engineering acceptance, with zero new historical experiments or independent readers. Physical devices remain untested.

Annotations and displayed Greek: Clear Bible / Biblica, [MACULA Greek](https://github.com/Clear-Bible/macula-greek), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes here are derived features, scores, packaging and interface presentation. Full source and dependency hashes retain provenance.

Live postflight: all 19 browser checks passed on revelationfirst.com and all 127 initial release files matched their Git blob hashes (74,613,086 bytes). [Live acceptance](../api/v1/links-browser-acceptance.json), [local acceptance](../api/v1/links-browser-acceptance-local.json), [deployment checks](../api/v1/links-deployment-checks.json). Initial release commit: `d987436e5ca3ea32565478b16fd049dddb42672a`.
