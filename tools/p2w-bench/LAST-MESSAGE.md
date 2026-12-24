**24 Dec 2026 · slot 06:54 → running IST · 12 min**

**Stage B.** Both refusal counts read zero, so the gate is the frozen snapshot: **68 frozen, 23 still
open, 3 of them with no attempt record** (`snapshot.py`, taken 2026-12-07 17:06).

    Google: 28 documents pass every check offered, of 243 verified (0 refused, page count)
    LibreOffice: 74 of 244 pass every check offered (0 refused, page count)
    .txt: 240 of 244 pass every check offered
    pending: 158 rows (deferred - not the gate)

## The attempt — `txt:eq-inline-01`, attempt 2 of 3, REVERTED

Change: `PdfToWord.toParagraphs()` skipped every line with `mate` set, but `mate` is set at CLAIM and
a mate is only ATTACHED by `addRowMates()`, which runs only when its owner starts a paragraph. Added
`Line.mateAttached`, set it in `addRowMates()`, and made the grouping loop skip only an attached
mate. Built `5fdbdeaf9adc3561`, corpus converted 244/244 (4.0 min), 37 of 244 `.docx` changed.

| measured | HEAD | arm |
|:--|:--|:--|
| `.txt` `t01_word_accuracy` (eq-inline-01) | 92.3 FAIL | **100.0 PASS** — all 19 lost tokens, 27 chars recovered |
| `.txt` `t04_structure` | 33 lines PASS | **36 lines FAIL** (source 16 rows, ceiling = drawn segments) |
| Google eq-inline-01 (gcheck, suffix `m24mate`) | 32/42 | 32/42 — no check gained, none lost |
| Google 041122-Account_Opening_Form | 26/47 | 26/47 |
| Google Account_Opening_Form_Fillable_filled | 24/47 | 24/47 |
| LibreOffice, same 3 documents | 31/42, 29/47, 28/47 | identical |

`regress.py --check` refused on one clause: `google-safe : eq-inline-01 w:drawing 15 -> 16` (the
recovered line carries a drawing). With the `.txt` still failing one check (`t04` instead of `t01`)
and no Google check moved, the arm was reverted: source restored, engine rebuilt to
`f909929be1cbc03c`, corpus re-converted, the 3 documents re-measured in Google (suffix `m24rev`),
`regress.py --check` **PASS**. Attempt recorded in `ATTEMPTS.json`; finding committed as
`FINDINGS/24DEC-MATE-ATTACH-RECOVERS-19-TOKENS-AND-EXPOSES-THE-T04-LINE-CEILING-24DEC-fixer.md`.

Next arm named by the measurement: the `t04` ceiling is the `toLines` fragmentation at
`PdfToWord.java:4444` (`outlier = max(6, median*0.85)`, 19 cuts on this page) — that one has to go
with the mate-attach fix for `eq-inline-01` to pass both checks.

## Sub-agents — two, both read-only, both answered

1. **`defect-group:audit`** (frozen, 0 attempts, one of the 3 undecided rows): **NO LANDABLE CHANGE —
   work exhausted.** Its only `landable` flag is a spent `.txt` patch already in `TxtWriter`
   (`:738`, `:784`); its one proposal (`PAGE_ROOM_MIN_TW = 1531`) is already at
   `DocxWriter.java:1735/:3085` with a measured blast radius of zero documents; all 12 documents it
   names are `.txt`-clean and all still fail `18_displacement` (43 attempts, PARKED, net −29).
2. **the `closed` classification** (`findings-group.py:191`): the 23 Dec claim is **true and the
   stores say so** — `symbol` is filed closed while `Prakashan_Print_Fidelity_Handbook` still fails
   `t03_symbols` and `t07_symbol_counts`; `line-order` is genuinely closed; `ocr` flips only on a
   prose check list. A patch is left at `/scratch/input/findings-group-closed-store-check.diff`
   (not applied): closed groups 3 → 1, `symbol` becomes `defect-group:symbol` (6 attempts), and the
   gate would gain one open row (`defect-group-big:ocr`).

## Rows closed, and what remains

Rows closed this run: **0** (no attempt landed; snapshot open stays 23, undecided 3). Attempts: **1**
recorded (`txt:eq-inline-01`). Remaining Stage B work: the same 23 frozen rows — 21 defect groups
(attempt budgets 1–10, most at 1–5), `open:401_trifold_brochure` (2 of 3), `txt:eq-inline-01` (now 2
of 3). Stage C is not open: `classpick.py` still answers `PENDING FIRST`.



---

## The txt

| | |
|:--|:--|
| Measured | **2026-12-24 06:30** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Timing

| | |
|:--|:--|
| Slot window | 06:54 → running · 11 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 36 |
| Longest silence | **2.9 min** — from 07:01:24, after `heartbeat from a run that does not hold unclaimed: corpus-slice: 10 of` |
| Silences over 2 min | 2 |
| Time with no tool call | **5 min of 10 = 55%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `#################` |
| build - compiling the engine | **2 min** | `#####` |

---

## Run facts

Started 00:45 UTC, claimed the slot 00:52, ended ~01:40 UTC (≈ 55 min). The claim went stale at
01:31 without a beacon and another fixer run took the slot — my fault, the 25-minute beacon was not
sent. Everything measured is committed and pushed (`d1d610fa6` on `main`); the slot was not released
by this run because it no longer held it.
