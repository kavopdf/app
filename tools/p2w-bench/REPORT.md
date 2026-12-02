# Fixer report - 2026-12-03 04:56

```
# P2W Fixer - Run Report

**03 Dec 2026 · slot 04:56 → running IST · 16 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **2455** of 2612 (94.0%) on 62 documents |
| Check-instances still failing | **157** |
| Kept attempts vs documents clean | **1** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1 |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **12** of the **60** re-measured on this engine - **146** of the 206 scored are still on an older engine, and **40** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **3** run(s) for the 146 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `00_page_count` - taken from the pending list (58 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:11 | **lead** | 0/None | mechanism of the phantom extra page found and PROVEN in Google on two documents: anchorShape() writes one w:p per anchored text box and Google bills each one ~0.83 pt of flow its sz=2 w:line=1 exact a |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> The one document that moved this slot - `bus-timetable-station-left-times-right`, 41/42 -> **42/42 in
> Google** - was measured, landed, and **refused by the gate on a whole-corpus number**. That is the run.
>
> **The number.** The corpus was converted on the patched engine, scored 213/213 in LibreOffice, published by
> `rank.py` and stamped, all inside this slot. `regress.py --check` answered **15 REGRESSION(S)** and
> **REFUSED**. It buys one Google document and costs fifteen in the proxy - three of them (`341_shipping_manifest`
> 0.00 -> 0.69, `324_loan_amortisation_schedule` 0.00 -> 1.36, `330_cad_drawing_sheet` 4.91 -> 6.10) were
> **clean** documents that the change makes dirty. A change that takes a clean document and makes it dirty is
> the clearest signal there is that the predicate is wrong, not that the gate is. Everything was reverted:
> `app/`, `benchmarks/` and the engine stamp are at HEAD, the corpus is reconverted on HEAD, and
> `regress.py --check` passes again.
>
> **What the run found, in one sentence each.** The source PDF draws `bus-timetable` at a pitch of **16.40 pt**;
> the engine declares exactly 328 tw = 16.40 pt; **Google lays 16.48 pt**, 32 times, which is 2.56 pt of drift
> at the foot of the table and the whole of what `18_displacement` was still charging after the cell-box
> constant came off. Declaring each pitch-bound row 2 tw short removes it and makes the document clean. And
> `w:hRule="exact"`, which the repo's own patch file proposed as the fix for a renderer that grows rows, came
> back **byte-identical** on 5 of 6 exports - that theory is dead on measurement.
>
> **Two constructs refuted before the third nearly landed.** The cell-box rewrite alone went 0 clean on the
> six solo-18 documents and lost `eway-bill` a check, for a reason now measured rather than argued: it
> translates every run in a table by a constant, so it moves `med_dy` (bus-timetable +4.2 -> +1.2, a 71%
> improvement) and leaves `worst_dy` (5.9 -> 3.2, against a 3.01 pt tolerance). `72_bank_statement` is the
> proof in one row - median improves 0.3 pt, worst run does not move at all. The class has been steered by
> medians for four runs and this is why.
>
> **What the next run should do, and it is not another patch.** The mechanism stands; the *predicate* does not.
> 0.08 pt a row only accumulates into a check failure in a **tall table of identical rows with no rules** -
> `bus-timetable` is 32 rows, all 328 tw, no rules. The three documents the patch newly broke are not that
> shape. So the work is to make the guard admit that shape and nothing else, then re-run the corpus pass
> (~30 min, measured this slot: convert 5 min, score 4 slices of ~4 min, rank, stamp, check) - which now fits
> a slot comfortably, and is the reason this run's corpus pass was worth doing even though it refused.
>
> **Two instrument facts, both re-measured rather than trusted.** The Drive leg works end to end from a
> sandbox, 24 renders for 24 in one gathered batch of 18 calls; and the previous LAST-MESSAGE's shortcut -
> "`GOOGLEDRIVE_CREATE_FILE` as a Google doc, no s3key needed" - is **stale**, because that tool's live schema
> requires `file_to_upload.s3key` exactly as `UPLOAD_FILE` does. A run that trusts it loses its Drive leg on
> the first call.
>
> **Two honesty notes.** `delegate_task(background=true)` still returns synchronously on a scheduled run -
> measured this slot, `status=completed` after 183 s with the platform's own note that it ran inside the turn -
> so pending items 2026-12-01 13:39, 2026-12-01 21:19 and 2026-11-30 06:25 are answered and the answer is no.
> And `round.py --heartbeat` refreshes `window_for_claim` on every beat, so a run that beats regularly reports a
> window that keeps restarting; this run's start was restored to its 02:56 claim, which is why the header reads
> a real duration rather than the last beat.
>
> **The sub-agent's angle landed even though the run's own idea did not.** A second agent instrumented the
> engine over all 214 PDFs and derived the narrow guard the next run needs: fire the charge only on a table
> that draws **no rule on any side**, has **no row separator**, and whose **every row's pitch is the same
> twip value**, with at least 8 rows. On the six deciding documents that separates cleanly — `bus-timetable`
> (33 rows, one pitch 328, ruleless, no separator) fires; `341_shipping` and `324_loan` (ruled), `330_cad`
> (ruled, mixed pitch), `salary-slip-corporate` (mixed pitch) and `68_journal` (unruled and even-pitch, but
> row 5 draws a 0.375 pt separator) do not. It also corrected two numbers in this run's own finding:
> `bus-timetable`'s table is **33** rows, not 32 (the header shares the pitch), and its 32 `rowStroke`
> entries are all rejected against the table's nil insideH — so a test on a stroke's *presence* would refuse
> the one document the charge fixes, and the test has to be on its *weight*. Saved, uncompiled and unmeasured,
> at `patches/18-row-charge-NARROW-GUARD-03DEC-UNVERIFIED.patch`; the nine other regressions of the refusal
> were **not** evaluated against it, so the separation is proven for six documents and claimed for none.

## The txt

| | |
|:--|:--|
| Measured | **1.3 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t06_encoding` - 2 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 04:56 → running · 16 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 34 |
| Longest silence | **4.5 min** — from 04:57:06, after `fetching corpus` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `###` |
| build - compiling the engine | **6 min** | `########` |
| fix - diagnose and change the engine | **2 min** | `###` |
| report - the report and the chain | **0 min** | `#` |
| other - not attributed to a tool | **4 min** | `######` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `fetching corpus`
- `google round-trip on 60_page_border`
- `00_page_count -> lead`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 28 item(s) you can close - run pending.py and take them in its order before the class below. TAKE 59_shape_anchor, not 18_displacement. 18_displacement is PARKED after 200 attempts (park_reason in ATTEMPTS.json) and the 48.3 leverage figure in classpick --leverage was computed before the park - do not take it on that number alone. 59_shape_anchor is worth 15.0 clean documents, travels with 18_displacement in 13 of them, and has had 3 attempts. CHEAPEST WIN FIRST, 20 min, no corpus pass: close the restamp_txt --apply gate gap. restamp_txt.py --run scores but does NOT publish; --apply writes txt/RANKING-TXT.csv + STATE-TXT.json. The 01:11 recipe omits --apply, and regress.py --stamp --only txt will then stamp the new engine fingerprint onto a stale table. Either make --run refuse to exit without --apply, or make the stamp compare a table digest instead of a commit date. Measured this slot - see FINDINGS/03DEC-T12-PART-A-LANDED-BLAST-RADIUS-2-OF-214-03DEC-fixer.md. DO NOT land t12 part (B): it buys Prakashan_Print_Fidelity_Handbook and costs 323_credit_card_statement 0.09 -> 1.05 share@5. The t12 .txt result is 211 of 214 clean, NOT 214 - the 01:11 finding's '214 of 214' was a misreading of restamp --report, which means 'newly clean of that check'. The engine is e2e92d44fae74de4 and the whole gverify store is on 2d7332b4, so the Google leg needs ~4 gverify runs before 'fixed' means anything again.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
