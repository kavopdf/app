# P2W Fixer - Run Report

**24 Dec 2026 · slot 04:02 → 04:32 IST · 29 min**


## Stage, and the two numbers that decide it

**STAGE B - the frozen snapshot.** Google refused **0** of 243 and LibreOffice refused **0** of 244 on
the page count, so Stage A is closed and the gate is the 07 Dec snapshot: **68 frozen, 23 open,
4 undecided** (was 5 at the start of this run). `classpick.py` still answers `PENDING FIRST: 4 frozen
row(s) carry no attempt record` - `defect-group-big:ledger`, `defect-group:audit`,
`defect-group:colour`, `defect-group:header-footer`.

## The row this run took: `defect-group-big:encoding` (0 attempts -> 1)

`script-telugu-03` is the only `.txt` document failing on `t12_word_invention` alone: the `.txt`
carries `పిల్లల` and the source census reads `పిల్ల` - one `ల` short. The page's own `/ActualText`
declares the character (`/Span <</ActualText <FEFF0C4D0C32>>> BDC ... 266.8 520.689 Tm ... <51> Tj
EMC`, glyph 0x51 has no /ToUnicode entry, and the next text object starts with glyph 1B = `ల`). A 6x
render of the line reads `పిల్లల`. **The writer is right and the census is wrong**: `get_text()` and
`get_text("rawdict")` both drop the character, and `glyph_truth`'s dedupe is not the cause (it reads a
string that is already short).

**The change, measured and reverted.** `verify_txt.py` gained `_actualtext_at(pg)` (the page's
`/ActualText` declarations keyed by `Tm` x) and the span walk took a declaration's text when a trace
span was not in the declaration page. Measured all 244 `.txt` with `verify_txt.compare()`: clean
**240 -> 240**, the same four failing, `script-telugu-03` census **1028 -> 1037 chars** and the word
mangled to `పిల్లూడా`, t12 still 1 invented. Reverted; corpus re-measured at 240 clean / 4 failing,
`regress.py --check` PASS.

**Why it failed**: 51 of the page's 57 spans miss the declaration for unrelated reasons (out-of-order
spans, a span split across two text objects) and the `Tm` x is not an identity - the page draws the
same line twice, so one x carries several declarations. The next attempt must build the splice in
content order (BDC...EMC), not by x.

**Patches in hand: 0. Landed: 0.** The work is banked as
`FINDINGS/defect-group-big:encoding-24DEC-SCRIPT-TELUGU-03-T12-IS-A-CENSUS-GAP-24DEC-fixer.md`.

## Clean count (Google first, LibreOffice second)

