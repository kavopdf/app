# 26 DEC fixer run — Stage B

**26 Dec 2026 · slot 13:56 → running IST**

**Stage: B.** Google refused (page count) **0 of 244**, LibreOffice refused (page count) **0 of 244** — both zero, so the gate is the frozen snapshot: 68 frozen, **10 still open** at the start of the run and 10 at the end.

**One frozen row was worked, and the attempt LANDED: `defect-group:colour` attempt 5/6, kept.**

1. **`defect-group:colour` attempt 5/6 — LANDED.** Attempt 4 (this morning) ranked the "behind" colour marks in `PdfToWord.ColourWalker.colourAt()` by across-baseline distance `|perp|`: it cleared `13_text_colours` on `text-held-twice-shadow-text` in both renderers but raised p2w share@5 56.12 -> 59.95 and `regress.py --check` refused it. A read-only sub-agent isolated the cause by rebuilding the HEAD `word/document.xml` with one subset of the six `w:color` flips at a time: the 14 pt heading is drawn twice 0.35 pt along / 0.20 pt across the baseline (one operator redrawn, not two lines), so the bare perp rule flips the heading run to `#FFFFFF`; the two heading copies are adjacent inline runs of one paragraph, so the visible heading moves 291 pt right and wraps. Heading flip alone reads 69.74; body flips alone 46.33; both 59.95. **The landed change:** the perp answer now wins only when the mark it prefers and the along-rule mark are more than 1.0 pt apart on the page (heading pair 0.40 pt must not fire; price 1.58 pt and body 2.83 pt must fire). Engine 86cd59adce42ed88, corpus 244/244, `word/document.xml` moved on 5 of 244.
   - **Google** (gcheck, release `p2w-colour5-26dec`, 5 of 5 scored, 0 refused): `text-held-twice-shadow-text` 42/47 -> **43/47** (+13_text_colours); the other four unchanged; 0 lost.
   - **LibreOffice** (244/244 restamped): `text-held-twice-shadow-text` 42/47 -> **44/47** (+13_text_colours, +25_invisible_text); `305_vaccination_certificate` 45/47 -> **46/47** (+59_shape_anchor); 0 lost.
   - **p2w table** (gate.py, 243 of 243 scored on the arm engine): share@5 **56.12 -> 46.33** (-9.79), regressions [], verdict OK. `regress.py --check` **PASS**, txt gate **PASS**. Committed `eae504669`, pushed.
2. **The measurement was carried to the engine it describes.** LO store restamped for all 244 (`gverify --lo-stale`, 239 -> 0 stale); the Google leg re-measured for all 244 through release `p2w-restamp-26dec` (suffix `rs26dec-a`, 8 chunks). Before that gverify read "0 measured on this engine + 28 carried"; now it reads **28 measured on THIS engine + 0 carried**, and `truthnow.py` agrees: clean **28 of 244**, engine 86cd59adce42ed88.
3. **Two agent reads landed.** (a) colour — the heading-pair mechanism above, which produced the landed rule; (b) `defect-group-big:stamp` — the `rot_only` arm (carry the angle in `wps:spPr/a:xfrm @rot` on the existing AABB box, 2-line change in `DocxWriter.stampBox`) clears `35_rotation` on 03/04 with zero LibreOffice check lost (03 38->39/44, 04 39->40/42, measured), but Google honours `a:xfrm rot` on a text box and LO does not, so the box would turn about its centre in Google (text displaced 32.9/72.0/82.4 pt on 03, 106.9/169.0 pt on 04, all on-page; both documents already fail `18_displacement` in Google). **Not landed** — Google unmeasured; falsifier recorded in `FINDINGS/26DEC-STAMP-ROT-ONLY-ARM-MEASURED-LO-NEUTRAL-GOOGLE-UNMEASURED-26DEC-fixer.md`.

