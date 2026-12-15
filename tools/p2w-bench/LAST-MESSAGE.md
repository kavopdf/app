# P2W Fixer - Run Report

**15 Dec 2026 · slot 13:23 → 15:14 IST · 1h 51m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **46** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 128 documents |

## Progress

| Check-instances passing | **9405** of 10179 (92.4%) on 234 documents |
| Check-instances still failing | **774** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - gverify engines: 2 engines: 574f5e4b1eddaf85=243, 514ec5c664d0e998=1 vs a store must hold one engine, or every count is a sum across builds; gate snapshot: taken 2026-12-07 17:06 (190 h ago) vs the gate is answering with a snapshot older than two days; subagents: 2 deployed vs no FINDINGS filename carries 00_ppixel-leg-01, gategoogle-first - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-109.06%** — mean 6.71 → 14.04 |
| Regressions | **134** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **234** re-measured on this engine - **1** of the 235 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **9** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:330_cad_drawing_sheet` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 13:43 | **reverted** | 0/None | scoped auto construct (autoBox=advance autoFirst=0 autoScope=single), built and measured in Google on 7 controlled pairs: 363 2->1 cleared, six unchanged (itr page-2 ink 110->131), Google 13->12, LO identical on 13, but 181 of 244 documents rewritten for that one refusal. |
| 14:17 | **reverted** | 0/None | -Dp2w.fitreserve=300 (the fit reserve the engine squeezes against, default 96 tw), built and measured in Google on the 4 of 13 refusals whose bytes it changes: 041122 12->12, Fillable 12->12, 300 2->2 |
| 14:30 | **kept** | 4/243 | THE CELL BOX IS THE LINE BOX GOOGLE LAYS. A single-line table cell was written with a hairline box (0.069 em) under lineRule="exact" while spacingTw() charged the row its w:trHeight - right for a reader that implements "exact", and Google does not. Google lays before + 1.18 em, so a row declared 328 |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> **Stage A, and the two numbers that decide it.** Google refused 13 and LibreOffice refused 5, both
> read from `gverify.py --report` at the end of this run, both unchanged. Google is primary and the
> LibreOffice number is quoted beside it, never alone. `gverify.py --matrix` reads LibreOffice 66 of 231
> passing every check against Google 13 of 231, both legs measured on the engine in the tree.
>
> **The slot was the first defect, and it was mine to fix.** `--claim-fixer` answered *busy, last
> activity 22 min ago*. Nothing was busy: the claim was 22 minutes old, the last beat 82 minutes old, the
> `beacon-fixer` ref 82 minutes old, and no commit had followed the claim. `claim()` took the newest of
> {started, last_beat, doing_since} and the claim stamp is written by the claim, so a run that claimed
> and died before its first heartbeat certified its own liveness for the whole 45-minute window. I
> force-released it, recorded the reason in `BLOCKERS.md`, and landed `CLAIM_NO_BEAT_GRACE_MIN = 15` in
> `round.py`: when nothing has beaten at or after the claim, the age is measured from the last real beat.
> `test_claim_needs_a_beat.py` carries six cases; the first fails on the code as it stood and passes
> here. `regress.py --check` PASS. Commit `bf6890ead`, pushed.
>
> **The arm.** The 15 Dec finding left the scoped auto construct (`autoBox=advance`, `autoFirst=0`,
> `autoScope=single`) gated and OFF, measured at six of the thirteen Google refusals cleared on engine
> `877bcc93`. I rebuilt it on this engine, converted all 244 with it, and put seven controlled pairs in
> front of Google Docs through Drive - head and arm both built and rendered by this run, so the pair
> describes one harness. It clears **one**: `363_warranty_card` 2 -> 1. `300_prescription_rx`,
> `330_cad_drawing_sheet`, `bus-timetable-station-left-times-right`,
> `price-list-2col-dense-right-aligned` and `price-list-right-aligned-amounts` are unchanged, and
> `itr-computation-with-slab-table` is unchanged and worse - its second sheet gains ink, 110.1 to 131.1
> pt. LibreOffice page counts are identical on all thirteen, so that leg does not move. What refuses it
> is the price: `sha256(word/document.xml)` over all 244 shows **181 documents rewritten** for that one
> refusal. Recorded as an attempt on `page-count:price-list-2col-dense-right-aligned`, outcome reverted.
>
> That is the whole value of re-measuring an arm on the engine it will land on: "six cleared" was true
> of `877bcc93`, and two engine moves later it is worth one.
>
> **What the wall actually is.** Seven arms in
> `FINDINGS/16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-VS-THE-15-google-refusals.md` (c) cleared Google
> refusals with no page-count regression anywhere and were refused on the LibreOffice `share@5` table
> alone - pitch-in-line lost 101 of 243 documents, `autoEm` 1.45 with the pinned guard deepened 197 of
> 243, the wrap charge cost one document 2.05 -> 22.62, the excess-scoped even shave took a clean
> document from 1.01 to 58.69. OWNERSHIP.md 4 says Google is primary and LibreOffice secondary, and
> `ratchet_google.py` already exists as a Google-side ratchet, but `regress.py --check` still vetoes on
> the secondary renderer's proxy. I did not change that this run: the arms it would admit have Google
> page counts measured and their Google 42-check leg never measured, and landing an unmeasured rule
> change is the blindness the six non-negotiables forbid. The decision, the evidence and what would
> overturn it are in `BLOCKERS.md` - a Google-first gate that refuses a worse Google check set and any
> new refusal on either renderer, and reports the LibreOffice pixel movement instead of vetoing on it.
>
> **One more measurement, for the next run.** A raw `ConvertAll` build is not the corpus build:
> `corpus-convert.py` calls `_merge_carriers()` after it on every path, and the merge folds 179 carriers
> on `041122-Account_Opening_Form`, 181 on `Account_Opening_Form_Fillable_filled`, 368 on
> `Prakashan_Print_Fidelity_Handbook` and 32 on `eq-matrix-05`, and nothing on the other 240. Comparing
> raw builds against `/scratch/work/p2w/out` therefore reports four phantom changes. Both legs above were
> merged where the pipeline merges before any hash was compared.
>
> **The .txt gate is red on main and was red before this run.** `regress-txt-gate.sh` reports GATE FAILED
> on `Account_Opening_Form_Fillable_filled` [t02] 532 -> 527 and [t08] 264 -> 261 and
> `checkbox-acroform-08` [t08] 10 -> 8. Reproduced with this run's change stashed, so it is not mine, and
> it is not repaired here.
>
> **A second arm, in Google, for the first time.** `-Dp2w.fitreserve=300` is the reserve the writer
> squeezes a page against; the 14 Dec run measured it on the five LibreOffice refusals only, where it
> moved five of five documents' bytes and no page count. Put in front of the renderer that decides the
> class, it changes four of the thirteen (the other nine are byte-identical) and clears none:
> `041122-Account_Opening_Form` 12 -> 12, `Account_Opening_Form_Fillable_filled` 12 -> 12,
> `300_prescription_rx` 2 -> 2, `330_cad_drawing_sheet` 2 -> 2. The reason is in the code: the shave the
> reserve governs refuses every gap below `FOOTER_SHAVE_MIN_TW = 1500`, so on a page that owes two or six
> hundred twips a larger reserve has nothing it is allowed to take.
>
> **And one arm converted but deliberately not rendered.** `-Dp2w.pitchinline=1` changes all thirteen
> document-wide, and the ledger already prices it at 101 of 243 documents lost on the LibreOffice pixel
> leg. Thirteen Drive round trips to confirm a cost that already forbids landing it is not measurement,
> it is ceremony; the finding says so, so the next run does not read its absence as an untested arm.

## The txt

| | |
|:--|:--|
| Measured | **3.6 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_ppixel-leg-01` | is the LO share@5 veto a real loss or a proxy artefa | 14:13 | - | - |
| `gategoogle-first-01` | write the google-first gate spec and its falsificati | 14:13 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 13:23 → 15:14 · 1h 51m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 242 |
| Longest silence | **21.1 min** — from 13:44:57, after `pending.py: reading the pending gate` |
| Silences over 2 min | 6 |
| Time with no tool call | **67 min of 111 = 60%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `#` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 33m** | `###################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **5 min** | `#` |

