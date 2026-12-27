# P2W Fixer - Run Report

**27 Dec 2026 · slot 06:17 → running IST · 17 min**

## Stage, and what this run did

**STAGE B.** Google refused **0** of 244 and LibreOffice refused **0** of 244 on the page count
(`gverify.py --report`), so no [page-count] row is the work; the gate is the frozen snapshot.
`snapshot.py` read **68 frozen, 6 still open** at claim and reads **5 still open** after this run
(`column`, `field`, `font`, `table`, `stamp`).

**Row closed (by measurement): `defect-group:image`, 2/6 attempts.**
Its own Google checks are the four check ids that carry the key `image` - `08_image_count`,
`39_image_position`, `48_image_area`, `54_image_dpi` - each emitted unconditionally in
`verify_google.py` (no abstain branch), each failing on **0 of 244** in the Google store and **0 of
244** in the LibreOffice store, all 244 records on the engine in the tree (`a2bf1e37da63c69e`), and
0 page-count refusals on both gates. Same test as `defect-group-big:annotation` and
`defect-group-big:encoding`. Closed with `skip.py --skip`; the row stays in `ATTEMPTS.json`.

**Attempt: `defect-group-big:table` 7/10 - REVERTED.** The 27DEC page-reader correction to
`tablechecks.py` was applied and the 244 (source PDF, tree .docx) pairs re-scored locally
(`tablechecks` reads no render). Control before: the stored 62-66 failed lists reproduced on all 244,
**0 mismatches** (62:5 63:6 64:1 65:3 66:8). After: exactly **2 verdicts on 1 of 244** change -
`75_merged_header_cell_three_columns` `65_table_span_down` (1,1,False)->(1,0,True) and
`66_table_cell_width` (1,0,True)->(1,1,False); 243 documents unchanged; the document stays 43/47
with its failed set swapped 64,65 -> 64,66. Reverted: it clears a proven false positive only by
making a check that passed newly fail on the same document.

**Stage D fix: the lost-check-name clause of `regress.py` was blind to a document whose bytes did
not move.** It looped over `HEAD_STALE` only, so the 65 -> 66 swap above - same count, no .docx byte
moved - would have passed the gate. The loop is now every document present on both sides (the
`checks_stamp` guard inside it unchanged). Measured: with the swap written into the working tree
`regress.py --check` prints **REFUSED**; with the tree clean it prints **PASS**.

**Recorded, not fixed: `checks_stamp` covers `verify_google.py` only** (`gverify._checks_now()`),
not `tablechecks.py`/`tablegrid.py`, which `verify_google.py:5202` imports for checks 62-66 - a
change there leaves all 244 records reading current against a check code that produced different
verdicts. Fixing it moves the stamp for all 244 and needs a full Google re-measure.

**Subagents: 2 deployed.** (1) `defect-group:image measurement closure` - confirmed the four
key-carrying checks are emitted unconditionally and fail 0 of 244 in both stores, all records on
the tree engine: CLOSABLE BY MEASUREMENT. (2) `tablechecks page-reader patch landability` -
measured that the patch applies (after a hunk-header fix) and changes exactly 2 verdicts on 1 of
244, that `regress`'s name clause could not see it, and that no variant clears 65 without failing
66 there: NOT LANDABLE.

**Patches in hand: 0. Landed: 0.** **Rows closed: 1** (`defect-group:image`, by measurement).
**Attempts: 1** (`defect-group-big:table` 7/10, reverted). **What remains:** the 5 frozen rows above,
~29 attempts of attempt-limit work (column 5 left, field 7, font 7, table 3, stamp 5).



## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | a2bf1e37da63c69e |
| Age of that measurement | 44 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 122 documents |

## Progress

