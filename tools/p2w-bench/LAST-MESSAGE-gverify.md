gverify run — 01 Dec 2026

Stage: classify. 214 measured through Google, 206 scored, 8 refused on page count, 154 fail at least one check.

Both halves already carry the engine in the tree: Google 206 of 206 pairs, LibreOffice 206 of 206 pairs. `--lo-stale` found 0 of 0 stale, and `--plan` reads 0 to go. Nothing was outstanding to measure this slot.

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| 18\_displacement | 107 | 89 |
| 04\_chars\_missing | 54 | 2 |
| 59\_shape\_anchor | 49 | 39 |
| 60\_text\_column\_right\_edge | 47 | 15 |
| 13\_text\_colours | 32 | 1 |
| 45\_char\_accuracy | 32 | 1 |

Capability table, regenerated and compared against the committed copy: byte-identical, so there was nothing to add to `benchmarks/GOOGLE-VS-LIBREOFFICE.md`. LibreOffice passes all 42 checks on 88 of 206 documents; Google on 52 of 206.

Next: classify. The class table is older than the results it summarises, so the failing 154 belong to the classifier cron, not this one. Stopping here — no engine code touched.
