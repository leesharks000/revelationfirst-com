# DESIGN-TRI2 — the instrument repaired, and the triangles searched for (sealed before any count)

Sealed 2 December 2026, before any count. Working file PAUL-WORKING.md, P12. Script tri2.py, bound to this hash.

The author, 00:28: "lets fix those instrument defects and run triangles".

## The two repairs (P10.5)

1. **The family rule.** In tri.py each lemma took one id, the shortest family it shared with another lemma. That split a verb from its noun when only one of them had also been matched to a shorter family: μακροθυμέω → μακρ-, μακροθυμία → μακροθυμ-. Stem alternations split others (θλίβω/θλῖψις, ὑπομένω/ὑπομονή, κατάρα/ἐπικατάρατος). The repair is ROOT in scripts/rel.py (FAM unchanged, so earlier scripts are unaffected). Lemmas are joined when they share a stem, or when their stems agree after one trailing vowel is dropped, with a final stop taken with its own -σ- form and the last ο read as ε, given a shared Louw–Nida subdomain (or domain, under the guards written in rel.py), with one prefix removed at most. Within a joined group the id is the shortest family every member holds. Checked before sealing on the instrument only (no count of this design): μακροθυμέω and μακροθυμία now share one id; so do θλίβω/θλῖψις, ὑπομένω/ὑπομονή, κατάρα/ἐπικατάρατος, δοκιμή/δοκίμιον/δοκιμάζω, φυλάσσω/φυλακή/φύλαξ. 160 of 5,249 lemmas change id. Known residue: proper names joined by stem (Πέργαμος/Πέργη), and a stem shared by προφήτης and πρόφασις that is older than this repair.
2. **The window rule.** A window is three consecutive verses of one book, and only full windows count (the old rule let a book's last one or two verses stand as a window, and its tie rule then picked 1 John 5:21 wherever nothing matched). Where no window holds any of S, the anchor has no best window and its book is not tallied.

## R. The twenty anchors again (described)

DESIGN-TRI's twenty anchors are run again with ROOT and the window rule, in its classes (through, past, none). Q1 and Q2 were sealed under the old instrument and stand as they fell; this run is reported beside them, not as a new test of them. Q3's tally (which book of the catholic letters is best for each anchor) is reported for the first time.

## T. The triangle search

Corpora: Revelation; the catholic letters K (James, 1–2 Peter, 1–3 John, Jude); the nine (Romans, 1–2 Corinthians, Galatians, Ephesians, Philippians, Colossians, 1–2 Thessalonians). Content lemmas of MACULA Nestle 1904 under ROOT. A root is *marked* if it stands in 120 or fewer verses of the New Testament.

A triangle is a Paul verse p and a full window w of K such that:
- **pivot**: at least one marked root stands in p, in w, and in Revelation (the place Revelation holds);
- **turn**: at least one marked root stands in p and in w and nowhere in Revelation (Paul and the letter agree on a word Revelation does not use).

For each triangle the Revelation place r is the full three-verse window of Revelation holding most of the pivots (ties: fewest roots outside the pivots, then earliest). For each Paul verse and each book of K only the best window is kept (most turns plus pivots; ties as above). Score: the sum of log(N/n) over pivots and turns, N the verses of the New Testament, n the verses holding the root.

## Predictions

T1. Rom 2:4 forms a triangle with a window of 2 Peter holding 3:9, with μετανο- among the pivots and μακροθυμ- among the turns (the A8 triangle of P10.5, which the old instrument could not see).
T2. Gal 3:13 forms no triangle with a window of 1 Peter holding 2:24 (the A14 agreement is configurational: the tree as the place where something is borne for us).
T3. Rom 5:4 forms a triangle with a window of James holding 1:3, with ὑπομεν- among the pivots and δοκιμ- among the turns (the chain of trial, Rom 5:3–4 against Jas 1:2–4 and Smyrna, P10.7).
T4. Rom 2:13 forms no triangle with a window of James holding 1:22 (hearers and doers: ἀκούω is not marked, so there is no pivot).
T5 (described). How many triangles there are; how they fall by book of K and by letter of Paul; the thirty highest by score, read in the seat.

Nothing here bears on direction among the three. Counts are reported as they fall.
