# 16 Dec relay (04:11 IST) — STAGE A: Google 9 refused, LibreOffice 0

**slot 03:53 -> running IST · 45 min**

**The stage is A, and the two counts that decide it are Google 9 of 244 refused and LibreOffice 0
of 244 refused.** Nothing outside the page-count row was taken, as the order of 10 Dec requires.

## What this run did, in four lines

1. **The slot was dead when I arrived.** The :50 run claimed at 22:23:29Z and wrote no beat, no
   beacon and no commit; `--claim-fixer` still answered "busy - last activity 39 min ago (stale
   after 45 min)" at 22:48. I took the slot at 22:54:54Z - a 31-minute hole in a 45-minute slot.
2. **Landed `45a8fd63e`**: a beat-less claim is now reaped at the 15-minute grace instead of at the
   45-minute window, which is what `CLAIM_NO_BEAT_GRACE_MIN` was written for and what the code did
   not do. `test_claim_needs_a_beat.py` gains the case (claim 25 min old, last beat 39 min) that
   **fails at HEAD and passes here** - proved by reverting the file and re-running it.
3. **One attempt on the page-count row, a measurement not a construct**: the spill on
   price-list-right-aligned-amounts is one trailing note placed by `w:spacing w:before="1898"`
   (94.9 pt), and 200 tw (10 pt) of extra room takes it **2 pages -> 1 in Google**. The control
   reproduces the store's 2, so the pipeline measured the bytes it thinks it did.
4. **Two findings landed** (`9a44dba10`): the per-document audit of all nine, and the arm spec.
   Only price-list is clearable from its own gap; 300 needs 1580 tw plus a companion clause; the
   other six cannot be reached by this family at all.

**Google refused 9 before and 9 after. LibreOffice 0 before and 0 after. No document got worse.**
Rows closed: 0. Run duration: 27 minutes, of which 13 were lost to a dead claim and a test tool
that claims the real slot.

> **Read the two tables below with this caveat.** `report.py`'s window was reset mid-run when
> `test_claim_remote.py` claimed on origin and archived this live run's claim as dead (blocker
> `07c8e59d1`). So its "3 attempts" counts two from the :50 run beside my one, its slot line says
> 03:53, and its Subagents row says none were recorded although two were. The attempt of mine is
> the `lead` row at 04:38. **This run's real window was 22:41:09Z -> 23:08Z, 27 minutes**, of which
> 13 were lost to the dead claim and to the test tool.

# P2W Fixer - Run Report

**16 Dec 2026 · slot 03:53 → running IST · 45 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 128 documents |

## Progress

| Check-instances passing | **9452** of 10226 (92.4%) on 235 documents |
| Check-instances still failing | **774** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - .txt age: measured 6.9 h ago vs nothing re-measures it on a schedule; gate snapshot: taken 2026-12-07 17:06 (204 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.34%** — mean 6.71 → 13.92 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **235** re-measured on this engine - **0** of the 235 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **9** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:price-list-right-aligned-amounts` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:26 | **reverted** | None/None |  |
| 04:26 | **reverted** | 0/None | auto construct (lineRule=auto autoBox=advance autoFirst=0 autoScope=single): Google 9->6 (300 2->1, price-list 2->1, script-dev 2->1 CLEARED; 330/eq-matrix/itr unchanged; 041122/Fillable/Prakashan byt |
| 04:38 | **lead** | 0/None | bisection through Google Drive: the spill is one trailing note placed by w:spacing w:before=1898; raising the whole body 200 tw (10 pt) takes it 2 pages -> 1, 0 tw reproduces the store's 2. itr needs |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **6.9 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 03:53 → running · 45 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 34 |
| Longest silence | **32.5 min** — from 03:53:53, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **41 min of 45 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| fix - diagnose and change the engine | **9 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **32 min** | `################` |
| record - attempt, handoff, class rows | **2 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 213 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 9, LibreOffice refused 0 - read live off gverify.py --report on engine 7cef7b3b4a2da27c, 244 of 244 measured. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## Why nothing moved, in this run's own words

The refusal did not move because the mechanism is a **height** defect and every height lever is
already closed: `w:trHeight hRule="exact"` was built and measured on all nine on 16 Dec and
refused (it clips, or moves the row whole to the next page), `w:lineRule` is closed on both
renderers, and the autoslack family fires on one document. What this run added is the dose: Google
needs **10 pt** more room on price-list and **more than 19.35 pt** on itr - the second cannot be
paid out of that document's top margin at all. The arm spec states plainly that the
no-fitted-constant trigger is provable and **inert** (the doses needed are 1666 / 1944-2537 / 4566
tw against an engine undercount of 1531), so landing it would have been an engine change that moves
no document on a tree whose numbers are already measured. I did not land an inert change.

## The two tool defects this run measured and did not fix

* `test_claim_remote.py` **claims the real slot on origin** from a `test_*` file, and at 04:27 it
  archived this live run's claim into `RUN-HISTORY.json` as "found dead, no beat, 2.8 min" - a
  phantom row of exactly the kind the 11 Dec finding counted 37 of. I reverted the phantom files
  rather than commit false evidence.
* Its case 8b (`re-claim at 57 min, our beacon also 57 min old`) **fails at HEAD, before my patch**,
  proved by `git checkout -- round.py` and re-running it. Both are in `BLOCKERS.md` as unresolved,
  both are tool fixes for the next run, neither is an engine change.
