# P2W Fixer - Run Report

**26 Dec 2026 · slot 21:55 → 22:33 IST · 38 min**

*(This run claimed at 16:53:33 UTC = 22:23 IST and worked 47 min; the 17:24:44 UTC claim now in ROUND.json is another sandbox's, so the header's window is report.py's own. No slot release was called by this run.)*

## Stage, and the arm this run carried

**STAGE B — the frozen snapshot.** Google refused **0 of 244** and LibreOffice refused **0 of 244**
(`gverify.py --report`), so Stage A is closed; `snapshot.py` reads 68 frozen, **7 still open**
(column, encoding, field, font, table, image, stamp), 134 deferred, and `classpick.py` refuses with
`PENDING FIRST`.

**The row: `defect-group-big:encoding`, attempt 4/10.** Attempt 3 (12:0x slot) dropped the duplicated
RECORD OF ISSUE rows in `PdfToWord.dropRetellings` and lost Google `13_text_colours` on Prakashan.
This attempt changed the **.txt writer only** — `TxtWriter.java` (40 lines): per page it remembers
the box and the trimmed cell lines of every earlier table, and `appendTable()` **skips a row** whose
every non-empty line an **overlapping** earlier table already wrote. The geometry gate is measured:
a text-only form of the same drop lost 3 documents a check (`041122-Account_Opening_Form`,
`Account_Opening_Form_Fillable_filled` — t01, the `D D M M Y Y Y Y` date box repeated on one page;
`80_gstin_pan_cin_ifsc_table` — t01+t07); with the box-overlap gate those three .txt are
byte-identical to HEAD.

**Measured.** Engine built 7 s, corpus 244/244 re-converted. `restamp_txt.py --run`: **244 scored,
1 newly clean (check), 0 newly failing, 243 unchanged** — Prakashan `t12_word_invention` 89 surplus
chars → **0** (t01 98.6 still fails). `.txt` clean **241 → 241**. `regress.py --check`: **PASS**
(scope `txt`, no document worse, google-safe PASS). **The .txt gate FAILED**:
`regress-txt-gate.sh` — Prakashan `t08_line_order` **population 268 → 263** ("fewer partners can be
judged"): the 5 standalone source lines (`DATE OF ISSUE`, `TIME, IST`, `CLASSIFICATION`,
`REVIEW DUE`, `11:42`) now exist only inside the kept grid lines. Reverted per OWNERSHIP 4d;
engine `658d89848a3cca19`, corpus 244/244 at HEAD, `restamp_txt --run` 244 unchanged.

**Patches in hand: 0 landed from this attempt. Stage D patch landed: 1.**
`corpus-convert.py --ensure` announced a .txt-only rebuild, converted **nothing** (`doc_fresh()`
asks only the docx engine) and then wrote the stamp with the **new** `txt_engine` over the **old**
.txt files — a measurement that lies about its engine. It now forces the rebuild when the txt engine
moved, and `--force` is resume-able by the .txt's own mtime. Committed `0276e7db0`.

**Subagents: 2 deployed.** `5YPCV9M...` (Explore): the last-attempt question on chars-missing — the
row was already closed at 10/10 SKIPPED by the 16:53 push; no `04_chars_missing` lever can make a
document clean (61 docs fail it, 0 alone). `5RKQYJ...` (Explore): the txt gate's t08 population
refusal is a **false positive** (the 5 "lost" partners are text the .txt still carries on the grid
line above); a cell-level variant gives t12 0 and partners 275 but breaks the gate's `rows` metric
381 → 377; a trilemma — no writer-only change clears all three.


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 658d89848a3cca19 |
| Age of that measurement | 329 min |
| STALE | newest measurement is 329 min old (limit 180) |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 123 documents |

## Progress

| Check-instances passing | **9820** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **819** |
| Kept attempts vs documents clean | **43** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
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
| 22:22 | **reverted** | None/None | ATTEMPT 10/10 (26 Dec, 16:22 UTC slot) - THE HOIST AS A PAGE-FIT DECISION. Base: attempt-7 reconstructed patch with its page-slack guard removed (= attempt 6's arm) + new Ctx.hoistOff/hoistCount: after the page's ctx.measuring pass, if the page hoisted any box and (needTw > pageBudgetTw // writtenTw |

## Why nothing moved, in this run's own words

STAGE B, 7 frozen rows open. The attempt on `defect-group-big:encoding` fixed a real .txt check
(t12 on Prakashan, 89 surplus characters to 0) with 0 documents newly failing, and the .txt gate
refused it on the t08 partner population 268 -> 263. No document became clean: Prakashan still
fails t01_word_accuracy (98.6, a 14-character deficit of its own). The docx/Google side did not
move - the change is TxtWriter-only and scope.py proved the .docx out of scope.

### The run before this one said


*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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

## The txt

| | |
|:--|:--|
| Measured | **2026-12-26 17:36** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **241** (98.8%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-02` | which box predicate separates the 3 hoist page-count | 22:29 | 22:30 | 1 min |
| `defeB-03` | rank the 7 remaining frozen rows by untried engine l | 22:29 | 22:30 | 1 min |

## Timing

| | |
|:--|:--|
| Slot window | 21:55 → 22:33 · 38 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 65 |
| Longest silence | **12.0 min** — from 21:57:30, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **28 min of 38 = 75%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **28 min** | `#################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 141. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 141 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B: 7 frozen rows still open. Take defect-group-big:table (5/10, nearest the limit) or defect-group-big:column/encoding/field/font (3/10 each). NOTE from 26 Dec attempt 10: the page's own measured flow (ctx.measuring pass, needTw/writtenTw vs pageBudgetTw) is the one quantity that separated the hoist's refusing page; no box predicate did (attempts 7-9). The hoist arm is now SKIPPED at 10/10 - do not re-open it without a new mechanism.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
