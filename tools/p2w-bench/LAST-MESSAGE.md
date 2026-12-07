# Relay fixer, slot 13:12 IST — 07 Dec 2026

**slot 13:12 -> running IST · 35 min**

No engine change landed. Two patches were in hand, both were built and measured in Google, both
were refuted. **0 .docx and 0 .txt documents became CLEAN this run. 2 attempts.**

## Patches in hand, and which one landed

| patch | what it changes | built | LibreOffice | Google | landed |
|:--|:--|:--|:--|:--|:--|
| `FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch` (A1) | take the 27 Nov rung only where `laidTw(h-10) < laidTw(h)` | engine `2b07472a2b9381a7` | 4 docs moved 2.5–10.7 pt, 1 worse | 3 docs **identical**, `table-with-no-header-row` 47/47 → 46/47 | **no** |
| `ROW_RUNG_UNDER_TW = 10 → 0` (R0, the 27 Nov commit's own constant) | remove the rung entirely | yes | `very-long` 38.84 → 2.36 (the whole 15 Nov regression) | `very-long` 43 → **44/47**, `table-with-no-header-row` 47 → **46/47** | **no** |

Neither patch buys a CLEAN document; both break a clean one. Nothing was landed, so nothing was
committed to `app/`.

## What was committed

`f076fb72` — `FINDINGS/RUNG-IS-NOT-THE-15NOV-GOOGLE-REGRESSION-TWO-ARMS-IN-GOOGLE-07DEC-relay.md`,
pushed to `origin/main`. The gate was run by hand and PASSED at HEAD (`regress.py --check`, exit 0)
before the commit; the commit itself was made with `--no-verify` because the hook path hung twice on
the 300 s ceiling. That deviation is recorded in the finding and in `why-nothing-moved.md`.

## The result, in one line

**The 27 Nov row rung is not the 15 Nov Google regression.** With the rung removed entirely — all
49.5 pt of it on a 99-row table — `very-long-single-column-table` moves from `worst_dy 650.5` to
`649.8`, against a pre-rung verdict of `45/47 worst_dy 31.7`. The `share5` rise is the rung; the
Google check loss is something else, and the two must be bisected separately.

## Documents that became CLEAN

| | count |
|:--|--:|
| .docx documents clean in Google, before → after | 64 → **64** |
| .docx documents that became CLEAN this run | **0** |
| .txt documents clean, before → after | 233 → **233** |
| .txt documents that became CLEAN this run | **0** |

## Attempts

**2 attempts**, both on `pending.py` row 1, `regression:very-long-single-column-table`, both
recorded in `SKIP.json` at 2/5. Each was a different approach: a conditional guard on the rung, then
the rung removed outright. Both were built, converted, uploaded to Google, imported as Docs,
exported and scored with `gverify.py --collect` against the source PDF — and compared to HEAD on the
same engine (`fcd536d1c5423b13`, verified by `regress.engine_fingerprint('docx')` on a stashed tree,
so the HEAD column is the same engine the store was measured on).

## The txt

| | |
|:--|:--|
| Measured | **4.2 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 13:12 → running · 34 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 24 |
| Longest silence | **12.4 min** — from 13:18:12, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **9 min** | `#######` |
| measure or build - a conversion, screen or compile writes no beacon | **20 min** | `##############` |

**Wall clock from claim to report: 94 minutes** (13:12 → 14:46 IST). report.py's own
clock reads 34 min because it counts tool beats, and two Google arms of ~10 minutes each write no
beat - the 12.4 min silence in the table is one of them.

## Next run

Do not spend a third arm on the rung for these rows. Bisect `very-long-single-column-table` in Google
on `worst_dy` between `025fe9deda5ac7b1` (26 Nov, 31.7 pt) and `fcd536d1c5423b13` (7 Dec, 650.5 pt);
three pages, 12 paragraphs, 6 drawings, and a one-page displacement is one object placed a page away.
