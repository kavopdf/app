# P2W Fixer - Run Report

**27 Dec 2026 · slot 22:16 → running IST · 50 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 60fe837710dee002 |
| Age of that measurement | 239 min |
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
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries defeA-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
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
| 22:53 | **reverted** | None/None | ATTEMPT 10/10 (27 Dec, fixer slot 16:46 IST) - THE DOCUMENT-LEVEL SCOPE, BUILT IN THE ENGINE, SELECTS 21 DOCUMENTS AND LOSES TWO. Implemented in DocxWriter.write: a probe pass with the construct withheld (Ctx.autoFlowOff), docWithholdsAuto(plain) decides - (a) every top-level flow paragraph is w:lin |

## Why nothing moved, in this run's own words

> Why nothing moved: the document-level autoflow scope, built in the engine for the first time,
> selects 21 documents and LOSES a check on two of them (script-mixed-indian-07 44_header_footer,
> script-telugu-03 34a_span_size_match). Every term that widens the scope past the measured
> 44-document population picks up a new loser, so the scope is fitted to a measurement rather than to
> a mechanism. No document gets worse, so the arm was reverted.

## What I did

**One attempt, `defect-group-big:gate` 10/10, reverted.** No patch landed: the arm loses a check on
two documents, and no document gets worse. With this attempt the row reached its limit (10 of 10)
and the snapshot's frozen queue fell from 3 open rows to 2 (`field`, `font`).

The lead: attempt 9's document-level floor scope cut the 25 Dec autoflow arm's losses 6 → 1 and took
8 documents Google-clean, but it had been applied to the arm's bytes post-hoc. **This attempt built
it in the engine**: `DocxWriter.write` probes the document with the construct withheld
(`Ctx.autoFlowOff`) and `docWithholdsAuto(plain)` decides — (a) every top-level flow paragraph is
`w:lineRule="exact"` with `w:line <= 13` (a floored paragraph is `auto` and falls out of the same
term), (b) no top-level table with more than one row. The scope is read off the **default
construct's own bytes**; the first build asked it of the autoflow output, where every paragraph is
`auto`, and withheld the construct from all 244 — caught by the byte comparison, not by a test.

Engine `4433fd05bb6e6b53`, corpus converted 244/244, **21 of 244 `word/document.xml` differ from
HEAD**, 226 are the product bytes byte for byte. Google measured on all 21, 0 refused, 21 of 21
scored (releases `p2w-af0-27dec` suffix `table17-27dec`, `p2w-docscope8-27dec` suffix
`docscope8-27dec`, `p2w-docscope7-27dec` suffix `docscope7-27dec`): **7 newly clean, 12 gained a
check, 2 LOST** — `script-mixed-indian-07` 37/42 → 36/42 (`44_header_footer`) and
`script-telugu-03` 36/42 → 35/42 (`34a_span_size_match`). An earlier, wider scope also lost
`334_patent_document` (`59_shape_anchor`) and `product-catalogue-code-left-price-right`
(`43_within_10pt_x`); `76_devanagari_table` (`47_margins`, indent clause, 10 unregistered pairs,
worst 9.9 pt) is excluded only by the table term. So the scope is fitted to a measurement, not to a
mechanism — REVERTED: `DocxWriter.java` and the store restored to HEAD, engine rebuilt at
`60fe837710dee002`, corpus reconverted 244/244, `regress.py --check` PASS, txt gate PASS.

**Two sub-agents, both read-only, both named a result.** `defeA-01` read `DocxWriter`'s write path
and returned the document-level scope design (the two-pass probe, the `Ctx` state that must be
reset, the JVM-lifetime counters that must be restored) — this attempt's implementation follows it.
`defeB-01` audited the `field` row: **0 documents fail `51_field_values` for a field-specific
reason** — all 3 (601, checkbox-acroform-08, Account_Opening_Form_Fillable_filled) fail on the
class-level flow displacement, so the row cannot close by measurement either.

## What remains

* `defect-group-big:field` 3 of 10 and `defect-group-big:font` 6 of 10 — the snapshot's two open
  rows, and the whole of Stage B. Stage C is not open.
* Both refusals stay at 0; the snapshot is the gate.

**A second, inert change was tried and reverted: the scope as an instrument.** The same
`docWithholdsAuto` scope was re-applied behind `-Dp2w.docScope=1`, default OFF — 244 of 244
`word/document.xml` byte-identical to HEAD, corpus reconverted, `regress.py --check` — and the gate
REFUSED it: an engine change needs the LibreOffice leg re-measured on the new engine stamp even when
every byte is the same. Not worth a full LO re-measure for a flag no document uses, so it was
reverted and the engine is back at `60fe837710dee002`. The design is in the finding and in the
sub-agent's report; recreating it is a ten-minute job for the next run.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-27 19:37** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-01` | minimal DocxWriter source change making the autoflow | 22:57 | 22:57 | not recorded |
| `defeB-01` | does any document fail 51_field_values for a field-s | 22:57 | 22:57 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 22:16 → running · 50 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 51 |
| Longest silence | **35.7 min** — from 22:17:39, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **38 min of 44 = 88%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **35 min** | `####################` |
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

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.