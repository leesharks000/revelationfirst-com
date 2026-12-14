# Symmetric contact, through the Open Relations Instrument

14 December 2026. Lee (15:37): "every instrumentation proceeds thru the open relations instruments. if those instruments arent good, they need to change there."

Earlier the same afternoon this session ran three ad hoc instruments (a five-letter-stem link count, an exact-frame count, and two-book lemmas) outside the Open Relations Instrument. They were blind in exactly the ways the instrument had already been built to surpass, and they are withdrawn: their scripts and outputs are removed, and their numbers are not to be cited.

## What is here

- `READING-SEVEN.md`: 1 and 2 Thessalonians, 1 Timothy, Titus, Philemon, 2 and 3 John read against Revelation (15:29). Each has contact. The instrument's own trace readings (`relations/api/v1/trace-readings.json`) already hold all 27 books against Revelation: Philemon 5 borrowings, 2 John 8, 3 John 10, Titus 20, 2 Thessalonians 27, 1 Thessalonians 37, 1 Timothy 50.
- `CALIBRATION.txt`: the 24 relations of that reading, as calibration targets. `cal_ranks.txt`: where links2 v0.3.1 (the instrument's measurement engine) ranks each against Revelation's 405 verses. 13 of 24 in its top ten; six at rank 1.
- `links2_sym.py`: links2 v0.3.1 imported unchanged and run with each of the 27 books in turn as the column set. Its first act reproduces links2's Revelation run exactly (an assertion). Output `links2_sym.json`, table `links2_sym_table.txt`.

## What the symmetric run gives

The rule sealed in `links2_sym.py` before the run: two books are in contact if any verse pair reaches tau, the weakest calibration relation that links2 ranks in its top ten (D/scale 5.525, Phm 1:1 / Rev 1:9). The result is that every book is in contact with every other, 26 of 26 each. At this threshold the binary test does not discriminate: the direct score is positive for almost every verse pair, so contact at the grain of verse relations is universal. The sealed test is uninformative, not a finding either way.

Observed, not sealed: by the count of verse pairs at or above tau, against what the two books' lengths predict, Revelation stands at 1.40, third of 27, behind 1 John (1.43) and 2 John (1.41), above every Gospel and every Pauline letter.

## What the instrument needs, from this run and the reading

1. **Symmetry.** The measurement layer scores each verse against Revelation only; the trace readings are readings against Revelation only. Neither can test a lateral claim. `links2_sym.py` is the engine made symmetric; the published reader (`relations/measure/`) is not yet.
2. **Form.** links2 states that it does not see "sequence and order". The contact Lee names first (15:28) is at the grain of form: Revelation a letter containing letters, sayings and narrative. The instrument has no layer for form, and 3 John 9 against Rev 2:2 (a letter to a church: rank 46) is the calibration it fails for that reason.
3. **Synonymy beyond one subdomain.** 2 Thess 2:4 against Rev 13:4 (σέβασμα and προσκυνέω, the one worshipped): rank 230.
4. **Negation beyond a four-token window.** Not writing, 2 John 12 and 3 John 13 against Rev 10:4: ranks 56 and 119.
5. **A contact rule that discriminates.** Binary contact at a fixed score is universal at verse grain. Lee's claim (15:28) is graded by grain: generic contact first, then finer arrangements, "the same relation at different grains". The rule has to be stated per grain, form first, and sealed before it is run.

Lee's claim stands on the reading and on the form, not on these runs.
