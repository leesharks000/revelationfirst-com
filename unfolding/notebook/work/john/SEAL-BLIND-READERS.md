# SEAL: the two owed second readings (sealed before any second reader sees a packet)

6 December 2026. The packets carry the texts only. The keys name each item's source, and for T1 the first reader's type. Both are hashed here and are not given to the readers. Packets built by `blind_packets.py` (seed 20261206).

| File | sha256 |
|---|---|
| Q21-BLIND-PACKET.md | 9e60f600987928963ae0d1632b3a5ed0f1c7e1dd226f0a0bf9b2f2aff9e7688b |
| Q21-KEY.json | 4305acad918b71a87fcf7effc84c1dbaf94d0156ecec7347948c066c5ad8e52a |
| T1-BLIND-PACKET.md | 8e422d01f3c94d5a32730b4e543778dae691948a673a4c7e281f3cac17f525e3 |
| T1-KEY.json | 8a429ea9965c0b66b8d557793d65ac8a21c37ae4d0838d8dd65befd5b96ee323 |

**Readers.** Each reader has not read JOHN-WORKING or THOMAS-WORKING, and is given only the packet. LABOR and PRAXIS may serve if given only the packet; that each has seen earlier versions of these files is disclosed, and it counts against blindness. A reader with no prior exposure is preferred.

## Q21 (JOHN-WORKING J5.2): what carries the John–Revelation frames

The packet holds 40 items, shuffled. Twenty are John against Revelation and twenty John against the Synoptics: one verse pair per distinct REL-02 relation, drawn at random.
- **H-Q21:** the share of class (a) among the Revelation items exceeds its share among the Synoptic items by at least 0.25. Class (a) is the act borne by Jesus or his hearers in John, by another bearer in the other text.
- **Against:** the difference is under 0.10.
- **Between 0.10 and 0.25:** undecided.

## T1 (THOMAS-WORKING T1; JOHN-WORKING J4): the John–Thomas reversals

The packet holds 29 items, shuffled: the nineteen sealed pairs of DESIGN-JT, and the ten baseline speeches of DESIGN-BASELINE that paired.
- **Release (T1 carries):** on the nineteen, the second reader's REVERSE/KEEP agrees with the first reader's R/K on at least 14. And the REVERSE share among the nineteen exceeds the REVERSE share among the ten baseline items by at least 0.30.
- **Against:** the REVERSE shares differ by less than 0.10.
- **Unresolved:** agreement under 14 of 19. The typing then needs a sharper definition before any rate is read.
