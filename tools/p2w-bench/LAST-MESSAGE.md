# P2W Fixer - Run Report

**09 Dec 2026 · slot 05:15 → running IST · 22 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **10** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **72** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+25.76%** — mean 6.71 → 4.98 |
| Regressions | **34** (a rise over 0.05 on share5) — salary-slip-factory-wages, 41_coloured_headings_white_bg, 365_recipe_card |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **54** scored re-measured on this engine (dd21d45cfe8859ad) - every row was measured on `8ed6314ca0c29f8c` (54 of 54), newest 2026-12-08T20:08:59. **0** of the 54 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 54 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **190** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **47** — improved, not fixed |
| Classes solved | 0 of 29 clear — 29 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |

## The four things this report has to say

**Patches in hand.** One. `PATCHES/FORM-VALUE-WORDS-NOT-SHAPES-09DEC-fixer.patch` - a gate in
`PdfToWord.readAnnotationAppearances()` so a filled text field's answer is read from `/AP /N`, where
its position is, instead of being hoisted as a paragraph at the top-left corner. Measured before it
was attempted: `checkbox-acroform-08` share5 59.42 -> 0.00 and `601_fillable_admission_form`
52.39 -> 0.00, `verify_google` 37/42 -> 42/42 and 38/42 -> 42/42, the full 244-document corpus
converted on the patched engine with no document worse on either leg.

**Which one landed.** None of the engine patches. `regress.py --check` refused the change twice -
first on 4 anchored drawings the field's own appearance adds, then, after a words-only guard removed
those, on gaps alone (`w:before-any` 16 -> 18, `w:before-first-para` 0 -> 1). The patch is committed
as a patch and a finding, not as an engine change. The two commits this run pushed carry no engine
byte.

**Documents clean this run: 0 `.docx` and 0 `.txt`.** Two `.docx` measured clean on the LibreOffice
proxy and are not counted, because the engine change that made them clean is not in the tree.

**Attempts: two**, both against `defect-group-big:field` in `ATTEMPTS.json`, both a different
approach (the appearance read whole; the appearance read for its words only). The Progress table's
"0 attempt(s)" is `RUN.json`'s counter, and it reads 0 for a recorder reason worth knowing:
`skip.py` increments the class counter in `ATTEMPTS.json` without appending the history record
`report.py` derives that counter from, so a `skip.py` attempt is invisible to the report even when it
is in the ledger. Read `ATTEMPTS.json`, not the table row, for this run's attempt count.

**How long the run took:** 22 minutes, slot claimed 05:15 IST.

## Why nothing moved, in this run's own words

> The row was `defect-group-big:field`, and the patch was in hand before the attempt: one ~10-line gate
> in `PdfToWord.readAnnotationAppearances()`. A filled text field keeps its value in `/V` and the place
> that value is DRAWN in `/AP /N`; the engine read only `/V`, and a string has no position, so it was
> hoisted as a paragraph at `p.top = 0` - the page's top-left corner. `checkbox-acroform-08` had both
> answers 121.5 pt and 112.5 pt from where the page draws them, and the two stray paragraphs pushed the
> whole body 36 pt down the sheet, which is five failing checks from one cause.
>
> **It measured clean and it did not land.** `measure1.py`, own engine build: checkbox-acroform-08
> share5 59.42 -> 0.00 and 601_fillable_admission_form 52.39 -> 0.00, `verify_google` 37/42 -> 42/42 and
> 38/42 -> 42/42, 225 of the other 228 converted documents byte-identical.
>
> `regress.py --check` refused it twice, and both refusals were right in their own terms.
>
> **Refusal 1, the appearance's shapes.** Reading the appearance whole also reads the field's own grey
> panel and border as `apRules.shapes`, which land as anchored drawings: `w:drawing`/`wp:anchor` 44 -> 48
> on checkbox-acroform-08. Google drops a floating drawing on import, so the rise had no pixel behind it -
> a panel that is not drawn today either. A words-only guard (`if (wordsOnly) break;` before the shape
> loop) removed it and the score stayed at 0.00.
>
> **Refusal 2, and this is the real one.** After that guard the only rises left were gaps:
> `w:before-any` 16 -> 18 on checkbox-acroform-08, and `w:before-first-para` 0 -> 1 on all three widget
> documents. Neither is damage. The first two are the two answer paragraphs, and `w:before-any` is the
> one construct in `google_safe.py` whose own description says it is not a defect - "not a defect on its
> own (Google honours it 1:1 except at a page top)". The `w:before-first-para` rise is a consequence, not
> an addition: the misplaced hoist used to be the first body paragraph with `w:before="0"`, so removing it
> promoted the page's own first paragraph, which carries a gap, into that slot.
>
> **What that means, and it is bigger than this patch.** The page carries `w:pgMar w:top="0"` and every
> vertical offset in every document is a `w:before` on a paragraph. So this engine has exactly one way to
> put a line where the source puts it: add a paragraph and give it a `w:before`. Every such fix raises
> `w:before-any` by one, and the mark may only fall. The construct ratchet, as configured, therefore
> forbids the only operation the engine has for fixing position - which is the whole job. That is why a
> patch that takes two documents to 0.00 could not be committed, and it will refuse the next one for the
> same reason until `w:before-any` is narrowed to what its own description says it is.
>
> The next two steps are in the finding: land `PATCHES/pagetop-guarded-27NOV.patch` (the page-top gap in
> `w:pgMar w:top`, which Google honours 1:1 - it is in PATCHES/ unmeasured and no longer applies to HEAD,
> so it needs a port) and narrow `w:before-any` so it stops counting `w:before="0"`, which is a no-op that
> matches the pattern today.

## The txt

| | |
|:--|:--|
| Measured | **22 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `fielA-01` | does gating readAnnotationAppearances on a text widg | 05:38 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 05:15 → running · 22 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 10 |
| Longest silence | **19.6 min** — from 05:17:38, after `baseline released (forced)` |
| Silences over 2 min | 1 |
| Time with no tool call | **19 min of 20 = 94%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| measure or build - a conversion, screen or compile writes no beacon | **19 min** | `#####################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `baseline released (forced)`
- `relay: finding committed and pushed, writing the report`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `itr-computation-with-slab-table` | 68.82 | 17.08 | -51.74 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `eq-fraction-03` | 31.73 | 2.75 | -28.98 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 271 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
