# P2W Fixer - Run Report

**25 Dec 2026 · slot 18:02 → running IST · 32 min**



## Stage, and what this run did

**STAGE B — the frozen snapshot.** Google refused **0** and LibreOffice refused **0** of 244 on the
page count, so Stage A is closed; `snapshot.py` reads **15 of 68 frozen rows still open** and
`classpick.py` answers `PENDING FIRST`. This run took one of them by name:
`defect-group-big:header-footer`, two attempts (4 and 5 of 10).

**Patches in hand: 2. Landed: 0.** Both were built, converted and measured in Google on every
document they moved, and both were reverted:

* **Attempt 4 — the FOOTERGAP shave cap** (attempt 3's change, rebuilt and measured on all **31**
  documents it moved; attempt 3 had measured 3). It clears `44_header_footer` on
  `balance-sheet-and-profit-loss` (45/47 -> 46/47) and turns `360_restaurant_menu` into a Google
  **page-count refusal** (2 pages, want 1). Google refused went 0 -> 1, so it does not land.
* **Attempt 5 — the pinned-residue gate** on the same cap (cap dropped when the residue is
  `ctx.cellGrowPinnedTw`). It removes the refusal and the gain alike: **14** documents moved, all
  **14** Google verdicts identical to HEAD, `balance-sheet-and-profit-loss` still 45/47.

Both findings are committed (`FINDINGS/defect-group-big:header-footer-25DEC-ATTEMPT-4-...` and
`...-ATTEMPT-5-...`), the engine is back at `1d44b3a95c7de533`, the corpus reconverted 244 of 244,
`regress.py --check` PASS.

**Stage D:** `selfcheck.py` ran early — 219 tools, 0 broken, nothing to fix.

## What this run leaves

The header-footer row has 4 attempts of its 10 still open, and the cap is now refuted in both its
forms: the gain sits on `balance-sheet-and-profit-loss` page 2 (pinned 377, cap 137) and the cost on
`360_restaurant_menu` page 1 (pinned 2005, cap 568). A sixth attempt must be a different arm.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **0** of 244 |
| Engine the count describes | 1d44b3a95c7de533 |
| Age of that measurement | 122 min |
| STALE | 28 row(s) carry a different engine |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **42** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 117 documents |

## Progress

| Check-instances passing | **9817** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **822** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 0 were scored on the check code in the tree (sha1:a0450d9e7); the other -28 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries defeA-10, headB-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       28 clean of 226 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       0 clean of 9 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | oldest Google verdict 2026-12-23T01:03:22 (60 h ago); gate watermark: 15 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 18:21 | **reverted** | None/None | ATTEMPT 4/10 (25 Dec, fixer slot 18:0x IST) - THE FOOTERGAP SHAVE CAP (attempt 3's change) REBUILT AND MEASURED ON ALL 31 MOVED DOCUMENTS IN GOOGLE: IT CLEARS 44_header_footer ON balance-sheet-and-profit-loss (45/47 -> 46/47) AND TURNS 360_restaurant_menu INTO A GOOGLE PAGE-COUNT REFUSAL (1 -> 2 pag |
| 18:34 | **reverted** | None/None | ATTEMPT 5/10 (25 Dec, fixer slot 18:0x IST) - THE PINNED-RESIDUE GATE: cap the FOOTERGAP shave only where the residue the cap leaves is growth the renderer will not apply (shaveCapTw < ctx.cellGrowPinnedTw -> drop the cap). Built on attempt 4's finding (31 docs measured: cap clears 44_header_footer  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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
| Measured | **2026-12-25 18:20** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-10` | does google_safe --check refuse the w:before-any ris | 18:34 | - | - |
| `headB-01` | is there a Ctx field in the FOOTERGAP block that sep | 18:34 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 18:02 → running · 32 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 26 |
| Longest silence | **14.5 min** — from 18:07:16, after `Stage B: reading frozen rows, starting attempt 4 on defect-group-big:h` |
| Silences over 2 min | 2 |
| Time with no tool call | **25 min of 32 = 80%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `#####` |
| fix - diagnose and change the engine | **6 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **19 min** | `#############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 154. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 154 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*