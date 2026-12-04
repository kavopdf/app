gverify run — 4 Dec 2026

Stage: classify. 244 measured through Google, 236 scored, 8 refused on page count.
LibreOffice passes every check offered on 102 of 236; Google on 68 of 236.
Both halves sit on engine ffc0602ac3221d26 — Google 236 of 236 pairs, LibreOffice 236 of 236, so no document is waiting on a stale render.

The capability table was regenerated from gverify.py --matrix and came out identical to the committed copy, so there was nothing new to commit this slot. It is current, not stale.

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| 18\_displacement | 119 | 95 |
| 04\_chars\_missing | 67 | 7 |
| 59\_shape\_anchor | 54 | 41 |
| 60\_text\_column\_right\_edge | 42 | 23 |
| 47\_margins | 41 | 28 |
| 17\_matched\_runs | 41 | 7 |
| 45\_char\_accuracy | 40 | 2 |
| 13\_text\_colours | 32 | 1 |

Next: classify — 168 documents fail at least one check, and the class table is older than the results. That is the classifier cron's turn; this run measures and stops.