| | |
|---|---:|
| **Documents clean in Google** | **28** of 244 on the engine in the tree `f909929be1cbc03c` |
| **Documents clean in LibreOffice** | **74** on the engine in the tree, 0 refused |
| Google refused (page count) | **0** of 243 |
| LibreOffice refused (page count) | **0** of 244 |
| **.txt clean** | **240** of 244, 4 failing |
| Frozen snapshot | 68 frozen, **23 open**, **4 undecided** |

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
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9770** of 10592 (92.2%) on 243 documents |
| Check-instances still failing | **822** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 28 were scored on the full 47-check set; the other 28 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries defeA-03, defeB-03 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       0 clean of 14 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       28 clean of 211 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); gate watermark: 20 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `defect-group-big:encoding` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:15 | **reverted** | 0/0 | ATTEMPT 1 (24 Dec) - THE LAST t12 FAILURE IS A CENSUS GAP, AND THE /ActualText SUBSTITUTION RULE MANGLES THE CENSUS. Change: verify_txt.glyph_truth took a span the declaration page could not carry from the page's own /ActualText (new _actualtext_at, keyed by the span's Tm x). Measured all 244 .txt w |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
> The one attempt this run was the question the previous run left open, and it now has an answer:
> the column patch does not land, and the measurement that says so is Google's.
>
> Attempt 1 on `defect-group-big:column` (23 Dec 00:46) applied `TXT-RESIDUAL-REBASED-05DEC-fixer.patch`
> and measured the .txt leg: .txt clean 240 -> 241, `legal-pleading-us-02` t08_line_order fail -> pass,
> 0 documents worse. It reverted because "landing needs a Google re-measure of the 22 changed documents,
> which this run could not do." That was the whole of the open question.
>
> This run took that leg. Patch applied to HEAD, engine `ccade969f338f0fb` built, corpus converted
> 244/244, `corpus-changed --record` named **25** documents whose word/document.xml moved. All 25 were
> measured in GOOGLE through the release-asset path (release `p2w-col-ccade96-24dec`, `gcheck.py
> --suffix colccade96 --jobs 4`, 25 of 25 measured, every verdict stamped on the arm engine) and in
> LibreOffice in the same pass. Against the committed HEAD verdicts: 3 gained a check, 15 unchanged,
> **7 LOST a check**, and **two documents that were clean in Google became unclean** -
> `70_magazine_drop_cap_photo_caption` 0f -> 1f and `checkbox-mixed-07` 0f -> 1f, both on
> `18_displacement`. 0 documents became clean.
>
> So the patch is not a fix that was blocked on a measurement; it is a fix that the measurement
> refutes. Google is primary, and a .txt gain that costs 7 Google checks and two clean documents is a
> loss. Reverted: engine back at HEAD `f909929be1cbc03c`, corpus re-converted 244/244, all 244
> word/document.xml byte-identical to the HEAD manifest, the 25 verdicts restored from HEAD (the same
> bytes, the same measurement), `regress.py --check` PASS and the txt gate PASS.
>
> Two things this leaves the next run:
>
> 1. The `column` row is now at 2 of 10 with a real Google measurement behind each. The patch is
> refuted at the docx level and should not be rebuilt in this form.
> 2. The gate is still shut for the same reason it was: 5 frozen rows still carry no attempt record
> (`defect-group-big:encoding`, `defect-group-big:ledger`, `defect-group:audit`,
> `defect-group:colour`, `defect-group:header-footer`) and 23 frozen rows are still open. A landed
> fix does not close a defect-group row - the group stays in the pending queue until its kind's
> attempt limit skips it - so the frozen queue closes by attempt, not by landing.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-24 04:30** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-03` | is a census rebuilt from get_texttrace plus /ActualT | 04:25 | - | - |
| `defeB-03` | are the colour and header-footer frozen rows closabl | 04:25 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 04:02 → 04:32 · 29 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 61 |
| Longest silence | **9.7 min** — from 04:15:35, after `classrow.py: refreshing the class file` |
| Silences over 2 min | 2 |
| Time with no tool call | **14 min of 29 = 49%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **15 min** | `#############` |
| measure or build - a conversion, screen or compile writes no beacon | **9 min** | `########` |
| record - attempt, handoff, class rows | **2 min** | `##` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |


## What remains

* **4 frozen rows still carry no attempt record** - `defect-group-big:ledger`, `defect-group:audit`,
  `defect-group:colour`, `defect-group:header-footer`. Agent B read `colour` and `header-footer`:
  neither has an unapplied, unrefuted engine patch (colour: 0 patch files, the tick-tab-stop lever is
  already in the tree, the `&& !cellPlaced` edit is refuted by the 21 Dec sweep; header-footer: its
  one patch is a JUnit guard, and the quarter-gate at `DocxWriter.java:2814` regresses share5 on 7
  documents). Both rows close by the attempts their kind's limit earns, or by a fresh measurement.
* **23 frozen rows are still open** in the live queue (`open:401_trifold_brochure`, `txt:eq-inline-01`,
  and the defect-group rows whose documents are still open).
* **`defect-group-big:encoding` attempt 2** - build the census splice in content order from
  `get_texttrace()` + `/ActualText`, gated on `b"/ActualText" in pg.read_contents()`; 12 of 244
  documents carry any `/ActualText` (989 declarations) and the other 232 are byte-identical. Agent A
  measured that a per-glyph splice moves script-telugu-03 to PASS (census 1028 -> 1029) and no other
  document.
* Two Google verdicts are one engine behind the tree (`318_court_summons_form`, `331_pid_diagram`,
  both `64b0ff96fafdab9b`) - a `gverify.py --collect` re-verdict is the open measurement.

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 159. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 159 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
