# 26 DEC fixer run — Stage B

**26 Dec 2026 · slot 13:56 → running IST**

**Stage: B.** Google refused (page count) **0 of 244**, LibreOffice refused (page count) **0 of 244** — both zero, so the gate is the frozen snapshot: 68 frozen, **10 still open** at the start of the run and 10 at the end.

**One frozen row's attempt LANDED (`defect-group:colour` 5/6, kept) and one more was measured and refused (`defect-group-big:stamp` 2/10, reverted).**

1. **`defect-group:colour` attempt 5/6 — LANDED.** Attempt 4 (this morning) ranked the "behind" colour marks in `PdfToWord.ColourWalker.colourAt()` by across-baseline distance `|perp|`: it cleared `13_text_colours` on `text-held-twice-shadow-text` in both renderers but raised p2w share@5 56.12 -> 59.95 and `regress.py --check` refused it. A read-only sub-agent isolated the cause by rebuilding the HEAD `word/document.xml` with one subset of the six `w:color` flips at a time: the 14 pt heading is drawn twice 0.35 pt along / 0.20 pt across the baseline (one operator redrawn, not two lines), so the bare perp rule flips the heading run to `#FFFFFF`; the two heading copies are adjacent inline runs of one paragraph, so the visible heading moves 291 pt right and wraps. Heading flip alone reads 69.74; body flips alone 46.33; both 59.95. **The landed change:** the perp answer now wins only when the mark it prefers and the along-rule mark are more than 1.0 pt apart on the page (heading pair 0.40 pt must not fire; price 1.58 pt and body 2.83 pt must fire). Engine 86cd59adce42ed88, corpus 244/244, `word/document.xml` moved on 5 of 244.
   - **Google** (gcheck, release `p2w-colour5-26dec`, 5 of 5 scored, 0 refused): `text-held-twice-shadow-text` 42/47 -> **43/47** (+13_text_colours); the other four unchanged; 0 lost.
   - **LibreOffice** (244/244 restamped): `text-held-twice-shadow-text` 42/47 -> **44/47** (+13_text_colours, +25_invisible_text); `305_vaccination_certificate` 45/47 -> **46/47** (+59_shape_anchor); 0 lost.
   - **p2w table** (gate.py, 243 of 243 scored on the arm engine): share@5 **56.12 -> 46.33** (-9.79), regressions [], verdict OK. `regress.py --check` **PASS**, txt gate **PASS**. Committed `eae504669`, pushed.
2. **The measurement was carried to the engine it describes.** LO store restamped for all 244 (`gverify --lo-stale`, 239 -> 0 stale); the Google leg re-measured for all 244 through release `p2w-restamp-26dec` (suffix `rs26dec-a`, 8 chunks). Before that gverify read "0 measured on this engine + 28 carried"; now it reads **28 measured on THIS engine + 0 carried**, and `truthnow.py` agrees: clean **28 of 244**, engine 86cd59adce42ed88.
3. **Two agent reads landed.** (a) colour — the heading-pair mechanism above, which produced the landed rule; (b) `defect-group-big:stamp` — the `rot_only` arm (carry the angle in `wps:spPr/a:xfrm @rot` on the existing AABB box, 2-line change in `DocxWriter.stampBox`) clears `35_rotation` on 03/04 with zero LibreOffice check lost (03 38->39/44, 04 39->40/42, measured), but Google honours `a:xfrm rot` on a text box and LO does not, so the box would turn about its centre in Google (text displaced 32.9/72.0/82.4 pt on 03, 106.9/169.0 pt on 04, all on-page; both documents already fail `18_displacement` in Google). **Not landed** — Google unmeasured; falsifier recorded in `FINDINGS/26DEC-STAMP-ROT-ONLY-ARM-MEASURED-LO-NEUTRAL-GOOGLE-UNMEASURED-26DEC-fixer.md`.

4. **`defect-group-big:stamp` attempt 2/10 — measured, REFUSED by the p2w ratchet, reverted.** The rot-only attribute arm (carry the angle in `wps:spPr/a:xfrm @rot` on the existing AABB box, 2-line change in `DocxWriter.stampBox`) moved `word/document.xml` on 2 of 244. Google (gcheck, release `p2w-stamp-rot-26dec`, 2 of 2 scored, 0 refused): `03_stamp_vertical_90deg` 36/44 -> **37/44**, `04_stamp_180deg_upside_down` 36/42 -> **37/42** (both +35_rotation), 0 lost. LibreOffice: 38/44 -> **39/44** and 39/42 -> **40/42** (+35_rotation), 0 lost. But the p2w table re-measured on the arm engine reads share@5 22.64 -> 25.85 (03) and 3.28 -> 6.94 (04) — inside the 6.8 noise floor, still a rise — and `regress.py --check` REFUSED (2 REGRESSION(S) share@5 up). Reverted: DocxWriter.java to HEAD, engine 86cd59adce42ed88, corpus 244/244, stores and tables restored, `regress.py --check` PASS.

**What remains:** the 10 frozen rows — chars-missing 6/10, column 3/10, encoding 2/10, field 3/10, font 3/10, table 5/10, colour 5/6, image 2/6, margin 6/10, stamp 1/10. `defect-group:colour` has one attempt left; 33 of the 34 `13_text_colours` failures are the anchored `wps:wsp` text-box text Google does not export, and every construct that puts it back has been measured and refused.


---

# P2W Fixer - Run Report

**26 Dec 2026 · slot 13:56 → running IST · 1h 47m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 86cd59adce42ed88 |
| Age of that measurement | 16 min |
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
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries defecolourA-01, defestampA-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | gate watermark: 10 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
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
| 15:04 | **kept** | None/None | ATTEMPT 5/6 (26 Dec 13:56 IST slot) - THE PER-BASELINE COLOUR-MARK PICK WITH A 1.0 pt MARK-SEPARATION MARGIN LANDS. Attempt 4 ranked the 'behind' colour marks in PdfToWord.ColourWalker.colourAt() by across-baseline distance /perp/ and cleared 13_text_colours on text-held-twice-shadow-text in both re |
| 15:43 | **reverted** | None/None | ATTEMPT 2/10 (26 Dec 13:56 IST slot) - THE ROT-ONLY ATTRIBUTE ARM: +35_rotation IN BOTH RENDERERS ON 03/04, ZERO CHECKS LOST, AND THE p2w RATCHET REFUSES IT. Change: DocxWriter.stampBox() keeps the AABB box and the run placement exactly as today for a quarter or half turn (/ux*uy/ <= 1e-3, /lineAngl |

## Why nothing moved, in this run's own words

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
| `defecolourA-01` | why share@5 rose after the per-baseline colour pick, | 15:29 | 15:31 | 2 min |
| `defestampA-01` | what a landable rotation arm for 35_rotation would l | 15:30 | 15:31 | 1 min |

## Timing

| | |
|:--|:--|
| Slot window | 13:56 → running · 1h 47m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 148 |
| Longest silence | **23.6 min** — from 13:57:06, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **70 min of 106 = 66%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 39m** | `####################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 140. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 140 item(s) you can close - run pending.py and take them in its order before the class below. defect-group-big:chars-missing (3/10): build the scoped wps:txbx text hoist from FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch with the hoistable stamp flag; take the Google verdict on the same documents (gcheck) before regress.py --check so the LO-proxy allowance at regress.py:1734-1743 can fire

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
