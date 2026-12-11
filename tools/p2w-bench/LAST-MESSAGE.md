# P2W Fixer - Run Report

**11 Dec 2026 · slot 07:54 → running IST · 1h 10m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Clean on an engine that is not in the tree | **13** - not counted above, and not this engine's number |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - kept change: 1 code commit(s) in this window, first: engine: count table nesting, not lastIndexOf, wh vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-119.75%** — mean 6.71 → 14.75 |
| Regressions | **134** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **216** scored re-measured on this engine (1ddd512a220023de) - every row was measured on `689aeca8027c0078` (216 of 216), newest 2026-12-10T23:17:54. **13** of the 216 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 216 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **28** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 09:02 | **reverted** | None/None |  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Nineteen of the twenty-eight Google page-count refusals carry one construct: a run holding
> `<w:t> </w:t><w:tab/>` with no `w:rPr`, so it takes the document default of 11 pt and Google lays
> that line at 1.18 x 11 instead of 1.18 x the row's size. The page runs long and one line or the
> page foot lands on a second sheet.
>
> This run tried to fix the height without moving the x, which is the only thing that has stopped
> this class: sizing the run fixes the height and moves the space's advance, and four documents lose
> an x check because of it. The arm was to declare the row's size on the run and give the advance
> back as `w:spacing` character spacing on the same run. It was built, converted and measured on the
> LibreOffice leg (seven documents unchanged, `305_vaccination_certificate` 45/47 -> 44/47), and it
> was then refuted **before** the Google round trip by this repo's own Google-safe detector: `w:spacing`
> in `w:rPr` is the `w:spacing-letter` entry in `google_safe.py`'s IGNORED list, measured in
> `FINDINGS/GOOGLE-IGNORES-CHARACTER-WIDTH-2424.md` as ignored by Google Docs. Seven documents gained
> the carrier and the pre-commit gate refused the commit.
>
> That closes the route rather than postponing it. The space's advance and the line box's height are
> the same number - the run's declared size. Keep the advance and an 11 pt run stays in the line and
> the box stays 1.18 x 11, which no Google-honoured control can lower (`lineRule="exact"` not
> implemented, `w:spacing` and `w:w` ignored, `w:position` ignored, `w:vanish` removes the advance
> too). Drop the box and the advance goes with it, which is the four x regressions. A tabbed row's
> floor in Google is 12.98 pt against a page pitch of about 10.35 pt at 9 pt type, so the auto-rewrite
> construct that fixed the other 170 refusals cannot pay it either: the floor at `before = 0` stops it.
>
> Nothing landed, and the honest reason is that this class has no fix in the XML. The nine refusals
> with **no** tab run are a different class and are where the next attempt belongs: several of them
> (`344_customs_declaration`, `360_restaurant_menu`, `370_offer_letter`, `401_trifold_brochure`,
> `406_passport_mrz_page`, `52_one_cm_margin_wide_body`, `80_gstin_pan_cin_ifsc_table`,
> `script-devanagari-heavy-08`, `eq-matrix-05`) carry zero `w:lineRule="auto"` paragraphs, so the
> engine's own Google-height model says the page fits while Google answers with two sheets. A model
> that under-counts can be made truthful; a construct that cannot be honoured cannot be fixed.
>
> One process incident, recorded because it cost time and would cost it again: a delegated sub-agent
> does **not** get an isolated sandbox - it shares `/scratch/work`, so its `corpus-convert.py --force`
> replaced this run's converted corpus with its own patched build. The stamp and the `.docx` bytes
> disagreed and the corpus had to be re-converted. Treat `/scratch/work/p2w` as shared state, and
> re-verify the engine stamp before reading any measurement.

## The txt