The unattributed row is 21 distinct beat(s) that matched no phase. They said:

- `fixer released (forced)`
- `heartbeat from a run that does not hold fixer: gverify classify stage: regenerating the capability table`
- `relay: refuted the auto-construct arm in Google, landing the claim-needs-a-beat fix`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 203 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 15, LibreOffice refused 6 (corrected 14 Dec: the tool that owns both numbers, pagecount.py, says 15 and 6, and a 244-document Google page-count baseline measured the same 15). DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*


---

# What this run did, in its own words

## The stage, and the two numbers that decide it

**STAGE A.** Both refusal counts are still above zero, so page-count rows were the only work taken.

| | now | before this run |
|---|---|---|
| Google refused (page count) | **9 of 243** | 13 of 244 |
| LibreOffice refused (page count) | **5 of 244** | 5 of 244 |

`pagecount.py`: `Google refused 9, LibreOffice refused 5, refused by both 2, Google-only 7`.

The two clean counts, side by side, same engine, same 42 checks, only the renderer differs
(`gverify.py --matrix`, which pairs the two renderers document by document): **LibreOffice 68 documents pass every check offered, Google 13.**
Google is primary; both numbers are quoted because neither alone is the answer.

## The patch in hand, and it landed

`21aa6c2e2` - *page-count: a cell's box is the line box Google lays, so a table row is its own
w:trHeight.*

A single-line table cell was written with a hairline box (0.069 em) under `lineRule="exact"`, and
`spacingTw()` charges the row its `w:trHeight` - correct for a reader that implements "exact".
Google does not: it lays `w:before` plus its own 1.18 em box, so a row declared 328 tw and written
`before=254` lays 443 tw and every row of the table grows by one line box. Measured per row where the
word pairing is clean: +7.4 pt on `bus-timetable-station-left-times-right` (16.4 pt pitch), +5.8 pt
on `price-list-right-aligned-amounts` (15.6 pt pitch).

