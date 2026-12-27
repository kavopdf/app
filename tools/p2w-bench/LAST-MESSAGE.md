# P2W Fixer — Stage B, one landed attempt, two frozen rows still open

**27 Dec 2026 · slot 18:58 → running IST · 33 min**

**Stage: B** (the frozen snapshot). Refusals on both renderers: **Google 0 of 244, LibreOffice 0 of 244** — Stage A is clear. The gate (`snapshot.py`) reads **68 frozen, 2 still open: `defect-group-big:field` (3/10), `defect-group-big:font` (6/10)**; `classpick.py` refuses with PENDING FIRST, so Stage C is closed.

**Clean counts, side by side:** Google **28 of 244**, LibreOffice **75 of 244** (engine in the tree `60fe837710dee002`; 0 refused on either).

**One attempt, and it landed.** `defect-group-big:font` attempt 6/10 — the Computer Modern name code is the style. `PdfToWord.GlyphCollector.processTextPosition` (`:2348-2350`) now reads the TeX face codes (`cmmi`/`cmsy`/`cmti`/`cmsl` → italic, `cmbx` → bold, subset prefix stripped). 6 of 244 `word/document.xml` moved (the six `eq-*`). Google **and** LibreOffice: all six gain `34c_span_weight_match`, 0 lost, page count unchanged; 34c failing documents **7 → 1**. `regress.py --check` PASS, txt gate PASS. Commit `dabb102b0`.

**No document became clean** — the six already fail 10-13 other checks each; Google 28 and LO 75 before and after.

**Stage D, one tool fixed.** `charter.py` counted a Google record as this engine's only if its `engine` field matched, so after the attempt moved 6 documents it wrote "today 0 clean of 6 scored in Google" at the top of FIXER-BRIEF while `gverify.py --report` said 28 of 244. It now asks `gverify._record_current` (the docxml-hash rule that owns currency); both read 28 of 244. Commit `a07694ce6`.

**Sub-agents: 2 deployed**, both read-only audits, both landed in FINDINGS. (1) font style-name census: the name test plus this run's CM codes agree with the source on 25,219 of 25,288 spans (99.73%); residual 69 bold spans, one document (Prakashan, Noto-Nastaliq-Urdu); a descriptor-driven test moves 1,320 spans across 86 documents and fixes 0 of the 69 — not landable. (2) field row: attempt 4 is attempt-limit work — 601 38/42, checkbox 39/42, Account 24/47; the U+2713 tick arm is dead (4 documents, 7 runs, moves nothing); the floating table needs 3/6/14 placements on page 1 against a measured one-per-page limit.

**What remains:** the two frozen rows. Font has 4 attempts to the limit, field 7; both audits say no untried narrow arm is left on either, so the rest is attempt-limit work, then Stage C opens.


  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
# P2W Fixer - Run Report

**27 Dec 2026 · slot 18:58 → running IST · 33 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 60fe837710dee002 |
| Age of that measurement | 24 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **50** documents - one class fix finishes each outright |
| 2 checks from clean | 52 documents |
| 3 or more | 114 documents |

## Progress

| Check-instances passing | **9849** of 10639 (92.6%) on 244 documents |
| Check-instances still failing | **790** |
| Kept attempts vs documents clean | **46** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 0 were scored on the check code in the tree (sha1:7f52ee3e2); the other -28 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | gate watermark: 2 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.04%** — mean 6.71 → 14.91 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:19 | **kept** | None/None | ATTEMPT 6/10 (27 Dec, fixer slot claimed 18:59 IST) - THE COMPUTER MODERN NAME CODE IS THE STYLE: PdfToWord.GlyphCollector.processTextPosition, the run-level style test at :2348-2350, gains the TeX face codes (subset prefix stripped): cmmi/cmsy/cmti/cmsl -> italic, cmbx -> bold. Population counted t |

## Why nothing moved, in this run's own words

> The attempt landed and no document became clean, because the six documents it repaired were
> already failing other checks.
>
> What moved: 34c_span_weight_match on the six eq-* documents (Google 36/33/32/31/31/31 -> 37/34/33/
> 32/32/32, LibreOffice the same +1 each, 0 lost, page count 1 page before and after). 34c failing
> documents 7 -> 1 (305_vaccination_certificate, whose faces the name test already reads correctly).
>
> Why no clean document: the eq-* documents fail 10-13 other checks each (17_matched_runs,
> 18_displacement, 23_line_pitch, 43_within_10pt_x, 47_margins, 60_text_column_right_edge), so one
> more passing check does not finish any of them. The one document the census says still disagrees
> with the source on style (Prakashan, 69 bold spans, Noto-Nastaliq-Urdu) already passes 34c.
>
> The two frozen rows still open are defect-group-big:field (3/10) and defect-group-big:font (6/10
> after this attempt). Both audits this run say the same thing: no untried narrow arm remains -
> field attempt 4 is attempt-limit work (U+2713 tick arm dead, tblpPr population closed), and the
> font style-name census says the name test now agrees with the source on 25,219 of 25,288 spans
> with a descriptor-driven test moving 1,320 spans across 86 documents and fixing 0 of the 69.

### The run before this one said


Accounts share 1% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-27 19:18** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `font style-name census after attempt 6` | Explore | 19:28 | - | not recorded |
| `field row attempt 4 - any untried narrow arm` | Explore | 19:28 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 18:58 → running · 33 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 19 |
| Longest silence | **16.6 min** — from 19:02:47, after `Stage B: 2 frozen rows open (field 3/10, font 5/10); reading DocxWrite` |
| Silences over 2 min | 1 |
| Time with no tool call | **16 min of 21 = 77%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **16 min** | `#################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 133. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 133 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B: 7 frozen rows still open. Take defect-group-big:table (5/10, nearest the limit) or defect-group-big:column/encoding/field/font (3/10 each). NOTE from 26 Dec attempt 10: the page's own measured flow (ctx.measuring pass, needTw/writtenTw vs pageBudgetTw) is the one quantity that separated the hoist's refusing page; no box predicate did (attempts 7-9). The hoist arm is now SKIPPED at 10/10 - do not re-open it without a new mechanism.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
