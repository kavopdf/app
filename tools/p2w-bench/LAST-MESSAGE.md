# P2W Fixer - Run Report

**16 Dec 2026 · slot 08:03 → running IST · 39 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 128 documents |

## Progress

| Check-instances passing | **9452** of 10226 (92.4%) on 235 documents |
| Check-instances still failing | **774** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - .txt age: measured 11.0 h ago vs nothing re-measures it on a schedule; gate snapshot: taken 2026-12-07 17:06 (208 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.34%** — mean 6.71 → 13.92 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **235** re-measured on this engine - **0** of the 235 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **9** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 08:40 | **reverted** | None/None | pitchinline=1 (pitch folded into w:line, before=0): Google 2 -> 1 MEASURED via gpage-local.py (tag pi16dec_price-list-right-aligned-amounts). LO page count 1 -> 1. Not landed: the LO pixel cost of the |
| 08:40 | **reverted** | None/None | pitchinline=1: Google 2 -> 1 MEASURED via gpage-local.py (tag pi16dec_script-devanagari-heavy-08). LO page count 1 -> 1. Not landed for the same unmeasured LO pixel cost. |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Stage A. Google refused 9 of 244, LibreOffice refused 0 of 244, and 244 of 244 rows sit on the
> engine in the tree, so `[page-count]` was the only legal row and I took it - on
> `price-list-right-aligned-amounts`, with the arm the 16 Dec fixer's handoff named.
>
> I built it: the judged overrun `(writtenTw + googleExtraTwSeen) - pageBudgetTw` paid out of
> `shaveLastBodyGap` with no bookkeeping, plus the in-column charge behind a switch, both property-gated.
> It is proved inert by default - HEAD and this engine, both converted by `corpus-convert.py`, are
> byte-identical on 244 of 244 - and it works: `price-list-right-aligned-amounts` is 2 pages in Google
> and 1 in the arm, a real Drive render this session, release `p2w-judgedsh-16dec-relay`, suffix
> `jsh500`.
>
> It did not land for two measured reasons, and neither is "the construct is wrong".
>
> 1. NO CEILING SEPARATES THE REFUSAL FROM THE CLEAN DOCUMENTS. The arm's blast radius is 10 of 244 at
> an open ceiling and 6 of 244 at 500 tw, and the per-document overruns off the engine's own
> `-Dp2w.debugFlow=1` are: form16-part-b 148, 375_attendance_register 162, 42_table 246,
> 56_table_indented_from_margin 299, **price-list-right-aligned-amounts 428 (the refusal)**,
> 374_org_chart 443, 77_arabic_rtl_document 598, 405_sheet_music_lyrics 1515, 342_packing_list 2162,
> 62_two_col_newsletter_pull_quote 6180. The refusal's 428 sits between two documents Google already
> renders at one page. A ceiling that admits it admits at least four clean documents' ink; one that
> excludes 443 excludes 428 too and clears nothing.
>
> 2. IT REACHES ONE OF NINE. `300_prescription_rx`, `330_cad_drawing_sheet`, `eq-matrix-05`,
> `itr-computation-with-slab-table`, `script-devanagari-heavy-08`, `041122-Account_Opening_Form`,
> `Account_Opening_Form_Fillable_filled` and `Prakashan_Print_Fidelity_Handbook` print no JUDGEDSH
> line at all - they never reach this branch, so no setting of it can touch them.
>
> So landing it costs a 43-minute pixel pass - which reads `scored 0/243` on every pod, because the
> results live under `/scratch/work/p2w/` and nothing carries them forward on a byte proof - plus six
> real Google renders at four Drive round trips per document, to clear ONE refusal while moving five clean
> documents' ink. That is the whole slot, and it is the trade the gate exists to refuse.
>
> And the blocker is the instrument, not the documents: every other leg of the gate now carries
> forward on a byte proof (`grestamp.py` for Google, `regress.py` for the table) and the pixel leg does
> not. That is the next run's first job, and it is written up in
> `FINDINGS/THE-CEILING-ON-THE-JUDGED-OVERRUN-IS-NOT-A-GATE-16DEC-relay.md` and in `BLOCKERS.md`,
> with the second defect found beside it - `grestamp.py --prove` reports 8 phantom changes when one
> side was converted by `variant-convert.py` (the four `hand-note-*` and four `scan-*` documents),
> against 0 when both sides are `corpus-convert.py` output.
>
>
> Stage A: the only legal row is [page-count], and I took the six single-sheet Google refusals.
>
> Nothing moved because the construct that fixes two of them cannot be aimed at them from inside the
> writer. Four arms were built and measured on Drive this run, control first in the same session:
>
> 1. Undoing foldTopGapIntoMargin (w:top=0, the gap restored as the first paragraph's w:before).
> Hypothesis: Google suppresses space-before at the top of a page, so the fold trades a free gap for
> a charged margin. MEASURED 0 of 6 cleared. Google charges it either way. That also closes the
> "build the smaller top margin" arm the previous finding's §5 asked for: the smaller margin only
> works because it is less room, and less room moves ink.
>
> 2. The judged-overrun shave: pay (writtenTw + googleExtraTwSeen) - pageBudgetTw out of the last
> top-level footer-scale w:before that can hold the whole of it. MEASURED price-list-right-aligned-
> amounts 2 -> 1 and 300_prescription_rx 2 -> 1. The construct is real; it is the relay's construct
> reached from the engine instead of by hand.
>
> 3. It could not be scoped. On 244 bodies the same gate changed 47 documents and only 3 of them were
> refusals, moving ink by up to 9409 tw on 44 clean ones. The reason is a fact about the instrument:
> the AUTOPAGE line's "google = exact + extra" identity holds on the nine refusals and fails
> everywhere else - 305_vaccination_certificate reports 17474 against a 16836 sheet and renders ONE
> page, 361_product_catalogue_grid 21650 and one page, 62_two_col_newsletter_pull_quote 23196 and one
> page. googleExtraTwSeen over-counts by up to 6360 tw, so any gate written on the judged height
> crossing the sheet fires on pages that are not broken. Three narrowings were measured and each
> failed: a near-full-slack guard took 47 to 42, a one-line-excess floor removed two documents but
> not 62, and a column exclusion (hasColumnBands) removes 62 AND price-list, which is the only
> document the arm clears.
>
> 4. The pixel-safe form through shaveLastBodyGap shrank the blast radius to 7 of 244, cleared price-
> list 2 -> 1 and held every other page count - and regress.py still refused it, because
> 62_two_col_newsletter_pull_quote went 0 -> 1 failing checks (its gap is a column gap) and
> 11_stamp_with_signature_image went 5 -> 6 until the flowTw/writtenTw bookkeeping was removed.
>
> So the answer to "why did nothing move" is: the engine can now produce the bytes that clear two
> refusals, and it cannot tell which pages need them. The three documents in (3) are the calibration set
> for the number that would let it.
>
> Accounts share 23% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **11.0 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 08:03 → running · 39 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 42 |
| Longest silence | **12.5 min** — from 08:27:12, after `corpus-slice: 1 of 1 converted` |
| Silences over 2 min | 4 |
| Time with no tool call | **32 min of 37 = 87%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **7 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **23 min** | `##############` |
| other - not attributed to a tool | **4 min** | `###` |

The unattributed row is 1 distinct beat(s) that matched no phase. They said:

- `diagnosed 041122: engine pitch 240tw vs source 10.8pt; measuring arm`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 211 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 9, LibreOffice refused 0 - read live off gverify.py --report on engine 7cef7b3b4a2da27c, 244 of 244 measured. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
## This slot, in the owner's terms

**Stage A.** Google refused **9** of 244, LibreOffice refused **0** of 244 — `[page-count]` was the
only row taken. Clean side by side: **Google 13 of 244 pass every check offered; LibreOffice 68 of 243 pairs.**
(Both copied from `gverify.py --report` / `--matrix`.) Pending 211.

### The patch that landed: the gate was excusing 235 documents on a list from a different change

`regress.py --check` returned **PASS** on a build that changed **all 244** documents, saying
`docx bytes : 234 of 243 .docx unchanged in this build`. Hashing every `.docx` against HEAD:
**244 of 244 differ.** The cause is `benchmarks/DOCX-CHANGED.json` — committed by `88337c44c`
(15 Dec, the in-cell wrap arm). Its stamp guard compares the file's `engine 7cef7b3b4a2da27c` with
`engine_fingerprint("docx")`, which hashes the `.java` only, so a build that changes a **build flag**
passes the guard and a list describing a different change excuses 235 documents from the table
clauses. Fixed and pushed as `17a59bc17`: the list is trusted only when the working tree **modifies**
it; anything else returns `None` and every table clause runs, as before the rule existed. The gate now
prints `docx bytes : no usable changed-list (DOCX-CHANGED.json is committed and unmodified...)`.

Any PASS in the last day carrying `docx bytes : ... unchanged in this build` was reached with 235
documents excluded on that stale list, and is not evidence. This run does not rewrite those; it stops
the next one.

### Attempts, with the numbers

| arm | measured | result |
|---|---|---|
| `-Dp2w.pitchinline=1`, 6 single-page refusals | Google pages (Drive) | **2 cleared**: `price-list-right-aligned-amounts` 2→1, `script-devanagari-heavy-08` 2→1; `300`, `330`, `eq-matrix-05`, `itr` stay 2. LO page count 1→1 on all six |
| `-Dp2w.pitchinline=1`, 3 multi-page refusals | LO page count | `041122` 9→10, `Fillable_filled` 9→10 — would add two LO refusals |
| `-Dp2w.keepauto=0` on `041122` | Google pages | **12 → 19. Refuted** |
| engine budget model, `041122` | `-Dp2w.debugBudget=1` | page 3 written 6363 of 16836 while pages 1,2,4,5,6 carry 3871–7189 twips of Google excess; source page 5 has 125 lines on 78 baselines and the writer emits 91 paragraphs at `w:line="240" exact` = 1092 pt on an 842 pt sheet |

`pitchinline` is **not landed**: it clears a refusal and leaves the LO page count alone, but its
LibreOffice *pixel* cost is unmeasured (`score-slice.py`, ~43 min, not run this slot) and the ledger's
standing number against it is 101 of 243 documents lost.

### Rows

Attempts recorded with `skip.py --attempt` on `page-count:price-list-right-aligned-amounts` (10/5) and
`page-count:script-devanagari-heavy-08` (8/5). Both were **SKIPPED while 9 refusals stood**, which
contradicts HARD RULE 0, so both were reset to open before recording. **0 rows closed** — no refusal
count moved in a committed build. 1 patch in hand, landed.

### Remains

Google 9 refused, LibreOffice 0, 13 clean of 244. Next run's cheapest specified question: build with
`P2W_PROPS="-Dp2w.pitchinline=1"` (1.5 min), run `score-slice.py` to completion (~43 min), then
`regress.py --check --only docx`. If the pixel leg holds, that flag clears 2 of 9 refusals for free.
If not, the scoping left is per page: fold only where `written + extra + pinned` crosses
`pageBudgetTw`.

Run took about 1 h 15 m (08:03 → ~09:20 IST). The 38 min window above is the known run-window reset
(`FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`): the merge took origin's
`ROUND.json`, whose `fixer_started` is a later claim than this run's.