| | |
|:--|:--|
| Measured | **47 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 07:54 → running · 1h 10m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 229 |
| Longest silence | **19.8 min** — from 07:59:29, after `cell-growth-in-page-budget patch built; 370_offer_letter fixed in Goog` |
| Silences over 2 min | 6 |
| Time with no tool call | **49 min of 69 = 71%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **3 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **58 min** | `##################` |
| other - not attributed to a tool | **4 min** | `##` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `checking toolchain`
- `cell-growth-in-page-budget patch built; 370_offer_letter fixed in Google; measuring full corpus`
- `narrowed patch + table-depth shave fix; re-measuring full corpus on new engine`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 200 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## What landed, and the patch in hand

**`a0c4ca550` — `tableDepthAt()`: the shave rules' table test was wrong on a page with two tables.**
`shaveLastGap` and `shaveLastBodyGap` must never move a `w:before` that belongs to a cell; their test
was `at < lastIndexOf("</w:tbl>")`, which on a page with two tables puts a `w:before` inside the
FIRST table outside the last one, and it was shaved. That is the mechanism measured on 10 Dec as
`76_devanagari_table` 12.47 -> 63.28 and `script-devanagari-heavy-08` 1.69 -> 93.31. Nesting is
counted now. Measured: **0 of 244 `.docx` changed** on this corpus, so it cannot regress anything.
`regress.py --check` PASS, both formats, google-safe clean, debt ratchet allowed.

**The patch in hand did not land.** The lead was that the page model never charges `ctx.cellGrowTw`
in its overrun test. `370_offer_letter` reads written 11929 + extra 4585 = 16514 against a 16836
budget — 322 twips of slack, so no rewrite — while its tables add 1701 twips in Google and the page
is 1379 over. The arm was built, converted on the full corpus and **measured through Drive:
`370_offer_letter` went 2 Google pages -> 1**, with `363_warranty_card`, `360_restaurant_menu` and
`401_trifold_brochure` measured in the same round trip and unmoved. It was refused by the gate on the
full corpus: `rank.py` says `REGRESSION: 3 document(s) worse than baseline`, because it also fires on
nine other documents and the two that matter — `script-devanagari-heavy-08` 1.69 -> 93.31 and
`76_devanagari_table` 12.47 -> 58.83 — are not page-count refusals.

Two further full-corpus arms isolated the cause, both returning identical numbers: skipping the
footer shave on the new arm's pages changes nothing, and dropping the reduced budget changes nothing.
The cause is the construct — the rewrite sets the page's FLOW paragraphs to `w:lineRule="auto"` while
its CELL paragraphs keep `exact` (`autoCellBoxes()` is `LINE_MODE == 2`, not `ctx.autoPage`), and on a
table page LibreOffice lays the mixture 46 to 93 share-points from the source. That is the next
measurement and it blocks every page-count arm that has to rewrite a table page.

The arm is kept as `FINDINGS/page-count-table-growth-arm-11DEC.patch` with
`FINDINGS/PAGE-COUNT-TABLE-GROWTH-IS-REAL-AND-THE-REWRITE-CANNOT-PAY-IT-11DEC-fixer.md`, both on main.
It could not be kept on a branch: the post-commit gate reverts an unmeasured engine change on any
branch and `P2W_SKIP_PUSH_GATE=1` does not reach it, so the brief's `fixer/<topic>-<ddmm>` recipe
cannot be followed at all. That is a gate defect and it is written down in the finding.

## What remains

* **Google 28 refused, LibreOffice 8 refused — neither count moved.** The one arm that would have
  taken Google to 27 costs two documents Google does not refuse, and a patch that cannot be committed
  this run is a finding, not a success.
* The blocker is named and measured: the flow/cell construct mixture on a rewritten table page. Fix
  that and this arm becomes landable and 370 clears.
* `defect-group-big:page-count` reached 10/10 attempts and is now skipped; it stays in ATTEMPTS.json
  and is revisited in the last stage of the last cycle.
* The `.txt` gate fails identically on HEAD and on this tree (verified by stashing the engine change
  and re-running it) — pre-existing, not caused by this change.
* Four probe Google Docs were created in `KavoPDF-Verify`, exported, page-counted and trashed **by
  exact file id**. Nothing was left behind and nothing was matched by name.
