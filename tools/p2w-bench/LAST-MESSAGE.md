# 21 Dec relay fixer — Stage B. The `autoEm=1.10` handoff is refuted in Google, and the Google store is complete at 244 of 244.

**21 Dec 2026 · slot 02:17 → running IST · 1h 00m**

Slot: the `:50` run was dead 54 minutes past its last heartbeat, force-released and claimed. Engine unchanged: `52aee07e3fb0f26f`. No engine code was touched, so nothing had to be reverted.

## Stage

**Stage B — pending.** Both refusal counts are zero, so Stage A is closed and the pending list is the work.

    Google refused (page count)      : 0 of 244
    LibreOffice refused (page count) : 0 of 244

## The two clean counts, side by side

    gverify.py --report :  244 verified | 21 pass every check offered | 223 fail at least one | 0 refused
    gverify.py --matrix :  Google Docs 21 of 244   |   LibreOffice 70 of 244
                           measured on: the bytes this tree builds - both halves, 244 of 244 pairs

**Google is primary: 21 of 244 clean. LibreOffice: 70 of 244 clean.** These are the first numbers in this store's history where `--report` and `--matrix` agree on the Google count, because there is no longer an unmeasured row for the two to sum differently.

## What was wrong when I claimed it

`gverify.py --report` opened with 9 rows unmeasured against the tree engine, so the two tables disagreed on the Google clean count by eight documents. Nine rows carried a `word/document.xml` the tree does not emit — the eight scans and `very-long-single-column-table` itself, so row 1's own Google verdict was on bytes nobody has.

## Patches in hand

**None landed. One arm measured and refuted; no engine commit.** This was the 20 Dec run's explicit handoff and it is now answered.

**`-Dp2w.autoEm=1.10` is refuted.** Measured by hashing `word/document.xml` out of each built `.docx` (never zip bytes): it changes **185 documents**. All 185 were page-counted in Google (`gpage.py`, release `p2w-21dec-relay-autoem`, two chunks of 95 and 90, 185 measured, 0 failed):

    page count held at source   182
    page count WRONG              3
      12_stamp_across_page_break            2 -> 3
      Prakashan_Print_Fidelity_Handbook    10 -> 11
      bank-statement-horizontal-rules-only  1 -> 2

Three new refusals is a Stage A regression and §4d forbids it, so the arm does not land as a default despite its real LO win on the queue's head (`mutual-fund-statement` 19.50 → 0.31). Its existing scope does not rescue it: `-Dp2w.autoEm=1.10 -Dp2w.autoScope=single` changes the **same 185** documents, because `autoEm` sets the box at `DocxWriter.java:371` and that line is not gated on `autoScopeOk()`. Written up in `FINDINGS/21DEC-THE-AUTOEM-ARM-IS-REFUTED-3-NEW-GOOGLE-REFUSALS-ON-185-MEASURED-21DEC-relay.md`.

## Rows closed and attempts

    row 1  open:very-long-single-column-table   3 attempts of 3, all `reverted`, google 0
           SKIPPED - pending.py will not list it again until skip.py --reset

Three attempts on the row, each a different approach, each built and measured:

| # | arm | Google page count over what it touches | outcome |
|--:|:--|:--|:--|
| 1 | `-Dp2w.autoEm=1.10` | 185 measured: 182 hold, **3 newly refused** | reverted |
| 2 | `-Dp2w.autoEm=1.10 -Dp2w.autoScope=single` | same 185 changed — the scope does not reach the box | reverted |
| 3 | `-Dp2w.autoEm=1.12` | 6 measured: **2 of the 3 saved**, `Prakashan` still 11 of 10 | reverted |

`-Dp2w.autoEm=1.12 -Dp2w.autoScope=single` was then built and page-counted too: identical numbers, so the existing scope does not save the one document left. The row is now **SKIPPED — closed by evidence after 3 attempts of 3**, which is one of the two ways a row may close.

**Closed by measurement, not by attempt: 9 rows.** `gcheck.py` re-measured the 9 rows whose bytes the tree does not emit — `measured 9 of 9 (0 not measured, 0 refused-or-failed)`. The eight scans read **41/41 clean on both renderers** (they were 38/41 when 20 Dec last looked, on an older engine: the OCR text-layer commit fixed them and no run had been back). `very-long-single-column-table` scored 45/47, failing `18_displacement` and `44_header_footer`.

**That is the whole of the Google clean count's move: eight documents, and every one is a document re-measured onto the engine that already fixed it, not a new fix.**

## Pending and what remains

    pending.py : 184   (was 194 when the run started)
    classpick  : PENDING FIRST - 43 items closeable by a patch; nothing new starts until the list prints zero

Stage B is not done. Stage A stays closed only while refusals read 0 on both, and the next run's obvious target is the 3-document cost that keeps `autoEm` out: gate the box at `:371` on the page-fit question `:2784` already asks, then re-run the same 185-document pass, which now costs one release and two `gpage.py` calls of about 4.5 minutes each.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-21 02:35** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `--ag-01` | --agent | 03:06 | - | - |
| `--ag-02` | --agent | 03:06 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 02:17 → running · 1h 00m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 43 |
| Longest silence | **24.4 min** — from 02:34:34, after `heartbeat from a run that does not hold fixer: measuring final 2 docum` |
| Silences over 2 min | 5 |
| Time with no tool call | **50 min of 54 = 93%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `##` |
| fix - diagnose and change the engine | **3 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **38 min** | `#################` |
| other - not attributed to a tool | **5 min** | `##` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `heartbeat from a run that does not hold fixer: measuring final 2 documents through Google`
- `heartbeat from a run that does not hold fixer: re-measuring the 9 rows not current against the tree engine, in`
- `fixer: dead claim cleared by a new claim - ran 22 min, last heartbeat`

## Gates run

    regress.py --check : PASS - nothing got worse in both formats, and the table matches this engine
    debt ratchet       : 170 frozen, no document joined or deepened the debt
    google-safe        : no construct Google ignores has spread

## Commits pushed

    76040576f  the finding, the attempt record, the numbers
    b5e567a6b  the 9 re-measured Google records under benchmarks/gverify/
