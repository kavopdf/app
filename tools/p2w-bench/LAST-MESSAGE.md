# P2W Fixer - Run Report

**27 Dec 2026 · slot 00:02 → running IST · 20 min**



> **STAGE B, one attempt spent on `defect-group-big:encoding` (4 -> 5 of 10) and it landed nothing: widening t08's reader to see a row line's cells makes 3 documents newly fail t08_line_order (244 scored | 0 newly clean, 3 newly failing, 241 unchanged), so the population drop attempt 4 was refused on is not a reader bug. Google clean 28, LibreOffice clean 75, .txt 242 of 244, refused 0 of 244 on both gates, snapshot 7 open.**

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 658d89848a3cca19 |
| Age of that measurement | 407 min |
| STALE | newest measurement is 407 min old (limit 180) |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 123 documents |

## Progress

| Check-instances passing | **9820** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **819** |
| Kept attempts vs documents clean | **44** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries defeA-03 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | gate watermark: 7 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-121.97%** — mean 6.71 → 14.90 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 00:18 | **reverted** | None/None | ATTEMPT 5/10 (26 Dec 18:4x UTC slot) - THE t08 READER CANNOT SEE A ROW LINE'S CELLS, AND WIDENING IT REFUTES ITSELF. Change: tools/p2w-bench/verify_txt.py only - the t08 txt_seq is built by a new _t08_txt_seq(lines, src_by_text) that splits a multi-cell row line into one piece per cell (the split _t |

## Why nothing moved, in this run's own words

