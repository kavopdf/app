# Fixer report - 2026-12-06 23:57

```
# P2W Fixer - Run Report

**07 Dec 2026 · slot 23:57 → running IST · 1h 16m**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **70** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 33 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **6551** of 6929 (94.5%) on 160 documents |
| Check-instances still failing | **378** |
| Kept attempts vs documents clean | **3** classes with a kept attempt, **70** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 70 were scored on the full 47-check set; the other 56 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - .txt age: measured 7.7 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       70 clean of 236 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **50** of the **160** re-measured on this engine - **76** of the 236 scored are still on an older engine, and **20** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **2** run(s) for the 76 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (51 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 01:04 | **reverted** | 0/244 | ATTEMPT 2, no corpus pass paid because both named discriminators died on 14 documents. (1) 'deficitTw > rowHeightTw/2' can never fire - the live bound at DocxWriter.java:7414 is deficitTw*4 <= rowHeig |

## Why nothing moved, in this run's own words

> Nothing moved on `share5` because this run took the one class the pending list puts first - `18_displacement`,
> the whole-row charge - and proved with numbers that its patch is a trade, not a fix. The 05 Dec patch
> places the cell's text at the page's own baseline; measured against the page's own `origin[1]` it is
> EXACT on both the documents it fixes (363_warranty_card: 8.00 pt asked, 8.00 drawn) and the documents it
> breaks (marksheet: 11.19 asked, 11.20 drawn). It still renders marksheet 2.70 pt high, and 2.70 pt is
> exactly the deficit it stopped charging. The only reading that satisfies both is that the TABLE does not
> render at `rowTopPagePt` on that document, and the foot-charge was cancelling a table-level vertical
> offset by accident. That is not a cell-scope defect, so no test on `deficitTw`, `rowHeightTw`, `spanTw`,
> `cellBoxTw` or `r` can narrow the patch - and both of the discriminators the 06:56 run named are dead
> before a corpus pass is paid for: `deficitTw > rowHeightTw/2` can never fire because the live bound is a
> quarter, and the fire-point numbers of the 8 fixed and the 6 regressed documents are the same numbers.
>
> So the slot went where the measurement pointed: **two of the three gates this pipeline trusts were
> refusing an unchanged tree.** The `.txt` gate reported 179 of 244 documents regressed before anything was
> changed, and the reason is not the verifier - re-running the same `.txt` through the pre-`7654d017`
> verifier reproduced today's numbers to the document. It is that `txt-gate/baseline.json` was committed on
> 05 Dec and nothing has advanced it since, while `regress.py` ratchets against `git show HEAD`. Every `.txt`
> attempt judged since then was judged against a state the corpus had already left. The mark is now re-cut
> from this engine's own HEAD run (the 05 Dec one preserved as `baseline-2026-12-05.json`), and the gate
> answers PASS on an unchanged tree - which is the only property that makes it able to judge a change.
>
> The second was `GOOGLE-SAFE-MARK.json`: stamped engine `00af61aaa2cdc786`, refusing every commit because
> `w:before-any` had risen (Prakashan 905 -> 1273). `w:drawing` (14034), `wp:anchor` (14034) and
> `w:before-after-pagebreak` (357) reproduced the mark exactly, so the corpus is that engine for every
> construct that reaches Google; only the count google_safe itself calls "not a defect on its own" was
> behind, and re-converting `gst-invoice-horizontal-rules-only` with `ConvertOne` into a fresh directory
> gave 38 again, not the mark's 34. Corrected with the tool's own documented `--mark --reason` path, which
> keeps the replaced numbers under `rebase`.
>
> No engine byte changed this run. That is the honest result: the queue's top item is a measured trade, and
> the instruments that would have judged the next one were lying.

### The run before this one said

> Nothing moved on `share5` because the defect this run fixed is not made of pixels. The eight ticked
> survey answers on `391_survey_questionnaire_grid` are eight characters about 5 px across, on a page
> already scoring 0.11 - the pixel metric cannot see them, and `318_court_summons_form` was already at
> 0.00. The change is still right: the document lost content the user reads, and a Google check that
> counts words (`45_char_accuracy`) is the one that will see it, on the next `:20 gverify` pass.
>
> The one thing that DID move is the gate: a `.docx` engine change landed for the first time in two
> days, because this run established that `share5` is computed locally (`soffice` + PyMuPDF) and that
> the 06 Dec 04:24 belief - "the docx truth is a 43-minute Google render" - was wrong. Eight score
> slices, 243 of 243 scored, then `regress.py --check` PASS.
>
>
> The queue's top item was a `.docx` patch that had already passed the `.txt` gate on 06 Dec and never got its
> docx rescore: `TXT-INDIC-CLUSTER-SPLIT-ATTEMPT2-PASSES-TXT-GATE-06DEC-fixer.patch`. It got one this run —
> applied, compiled, whole corpus re-converted (244) and scored 243/243 on engine `f6f6002b87422bb1`, `rank.py`
> publishing with `verdict 'OK: no regressions against baseline'` — and `regress.py --check` refused it on two
> documents: `script-tamil-01` share@5 4.04 → 5.24 and `script-telugu-03` 3.67 → 3.74.
>
> The cause was isolated instead of assumed. The patch has two parts and the 06 Dec finding suspected the wrong
> one: measured on `script-tamil-01` with `probe.score_share5`, the patch reads 5.24 WITH the `glyphText` space
> guard and 5.28 without it. The guard helps; the join is the whole damage — welding the two Paras into one moves
> the second fragment's glyphs from their own `left` to the first's, and share5 counts exactly that displacement.
>
> So the join was rewritten where it is right and cannot touch a docx byte: `TxtWriter.weldContinuation()`. It was
> measured twice against the `.txt` gate and refused both times — 181 regressions with a ruler guard, 179 with the
> Para's drawn box as the guard (`|p.left - held.right| <= 1.0`). It improves one document (`eq-inline-01` rows
> 9 -> 10) and breaks row integrity on four (`01_stamp_rotated_15deg_upright` 37/38 -> 36/38,
> `041122-Account_Opening_Form` 433/589 -> 431/589, `04_stamp_180deg_upside_down` 23/24 -> 22/24). The premise is
> what fails, not the guard: two Paras on one baseline are overwhelmingly the CELLS of a table row, not two halves
> of one word, and a row's cells are drawn edge to edge so box adjacency cannot separate them.
>
> Nothing was committed to the engine, and the measurement artifacts were put back: the `RANKING.csv` published
> this run describes an engine that is not the tree.
>
>
>
>
>
>
> Accounts share 3% of their significant words - a different account (the cut is 50%).
>
> Accounts share 12% of their significant words - a different account (the cut is 50%).

Accounts share 15% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **7.7 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 23:57 → running · 1h 16m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 1 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 51 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
