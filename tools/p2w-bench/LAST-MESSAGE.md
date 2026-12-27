# P2W Fixer - Run Report

**27 Dec 2026 · slot 05:03 → running IST · 1h 04m**

## Stage

**STAGE B - the frozen snapshot.** Google refused **0** of 244 and LibreOffice refused **0** of 244
on the page count, so no `[page-count]` row is the work; `snapshot.py` names **6 frozen rows still
open** (`defect-group-big:column`, `field`, `font`, `table`, `defect-group:image`,
`defect-group-big:stamp`) and `classpick.py` refuses a new class with PENDING FIRST.

**Google clean 28 of 244, LibreOffice clean 75 of 244, refused 0 / 0.** Both counts now read
*measured on THIS engine* (was: 0 measured + 28 carried).

## What this run did

**One attempt, on `defect-group-big:column` (4 -> 5 of 10), and it LANDED.** Committed `b67d701ad`,
pushed. Engine unchanged `a2bf1e37da63c69e` - this is a check-side change, no `.docx` byte moved.

**The finding.** `60_text_column_right_edge` failed on 55 of 244 and every one of them also failed
`18_displacement`. The 7 that fail exactly those two were exported from Google and read with
`P2W_DBG60=1`: the substituted-face guard (`verify_google._subst_explains`) had its own evidence
built - the .docx declares DejaVuSerif, Google draws Verdana/ArialMT, ratio groups n=3 med 1.006 and
n=4 med 1.015 - and then returned False at `if not hit` because **the widest source line had no
pair**: its render twin sits 23.27 pt lower (the document's lines are displaced) and the pairing
window is `abs(sb[1] - b[1]) <= 10`. LibreOffice, which HAS DejaVu Serif, passes 60 on the same
`.docx` - the column never moved.

**The change** (`tools/p2w-bench/verify_google.py`, inside `_subst_explains`): when the widest source
line has no pair, pair it with the one render line in the column carrying the same text key - only
when the source key is unique on the page and the render key unique in the column. Every other
condition of the guard is unchanged.

**Measured, full corpus, both directions** - the 55 documents failing 60 re-measured in Google
(release `p2w-col60pair-27dec`, suffix `col60p27`, 55 of 55):

| document | Google HEAD | after | gained |
|---|---:|---:|---|
| 343_air_waybill | 39/42 | **40/42** | 60_text_column_right_edge |
| 365_recipe_card | 40/42 | **41/42** | 60_text_column_right_edge |
| 381_incident_report_timeline | 45/47 | **46/47** | 60_text_column_right_edge |

`60_text_column_right_edge` failures **55 -> 52**; **0 documents lost a check**; Google clean stays
28 of 244 (none of the three is near clean), LO 75. Falsified: `prove_checks.mut_column_narrow` on
381's Google export (column 28 % narrower) still reads 60 **FAIL**.

**Then the whole store was restamped** onto the check code in the tree (`sha1:a51383bba7177e00`):
189 remaining records re-measured through `gcheck`, 244 of 244 now carry it, 0 lost a check.
`regress.py --check` PASS, txt gate PASS, `selfcheck.py` 0 broken.

**Subagents: 2, both with a named question, both answered.**
* *column / 60 failing leg* - the 7 two-fail documents' leg (5 `under`, 2 `over`), the numbers, and
  **no untried engine lever** - the `under` is the substituted face, the `over` is a line filed into
  the wrong column (18_displacement). That answer is what pointed at the guard.
* *font / 10_font_sizes* - the missing size set on all 10 documents, which are the engine's
  (Account pair: `Tf` size read from the matrix, 1167 runs written `w:sz="2"`) and which are the
  renderer's (textbox text absent from Google's export); **no untried lever**.

**Stage D:** the charter `FIXER-BRIEF.md` was stale (44 scored against the stores' 244) - regenerated
with `charter.py --write`, `report.py` self-check now reads *every field agrees with its second
source*.

## What remains

`defect-group-big:column` is still open at 5 of 10 - 52 documents still fail
`60_text_column_right_edge`; the other five frozen rows (field 3/10, font 3/10, table 6/10,
image 2/6, stamp 5/10) are untouched this run. The gate stays shut until those six close: ~35
attempts of attempt-limit work, and no recorded untried engine lever on any of them.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | a2bf1e37da63c69e |
| Age of that measurement | 18 min |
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
| Queued for re-measure | gate watermark: 6 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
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
| 05:27 | **kept** | None/None | ATTEMPT 5/10 (27 Dec 05:20 IST slot) - THE SUBSTITUTED-FACE GUARD'S WIDEST-LINE PAIR IS MISSING ONLY BECAUSE OF THE 10 PT Y WINDOW. Change: tools/p2w-bench/verify_google.py _subst_explains - when the widest source line has no pair (hit empty) it is paired with the one render line in the column carry |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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
| `defe60 leg-01` | which leg of 60 fires on the 7 two-fail docs and is  | 06:07 | 06:07 | not recorded |
| `defe10_font_sizes-01` | which sizes are missing on the 10 10_font_sizes docs | 06:07 | 06:07 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 05:03 → running · 1h 04m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 32 |
| Longest silence | **37.7 min** — from 05:28:04, after `column attempt 5 landed (60 false positive on 3 docs); restamping the ` |
| Silences over 2 min | 2 |
| Time with no tool call | **58 min of 64 = 91%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **58 min** | `####################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 135. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 135 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B: 7 frozen rows still open. Take defect-group-big:table (5/10, nearest the limit) or defect-group-big:column/encoding/field/font (3/10 each). NOTE from 26 Dec attempt 10: the page's own measured flow (ctx.measuring pass, needTw/writtenTw vs pageBudgetTw) is the one quantity that separated the hoist's refusing page; no box predicate did (attempts 7-9). The hoist arm is now SKIPPED at 10/10 - do not re-open it without a new mechanism.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
