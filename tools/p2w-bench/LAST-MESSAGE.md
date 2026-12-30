# P2W Fixer - Run Report

**31 Dec 2026 · slot 01:03 -> running IST · 34 min**

> **Stage C, refusals 0 on both renderers, gate snapshot CLEAR.** Google clean **41 of 244**, LibreOffice **76 of 244**, .txt **243 of 244**. One patch landed: the .txt ratchet was inert and the gate exited 0 on it. One attempt (84) on `18_displacement`, not landed.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **41** |
| **Clean - every check offered, derived by truthnow.py** | **41** of 244 |
| Engine the count describes | 49ac8ef1d5b9c21b |
| Age of that measurement | 190 min |
| Clean across **all** engines | **41** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **76** on the engine in the tree, **76** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **50** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9917** of 10639 (93.2%) on 244 documents |
| Check-instances still failing | **722** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **41** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **41** of those 41 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries 18_dA-06 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (80 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-119.03%** — mean 6.71 → 14.71 |
| Regressions | **149** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **41** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 01:26 | **reverted** | None/None | attempt 84 (31 Dec, this run): THE BOLD RUN IN A TABLE CELL AND THE SPACER BOX, measured on 342_packing_list with ten live Google renders (release p2w-att84-342-31dec, gone.py --no-collect --allow-foreign) plus one local LibreOffice render. (1) A table row whose cell runs are BOLD is content-driven  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> **Stage C, and the only class that blocks it is `18_displacement`.** 194 of 244 documents fail it and
> 50 fail nothing else. Both refusal counts are 0 and the gate snapshot is CLEAR, so the stage is open;
> what is missing is a construct that clears the check.
>
> **What this run measured, and why it did not land.** Google sizes a styled paragraph's line box from
> the paragraph style's `w:sz`, not from the run's. On `342_packing_list` that is a real, repeatable
> 3.3 pt over-charge: the HEAD control render reads median dy 14.82 pt, and setting the `Heading1`
> style's `w:sz` from 32 to 26 (the run's own size) reads 11.61 pt. Deleting every `w:pStyle` reads
> 10.86, deleting only the first paragraph's reads 11.11, and neither the paragraph mark's own
> `w:pPr/w:rPr` size (15.28) nor the document defaults (15.32) move it at all - so the size Google reads
> is the one on the style. `stylesXml()` declares `Heading1` 32, `Heading2` 28, `Heading3` 24 while the
> runs the engine writes under them are the page's own sizes.
>
> It is 3.3 pt on a 14.8 pt displacement, so no document becomes clean, and a corpus-wide version is
> mixed-sign: a sub-agent's census over the 244 built `.docx` found 148 documents carrying the
> construct, 103 whose `med_dy` would move toward zero and 42 whose `med_dy` would move away, with no
> docx-visible predicate separating them (best single feature 82 %). That is the same failure mode as
> attempts 67 and 80, and `regress.py` gates on LibreOffice, which this edit also changes.
>
> **The second sub-agent killed the class's working assumption.** A 131-feature discriminant search
> over the 244 `.docx` (50 solo-18 vs 41 clean) tops out at 86/91 = 0.945 accuracy, and the top twelve
> features are all one variable - "this document contains a data table". Three tests kill the table
> mechanism: in the 34 documents carrying displaced runs both inside and outside cells, the cell median
> |dy| is 13.93 pt and the body median 16.66 pt, the same sign in 34 of 34; the spread of `abs_pt`
> within a document is 3.0 pt, so it is a page-wide offset rather than an accumulation down the rows;
> and nothing in the row structure predicts magnitude (`n_tr` partial r +0.244). The one
> mechanism-shaped candidate it named, `fsp_exact` at partial r +0.583, was refuted by measurement:
> doubling every `w:line` on a `w:lineRule="exact"` paragraph took the median from 14.82 to 46.49 pt,
> so Google honours exact line spacing in twips.
>
> **So why nothing moved: no arm was left that both changes Google and survives the gate.** Attempts
> 49-83 have now measured and refuted the line-box constants, the per-face tables, `trHeight`, the
> rule carriers, the spacer spend, the paragraph mark, the document defaults and the exact-line
> branch. What remains untried is the between-rows rule carrier, which the 30 Dec census predicted
> would fail on the second residual.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-31 01:35** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-06` | docx-visible predicate separating the 50 solo-18 doc | 01:37 | - | - |
| `txtB-01` | is the .txt ratchet gated or inert - RATCHET-TXT.jso | 01:37 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 01:03 → running · 34 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 50 |
| Longest silence | **14.5 min** — from 01:12:12, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **22 min of 34 = 66%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **10 min** | `#######` |
| measure or build - a conversion, screen or compile writes no beacon | **22 min** | `###############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 110 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 110 item(s) you can close - run pending.py and take them in its order before the class below. Stage C. 47_margins: three of the four lead-tab guards (!ctx.inColumn, p.align==0, i==0 floor) are now MEASURED to exclude 0 of 244 docxml (FINDINGS/30DEC-47_MARGINS-THREE-OF-THE-FOUR-GUARDS-EXCLUDE-NOTHING-MEASURED-30DEC-fixer.md) - do not re-run them; the only unprobed guard is tickStopTw<0 (needs the tick stop and the lead tab merged into one w:tabs). 18_displacement: the insideH three-term arm (26 solo documents, FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md). Do not retry trHeight tuning, footer parts, or the wrap-charge family.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*


## This run — what was found and what landed

**LANDED: the .txt ratchet was inert and the gate exited 0 on it.** `txt/RATCHET-TXT.json` carried
`instrument.sha 18d2c574309a` against the live universe `2721671832e0`, so `txt_rank.py:236` set
`stale` and skipped the whole comparison (`:238`) and the mark-raising (`:253`), returned 3, and
`txt_gate.py`'s `--score` branch printed "the txt ratchet did NOT COMPARE" and then fell through to
`return 0`. The one scheduled caller (`gverify.py`) discards its output. Proof it was not comparing:
the marks held 240 same / **4 better** / 0 worse against `RANKING-TXT.csv`. A .txt document going
0 -> 1 failing would have been reported and exited 0.

* `txt_gate.py` — `score_rc = r.returncode` carried to the exit code. Measured: `--score 1` exited
  **0** before, **3** after.
* marks reset with `txt_marks_reset.py --reason ...`: archived to `RATCHET-TXT-20261230T200235.json`,
  stamped `2721671832e0`, 244 documents re-marked (0 worse, 4 better — no high-water mark lost).
  `txt_marks_reset.py --show` now reads **IN STEP**; `txt_gate.py --score 1` prints
  `ratchet: no document got worse`, exits 0.
* commit `ff82f6611`, pushed. `regress.py --check` PASS, `selfcheck.py --save` exit 0, commit gate PASS.

**NOT LANDED: attempt 84 on `18_displacement`** — 13 live Google renders on `342_packing_list`
(release `p2w-att84-342-31dec`, `gone.py --no-collect --allow-foreign`) plus one local LibreOffice
render; nothing in `app/` changed, no store record written.

* **A bold run in a table cell makes Google's row 5.16 pt taller** (new): the header row is 21.0 pt
  in Google where the same row without `w:b` is 16.0, and LibreOffice lays both at 16.0. Content-driven
  (`trHeight 400` -> 21.0, `trHeight 40` -> 21.0, `w:before 78 -> 0` -> 17.0). Three levers fail:
  `w:line 165 -> 20` (21.0), header cells to `line=240 auto` (page 14.82, identical to HEAD),
  `rFonts -> Verdana` (21.0), paragraph-mark `w:sz 2` (21.0). Only the run's own size moves it
  (`w:sz 14 -> 12` -> 16.0).
* **A plain cell row = trHeight + the two 0.375 pt border strokes** (16 -> 16.75), Google-only —
  LibreOffice lays the same bytes at 16.0 five times over. That is the +0.50 pt per row of the profile,
  and `trHeight` cannot buy it back without breaking LibreOffice.
* **The table spacer costs Google 10.83 pt against the 7.80 the engine intends** — deleting it takes
  median dy 14.82 -> 3.99 (attempt 76's 1.87 + 1.73*L, reproduced on a second document). 47 of the 50
  solo-`18_displacement` documents carry one; 37 carry a bold cell row.
* Best arm: spacer deleted + header bold removed -> median 1.17, dy within +-1.7 across the table, but
  **16 runs over tolerance against a budget of 3** — not clean, so not landed.

**Sub-agents: 2, both returned.** (A) the docx construct census — corrected the comparison set (50 pass
`18_displacement`, 194 fail, so 50 vs 50) and found the one clean separator: a table-cell paragraph
written `w:lineRule="exact"` is 45 of 50 solo against 0 of 50 passing, precision 1.00; every one of the
142 documents carrying HEAD's default cell construct fails the check. (B) the txt gate audit — the
inert ratchet above, the four-link code path, and confirmation that 243 of 244 is real (the one failure
is `Prakashan_Print_Fidelity_Handbook` `t01_word_accuracy` 98.6 against a deliberate 99.0 bar) and that
`t15..t18` structure checks are in no scored universe (25 of 244 fail one).

**What remains.** Stage C: Google 41 -> 243, LibreOffice 76 -> 243. `18_displacement` (194 documents,
83 attempts) is a composite of at least four Google-only terms and no single one clears a document.
The spacer is the only term with a lever that satisfies both renderers — delete it and move its
intended height into the first row's cell `w:before` with `trHeight = before + line`; that is an engine
change in the spacer-writing path and needs a full-corpus conversion plus a Google measurement of every
moved document. `gverify.py:1955-1956` still discards the return code of `txt_gate.py --score 60`.
`txt_rank.py:244-248` compares only the failed count, never `best_ids`.
