# P2W Fixer — 25 Dec 2026 · slot 19:02 → running IST

**STAGE B — the frozen snapshot.** Google refused **0 of 244**, LibreOffice refused **0 of 244**, so
Stage A is closed. `snapshot.py`: 68 frozen, **14 still open**, 137 deferred — `classpick.py` answers
`PENDING FIRST: 14 frozen row(s) still open`. Stage C is not open.

**Google 28 of 244 pass every check offered · LibreOffice 75 of 244** (gverify.py --report, engine
108b18688a15b3fc). No document became clean this run; no document got worse.

## This run

| | |
|:--|:--|
| Row worked | `defect-group-big:header-footer` — two attempts, **6/10** (reverted) and **7/10 LANDED** |
| Patches in hand | 1 landed: the FOOTERGAP shave cap gated on the pinned-ratio predicate |
| Rows closed | **0** (snapshot open 14 → 14) |
| Attempts | **2** (one reverted, one kept) |
| Sub-agents | **2** deployed, both landed a finding in `tools/p2w-bench/FINDINGS/` |

### Attempt 7/10 — LANDED: the FOOTERGAP shave cap gated on the block's own pinned-ratio predicate

Attempt 4's cap (all pages) cleared `44_header_footer` on `balance-sheet-and-profit-loss` 45/47 →
46/47 but refused `360_restaurant_menu` (1 → 2 pages). Attempt 5's gate (cap ≥ pinned) removed both.
Attempt 6 (this run) scoped the cap to `pageNo > 1`: 0 gained, 0 lost — it refuted attempt 5's claim
that the gain is on page 2: the gain needs the **page-1** cap too.

The discriminator is the block's own band gate (`DocxWriter.java:2835`):
`cellGrowPinnedTw * 4 < cellGrowTw` — pinned/grow is 0.112 (balance-sheet p1), 0.107 (p2) against
0.858 (`360_restaurant_menu`), 0.823 (`326_itr_computation`), 0.693 (`381_incident_report_timeline`).

Change: `Ctx.pageTopGapTw` = the emitted `fit[0]` of the page's first paragraph at both fit sites
(`flowRow`, `flowFromBox`), reset at `breakPage` and the per-page reset; in the FOOTERGAP block
`shaveBudgetTw = max(0, min(cellGrowTw, min(overrunTw, footBottomTw − round(0.90·pageBudgetTw) − (pageNo>1 ? pageTopGapTw : 0))))`
applied only when `ctx.footBottomPt > 0 && ctx.cellGrowPinnedTw * 4 < cellGrowTw`. Built (8 s,
engine 108b18688a15b3fc), corpus converted 244/244 (1.8 min), 8 of 244 docxml moved.

Measured in Google (release `p2w-hfcap6-25dec`, `gcheck.py --suffix hfcap6a`, 8 of 8 scored):
**`balance-sheet-and-profit-loss` 45/47 → 46/47 (`44_header_footer` cleared), 0 lost, 0 refused**;
the other 7 moved identical. LibreOffice: 8 of 8 identical; the whole LO leg re-measured on the
tree engine (`gverify.py --lo-stale`, 236 → 0 stale), 0 documents changed verdict.
`regress.py --check` PASS after `--stamp`; `google_safe` PASS (no `w:before-any` rise).

### Attempt 6/10 — reverted: the cap scoped to continuation pages only

`ctx.pageNo > 1` cap: built, converted, 10 of 244 moved; Google 9 of 10 scored — **0 gained, 0
lost, 0 refused**; `balance-sheet-and-profit-loss` stayed 45/47; `360_restaurant_menu` byte-identical
to HEAD. Reverted.

### Sub-agents (2, both named questions)

1. **headA-01** — is there a Ctx field in the FOOTERGAP block separating balance-sheet from 360?
   → YES: `ctx.pageNo > 1` and `cellGrowPinnedTw·4 < cellGrowTw`. The first was attempt 6 (no gain);
   the second is attempt 7 and it landed. `25DEC-headA-01-HEADER-FOOTER-CAP-DISCRIMINATOR-…-agent.md`.
2. **gateB-01** — is there a recorded property separating the 8 autoflow gainers from the 5 losers?
   → NO: every candidate collides; the per-document rewritten-paragraph count exists for 3 documents.
   `25DEC-gateB-01-AUTOFLOW-GAIN-LOSS-SEPARATOR-NONE-IN-THE-RECORD-…-agent.md`.

### What remains

14 frozen rows still open. `defect-group-big:header-footer` is at 7/10 attempts (4 left).
Stage D: `selfcheck.py` — 219 tools, 0 broken.

---

# P2W Fixer - Run Report

**25 Dec 2026 · slot 19:02 → running IST · 2h 03m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **0** of 244 |
| Engine the count describes | 108b18688a15b3fc |
| Age of that measurement | 12 min |
| STALE | 28 row(s) carry a different engine |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **43** documents - one class fix finishes each outright |
| 2 checks from clean | 40 documents |
| 3 or more | 118 documents |

## Progress