> **STAGE B. Google refused 0 of 244 and LibreOffice refused 0 of 244, and the gate is the frozen
> snapshot: 68 frozen, 7 still open (`defect-group-big:column`, `encoding`, `field`, `font`, `table`,
> `defect-group:image`, `defect-group-big:stamp`). Nothing new may start until those close.**
>
> **This run spent one attempt on `defect-group-big:encoding` (4 -> 5 of 10), and it landed nothing.
> It did, however, close the question attempt 4 left open.**
>
> Attempt 4 (26 Dec, 16:53 UTC) dropped TxtWriter's re-told table rows: `Prakashan_Print_Fidelity_Handbook`
> `t12_word_invention` 89 -> 0, and the .txt gate refused it on t08's partner population 268 -> 263.
> The natural reading was that the population rule measures .txt formatting: the 5 lost partners
> (`DATE OF ISSUE`, `TIME, IST`, `11:42`, `REVIEW DUE`, `26 November 2027`) are still in the .txt as
> the right-hand cell of a kept grid row, and t02 already reads them there (pairs 699 -> 706). t08
> reads whole lines only.
>
> So this attempt widened the t08 reader — one file, `verify_txt.py`, a new `_t08_txt_seq` that reads a
> multi-cell row line as its cells only when every cell that resolves to one source line sits on one
> source baseline (0.25 * size, half the writer's own `ROW_TOL = 0.5`). Everything else in t08 is
> untouched. `restamp_txt.py --run` over the whole corpus: **244 scored | 0 newly clean, 3 newly
> failing, 241 unchanged.**
>
> | document | HEAD partners / in_order | patched | verdict |
> |---|---|---|---|
> | 315_gazette_notification | 26 / 26 | 34 / 33 | pass -> FAIL |
> | magazine-2col-pullquote-spanning | 38 / 38 | 40 / 39 | pass -> FAIL |
> | report-2col-table-spanning-both-columns | 34 / 34 | 74 / 72 | pass -> FAIL |
>
> 6 documents improve (abstain -> judged) and 2 lose a partner. The three inversions are **real**:
> `315_gazette_notification` bucket 50 carries `months", the words "one month" shall be` at position 1
> where the source draws it at position 9. The reader was not wrong; t08 was blind to a real fault on
> those three documents, and widening it would take .txt clean 242 -> 239. **Reverted.**
>
> **What that settles:** the population drop attempt 4 was refused on is not a reader bug that can be
> fixed. The Prakashan t12 fix needs those three documents' .txt line order fixed first — a different
> row. Do not rebuild either the naive or the baseline-gated t08 cell reader.
>
> **Two subagents, both answered:** (1) the t08 population rule audit — false refusal in principle, and
> it proposed the pieces reader (refuted by the corpus measurement above); (2) a narrowing of that
> reader on the source baseline — also refuted: on the real corpus the same 3 documents still fail.
>
> **State left:** engine 658d89848a3cca19, no engine or writer change from this slot; Google clean 28 of
> 244, LibreOffice clean 75 of 244, both refused 0; .txt 242 of 244; snapshot 7 open; `regress.py
> --check` PASS; `selfcheck.py --save` clean.

### The run before this one said

> STAGE B: Google refused 0 of 244 and LibreOffice refused 0 of 244, and the gate is the frozen
> snapshot (68 frozen, 7 still open). The one thing that moved this run is the .txt product:
> **241 -> 242 clean of 244**.
>
> **`defect-group-big:column` attempt 4/10 - THE HOIST GUARD - KEPT (commit 45f4cc867).**
> `TxtWriter.hoistLastPara()` hoisted a paragraph the model parked at the end of a page above every
> line of that page. It now hoists only when that paragraph's own top is strictly ABOVE its
> predecessor's top (`blocks.get(last-1)`). The hoist was written for 305's letter-spaced seal ring
> (top 270.9, appended after a footer at 781.9); legal-pleading-us-02 simply ENDS with its notary
> block (rule 412, "Notary Public" 436) and was hoisted above every numbered line:
> `t08_line_order source=18 txt=17 FAIL -> PASS` (8/12 applicable, 8 passed).
>
> The lever is new for this row because it is **TxtWriter-only**. Attempts 1-3 were all in
> `PdfToWord.mergeRaisedFragments` (the shared model), so every one of them moved .docx bytes and lost
> Google checks; `scope.py: scope txt` proves this change cannot move a .docx byte.
>
> Measured, whole corpus: 244/244 .txt reconverted (corpus-slice.py --force, 3 slices); 6 of 244 .txt
> changed; restamp_txt 244 scored, **1 newly clean, 0 newly failing**; .txt clean 241 -> 242 of 244
> (99.2%); txt gate (regress-txt-gate.sh) PASS, IMPROVED 2 (legal-pleading-us-02 t08 fail->pass,
> 400_comic_page_speech_bubbles rows 14->15), 0 worse; regress.py --check PASS; Google clean 28 and
> LibreOffice clean 75 untouched; refused 0 on both gates.
>
> **Rows closed on the snapshot: 0.** `defect-group-big:column` stays open - the group's own Google
> checks still fail (60_text_column_right_edge 55 of 244, 62_table_columns 5 of 244). Attempt budgets
> left: column 6, encoding 6, field 7, font 7, table 5, stamp 6, image 4.
>
> **Subagents (2), both landed as FINDINGS files.** `txtwriter-t08`: can t08 on legal-pleading-us-02
> be fixed inside TxtWriter.java alone? YES - hoistLastPara :738-762, guard top >= prevTop; the
> inversion is the notary block, not a torn row (that became the attempt). `eqinline-t01`: who owns
> eq-inline-01's t01_word_accuracy? NONE of the 7 frozen rows - the diagnosis sits in chars-missing
> (10/10, closed), the fault is two dropped page-1 source lines in PdfToWord (:5771-5782 / :5867), so
> no .txt-only lever; no attempt spent.
>
> **Stage D.** selfcheck.py: 219 tools, 0 broken; selfcheck.py --save exit 0 after this run's commits.
> Repaired: RUN.json had reverted to the dead previous run's record across the rebase (started 21:55,
> agents defeA-02/defeB-03) - restored to this run's values; charter.py --write refreshed the stale
> charter line (txt 241 -> 242) report.py flagged; the two agent findings renamed so the id is in the
> filename (report.py self-check: "every field agrees with its second source").
>
> A second fixer run (claimed 16:53 UTC) was active in the same window and pushed its own encoding
> attempt 4/10 (reverted); the rebase was resolved by cherry-picking onto origin (34fa5349a), which is
> why the report's attempt count reads 2 - one of them is that run's.
>
> What remains: the same 7 frozen rows, Stage C still shut. The .txt half is one document from its
> goal: Prakashan_Print_Fidelity_Handbook (t01 + t12, encoding row) and eq-inline-01 (t01,
> chars-missing at 10/10). Google clean 28 of 244 and LibreOffice clean 75 of 244 did not move.
>
>
>
>
> STAGE B, 7 frozen rows open. The attempt on `defect-group-big:encoding` fixed a real .txt check
> (t12 on Prakashan, 89 surplus characters to 0) with 0 documents newly failing, and the .txt gate
> refused it on the t08 partner population 268 -> 263. No document became clean: Prakashan still
> fails t01_word_accuracy (98.6, a 14-character deficit of its own). The docx/Google side did not
> move - the change is TxtWriter-only and scope.py proved the .docx out of scope.
>
>
>
>
>
> One attempt, measured and reverted, on the last frozen row that still had a mechanism to try.
>
> **`defect-group-big:chars-missing` attempt 10/10 — the hoist as a page-fit decision.**
> Base: `FINDINGS/26DEC-HOIST-ARM-ATTEMPT7-RECONSTRUCTED.patch` with its page-slack guard removed
> (attempt 6's arm). New lever: the engine already writes each page once in `ctx.measuring` mode, so
> the page's own need is known there — after that pass, a page that hoisted a box and does not fit the
> paper (`needTw > pageBudgetTw || writtenTw > pageBudgetTw`) is measured again with a new
> `Ctx.hoistOff` and written **as HEAD writes it** (anchored `wps:txbx` boxes, not flowed lines).
>
> Why this and not another box predicate: attempts 7, 8 and 9 each tried to separate the refusing page
> by a predicate over the box (page-slack guard, single-line scope, per-line placement withhold) and
> got 3, 3 and 6 refusals. This stops predicting and measures the page. The sub-agent
> `FINDINGS/26DEC-agent-HOIST-REFUSER-DISCRIMINATOR-26DEC-agent.md` measured 202 leftover boxes against
> 13 gainer boxes and brute-forced 10 features × 2 signs × all pairs: no predicate separates them.
>
> Measured: engine `d473ca2f9d66d6d3`, corpus 244/244 converted, 29 of 244 `word/document.xml` moved.
> Google, all 29 measured (release `p2w-hoist-pagefit-26dec`, suffixes hp26a/hp26b):
> **24 documents gain a check, 2 lose one, Google clean 28 → 29, Google refused 0 → 2**
> (330_cad_drawing_sheet, magazine-2col-pullquote-spanning), **LO refused 0 → 1** (Prakashan 11 for 10).
> **Prakashan is cleared in Google** — 11 pages for 10 → 10 pages, 29/47 scored; that was attempt 6's
> only refusal, so the page's own measured flow IS the discriminator. `regress.py --check` refused on
> the 7 newly failing Google checks and the two refusals, so it was reverted: engine back to
> `658d89848a3cca19`, corpus reconverted, stores restored, `gverify.py --report` google 28 /
> libreoffice 75 / refused 0 of 244 both gates, `regress.py --check` PASS.
>
> The row is at **10 of 10 — its kind's limit — and is SKIPPED**. The frozen snapshot reads
> **7 still open (was 8)**.
>
> The second sub-agent (`FINDINGS/26DEC-agent-ROW-RANK-7-FROZEN-ROWS-26DEC-agent.md`) ranked the 7
> rows that remain: **no untried engine lever is recorded in FINDINGS for any of them**, every named
> lever is spent and refuted, and no one of them fixed alone makes a document clean. Stage B from here
> is attempt-limit work: column 3/10, encoding 3/10, field 3/10, font 3/10, table 5/10, stamp 4/10,
> image 2/6.
>
> **Stage D, pipeline (not gated by the snapshot):** `ATTEMPTS.json` `defect-group:image` attempt 1
> read `outcome: reverted` while its own reason says LANDED and the change is in HEAD —
> `FIXED_ZIP_TIME` at `DocxWriter.java:2045`, commit `6ba32cd79`. Corrected to `kept` with
> `outcome_corrected_why`, the same repair the `defect-group-big:stamp` row got on 26 Dec. No attempt
> was added and no state changed; the snapshot still reads 7 open. `selfcheck.py --save` after this
> run's commits: 0 tools broken.
>
> Accounts share 26% of their significant words - a different account (the cut is 50%).

Accounts share 22% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-26 23:43** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-03` | is the t08 partner-population rule a false refusal a | 00:22 | 00:22 | not recorded |
| `defeB-04` | design a narrow t08 rule that sees a row line's cell | 00:22 | 00:23 | 1 min |

## Timing

| | |
|:--|:--|
| Slot window | 00:02 → running · 20 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 26 |
| Longest silence | **11.4 min** — from 00:07:14, after `Stage B: reading the encoding row's .txt retelling conflict; deploying` |
| Silences over 2 min | 3 |
| Time with no tool call | **18 min of 20 = 88%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `##############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 139. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 139 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B: 7 frozen rows still open. Take defect-group-big:table (5/10, nearest the limit) or defect-group-big:column/encoding/field/font (3/10 each). NOTE from 26 Dec attempt 10: the page's own measured flow (ctx.measuring pass, needTw/writtenTw vs pageBudgetTw) is the one quantity that separated the hoist's refusing page; no box predicate did (attempts 7-9). The hoist arm is now SKIPPED at 10/10 - do not re-open it without a new mechanism.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
