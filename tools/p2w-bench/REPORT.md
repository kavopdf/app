# Fixer report - 2026-12-26 16:55

```
# P2W Fixer - Run Report

**26 Dec 2026 · slot 16:55 → running IST · 37 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 86cd59adce42ed88 |
| Age of that measurement | 5 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9819** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **820** |
| Kept attempts vs documents clean | **42** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries defeA-05, defeB-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | gate watermark: 9 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 17:29 | **reverted** | None/None | ATTEMPT 3/10 (26 Dec, 16:51 IST slot) - THE SPLIT-ANCHOR ARM: for a quarter or half turn stampBox writes TWO wps:wsp anchors at the same page position and extent - anchor A the existing custGeom outline with no rot and NO text (no wps:txbx), anchor B a rect prstGeom with a:noFill, no line, the same  |
| 17:31 | **reverted** | None/None | ATTEMPT 4/10 (26 Dec, 16:51 IST slot) - THE SINGLE-ANCHOR PRE-TURNED OUTLINE: keep ONE box (no extra w:drawing), set a:xfrm rot=lineAngle on it and turn the custGeom outline by -lineAngle about the box centre so the renderer's own rotation puts the outline back where the page drew it. Built (engine  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
>
>
> Stage B: Google refused 0 of 244 and LibreOffice refused 0 of 244, so the gate is the frozen
> snapshot: 68 frozen, 10 still open at the start of the run and 10 at the end.
>
> One frozen row was worked and its attempt LANDED. defect-group:colour attempt 5/6, kept.
>
> What it was. Attempt 4 (26 Dec 05:20) ranked the "behind" colour marks in
> PdfToWord.ColourWalker.colourAt() by across-baseline distance |perp| and cleared 13_text_colours
> on text-held-twice-shadow-text in both renderers, but the p2w table read share@5 56.12 -> 59.95
> and regress.py --check refused it. A read-only sub-agent this run isolated the cause by
> rebuilding the HEAD word/document.xml with one subset of the six w:color flips at a time: the
> 14 pt heading is drawn twice 0.35 pt along / 0.20 pt across the baseline (one operator redrawn,
> not two lines). The bare perp rule flips run 6 #111111 -> #FFFFFF, the two heading copies are
> adjacent inline runs of ONE paragraph, so the visible heading moves 291 pt right and wraps.
> Heading flip alone reads share@5 69.74; body flips alone 46.33; heading + body 59.95.
>
> The landed change: colourAt() keeps behindPerp / samePerp (and their |perp|) and prefers the perp
> answer only when the mark it prefers and the mark the along rule prefers are more than 1.0 pt
> apart on the page - two marks closer than that are one mark redrawn. The three pairs this
> document turns on: heading 0.40 pt (must not fire), price block 1.58 pt, body block 2.83 pt
> (both must fire). Engine 86cd59adce42ed88, corpus 244/244, word/document.xml moved on 5 of 244.
>
> Measured. Google (gcheck on release p2w-colour5-26dec, 5 of 5 scored, 0 refused):
> text-held-twice-shadow-text 42/47 -> 43/47 (+13_text_colours), other four unchanged, 0 lost.
> LibreOffice (244/244 restamped): text-held-twice-shadow-text 42/47 -> 44/47 (+13_text_colours,
> +25_invisible_text), 305_vaccination_certificate 45/47 -> 46/47 (+59_shape_anchor), 0 lost.
> p2w table (gate.py, 243 of 243 scored on the arm engine): share@5 56.12 -> 46.33 (-9.79),
> regressions [], verdict OK. regress.py --check PASS, txt gate PASS.
>
> Then the measurement was carried to the engine it describes: LO store restamped for all 244
> (gverify --lo-stale 239 -> 0 stale) and the Google leg re-measured for all 244 (gcheck on
> p2w-restamp-26dec, suffix rs26dec-a, 8 chunks). Before that gverify read "0 measured on this
> engine + 28 carried"; now it reads 28 measured on THIS engine + 0 carried, and truthnow.py
> agrees (clean 28 of 244, engine 86cd59adce42ed88).
>
> What remains: the 10 frozen rows. defect-group:colour is at 5/6 - one attempt left, and 33 of
> the 34 13_text_colours failures are the anchored-wps:wsp text-box text Google does not export
> (every construct that puts it back has been measured and refused). The second sub-agent read the
> stamp row (defect-group-big:stamp, 1/10): the rot_only arm (carry the angle in wps:spPr/a:xfrm
> @rot on the existing AABB box, 2-line change in DocxWriter.stampBox) clears 35_rotation on
> 03/04 with zero LibreOffice check lost (03 38 -> 39/44, 04 39 -> 40/42, measured), but Google
> honours a:xfrm rot on a text box and LibreOffice does not, so the box would turn about its
> centre in Google (text displaced 32.9/72.0/82.4 pt on 03, 106.9/169.0 pt on 04, all still
> on-page, and both documents already fail 18_displacement in Google). That arm is NOT landed -
> it is named for the next run with its falsifier (a Google round trip of the rot_only bytes).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-26 15:34** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **241** (98.8%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-05` | which of the 9 open frozen rows closes by a measurem | 17:32 | - | - |
| `defeB-01` | is the split-anchor stamp arm sound: 35_rotation, LO | 17:32 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 16:55 → running · 37 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 40 |
| Longest silence | **19.0 min** — from 16:59:30, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **28 min of 37 = 76%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **30 min** | `##################` |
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 141 item(s) you can close - run pending.py and take them in its order before the class below. defect-group-big:chars-missing (3/10): build the scoped wps:txbx text hoist from FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch with the hoistable stamp flag; take the Google verdict on the same documents (gcheck) before regress.py --check so the LO-proxy allowance at regress.py:1734-1743 can fire

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
