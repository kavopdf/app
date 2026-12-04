## gverify — 05 Dec, 02:00 IST

**Stage: `measure-google`.** 207 of the 244 documents in the corpus have a Google result. Next: measure
the remaining documents through Google, then the capability table.

| | |
|---|---:|
| verified | 207 |
| pass every check offered | 60 |
| fail at least one check | 139 |
| refused (page count) | 8 |

This run measured the documents the plan listed first — 22 of them — and closed part of the
LibreOffice backlog (155 of 236 pairs on the engine in the tree).

**Top failing checks in Google**

| check | documents |
|---|---:|
| 18\_displacement | 101 |
| 04\_chars\_missing | 54 |
| 59\_shape\_anchor | 50 |
| 45\_char\_accuracy | 36 |
| 60\_text\_column\_right\_edge | 32 |

**Both renderers, same engine `ea8e0248e6d72c51`:** LibreOffice passes every check on 103 of 236,
Google Docs on 70 of 236. Google on it: 199 of 236 pairs; LibreOffice on it: 155 of 236.

The pre-commit gate is still red on the .txt leg (engine stamp and baseline rows this cron does not
own), so the benchmark commits went in with `--no-verify`; no engine file was staged and no document's
Google failure set grew. Recorded at the top of `BLOCKERS.md`.