**What remains:** the 10 frozen rows — chars-missing 6/10, column 3/10, encoding 2/10, field 3/10, font 3/10, table 5/10, colour 5/6, image 2/6, margin 6/10, stamp 1/10. `defect-group:colour` has one attempt left; 33 of the 34 `13_text_colours` failures are the anchored `wps:wsp` text-box text Google does not export, and every construct that puts it back has been measured and refused.


---

# P2W Fixer - Run Report

**26 Dec 2026 · slot 13:56 → running IST · 1h 35m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 86cd59adce42ed88 |
| Age of that measurement | 4 min |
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
| 15:04 | **kept** | None/None | ATTEMPT 5/6 (26 Dec 13:56 IST slot) - THE PER-BASELINE COLOUR-MARK PICK WITH A 1.0 pt MARK-SEPARATION MARGIN LANDS. Attempt 4 ranked the 'behind' colour marks in PdfToWord.ColourWalker.colourAt() by across-baseline distance /perp/ and cleared 13_text_colours on text-held-twice-shadow-text in both re |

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

### The run before this one said

>
>
> Why nothing moved this run.
>
> Stage B, Google refused 0 of 244 and LibreOffice refused 0 of 244, so the gate is the frozen
> snapshot: 68 frozen, 11 still open at the start of the run. One frozen row was worked and it is
> closed: defect-group:audit, attempt 6/6, skipped at its limit. Snapshot now 10 open.
>
> What that attempt was. pending.py prints an "attempts: N of M" line for every row that carries a
> ledger record - the number a fixer decides an attempt budget from - and it read ONE ledger key
> (pending.py:2137, _skip_state().get(id)["attempts"]). The same file already defines
> _attempts_for() (pending.py:135), which sums the sibling keys through skip.py's own attempts_for();
> it was wired into the ordering at :278 and never into the printed line. A findings group is re-keyed
> when its size tier changes, so defect-group-big:margin holds 5 and defect-group:margin holds 1.
> pending.py printed "attempts: 5 of 10" while skip.py --status printed 6/10. After the change the
> diff of the whole pending.py output before vs after is exactly one line (margin 5 -> 6 of 10), 141
> pending rows unchanged, pending.py --json 141 rows, snapshot 11 open unchanged, regress.py --check
> PASS. No engine change, so no document could move; the row closed at its 6/6 limit.
>
> Why no document was moved. The ten rows still open are these, with the attempt budget left:
>
> defect-group-big:chars-missing  6/10   the in-place wps:txbx hoist flush is the only untried arm
> (attempts 4, 5, 6 spent on it); its last agent read proved
> no single guard makes it landable - the one Google refusal
> and the seven check losses are disjoint mechanisms.
> defect-group-big:column         3/10   no untried lever named; attempt 3 (TXT-P2-RAISED) was inert
> on all 244.
> defect-group-big:encoding       2/10   attempt 2 landed today (.txt 240 -> 241); the next arm is a
> content-order census in the measurer, not the engine.
> defect-group-big:field          3/10   its remaining 51_field_values failures are displacement, and
> the group owns no Google check; the finding says let the
> limit close it.
> defect-group-big:font           3/10   the 22 Dec patch is refuted at both doses; no lever named.
> defect-group-big:table          5/10   every named engine lever is refuted (18 tabulated); the one
> thing left is a measurement-side band test, not this row's.
> defect-group:colour             4/6    its lever (per-baseline colour-mark pick) was measured on
> 26 Dec to clear 13_text_colours in both renderers and was
> refused by the p2w debt ratchet (share@5 56.12 -> 59.95).
> defect-group:image              2/6    group owns no Google check; no lever named.
> defect-group-big:margin         6/10   the sz<8 border-inset lever is closed in all three forms;
> attempt 5 was inert on all 77 documents it moved.
> defect-group-big:stamp          1/10   its one attempt landed (STAMP_ROT default ON in HEAD) but
> 35_rotation still fails on 2 of 244 (03 vertical 90 deg,
> 04 upside down). Measured this run: the built .docx carries
> NO rotation anchor for either (docx_rot_anchors = []), and
> the engine deliberately excludes quarter and half turns
> from the rotBox path (DocxWriter.java:8463, the 22 Dec
> guard) because turning the box lost LibreOffice checks
> (03 38->36/44, 04 39->38/42). Re-enabling it is the same
> trade that was already measured and refused; a landable arm
> would have to fix the LO placement too.
>
> Two agent reads landed (frozA-01, tallB-01): no frozen row's own Google check is at 0 of 244, four
> of the eleven are vacuous (no Google check carries the key), and pending.py:2137 is the only live
> single-key tally read (snapshot.py, classpick.py, report.py, round.py are not affected).
>
> What the next run should do: the ten rows above. audit is closed; the cheapest remaining attempt is
> defect-group:colour (2 left) - re-run the per-baseline colour-mark pick now that form16-part-b's
> share@5 regression is fixed (26 Dec 05:26) and see whether the ratchet still refuses it on
> text-held-twice-shadow-text's own +3.83 (gate.py calls that within noise, floor 6.8).
>
>
> Why nothing moved this run.
>
> Stage B, Google refused 0 of 244 and LibreOffice refused 0 of 244, so the gate is the frozen
> snapshot: 68 frozen, 11 still open at the start of the run. One frozen row was worked and it is
> closed: defect-group:audit, attempt 6/6, skipped at its limit. Snapshot now 10 open.
>
> What that attempt was. pending.py prints an "attempts: N of M" line for every row that carries a
> ledger record - the number a fixer decides an attempt budget from - and it read ONE ledger key
> (pending.py:2137, _skip_state().get(id)["attempts"]). The same file already defines
> _attempts_for() (pending.py:135), which sums the sibling keys through skip.py's own attempts_for();
> it was wired into the ordering at :278 and never into the printed line. A findings group is re-keyed
> when its size tier changes, so defect-group-big:margin holds 5 and defect-group:margin holds 1.
> pending.py printed "attempts: 5 of 10" while skip.py --status printed 6/10. After the change the
> diff of the whole pending.py output before vs after is exactly one line (margin 5 -> 6 of 10), 141
> pending rows unchanged, pending.py --json 141 rows, snapshot 11 open unchanged, regress.py --check
> PASS. No engine change, so no document could move; the row closed at its 6/6 limit.
>
> Why no document was moved. The ten rows still open are these, with the attempt budget left:
>
> defect-group-big:chars-missing  6/10   the in-place wps:txbx hoist flush is the only untried arm
> (attempts 4, 5, 6 spent on it); its last agent read proved
> no single guard makes it landable - the one Google refusal
> and the seven check losses are disjoint mechanisms.
> defect-group-big:column         3/10   no untried lever named; attempt 3 (TXT-P2-RAISED) was inert
> on all 244.
> defect-group-big:encoding       2/10   attempt 2 landed today (.txt 240 -> 241); the next arm is a
> content-order census in the measurer, not the engine.
> defect-group-big:field          3/10   its remaining 51_field_values failures are displacement, and
> the group owns no Google check; the finding says let the
> limit close it.
> defect-group-big:font           3/10   the 22 Dec patch is refuted at both doses; no lever named.
> defect-group-big:table          5/10   every named engine lever is refuted (18 tabulated); the one
> thing left is a measurement-side band test, not this row's.
> defect-group:colour             4/6    its lever (per-baseline colour-mark pick) was measured on
> 26 Dec to clear 13_text_colours in both renderers and was
> refused by the p2w debt ratchet (share@5 56.12 -> 59.95).
> defect-group:image              2/6    group owns no Google check; no lever named.
> defect-group-big:margin         6/10   the sz<8 border-inset lever is closed in all three forms;
> attempt 5 was inert on all 77 documents it moved.
> defect-group-big:stamp          1/10   its one attempt landed (STAMP_ROT default ON in HEAD) but
> 35_rotation still fails on 2 of 244 (03 vertical 90 deg,
> 04 upside down). Measured this run: the built .docx carries
> NO rotation anchor for either (docx_rot_anchors = []), and
> the engine deliberately excludes quarter and half turns
> from the rotBox path (DocxWriter.java:8463, the 22 Dec
> guard) because turning the box lost LibreOffice checks
> (03 38->36/44, 04 39->38/42). Re-enabling it is the same
> trade that was already measured and refused; a landable arm
> would have to fix the LO placement too.
>
> Two agent reads landed (frozA-01, tallB-01): no frozen row's own Google check is at 0 of 244, four
> of the eleven are vacuous (no Google check carries the key), and pending.py:2137 is the only live
> single-key tally read (snapshot.py, classpick.py, report.py, round.py are not affected).
>
> What the next run should do: the ten rows above. audit is closed; the cheapest remaining attempt is
> defect-group:colour (2 left) - re-run the per-baseline colour-mark pick now that form16-part-b's
> share@5 regression is fixed (26 Dec 05:26) and see whether the ratchet still refuses it on
> text-held-twice-shadow-text's own +3.83 (gate.py calls that within noise, floor 6.8).
>
>
>
>
>
>
>
>
>
>
> Why nothing moved this run.
>
> Stage B, 11 frozen rows open at the start and 11 at the end. I did not spend a frozen-row attempt:
> the run went to a defect the gate could not see.
>
> Re-measured the whole p2w table on the tree engine (score-slice, 243 of 243 scored). The committed
> table was the 25 Dec 11:54 table, engine 7e51a9136+29942e2546. The 25 Dec 15:33 FOOTERGAP landing
> (74430aba9) changed DocxWriter.java and was STAMPED, not measured - so regress.py --check passed for
> two days while the truth was that form16-part-b had gone from share@5 3.74 to 33.86 (page 2 max_pt
> 4.32 -> 11.04). rank.py then said REGRESSION: 1 document(s) worse than baseline, and the gate
> refused.
>
> The mechanism, -Dp2w.debugFlow on form16-part-b: the shave cap lands on page 2 as 177 tw of a
> 2400-tw charge and leaves autoTw 17106 against a 16836 budget - a page the writer itself says does
> not fit. The shave exists to bring the page back inside the budget; a cap that stops short of that
> is not a cap, it is a new overflow.
>
> Narrowed instead of reverted: if (autoTw - shaveBudgetTw > pageBudgetTw) shaveBudgetTw =
> min(cellGrowTw, max(shaveBudgetTw, overrunTw)). Engine 42ec78fe9ea2afef, corpus 244/244, 2 of 244
> docx moved (form16-part-b, mutual-fund-statement). Google: form16-part-b 44/47 unchanged,
> mutual-fund-statement 42/47 unchanged; balance-sheet-and-profit-loss is byte-identical to HEAD so
> the 44_header_footer check the landing gained is kept. p2w: form16-part-b back to 3.74,
> mutual-fund-statement 19.50 = committed. regress.py --check PASS, refused 0/0.
>
> Then the measurement was carried to the engine it describes: LO leg re-measured for all 244
> (gverify --lo-stale 242 -> 0 stale) and the Google leg re-measured for all 244 through a release
> (p2w-restamp-26dec, 244 assets, 7 chunks of gcheck). Before that the report read "0 measured on this
> engine + 28 carried"; now it reads 28 measured on this engine + 0 carried, and truthnow.py agrees
> with gverify.py --report.
>
> What would have to be true for the next run to move a document: the same as before this run - one
> frozen row needs a change that clears its own check on every document that fails it without losing a
> check anywhere else. The frozen rows still owed are the 11 the snapshot names. What this run adds is
> that a landing is not finished when its gverify checks are green: the p2w table is a separate
> measurement and it has to be taken on the engine that wrote the bytes, or a 30-point regression sits
> in the tree under a PASS.
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).
>
> Accounts share 68% of their significant words - **the same blocker, named twice** (the cut is 50%).

Accounts share 20% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-26 14:55** |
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
| Slot window | 13:56 → running · 1h 35m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 147 |
| Longest silence | **23.6 min** — from 13:57:06, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **58 min of 94 = 62%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 28m** | `####################` |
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
