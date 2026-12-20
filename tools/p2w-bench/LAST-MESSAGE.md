# P2W Fixer - Run Report

**20 Dec 2026 · slot 16:03 → 16:39 IST · 35 min**

> **How long this run took: 16:58 → 18:47 IST, 79 minutes.** The 35 minutes above is `report.py`'s own
> slot record, and it describes the dead claim this run recovered at 16:58, not this run. The watchdog
> released this run's claim while the corpus score ran 50 minutes without a beacon, so the slot record
> moved on to the run that followed. Both numbers are true of different things; neither is a claim about
> a document. See the two process defects at the foot of this report.

## Which stage, and the two numbers that decide it

**STAGE B — PENDING.** Both refusal counts are zero, so Stage A is finished and the pending list is the work.

    Google      refused (page count) : 0 of 244
    LibreOffice refused (page count) : 0 of 244
    pending.py                       : PENDING (185)

## The clean counts, side by side

| | Google (primary) | LibreOffice (secondary) |
|---|---|---|
| refused (page count) | **0** of 244 | **0** of 244 |
| pass every check offered | **21** of 244 | **70** of 244 |
| engine | 52aee07e3fb0f26f, 244 of 244 current | 52aee07e3fb0f26f, 244 of 244 current |

`gverify.py --matrix`: both halves measured on the bytes this tree builds, 244 of 244 pairs — one engine, not a mix.

## The work this run: row 1, and the patch that was in hand

Row 1 of `pending.py` was `regression:table-across-page-break-repeated-header` (attempt 4 of 5). A patch was
already in the tree: `PATCHES/SPACER-SPEND-FRAC-1.00-20DEC-unlanded.patch`. HEAD had moved, so I re-applied
its intent by hand: `SPACER_SPEND_FRAC` 0.70 → 1.00, plus a new `SPACER_SPEND_FRAC_PAGE_TOP` 0.70 for a
spacer that starts its page.

Measured before and after, both renderers, full corpus:

| leg | before | after | result |
|---|---|---|---|
| LibreOffice, 243 of 243 scored | 82 clean | 82 clean | 238 identical, 1 better, 4 worse by ≤0.35 pt |
| `regress.py --check` | PASS | **PASS** | the gate cannot see this change |
| **Google, all 131 documents whose bytes moved** | — | — | **3 better, 7 worse, net −4 checks** |
| documents made fully clean | 0 | **0** | the arm buys nothing |

Google was measured on all 131 changed documents through release `fixer-20dec-spacer100` — 0 refused,
0 not measured. Better (3): `payslip-label-left-amount-right` 38→39, `gst-invoice-multipage-item-table`
43→44, `404_sudoku_grid` 43→44. Worse (7): `041122-Account_Opening_Form` 26→25,
`Account_Opening_Form_Fillable_filled` 24→23, `eway-bill` 46→45, `script-tamil-01` 40→39 — those four by
gaining `25_invisible_text`; `373_leave_application_form` 45→44, `390_wide_data_appendix` 44→43,
`script-devanagari-heavy-08` 40→39.

**Patches in hand: 1. Landed: 0. Reverted: 1.** The hard rule is no regression of any type, so the arm
comes out. Engine and store restored to HEAD, rebuilt, `regress.py --check` PASS, corpus and table back on
`52aee07e3fb0f26f`. Nothing about the engine changed on main this run.

## Why it failed, in one paragraph

Putting the whole gap in `w:before` forces `w:line` to the 1-twip hairline. A collapsed line box reads in
Google as text that occupies no space, and `25_invisible_text` fires — four of the seven losses are that
one check. The patch's premise is sound and its remedy is wrong: the dose-response on `362_price_list_dense`
(HEAD med_dy +16.2 → spacer zeroed −2.2 → all-in-`before` +13.0) does prove `w:line` exact is charged
~1.69× on this construct, not the 21.6 % the old comment claims — and that document still sits at 41/42,
still failing `18_displacement`. Committed as
`FINDINGS/THE-SPACER-SPEND-100-ARM-IS-REFUTED-ON-GOOGLE-20DEC-fixer.md` with a 131-row per-document CSV.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-20 18:05** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 16:03 → 16:39 · 35 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 26 |
| Longest silence | **12.6 min** — from 16:24:11, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **30 min of 35 = 85%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **20 min** | `###############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **4 min** | `###` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `row1 attempt2: probing raw engine bytes in Google to isolate the 59_shape_anchor run`
- `row1 attempt 3 recorded: row-slack guard, page counts hold, 59 clears`

*This Timing block is `report.py`'s, read from the slot record it owns. It describes the 16:03–16:39 IST
window because the watchdog released this run's claim during the 50 minutes the corpus score ran without a
beacon, and the slot record now belongs to the run that followed. This run's own window was 16:58–18:47 IST,
79 minutes; that is the defect named below, and it is mine.*

## Rows closed, attempts, what remains

* Rows closed: **0**. Row 1 goes to attempt 4 of 5, refuted with a measured number, not ignored.
* Attempts: **1** — `regression:table-across-page-break-repeated-header`, a change that differed from HEAD,
  built, converted (131 of 244 `.docx` moved), measured on both renderers before and after, compared
  against HEAD, and reverted with the reason recorded in `ATTEMPTS.json`.
* Remains: 185 pending rows; Google 21 of 244 clean, LibreOffice 70 of 244. Stage C is 222 Google
  documents away and cannot start while the pending list has rows.

## What the next run should do

Do not rebuild this arm and do not tune the fraction — the failure is the hairline, not the dose. If the
`w:line` over-charge is to be paid at all it must be paid without collapsing the line box: keep `w:line`
at a value Google charges honestly and declare a **smaller** gap, rather than the same gap in a different
property. And note the gate lesson: `regress.py --check` is share5 on the LibreOffice render, and this
construct is reader-neutral there by construction, so the gate passed a change that lost Google checks.
A reader-neutral change must be judged on Google or the gate will keep waving them through.

## Two process defects this run, both mine

1. **No beacon for 50 minutes.** The corpus score runs as six 250 s slices and I did not heartbeat between
   them. The watchdog saw a stale claim, released the fixer slot, and another run took it mid-work — the
   exact failure in `FINDINGS/FORTY-THREE-PERCENT-OF-CLAIMS-DIE-WITHOUT-RELEASING-11DEC-agent.md`. A long
   measurement must heartbeat between slices, not around them.
2. **`pod-prep.sh` OOMs at 4 workers on this 1607 MiB pod.** It died at conversion with the whole pod at
   the memory limit; `corpus-convert.py --ensure -j 2` finished the same work in 3.1 min. `pod-prep.sh`
   should default to `-j 2` on a pod this size.
