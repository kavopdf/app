# P2W Fixer - Run Report

**20 Dec 2026 · slot 14:25 → 15:20 IST · 54 min**

**STAGE B.** Both refusal counts are zero, so the pending list is the work. The `:50` run was dead, not
quiet - last beat 60 minutes old against a 45-minute window, 82 minutes after its claim with 0
attempts - so the slot was force-released at 14:24 and claimed at 14:25. Reason in `BLOCKERS.md`.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |

| | Google | LibreOffice |
|---|---:|---:|
| Pass every check offered | **21 of 244** | **70 of 244** |
| Refused (page count) | **0 of 243** | **0 of 244** |

Google first, as the primary renderer. 243 of 243 Google pairs and 244 of 244 LibreOffice pairs are on
the engine in the tree (`52aee07e3fb0f26f`), so neither half is an engine mix.

## Pending, and what the attempt found

    PENDING (136)   0 closeable by a patch, 0 blocked on a Google measurement, 136 with no verdict

**Rows closed: 0. Attempts: 1.** Row 1 `regression:table-across-page-break-repeated-header`, recorded
`reverted`. Its `share5 9.41 -> 32.40` is the `page-fit` post-pass, and
`page-fit-restore-cost.json` already records this document with both directions measured - fit 32.40
share5 and 45/47 Google, un-fitted 0.54 and 44/47 losing `59_shape_anchor`. OWNERSHIP 4d refuses a
worsening on either renderer in either direction, so the row cannot be closed by a patch until that
check is repaired on the un-fitted bytes. Measured on the tree engine this run, not quoted: raw engine
bytes **2.01**, shipped bytes **32.40**, **45/47** re-measured by `gverify.py --lo`. The two `.docx`
differ in 90 `w:trHeight` and 820 `w:spacing` attributes, every one **+8 twips**, text identical.

## Patches in hand: two committed, one table refused

No engine change and no `.docx` change. The run's substantive work was a complete scoring pass - the
score store lives outside the repository, so this pod started at 0 of 243:

    score-slice.py        0/243 -> DONE, 243/243 scored on 52aee07e3fb0f26f
    rank.py               published, STATE verdict "OK: no regressions against baseline"
    regress.py --check    REFUSED the commit

The refusal is four image-only scans, 0.06 to 0.35 share5 worse than the last commit's table:
`hand-note-ruled-01` 13.88 -> 14.23, `scan-form-clean-05` 1.06 -> 1.39, `scan-form-shadow-06`
0.84 -> 0.90, `scan-tilted-08` 0.17 -> 0.23. Only 4 of 244 rows differ from the committed table, so the
table was not stale in general - this pass reproduces it and the four are the movement. **The table was
reverted, not committed.**

Landed instead, both gate-PASSed and pushed:

* `6179d975b` **is** the commit that costs those four scans, measured on two builds with the sidecars
  present: the parent reproduces the committed rows to the digit and the commit moves all four. The
  only difference in `word/document.xml` is the added `<w:vanish/>` on the OCR transcript runs - the
  transcript is hidden but its runs still occupy the layout, so a tail of the scan's ink crosses the
  5 pt threshold (`scan-form-shadow-06` p90 8.64 -> 9.12, max 27.84 -> 28.80).
* `measure1.py` **could not see that**, and would have called the commit innocent: it symlinked only the
  PDF into its shard while `ConvertAll.sidecarHook()` looks for `<name>.ocr.json` beside it, so every
  image-only scan converted with no text layer. It now symlinks the sidecar too. Verified:
  `measure1.py scan-tilted-08` -> 0.23, max 28.80, the pipeline's own value.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-20 14:16** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

**One deployed, not two.** The bisect above ran as a sub-agent and answered the question the table
refusal needed; it is recorded (`regrA-05`). The release gate refused for the second and the slot was
released with `--force`, saying so rather than padding the count with an agent that had nothing to do.

## Timing

| | |
|:--|:--|
| Slot window | 14:25 → 15:20 · 54 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 167 |
| Longest silence | **12.7 min** — from 15:07:43, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **27 min of 54 = 50%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `##` |
| fix - diagnose and change the engine | **12 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **35 min** | `##############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 11 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a force release - ran 22 min`
- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 193 to go`

## What remains

1. Take the transcript's layout cost out of the flow as well as its ink, or land `6179d975b` knowing
   the four - until then a complete scoring pass cannot be published.
2. `59_shape_anchor` on this document's un-fitted bytes. That is the only thing that closes row 1.
3. `pending.py` does not read `page-fit-restore-cost.json`, though it already reads `EXEMPT.json` and
   `DEBT-SNAPSHOT.json` for the same purpose. Not changed this run: moving a row out of the work list
   deserves its own run with the numbers in front of it.
