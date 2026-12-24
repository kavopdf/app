# P2W Fixer - Run Report

**24 Dec 2026 · slot 17:56 → running IST**

## Stage

**Stage B — the frozen snapshot.** Google refused **0 of 244**, LibreOffice refused **0 of 244**
(gverify.py --report), so Stage A is clear. The gate is the snapshot: **19 of 68 frozen rows still
open** (20 at the start of this run), 0 undecided. Stage C has not opened.

| | |
|---|---:|
| Google clean (every applicable check) | **28 of 244** |
| LibreOffice clean (every applicable check) | **74 of 244** |
| .txt clean (verify_txt, its own gate) | **240 of 244** |

Google is primary; LibreOffice is the second gate and not the same measurement.

## What landed

Two commits on main (`af4f8f525`, `faf105d08`), both pushed, no engine patch:

* `tools/p2w-bench/verify_txt.py` — **a code the font's /ToUnicode CMap omits is unnamed too.**
  `Prakashan_Print_Fidelity_Handbook` draws 72 glyphs (43 codes, 14 Identity-H faces) whose code is
  absent from the CMap and answers U+FFFD to the glyph walk; the declaration printed the code as a
  character ('ɛ' for 0x25B, '¬' for 0xAC) and the writer emits nothing. `_cmap_named_codes()`
  removes the drawn count of `chr(code)` from the declaration; `_glyph_name_unicode()` reads the
  FontFile2 glyph order first, so a code the font program NAMES (uni0CBE, uni09C7) keeps its real
  character and the writer's loss of it stays charged. 51 glyphs removed, 9 named.
* `tools/p2w-bench/restamp_txt.py` — `done()`'s verifier-hash `continue` was the last statement of
  the loop and did nothing: `--run --force` scored **0 documents in 23 s** and said "every document
  is now scored" while all 45,745 records carried an older verifier hash. Fixed: 244 in 14 s.

Measured whole corpus: **1 document moved** — Prakashan 7 → 9 of 11 passed, `t03_symbols` 390/390
PASS, `t07_symbol_counts` 1117/1120 PASS; `t01_word_accuracy` 98.6 and `t12_word_invention` 89
remain. **0 documents worse**; .txt clean 240 → 240. txt gate PASS (1 improved, 0 worse);
`regress.py --check` PASS.

## Rows closed

**1 frozen row**: `defect-group:symbol` — the group's own checks (t03/t07) now pass, pending.py
re-files it `defect-group-closed:symbol`, the attempt is recorded there (2 of 1, SKIPPED) and the
snapshot dropped 20 → 19 open.

## Attempts

| Row | Attempt | Outcome |
|---:|---:|---|
| `defect-group-closed:symbol` | 2 | **kept** — verify_txt CMap-omitted-code arm; 1 document improved, 0 worse |

## Subagents (2)

* **defect-group-big:font read** — nothing landable: its one patch refuses two documents in Google
  (9 → 12 pages), the DejaVu→Verdana rename loses five clean documents, embedding is refuted in
  both directions, and no document fails only font-owned checks. Next measurement: the
  emission-only half in Google.
* **refute the change** — it did: 6 of the 43 codes carry a glyph name and 3 of those characters
  are really missing from the .txt; fixed in the second commit.

## What remains

19 frozen rows open (defect-group-big: annotation, chars-missing, column, encoding, field, font,
gate, ledger, measurement, table, text-position, header-footer, stamp; defect-group: audit,
colour, image, margin, txt-structure; open:401_trifold_brochure). classpick.py still refuses with
PENDING FIRST. The .txt half stands at 240 of 244.

---

# P2W Fixer - Run Report

**24 Dec 2026 · slot 17:56 → running IST · 38 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 59 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **74** on the engine in the tree, **74** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **40** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 103 documents |

## Progress

| Check-instances passing | **9815** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **824** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | oldest Google verdict 2026-12-23T01:03:17 (36 h ago); gate watermark: 19 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:13 | **kept** | None/None | ATTEMPT 2 of the row (24 Dec) - LANDED, and it closes the group by measurement. verify_txt.py: a code the font's /ToUnicode CMap OMITS is unnamed too - new _cmap_named_codes() + per-code removal of chr(code) from the declaration, guarded on the drawn count (and count>n for a char above ASCII). Praka |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> Nothing moved a document this run because the two attempts this slot made are pipeline-accounting
> fixes on `defect-group-big:ledger`, not engine changes: report.py printed "Clean against the full
> current set: 0 of those 28" and "1 check from clean: 44" while the store says 28 of 28 and 40. The
> engine (`f909929be1cbc03c`) and the converted corpus were not touched, so no verdict changed - and
> the document-side levers left on the frozen rows are the ones the findings already measure and
> refute (per-face autoEm clears 3 and loses 1 clean + 1 refusal; flowBox clears 1 clean and loses 1
> LO check on admit-card; 401's table-row construct is unbuilt with 1 attempt left).
>
> The frozen gate is still 20 of 68 rows open. `defect-group-big:ledger` moved 5 -> 7 of 10.
>
>
>
>
>
>
> Nothing landed because the one arm this run built clears a check and then fails the construct
> ratchet.
>
> The arm: cap the FOOTERGAP shave at the room between the foot's own bottom and the 0.90 band line,
> minus the continuation page's top gap (Ctx.pageTopGapTw, the emitted w:before of the page's first
> paragraph - 1040 tw asked, 777 tw emitted). Measured in Google on balance-sheet-and-profit-loss:
> page 1 last ink 782.0 (frac 0.929), page 2 788.4 (0.936, was 623.5 at HEAD); 46/47 with
> 18_displacement the only failure, med_dy -11.9 unchanged and the worst run 194.3 -> 40.0 pt. That is
> 44_header_footer cleared and nothing else worse.
>
> regress.py --check refused it twice: 32 documents carry no verdict on the bytes this build emits
> (the cap's blast radius), and the construct ratchet sees w:before-any rise 69->70 on
> 326_itr_computation and 62->63 on 381_incident_report_timeline. Both are one-page documents where
> the cap cuts the shave from 2848 tw to 288 tw, so the footer's w:before comes back where HEAD had
> shaved it to nothing. There is no override, so the arm is reverted, the corpus is reconverted at
> HEAD (f909929be1cbc03c) and regress.py --check is PASS again.
>
> Next: the cap's max(0, ...) form is the defect - it is right only when the body ends well below the
> band line. A page whose body ends just above it (326: footBottomPt 771.98 against a 757.8 band line)
> loses almost the whole shave. Cap at min(cellGrowTw, overrunTw, room) with
> overrunTw = autoTw + cellGrowTw - pageBudgetTw, and measure 326 and 381 in Google first.
>
> Accounts share 13% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-24 18:32** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 17:56 → running · 38 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 65 |
| Longest silence | **6.2 min** — from 18:03:27, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **6 min of 24 = 25%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **13 min** | `#############` |
| build - compiling the engine | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **7 min** | `#######` |
| record - attempt, handoff, class rows | **1 min** | `##` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 155. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 155 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