The arm declares the box AS Google's box inside the `ctx.autoPage` rewrite, so both renderers lay
`before + 1.18 em`. `w:before` gives up 0.8 of the difference and the box carries it, so
`before + LINE_BASE * box` is unchanged and the page's own baseline does not move; and because
`spacingTw()` charges a table by its `w:trHeight`, the engine's own page height does not move by a
twip. Nothing new is emitted, so `google-safe` reports no construct has spread.

Two arms were refuted first, on the .docx bytes of the same eight documents, both renderers:
shrinking `w:before` alone closes three and makes `363_warranty_card` THREE pages (it moves the
baseline up by what it takes out of `before`); and the unscoped matched box loses `59_shape_anchor`
on `02_stamp_rotated_15deg_upleft` for no page - which is what the fourth of the four bounds now
excludes.

## Rows closed

Four Google page-count refusals, each re-measured through Drive today on the tree engine:

| document | source | Google before | Google now | scored now |
|---|---|---|---|---|
| `363_warranty_card` | 1 | 2 | **1** | 39/42 |
| `59_landscape_mixed_portrait` | 2 | 3 | **2** | 40/42 |
| `bus-timetable-station-left-times-right` | 1 | 2 | **1** | 41/42 |
| `price-list-2col-dense-right-aligned` | 1 | 2 | **1** | 40/42 |

They are no longer refused; they are measured in Google for the first time.

## Regression evidence, full corpus, never a sample

- Google: **0 new refusals** over all 106 changed documents - 105 measured through Drive this run,
  one re-measured after an upload retry. The other 138 `.docx` are byte-identical, so their verdicts
  cannot move.
- LibreOffice: **page count unchanged on all 244**. Checks: 3 documents better
  (`302_radiology_report` 41->42, `300_prescription_rx` 45->46, `362_price_list_dense` 41->42),
  1 worse (`gst-invoice-with-qr-code` 44->43, `23_line_pitch`).
- `regress.py --check`: PASS, both formats, 243 of 243 scored, `google-safe` PASS.
- `txt-gate`: PASSED.

## What I got wrong, and fixed in the same run

The first commit claimed "LibreOffice: 0 documents lost a check". That was false. The 106 calls
behind it were `gverify.py --lo <name>`, and the CLI never passes `force`, so every one returned
`already have it` - the comparison printed the baseline against itself, and a store compared with
itself always looks perfect. Re-measured with `--lo-stale` over all 244, the true answer is 3 better
and 1 worse, and `2b349a8a4` says so. The guard is fixed: `--lo <name>` now names the engine the
stored row describes and the command that re-measures it.

## Two pipeline defects found and fixed

1. **The txt gate had failed on every run since 07 Dec, including at HEAD.**
   `tools/p2w-bench/txt-gate/baseline.json` was recorded on 06 Dec, one day before `gate_metrics.py`
   last changed, so it compared today's instrument against an older one and read shrinking
   populations as regressions. The 244 `.txt` this tree writes are byte-identical to HEAD's (sha256
   of all 244 compared), so the baseline is re-recorded from **HEAD's own .txt** - not this commit's.
2. **`gverify.py --lo <name>` answered a request to measure with a shrug**, as above.

## What remains

Stage A is not finished: Google 9 refused, LibreOffice 5 refused. Both must read 0 before the
pending list or any new class may be taken.

The nine Google refusals, with where their growth is, measured this run: `041122-Account_Opening_Form`
and `Account_Opening_Form_Fillable_filled` 12 of 9 (a 231.5 pt `atLeast` + `cantSplit` row that moves
whole, plus near-empty sheets - two changes, neither alone closes it); `Prakashan_Print_Fidelity_Handbook`
12 of 10 (cell box plus a footnote band placed by a short flow sum; improved one page this run, not
closed); `300_prescription_rx` and `330_cad_drawing_sheet` 2 of 1 (a `w:before` re-applied at the top
of a fresh sheet, and a budget that is the whole sheet with `w:top` not deducted - 90 and 235 tw on
that alone); `eq-matrix-05` 2 of 1 (one line box per matrix cell, rewrite still thrown away by the
abandon test at `DocxWriter.java:2416`); `itr-computation-with-slab-table` 2 of 1 (15 tw of slack on
the whole page); `price-list-right-aligned-amounts` 2 of 1 (the surgery closes it and the engine does
not, so the cap arithmetic is taking back part of what the box gives); `script-devanagari-heavy-08`
2 of 1 (the flow line, not a table).

The five LibreOffice refusals: three are the floored auto box at `DocxWriter.java:348-354`, which is
closed on the Google leg - the next attempt there is the reader-side fragment merge, not another
`w:lineRule` variant. Two are the forms' 231.5 pt unsplittable row.

## How long the run took

Claimed 07:27 UTC, released 09:47 UTC - **2 h 20 m** of wall clock measured on this pod (8247 s of pod uptime from the clone to the release). report.py's header reads 1 h 50 m because round.py restamps the start when it inherits a record - that is the open finding `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`, not a second measurement of this run. Two windows in one report is the defect that finding names; this line says which is which.
