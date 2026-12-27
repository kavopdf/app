# Fixer report - 2026-12-27 07:02

```
# P2W Fixer - Run Report

**27 Dec 2026 · slot 07:02 → running IST · 1h 04m**

> **8 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | a2bf1e37da63c69e |
| Age of that measurement | 11 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **48** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 119 documents |

## Progress

| Check-instances passing | **9833** of 10639 (92.4%) on 244 documents |
| Check-instances still failing | **806** |
| Kept attempts vs documents clean | **45** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:96fd2c1e9); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries defeB-06 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | gate watermark: 4 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **8** — 2 attempt(s), 2 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.03%** — mean 6.71 → 14.91 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `defect-group-big:table` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:26 | **kept** | 7/244 | ATTEMPT 6/10 (27 Dec) - THE UNIQUE-KEY PAIR FALLBACK: verify_google.py _subst_explains, when the +-10 pt window finds no candidate for a render line, pair it with the source line of the same text key only when that key occurs exactly once on the source page AND exactly once in the render column (the |
| 07:56 | **kept** | 1/244 | ATTEMPT 8/10 (27 Dec) - THE PAGE'S GLYPH-BAND READER SCOPED TO 65: tablechecks.py gains _page_bands (the engine's own cellMerge discriminator, PdfToWord.java:8758-8760) and _page_rects_down, and measure() compares ok_down with the band-split page rects while 64 (ok_across) and 66 (ok_width) keep tod |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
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
>
>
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
>
> Accounts share 13% of their significant words - a different account (the cut is 50%).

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
| `defeA-06` | is there a landable variant of the page-reader corre | 08:05 | - | - |
| `defeB-06` | blast radius of the per-span w:sz lever in cellParaX | 08:05 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 07:02 → running · 1h 04m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 37 |
| Longest silence | **29.8 min** — from 07:26:47, after `column attempt 6 KEPT (60: 52->45); restamping the store onto the new ` |
| Silences over 2 min | 4 |
| Time with no tool call | **58 min of 63 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `###` |
| fix - diagnose and change the engine | **48 min** | `#################` |
| measure or build - a conversion, screen or compile writes no beacon | **6 min** | `##` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 136. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 136 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B: 7 frozen rows still open. Take defect-group-big:table (5/10, nearest the limit) or defect-group-big:column/encoding/field/font (3/10 each). NOTE from 26 Dec attempt 10: the page's own measured flow (ctx.measuring pass, needTw/writtenTw vs pageBudgetTw) is the one quantity that separated the hoist's refusing page; no box predicate did (attempts 7-9). The hoist arm is now SKIPPED at 10/10 - do not re-open it without a new mechanism.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