| Check-instances passing | **9818** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **821** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 0 were scored on the check code in the tree (sha1:a0450d9e7); the other -28 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       28 clean of 226 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       0 clean of 8 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | oldest Google verdict 2026-12-23T01:03:22 (63 h ago); gate watermark: 14 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.70%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:21 | **kept** | None/None | ATTEMPT 6/6 (25 Dec, fixer slot 19:0x IST) - LANDED. The y-band table emission (attempt 5) with the row weld SCOPED TO THE PAGE THAT CARRIES A TABLE. TxtWriter.pageOrderByColumn: the 'Table -> return natural' guard replaced by a table list (NaN rowTopPt / out-of-order tables / a paragraph with no pa |
| 19:36 | **reverted** | None/None | ATTEMPT 2/10 (25 Dec, fixer slot 19:0x IST) - THE GAP-CAP-ALONE ARM, DOSE-RESPONSE MEASURED IN GOOGLE AT TWO DOSES, REFUTED ON REFUSALS. Instrument re-derived onto HEAD (DocxWriter.gapCapTw reads -Dp2w.gapcap, no-op by default), built, arm builds via variant-convert with P2W_PROPS. Dose 20000: 10 of |
| 20:40 | **reverted** | None/None | ATTEMPT 6/10 (25 Dec, this run) - THE SHAVE CAP SCOPED TO CONTINUATION PAGES ONLY (ctx.pageNo > 1): 0 GAINED, 0 LOST. Change: Ctx.pageTopGapTw = fit[0] of the page's first paragraph at both fit sites (flowRow, flowFromBox) guarded on ctx.newPage, reset at breakPage and the per-page reset; in the FOO |
| 21:02 | **kept** | None/None | ATTEMPT 7/10 (25 Dec, this run) - THE SHAVE CAP GATED ON THE BLOCK'S OWN PINNED-RATIO PREDICATE (cellGrowPinnedTw*4 < cellGrowTw), WITH ATTEMPT 4's topGap RULE (pageTopGapTw subtracted on pageNo>1 only): LANDED. Ctx.pageTopGapTw = fit[0] of the page's first paragraph at both fit sites (flowRow, flow |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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
> **This attempt: Stage B, slot 17:02-17:40 IST. 0 documents became clean; 0 frozen rows closed.**
> Google refused 0 and LibreOffice refused 0 of 244, so Stage A is closed and the gate is the frozen
> snapshot - 68 frozen, **15 still open**, 136 deferred. `classpick.py` still answers
> `PENDING FIRST: 15 frozen row(s) still open`.
>
> 1. **`defect-group:txt-structure` attempt 5 of 6 - the table kept in its own position by y-band.
> Refuted and reverted.** `TxtWriter.pageOrderByColumn()`: the `Table -> return natural` guard
> replaced by a tables list and the emission rebuilt as y-bands. Built 8 s, corpus converted
> 244/244, 12 of 244 `.txt` moved. `txt-structure.py --corpus` **26 -> 25**:
> `report-2col-table-spanning-both-columns` `t16_columns` FAIL -> PASS. The .txt gate (gate_metrics
> + gate_compare, 244 documents): **GATE FAILED, 2 regressed** - report-2col rows 25/35 -> 21/35
> (4 rows torn) and newsletter-3col-header-footer rows 25/57 -> 21/57. Arm B added a same-baseline
> straddle exemption: report-2col's rows preserved at 25/35, but the gate fails on **9 documents at
> t08_line_order**. Why: `-Dp2w.sdbg` shows EVERY straddling paragraph in those 11 documents is
> L=1 R=1 lines=2 - shape cannot separate a torn row from a running head. Reverted, corpus
> reconverted at HEAD (0 of 244 `.txt` differ), `regress.py --check` PASS.
> 2. **Stage D - `txt_gate.py` blamed the writer for a stale ratchet.** It printed "the txt ratchet
> refused: a document got worse" for every nonzero `txt_rank.py` exit. Exit 3 is STALE MARKS.
> Fixed: it now names the exit code, prints the reason and says nothing was proved.
> 3. **Stage D - the .txt ratchet was inert and is live again.** `verify_txt.py` moved twice on 25 Dec
> (af4f8f525, faf105d08) after `RATCHET-TXT.json` was stamped f0a8ee791c9a, so `txt_rank.py` exited 3
> and compared nothing for two days. Re-scored the corpus with the live instrument 18d2c574309a
> (244 scored, 240 clean, 4 failing - the same 4) and re-stamped the marks with a reason; the old
> marks are archived as `RATCHET-TXT-20261225T120337.json`. After: `txt_rank.py --limit 2` prints
> "ratchet: no document got worse".
>
> Another fixer attempt in the same slot landed `defect-group-big:margin` attempt 3/10 (sz>=8
> border-inset, Google +2 checks / -0, LibreOffice +2 / -0, LibreOffice clean 74 -> 75) - that is its
> report, not this attempt's.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-25 19:18** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `headA-01` | is there a Ctx field in the FOOTERGAP block that sep | 20:42 | 20:42 | not recorded |
| `gateB-01` | is there a document-level property separating the 8  | 20:42 | 20:42 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 19:02 → running · 2h 03m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 76 |
| Longest silence | **44.3 min** — from 19:37:43, after `pending.py: reading the pending gate` |
| Silences over 2 min | 7 |
| Time with no tool call | **108 min of 120 = 90%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **15 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 44m** | `###################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 149. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 149 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