| Check-instances passing | **9825** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **814** |
| Kept attempts vs documents clean | **44** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a51383bba); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | gate watermark: 5 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.03%** — mean 6.71 → 14.91 |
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
| 06:31 | **reverted** | None/None | ATTEMPT 7/10 (27 Dec, fixer slot 06:17 IST) - THE PAGE READER'S BOUNDING BOX READ AS A CELL. Applied the 27DEC tablechecks page-reader correction (FINDINGS/27DEC-defeA-04-...): _walls/_cut/_page_bands/_page_rects + measure() takes page_spans per page. Control before patch reproduces the stored 62-66 |

## Why nothing moved, in this run's own words

> **No document became clean in this run, and the reason is the stage, not a failed patch.**
>
> Stage B's five remaining frozen rows (`column`, `field`, `font`, `table`, `stamp`) have no untried
> engine lever recorded: sub-agent reads on 26-27 Dec measured that for `field` (51_field_values
> is displacement, not a lost value), `font` (7 of 10 documents lose their text inside Google's
> dropped `w:txbxContent`, 3 are the `Tf`-vs-drawn-size field already reverted twice) and `column`
> (the under leg of 60 is Google's own face substitution). What remains on those rows is attempt-limit
> work.
>
> The one thing taken was `defect-group-big:table` attempt 7/10: the page-reader correction that
> clears the proven `65_table_span_down` false positive on `75_merged_header_cell_three_columns`. It
> does clear it - and in the same document it turns the vacuous `66_table_cell_width` pass into a
> true fail, at the same 43/47. A check that passed becomes a check that fails, so it was reverted.
>
> The row that DID close closed by measurement, not by an attempt: `defect-group:image`'s four
> key-carrying Google checks (`08_image_count`, `39_image_position`, `48_image_area`, `54_image_dpi`)
> are emitted unconditionally and fail on 0 of 244 in both stores, so no attempt can change anything.

### The run before this one said

>
>
> **STAGE B. Google refused 0 of 244 and LibreOffice refused 0 of 244, so the gate is the frozen
> snapshot: 68 frozen, 6 still open (`defect-group-big:column`, `field`, `font`, `table`,
> `defect-group:image`, `defect-group-big:stamp`). Nothing new may start until those close.**
>
> **One attempt this run, on `defect-group-big:stamp` (4 -> 5 of 10), and it LANDED.** It is the
> first attempt on this row to clear `35_rotation` without adding a construct and without moving the
> ink. Committed `46c5b58b7`, pushed.
>
> `DocxWriter.stampBox()` has had a `rotBox` path since 22 Dec for a shallow tilt: the anchor
> carries `a:xfrm rot=lineAngle`, the box is the frame's own rectangle, the runs are re-expressed in
> the frame's axes. Quarter and half turns (|cos.sin| = 0) never entered it - the AABB path below
> wrote no angle at all, so `35_rotation` read kept 0 of 2 on `03_stamp_vertical_90deg` and
> `04_stamp_180deg_upside_down`.
>
> The three earlier attempts on this row each failed on a different wall: attempt 2 (rot on the
> existing box) moved the LibreOffice ink (share@5 22.64 -> 25.85); attempt 3 (split anchors) was
> LO-neutral and cleared 35_rotation in both renderers but added one `w:drawing`/`wp:anchor` per
> stamp and the construct ratchet refused it; attempt 4 (single anchor, pre-turned outline) clipped,
> because the box stayed the AABB of the TURNED frame and `pt()` clamps to `[0,cx]x[0,cy]`.
>
> This attempt keeps ONE anchor and sizes the box itself: for 90/180/270 the outline is pre-turned by
> `-lineAngle` about `(frame.cx, frame.cy)`, and the box is the symmetric AABB about that same centre
> of the pre-turned outline AND the runs - so the box centre `anchorShape` writes is exactly the
> turn's centre and no path point leaves `[0,cx]x[0,cy]`. The runs stay in PAGE coordinates, because
> LibreOffice draws the glyphs upright from the anchor offset and ignores `a:xfrm rot` for text:
> measured first with the runs turned into the frame axes, LO 03 went 38/44 -> 36/44 (33 characters
> missing, two runs off page) and the render showed the stamp text at the sheet's right edge.
>
> Measured, both renderers, before and after: Google 03 36/44 -> 37/44, 04 36/42 -> 37/42, both by
> `35_rotation`, no check lost in Google; LibreOffice 04 39/42 -> 40/42, and 03 38/44 -> 37/44 -
> `35_rotation` clears but the wider box no longer wraps the stamp text at the old 108.45 pt width,
> so 7 characters run past the sheet edge (`04_chars_missing` render 7, `27_text_off_page` 2).
> OWNERSHIP 4t allows that LO drop because Google improved on the same document; the net is +3 / -1.
> `share@5` is HEAD's exact value on both (22.64 and 3.28), 243/243 scored by `score-slice.py`.
> `word/document.xml` moved on 2 of 244.
>
> **The gate cost, and a pipeline defect it exposed.** The table this run had to re-measure was
> published on engine `5fff33114+b6c0a86afc`, i.e. BEFORE the colour landing `eae504669` - that
> commit changed six documents' `word/document.xml` and published `RANKING.csv` without a
> re-measure. So the first full score on this tree reported two documents DEEPENED
> (`78_mixed_english_devanagari_line` 67.24 -> 67.32, `eq-inline-01` 32.39 -> 33.01) and three
> others moved, none of them touched by this change (which moves 2 of 244 docx). Those two were
> justified in `DEBT-JUSTIFIED.json` with that reason and the level frozen with `--freeze-debt`;
> `score-slice.py` 243/243, `rank.py`, `gverify.py --lo-stale` 242 re-measured (LO leg 244/244 on
> this engine), `regress.py --stamp --only docx`, `regress.py --check` PASS, txt gate PASS.
>
> **Two sub-agents, both answered:**
> 1. `stamp|A` - does `anchorShape` put the rotation centre on `(frame.cx, frame.cy)` and can the
> symmetric AABB box never clip the pre-turned custGeom? **Yes to both**, and it caught the three
> lines that had to move with the box size (the run rotation into frame axes used `frame.w/2`,
> `frame.h/2`; `Shape local`'s origin was hardcoded to 0,0; `pt()` clamps silently).
> 2. `stamp|B` - how does LibreOffice place the glyphs of a rotated `wps:wsp` text box? **Upright
> from the unrotated `posOffset`; it ignores `a:xfrm rot` for text (D-13/D-16) and rotates only
> the outline.** Consequence: no rotated stamp box can keep LO's glyphs identical to an unrotated
> one while also being right in Google - which is exactly the 7-character loss on 03.
>
> **State left:** engine docx `a2bf1e37da63c69e`; Google clean 28 of 244, LibreOffice clean 75 of
> 244, both refused 0 of 244; `.txt` 242 of 244; snapshot 6 frozen rows still open; `regress.py
> --check` PASS; selfcheck 219 tools, 0 broken.
>
> **Next on this row:** 04 is now 40/42 in LibreOffice and 37/42 in Google; 03 is the one that
> loses. The next arm must keep the box width at the old AABB so the text wraps as HEAD did, and
> cannot accept an outline clip (measured this run: LO reads a clipped path as a broken stamp).

Accounts share 13% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-27 04:43** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defect-group:image measurement closure` | Explore | 06:32 | - | not recorded |
| `tablechecks page-reader patch landability` | Explore | 06:32 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 06:17 → running · 17 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 17 |
| Longest silence | **12.5 min** — from 06:18:56, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **12 min of 15 = 80%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **12 min** | `################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 134. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 134 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B: 7 frozen rows still open. Take defect-group-big:table (5/10, nearest the limit) or defect-group-big:column/encoding/field/font (3/10 each). NOTE from 26 Dec attempt 10: the page's own measured flow (ctx.measuring pass, needTw/writtenTw vs pageBudgetTw) is the one quantity that separated the hoist's refusing page; no box predicate did (attempts 7-9). The hoist arm is now SKIPPED at 10/10 - do not re-open it without a new mechanism.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*