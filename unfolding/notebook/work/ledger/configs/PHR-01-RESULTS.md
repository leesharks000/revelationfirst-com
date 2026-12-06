# PHR-01 — results against the seal

Seal: SEAL-PHR-01.md (sha256 70a62b8a…). Instrument: phr.py (skip-bigrams at distance 1–3, SAME/OPP slots, span 8, ≥3 slots, ≥2 SAME, min df ≤ 200, summed idf ≥ 16, 6 relabel nulls). Outputs: phr01.json, phr01-links.jsonl, phr01.log. Not committed.

## 1. Totals

1.1 Links observed 2,750; null mean 34.2 (OPP 11.5 + plain 22.7). Ratio ≈ 80.

1.2 Plain links 2,525 vs 22.7. OPP-flagged links 225 vs 11.5.

## 2. The five predictions

| | Sealed | Result | Status |
|---|---|---|---|
| R1 | ≥8 of Matthew's 12 formula citations found at the named LXX place (±2 vv.) | 6 of 12 | **failed** |
| R2 | Isaiah and Psalms in Matthew's top 5 LXX partners | Isaiah 22 (1st), Jeremiah 10, Psalms 10 (joint 2nd) | held |
| R3 | ≥2 of Ezekiel, Daniel, Isaiah in Revelation's top 5 | Ezekiel 14 (3rd), Daniel-OG 10 (6th, tied at the 5th value) | held at the margin |
| R4 | OPP ratio ≥ 1.5× plain ratio | OPP ≈ 19.6, plain ≈ 111 | **failed** (and see §4: the OPP count is contaminated) |
| R5 | ≥4 of Mt–Mk, Mt–Lk, Mk–Lk, Eph–Col, 2 Pet–Jude in the NT top 5 by ratio | Mt–Mk, Mt–Lk, Mk–Lk; then Mk–Jn, Mt–Jn; Eph–Col 6th by ratio (39.0), 2 Pet–Jude lower (11.0) | **failed** (3 of 5) |

## 3. R1 by citation

3.1 Found (6): Mt 1:23 / Isa 7:14; Mt 2:18 / Jer 38:15; Mt 3:3 / Isa 40:3; Mt 12:19–20 / Isa 42:2–3; Mt 13:14 / Isa 6:9; Mt 21:5 / Zech 9:9.

3.2 Missed (6): Mt 2:6 / Mic 5:1; Mt 2:15 / Hos 11:1; Mt 4:15–16 / Isa 8:23–9:1; Mt 8:17 / Isa 53:4; Mt 13:35 / Ps 77:2; Mt 27:9–10 / Zech 11:13.

3.3 What the misses share. Each is either short in rare roots (Hos 11:1 is four words, three of them common; Isa 53:4 the same), or rewritten off the LXX wording (Mic 5:1 negated and expanded; Zech 11:13 recombined with Jeremiah; Isa 8:23–9:1 compressed). The first kind is below the instrument's floor (≥3 slots, idf ≥ 16). The second kind is the ordered-transform case the instrument is meant to see and does not yet see: a negation (Mic 5:1 "least" → Matthew "by no means least") is exactly curse + bless at phrase grain.

## 4. Defect found in reading: the OPP flag

4.1 The top OPP-flagged links are parallels, not transforms: Mt 11:19 / Lk 7:34; Mk 2:17 / Lk 5:31–32; Heb 1:8–9 / Ps 44:7–8; Mt 6:24 / Lk 16:13. In each, both opposed roots (δικαι/αμαρτ, αγαπ/μισ) stand in both texts.

4.2 Mechanism. The O-variant key maps a root to its opposite. When a passage carries both members of an opposed pair, the opposite of X's root matches the other member already present in Y, and the box is flagged OPP though nothing was turned.

4.3 So the 225 counts boxes containing an opposed pair, not boxes in which one text turns the other. R4 is uninterpretable as sealed. This is a defect, disclosed here; it is not repaired inside PHR-01.

4.4 The repair is the next instrument: a slot counts OPP only when X has a, Y has opp(a) at the aligned slot, and Y's box lacks a (and X's box lacks opp(a)). Conditional on SAME anchors, as already planned.

## 5. Readings worth keeping

5.1 Mk 13:24–25 / Philo, Spec. 1.142? (sun, darkness, moon, light) is the one cross-corpus OPP-flagged link in the top 14. To be read in place before anything is said of it.

5.2 James–LXX carries 16 OPP-flagged links, the most of any NT–LXX pair. Under §4.2 these are likely antithetic-parallelism clusters, not turns. To be rerun under the repaired flag.

5.3 The Septuagint catalogue holds a catch-all label "The_Old_Testament_in_Greek" (16 Revelation links). It must be resolved to books before R3-type rankings are read; it may hide Isaiah.

## 6. Standing

6.1 The phrase grain recovers named citation at 50% and partner ranking for Matthew and Revelation. It does not recover short citations or rewritten ones, and its OPP flag does not measure transformation.

6.2 Next, in order: (a) repaired OPP, conditional on SAME anchors, sealed with the R1 misses (Mic 5:1, Zech 11:13) as named targets; (b) resolve the catch-all LXX label; (c) the scrolls through the Greek–Hebrew bridge; (d) frames.
