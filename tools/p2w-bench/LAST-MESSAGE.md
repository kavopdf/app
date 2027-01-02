# P2W Fixer - 02 Jan 2027 - STAGE C

**Stage C. Refused (page count): Google 0 of 244, LibreOffice 0 of 244. Snapshot CLEAR.**
**Google clean 49 of 244 · LibreOffice clean 81 of 244 · .txt 243 of 244.**
**Patches in hand: none landed this run. 1 attempt (140) on `18_displacement` — REFUTED, reverted.
Rows closed: 0. Sub-agents: 2, both negative (row-pitch census; is the 10-twip rung the page offset).**
**Run: claimed 16:00 IST, 33 min at the report.**

**02 Jan 2027 · slot 16:00 → running IST · 33 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **49** |
| **Clean - every check offered, derived by truthnow.py** | **49** of 244 |
| Engine the count describes | 2b499e4bd64c16df |
| Age of that measurement | 64 min |
| Clean across **all** engines | **49** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **81** on the engine in the tree, **81** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **43** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9926** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **713** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **49** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **49** of those 49 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (143 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.38%** — mean 6.71 → 14.26 |
| Regressions | **147** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **49** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 16:12 | **reverted** | None/None | attempt 140 (2 Jan): THE TURNED / STAMP TEXT-BOX HOIST. Google's importer drops the text of a wps:txbx; the hoist that answers it is scoped rotDeg==0 && vert==null (DocxWriter.java:10049) and the stamp path sets ctx.inHoist=true around its anchor write (DocxWriter.java:9792). Added hoistRotOn() (-Dp |

## Why nothing moved, in this run's own words

> Stage C, class `18_displacement` (Google 49 of 244 clean, LibreOffice 81 of 244, refused 0/0 on both,
> snapshot CLEAR, .txt 243 of 244). One attempt this run, attempt 140, and it was REFUTED; nothing landed.
>
> **The attempt.** Google's importer drops the text of a `wps:txbx` anchored text box. The hoist that
> answers it (`hoistTxbx`) is scoped `rotDeg == 0f && vert == null` (`DocxWriter.java:10049`) and the stamp
> path sets `ctx.inHoist = true` around its own anchor write (`DocxWriter.java:9792`), so every box whose
> text is drawn at an angle keeps its text in a box Google cannot read. Measured from the tree's
> `word/document.xml` first: 25 of 244 documents carry at least one ROTATED `wps:wsp` with non-empty text
> (60_page_border 45 chars, 05_round_company_seal 60, 305 44, 318 28, 352 25, 371 25, 312 24, 401 116,
> 09 17, 11 44, 43 32, 15 20, ...) and all 25 fail `04_chars_missing`. Five of them (09, 43, 11, 60, 05)
> fail nothing else a dropped box could explain.
>
> Change: `hoistRotOn()` (`-Dp2w.hoistRot=1`, default off) added, and both gates made conditional on it.
> Built (7 s), converted the five cheapest with the flag on.
>
> **What it measured.** 09, 43 and 11 came out BYTE-IDENTICAL to HEAD — `-Dp2w.hoistDbg=1` shows the hoist
> does fire (`HOIST x=228.96 y=483.84 sz=17.0 [FY 2024-25AUDITED]` on 09) and then the page-fit rule
> rewrites the page with `ctx.hoistOff`: `-Dp2w.debugFlow=1` on 09 reads `writtenTw=16232 googleExtra=4098`
> against a `16836` budget, 20330 > 16836, so one hoisted 17 pt line is refused. 60 and 05 move (60 grew
> 94268 → 104204 bytes) and keep all 47 / 63 `w:txbxContent`.
>
> **Why it failed — two deliberate walls, not a bug.** (1) the stamp guard, added 28 Dec because without
> `ctx.inHoist = true` the 07 Dec port made five stamp documents worse; (2) the page-fit rule, added
> 28 Dec because the hoist without it put five page-count-clean documents onto a second sheet in Google.
> No Google render was taken: the arm changes nothing on the three documents it was aimed at, and a render
> of bytes identical to HEAD measures HEAD. Reverted; 244/244 at engine `2b499e4bd64c16df`, `regress.py
> --check` PASS.
>
> **Two sub-agents, both negative.** `18_drowpitch-01` censused the declared table row pitch against the
> source pitch over the 43 solo-18 documents (562 measurable row-gaps, 70 tables): 283 right, **126 short
> by exactly 0.50 pt (10 twips) in 20 of the 43**, 85 other short, 68 long; the shortfall is exactly 10
> twips at source pitches 18.40, 15.00 and 18.00. The engine's own encoding is a staircase —
> `trHeight` alternates P−8 / P+12 with the cell's `w:before` at +8 / −12 — and on 18.40 pt it writes
> either 360/380 (declared 368) or 350/370 (declared 358). No independent docx predicate separates them
> (border, hRule, cell count, font size, row index all sit at the 0.4–0.5 base rate); the only thing that
> names the short rows is `w:trHeight` itself, i.e. the wrong quantity. LibreOffice fails 18_displacement
> on 32 of the 43, 26 of them on nothing else — the LO side of the same fault.
> `18_drungcause-01` then asked whether the engine's 10-twip rung explains the page-wide offset C that
> fails the class: it does not — C is 1.7–27.1 pt (median 13.0) and the rung accounts for 0 of it on the
> 21 documents whose built .docx it could match by hash. Its own signature test was too narrow (it looked
> for two trHeights 10 twips apart in one table; the staircase alternates 350/370) and the current build
> does carry 77×350 and 38×370 in 19 of the 43, so its "zero runged rows" is the weaker half of the pair.
> Note for the next run: sub-agent A read `tools/engine-verify/--help/*.docx`, of which only 21 of the 43
> match the tree's build by `docxml` sha256 — the census wants re-running on `/scratch/work/p2w/out`.
>
> **Where the class stands.** The 43 solo-18 documents each carry a constant page-wide offset of 4–33 pt
> whose boundary is one table row; every lever on that shape has now been refuted (row height, staircase
> rung, spacer exact line, face box, cell box, the turned text-box hoist). The one lever with a measured
> LibreOffice effect — the 0.50 pt declared-pitch shortfall — is a Google-bucket trade already refused by
> attempt 123 for script-tamil-01's `25_invisible_text`.

### The run before this one said

>
>
> **The attempt was real and it moved 30 documents — in the right direction in LibreOffice and the
> wrong direction on one document in Google.**
>
> Attempt 123 (this run's 139), class `18_displacement`. Two lines in `DocxWriter.java`
> (`rungRepairs()` at :132 and its call site at :11516). The engine lowers a pitch-bound row's
> `w:trHeight` by a 10-twip rung so that Google's 15-twip staircase lands the row on the page's
> pitch, and it asked `rungRepairs()` — the only test of whether the rung actually lands on the
> pitch — **only on a uniform grid**. On a mixed-height table the rung was taken unconditionally.
> The change asks `rungRepairs()` of every table and requires the runged bucket to be the nearer of
> the two to the pitch.
>
> Sub-agent `LO18-01` is why that is worth doing: LibreOffice honours the declaration, and the
> declared row pitch `trHeight/20 + (before[k+1]-before[k])/20` is **17.90 pt against a source 18.40**
> on electricity-bill table 1, marksheet-university-consolidated table 1 and salary-slip-corporate
> table 1 — 0.50 pt per row, accumulating (electricity-bill dy −1.71 → −3.71 over four rows).
>
> Measured, all 30 moved documents scored in Google and all 38 stale LibreOffice records re-measured:
>
> * LibreOffice: two documents improved and none got worse — insurance-policy-schedule 46/47 →
> **47/47** (18_displacement cleared) and gst-invoice-with-qr-code 43/47 → 44/47 (23_line_pitch
> cleared).
> * Google: **0 improved, 1 worse** — script-tamil-01 40/47 → 39/47, gained `25_invisible_text`.
>
> `regress.py --check` refuses on that one regression and there is no override, so the engine is
> reverted, the corpus reconverted 244/244 at `2b499e4bd64c16df`, the store restored, the gate PASS.
> Attempt recorded `reverted`, moved 30. The blocker is one document's `25_invisible_text`, and no
> predicate tried here separates it.
>
> Also measured, negative: extending attempt 138's row-0 cell `w:before` cut from the FIRST table to
> ANY table admits **exactly the same 4 documents** — no new document, so it was not built.
> And the 8 store records queued for re-measure (the hand-note / scan-form family) were re-measured
> in Google on the tree engine: 8 of 8 still pass every check offered (41/41), so the store is
> 244 of 244 current.
>
>
>
>
> Stage C, class `18_displacement` (Google 48 of 244 clean, LibreOffice 81 of 244, refused 0/0,
> snapshot CLEAR, .txt at 243 of 244). One attempt this run, attempt 137, and it was REFUTED.
>
> Attempt 133 measured the FOOTERGAP shave at 3,280.7 pt across the 44 solo-18 documents and proposed
> gating it. This run built that gate: the scoped rewrite re-lays the page with autoCellBoxes(), so
> the shave of `cellGrowTw` out of the footer's `w:before` looked like a second charge of the same
> growth, and 341_shipping_manifest's live render agreed (autoTw 11,755 tw = the unshaved footer at
> 11,886 tw less the baseline offset). Gated on the rewritten page's own overrun, built, corpus
> converted 244/244, 33 word/document.xml moved, and all 33 measured in Google AND LibreOffice.
>
> 0 documents better, 31 unchanged, 2 newly PAGE-COUNT REFUSED (07_stamp_over_table 1 -> 2 pages,
> 360_restaurant_menu 1 -> 2 pages). Reverted, engine back at 8eaed717a7692fbb.
>
> Two sub-agents answered the question the refutation opened. `18_dautotwundercount-01` rendered the
> tree's own .docx in Google twice per document and named the term: `spacingTw()` charges a table by
> w:trHeight and skips every w:before/w:line inside a w:tbl, so autoTw under-counts the row growth
> Google lays (+716 tw on 07, +2,116 on 360, +398 on 341, +333 on 320, -74 on 390) and 341 also
> spills to 2 pages without the shave (604.88 pt on a 595.28 pt sheet). The shave is therefore NOT a
> double-count: it is paying a real overflow the model does not carry.
> `18_dfshavedose-01` dosed the .docx directly: the dose is 1:1 in Google's flow, 341's minimum shave
> is 190 < D <= 250 tw (about 221 tw) against the 3,450 the engine takes - 6.4% - and 320 and
> mobile-bill need 0. The dose is not docx-computable: the docx sum answers "0 tw needed" on 27 of
> the 29 shaved documents and is refuted by the render on 341.
>
> So the class is still 44 documents, and the family that looked like the largest term left in it
> (3,280.7 pt, 5x the exact-line family) is closed to any change that does not know the render
> measurement. Nothing landed this run.
>
> Accounts share 11% of their significant words - a different account (the cut is 50%).

Accounts share 23% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2027-01-02 14:21** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-02` | is there a docx-visible lever for the declared table | 16:33 | - | - |
| `18_dB-02` | does the engine's 10-twip row rung explain the page- | 16:33 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 16:00 → running · 33 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 31 |
| Longest silence | **19.0 min** — from 16:13:56, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **26 min of 32 = 80%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **26 min** | `#################` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 30 min, last heartbeat`
- `attempt 140: rotated/stamp text-box hoist, measuring`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 104 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. 18_displacement: the LibreOffice leg is now measured and the rung is its carrier. A rung change that keeps script-tamil-01's 25_invisible_text is the open question - do NOT re-take attempt 123 unchanged. Do NOT extend attempt 138 to other tables (measured: same 4 documents). The 43 solo-18 Google documents have a measured compensation ceiling of 2 of 44 (73_marksheet landed, 303_discharge_summary left).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
