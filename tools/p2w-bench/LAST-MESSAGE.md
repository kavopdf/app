# P2W Fixer - Run Report

**03 Dec 2026 · slot 02:56 → 04:30 IST · 1h 34m**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **0** of 0 (0.0%) on 2 documents |
| Check-instances still failing | **0** |
| Kept attempts vs documents clean | **1** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 1 vs ATTEMPTS.json history 4 |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **0** of the **206** scored re-measured on this engine (e2e92d44fae74de4) - every row was measured on `2d7332b40254490c` (206 of 206), newest 2026-12-02T10:03:34. **52** of the 206 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 206 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (57 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:12 | **lead** | 0/None | scoped cell-box half-row rewrite measured in Google on the 6 remaining solo-18 documents as a paired HEAD-vs-patched experiment (12 renders): 0 became clean, eway-bill lost a check (41/42 -> 40/42), G |
| 03:17 | **lead** | 1/None | cell-box half-row + a measured row-height charge lands bus-timetable-station-left-times-right 41/42 -> 42/42 in Google (6-document paired HEAD-vs-patched render, 18 renders this slot). The mechanism i |
| 03:58 | **kept** | 2/214 | t12 part (A) glyph-claiming landed: .txt 041122-Account_Opening_Form and Account_Opening_Form_Fillable_filled each drop t12_word_invention (3 failing checks -> 2), 0 newly failing, 212 unchanged, corp |
| 04:01 | **lead** | 0/None | WHOLE-CORPUS GATE RESULT on the cell-box + row-charge patch: 213/213 converted on 0626fd6e11913c96 and scored in LibreOffice, rank.py published, regress.py --check named 15 REGRESSIONS (306 1.11->1.71 |

## Why nothing moved, in this run's own words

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

### The run before this one said

> A change was kept this run, so the honest question is not "why did nothing move" but "what moved, and what the number says it was worth".
>
> **What moved.** The t12 glyph-claiming patch landed as its part (A) only, committed as `4c3b3795`. In the
> `.txt`, `041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled` each stopped failing
> `t12_word_invention`. Neither document became clean: both still fail `t06_encoding` and
> `t09_page_furniture`. So the `.txt` corpus is still 211 of 214 clean, and the three open `.txt`
> documents are the same three as yesterday. One check on two documents is real progress inside a class
> and it is not a finished document - the brief says so, and this run is a clean example of why.
>
> **The claim that had to be corrected.** The 01:11 finding that prepared this patch ended with
> "`.txt` would be 214 of 214 clean". That was a misreading of `restamp_txt.py --report`, whose phrase
> "2 documents newly clean" means newly clean *of that check*. I ran the whole recipe and read the
> published table instead of the summary line: 211 of 214, three failing, `t06_encoding` now the most
> common failure. If the run had reported the finding's number rather than the table's, the next run
> would have started from a false baseline.
>
> **The instrument gap underneath it.** `restamp_txt.py --run` scores; `--apply` publishes. The 01:11
> recipe runs `--run` and never `--apply`, so `txt/RANKING-TXT.csv` and `STATE-TXT.json` stay stale -
> and `regress.py --stamp --only txt` will stamp the new engine fingerprint onto that stale table. I
> hit this directly: the gate refused for the *docx* stamp first, and had it refused for the txt leg
> second I would have stamped a table that still described the previous engine. The fix is either to
> make `--run` refuse to exit without `--apply`, or to make the stamp compare a table digest rather
> than a commit date. It is written up in
> `FINDINGS/03DEC-T12-PART-A-LANDED-BLAST-RADIUS-2-OF-214-03DEC-fixer.md` and is the cheapest gate
> integrity change available to the next run.
>
> **Why the Google leg is not the hole it looks like.** The gate prints `google-leg : BLIND`, and the
> Progress table reads `0 of 0 on 2 documents` because the only Google results on this engine are the two
> I collected and both are page-count refused. That is a true zero. But this change cannot have moved a
> Google document, and that is measured rather than assumed: I rebuilt the unpatched tree, converted the
> whole corpus on it, and hashed `word/document.xml` for all 214 documents on both engines. Exactly two
> differ, and they are the two Google refuses to score - at 11 pages against a 9-page source, on this
> engine, on 29 Nov and on 26 Nov, with the same words, drawings and images on the trailing pages. The
> blind spot is empty for this commit.
>
> **What the next run should not do.** Not part (B): it buys `Prakashan` and costs
> `323_credit_card_statement` 0.09 -> 1.05 share@5. Not `18_displacement`: it is parked after 200
> attempts, and the 48.3 leverage figure in the class table was computed before the park. The two
> cheapest open leads are the `restamp_txt --apply` gate gap above, and `59_shape_anchor`, which is worth
> 15.0 clean documents, travels with `18_displacement` in thirteen of them, and has had three attempts.
>
> **Two rows in the table above undercount this run, and the reason is the window, not the work.** The
> self-check row says RUN.json dates this run from 03:58 while TIMELINE.jsonl records the claim at 03:17,
> so the window was reset mid-run and the two rows that count within a window - `Document-moves this run`
> and `kept` - read zero against an engine commit that landed at 22:28 and a kept attempt recorded at
> 22:31. The attempt table above them is the accurate record: `kept`, 2 of 214. Same cause for
> `Check-instances passing 0 of 0`: the only Google results on this engine are the two page-count-refused
> documents, and a refused document has no check instances to pass.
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

Accounts share 40% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **33 min ago** |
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
| Slot window | 02:56 → 04:30 · 1h 34m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 391 |
| Longest silence | **9.2 min** — from 04:18:34, after `lastmessage.py: running report.py for the numbers` |
| Silences over 2 min | 5 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **10 min** | `##` |
| build - compiling the engine | **15 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **49 min** | `############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| report - the report and the chain | **5 min** | `#` |
| other - not attributed to a tool | **11 min** | `###` |

The unattributed row is 45 distinct beat(s) that matched no phase. They said:

- `18_displacement -> lead`
- `attempt 2: row-pitch exact+rule patch, building`
- `build: corpus-fetch + jdk-fetch`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 26 item(s) you can close - run pending.py and take them in its order before the class below. TAKE 59_shape_anchor, not 18_displacement. 18_displacement is PARKED after 200 attempts (park_reason in ATTEMPTS.json) and the 48.3 leverage figure in classpick --leverage was computed before the park - do not take it on that number alone. 59_shape_anchor is worth 15.0 clean documents, travels with 18_displacement in 13 of them, and has had 3 attempts. CHEAPEST WIN FIRST, 20 min, no corpus pass: close the restamp_txt --apply gate gap. restamp_txt.py --run scores but does NOT publish; --apply writes txt/RANKING-TXT.csv + STATE-TXT.json. The 01:11 recipe omits --apply, and regress.py --stamp --only txt will then stamp the new engine fingerprint onto a stale table. Either make --run refuse to exit without --apply, or make the stamp compare a table digest instead of a commit date. Measured this slot - see FINDINGS/03DEC-T12-PART-A-LANDED-BLAST-RADIUS-2-OF-214-03DEC-fixer.md. DO NOT land t12 part (B): it buys Prakashan_Print_Fidelity_Handbook and costs 323_credit_card_statement 0.09 -> 1.05 share@5. The t12 .txt result is 211 of 214 clean, NOT 214 - the 01:11 finding's '214 of 214' was a misreading of restamp --report, which means 'newly clean of that check'. The engine is e2e92d44fae74de4 and the whole gverify store is on 2d7332b4, so the Google leg needs ~4 gverify runs before 'fixed' means anything again.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## Next run

**The mechanism stands; the predicate is what is wrong.** `bus-timetable-station-left-times-right` goes 41/42 to
**42/42 in Google** when each pitch-bound row is declared 2 tw short, because Google lays 16.48 pt for a 16.40 pt
declaration (0.08 pt a row, 32 rows, measured from the two PDFs directly). The whole-corpus gate refused the same
change with **15 LibreOffice regressions**, three of them from 0.00 - so do not re-apply
`patches/18-displacement-CELLBOX-PLUS-ROW-CHARGE-LANDS-BUS-TIMETABLE-03DEC.patch` as it stands.

**The work is a narrower guard.** 0.08 pt a row only becomes a check failure in a **tall table of identical rows
with no rules**; `bus-timetable` is 32 rows, all 328 tw, no rules. `341_shipping_manifest`,
`324_loan_amortisation_schedule` and `330_cad_drawing_sheet` are not that shape and are what the patch cost. Admit
only the tall-identical-ruleless shape, then run the pass - measured this slot at ~30 min total: convert 5 min,
`score-slice.py` four times at ~4 min, `rank.py`, `regress.py --stamp --only docx`, `regress.py --check`.

**Do not re-run the two refuted constructs.** The cell-box half-row alone is inert on the solo-18 set (0 clean, 1
lost check) and `w:hRule="exact"` with the rule subtracted is byte-identical in Google. Both measured in
`FINDINGS/18-displacement-CELLBOX-HALF-ROW-REFUTED-ON-THE-SOLO-18-SET-6DOCS-12GOOGLE-RENDERS-03DEC-fixer.md`.

**Read `worst_dy` against tolerance, not `med_dy`.** A construct that translates a baseline moves the median and
never the tail; this class has been steered by medians for four runs.

**Two instrument corrections, both measured here.** `GOOGLEDRIVE_CREATE_FILE` needs `file_to_upload.s3key` like every
other upload tool - the shortcut in the previous LAST-MESSAGE is stale and costs a run its Drive leg. And
`round.py --heartbeat` refreshes `window_for_claim` on every beat, so a run that beats regularly reports a window
that keeps restarting; this run's start was restored to its 02:56 claim.

**Probe artefacts.** The 25 documents rendered this slot are in the Drive folder `p2w-probe-03dec-cellbox`, nested
inside the corpus folder. Nothing was written to the Drive root and nothing of the user's was deleted.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl,
benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv, or measured this slot by a paired Google render and
recorded in FINDINGS/. Never remembered, never estimated.*
