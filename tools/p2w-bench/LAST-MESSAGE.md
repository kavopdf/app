**STAGE A — refusals zero on both renderers.** slot 04:18 -> running IST. Google refused **7 of 244**, LibreOffice refused **0 of 244**. Stage A is the only legal work and that is what this run did.

| | |
|:--|:--|
| Measured | **2026-12-17 03:18** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## The two numbers that decide the stage

| renderer | pass every check offered | refused (page count) |
|---|---:|---:|
| **Google (primary)** | **13 of 244** | **7 of 244** |
| LibreOffice (secondary) | 68 of the 237 pair rows - the 7 Google-refused documents have no pair | 0 of 244 |

Both are exactly where they were when the run started. Nothing got worse, nothing got better, and that is the honest result: the one patch this run built was measured on both renderers, failed its own measurement, and was reverted in the same run.

## Patches in hand: one. Landed: none.

The patch made `shaveLastBodyGap` fall back to an even shave over the page's body gaps when its single candidate gap sits inside a table - the case that leaves `script-devanagari-heavy-08`'s last 13 words on a second sheet.

It worked where it was aimed: that document went **2 pages -> 1 in Google**, last ink 838.7 of 842.0, and its Google score went from *refused* (scored on nothing) to **40/47**. Google refused 7 -> 6 of 244. `regress.py --check` passed on the full corpus and so did the txt gate.

Then the other instrument was read, and it refuted the change:

- the document it fixed went **45/47 -> 43/47 in LibreOffice**, gaining `18_displacement` and `59_shape_anchor`;
- **six documents that passed every LibreOffice check stopped passing**, each on `18_displacement` - `317_rti_response`, `370_offer_letter`, `373_leave_application_form`, `52_one_cm_margin_wide_body`, `73_marksheet_subject_marks_grade`, `checkbox-blank-05`;
- LibreOffice "pass every check offered" went **68 -> 62**.

The reason is arithmetic, not tuning. Shaving k gaps by d each removes k*d from the page, but the last line moves up by the whole of it - the gaps are cumulative. An even shave therefore cannot keep a 10 pt page reduction under the `clamp(0.35*size, 1.5, 4.5) pt` tolerance `18_displacement` uses, whatever per-gap cap is chosen. Buying a page count by shortening a page always pays in displacement. So `5bfb63724` is reverted in `63db4f796`, and `ATTEMPTS.json` 00_page_count attempt 101 is corrected from `kept` to `reverted` with that measurement - a `kept` record for a reverted commit is a lie the next run would act on.

**One defect found in the gate itself.** `regress.py --check` did not catch it: its docx measure is share@5px from the pixel pipeline, which stayed flat while the 42-check instrument moved. A change can now pass the commit gate and still cost six documents their clean status on the renderer the goal counts.

**Rows closed: 0.** **Attempts: 1**, on `00_page_count` (attempt 101) - built, converted, measured before and after on Google and LibreOffice, compared against HEAD, reverted with the reason recorded.

## What this run committed instead

Three findings, each a diagnosis the next run does not have to re-derive:

- `17DEC-THE-CHARGE-IS-THE-DEFECT-FOUR-SINGLE-PAGE-OVERFLOWS-agent.md` - the four single-sheet refusals are one defect in the *charge*, not four: the page-fit test prices Google's line box at a flat 1.18 em when NotoSerifDevanagari lays 1.555; excludes cell growth from the page test (330_cad owes 1640 twips against a measured 76.7 pt spill); and charges a drawing carrier 1 twip for a 212.5 pt box (eq-matrix).
- `17DEC-THE-UNCHARGED-TAIL-THREE-MULTI-PAGE-OVERFLOWS-agent.md` - 041122, Fillable and Prakashan render 9/9/10 in LibreOffice, exactly the source count; only Google says 12/12/12. The charge is added at two emitters (`flowRow`, `flowFromBox`) and anything reaching a page by another route is invisible to the page-fit test.
- `17DEC-THE-EVEN-BODY-GAP-SHAVE-CLEARS-ONE-REFUSAL-AND-COSTS-SIX-LO-PASSES-17DEC-relay.md` - this run's own refutation, with the numbers.

## What remains

7 Google page-count refusals, 0 LibreOffice refusals, so Stage A still owns the pipeline. Behind it, 153 pending rows and 144 open classes untouched, as the order requires. The next run should build the **charge** - a measured per-face line box and cell growth inside the page test - not another shave: the shave route is now closed by measurement.

## Timing

| | |
|:--|:--|
| Slot window | 04:18 → running · 1h 02m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 188 |
| Longest silence | **16.8 min** — from 04:19:03, after `pending.py: reading the pending gate` |
| Silences over 2 min | 6 |
| Time with no tool call | **32 min of 61 = 52%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `###` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **48 min** | `#################` |
| other - not attributed to a tool | **3 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `stage A: shaveLastBodyGap returns 0 on devanagari because the 2nd-last gap is a table gap; writing the even fa`
- `stage A: patch built, devanagari 1 page in Google; re-measuring the corpus for the gate`
- `00_page_count -> kept`

State: engine `cc26032089ec6e51`, corpus byte-identical to the run-start build (0 of 244 `word/document.xml` differ), `regress.py --check` PASS, txt gate PASS, pending 153. Run time 64 minutes, 22:48-23:52 UTC.
