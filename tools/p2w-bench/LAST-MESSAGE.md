# P2W Fixer - Run Report

> **Nothing landed.** Stage C, class `18_displacement`: Google refused 0, LibreOffice refused 0, snapshot CLEAR, Google clean 49 of 244, LibreOffice clean 81 of 244. Four measurements: the row-growth model is a quarter of the gap, the partial line-box raise reaches 0 of the 43, 21 of the 43 are out of the line-box pass's reach, and **the 18 matcher pairs repeated tokens with the wrong row** - 341's stored worst_dy 328.26 is source row 1 paired to render row 24, 11.2x the true worst, with the verdict unchanged. One Google probe refuted `w:hRule`. 2 sub-agents deployed.

**02 Jan 2027 · slot 21:04 → running IST · 28 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **49** |
| **Clean - every check offered, derived by truthnow.py** | **49** of 244 |
| Engine the count describes | 2b499e4bd64c16df |
| Age of that measurement | 363 min |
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
| **Self-check** | **1 disagreement(s)** - .txt age: measured 7.2 h ago vs nothing re-measures it on a schedule |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (148 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.38%** — mean 6.71 → 14.26 |
| Regressions | **147** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **49** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 21:28 | **reverted** | 0/43 | attempt 146 (2 Jan, this run): DIAGNOSIS ONLY, no engine change, no document bytes moved. Three measurements, two levers closed and one instrument defect opened. (A) THE TABLE ROW-GROWTH MODEL IS A QUARTER, NOT THE CAUSE: modelled Google row height = max(w:trHeight, margins + max cell (w:before + ro |

## Why nothing moved, in this run's own words

> Stage C, class `18_displacement`. Google refused 0 of 244, LibreOffice refused 0 of 244, snapshot
> CLEAR, so Stage C is open — and 43 of the 244 documents fail exactly one check, that one. No other
> class can make a document clean, so this class is the whole of the remaining .docx gap. Nothing
> landed this run: no engine change, no document's bytes moved, Google 49 of 244 and LibreOffice 81
> of 244 unchanged, .txt 243 of 244 at its goal.
>
> **Four measurements, three levers closed, one instrument defect opened.**
>
> **(A) The table row-growth model is a quarter of the gap, not the cause.** Google charges a cell
> paragraph the face's 1.15 em line box whatever `w:lineRule` says, plus `w:before` 1:1; modelled over
> the built corpus for all 43 documents, growth is positive on only 12 of them (table-with-merged-cells
> 45.35 pt against a med_dy of 15.5, price-list-right-aligned 31.2 against 15.8, 41_coloured_headings
> 12.0 against 10.0, eway-bill 6.9 against 27.1, purchase-order 5.5 against 9.6, 302_radiology 3.0
> against 12.6) — a ratio of 0.25 to 0.30 — and **31 of the 43 have no row growth at all**. The "rows
> grow 0.6 pt each" reading that attempt 129 took off one document does not generalise; a row-fit
> construct would clear 0 documents. Sub-agent A built the harness, I ran it on the corpus.
>
> **(B) The partial exact-line-box raise is refuted by census before it is built.** `linebox.py` skips
> a paragraph whose `w:before` cannot pay the whole surplus (`before >= surplus`); the untried variant
> was to pay what it can. Census over the built corpus: it would move **13 of 244 documents, 119
> paragraphs, and 0 of the 43**. A construct that reaches none of them cannot clear one.
>
> **(C) 21 of the 43 are out of reach of the line-box pass entirely.** Only 22 of the 43 carry a text
> paragraph with `w:lineRule="exact"` below Google's 1.15 em floor that `w:before` can pay. The other
> 21 carry none — 341_shipping_manifest has 300 text paragraphs, every one `w:line="146" exact` on a
> 6 pt DejaVuSans run, and that face's Google floor is 1.2153 × 6 × 20 = 145.8 twips, *below* the
> declaration, so the floor never fires and there is nothing to raise.
>
> **(D) The 18 matcher pairs repeated tokens with the wrong row.** Sub-agent B reconstructed
> 341_shipping_manifest's Google render from the 40 stored `out_runs`; I verified its inputs on the
> source PDF: `INNSA` and `LKCMB` appear 24 times each at a pitch of exactly 13.00 pt, `20'` 13 times,
> and the 25 rows declare `w:trHeight 260` = 13.00 pt. 38 of the 40 stored dys fit one grid to 0.00 pt
> residual: **Google lays the row pitch at 13.5 pt against the source's 13.0**, row 1 at +17.76 pt and
> row 24 at +29.26. The same token carries both signs (+29.26 and −29.24), which no block displacement
> can produce: `verify_google.py:6260` assigns source runs to render runs greedily by
> `abs(dy) + abs(dx)` among same-text candidates, and a block shift larger than the row pitch locks a
> source row onto a neighbouring occurrence. **Stored worst_dy 328.26 is source row 1 paired with
> render row 24 — 11.2× the true worst; 20 of the 40 stored out_runs are mispaired.** The verdict does
> not move: order-preserving pairing on the same render gives n_out 304 of 304 (stored 274), worst
> 29.26, page still FAILS. So the check is right about the document and wrong about the number — and
> every attempt on this class has steered by that number. Not applied: an order-preserving pairing
> changes stored verdicts for every document with repeated cell text and the store can only be
> re-measured through 244 Drive exports. Proposed for the next run with that re-measurement.
>
> **(E) The 0.5 pt per row is not `w:hRule`.** One document, measured in Google (release
> `p2w-att146-hruleexact-02jan`, suffix `att146hr`): 341's 25 rows rewritten `w:hRule="exact"` give
> 46/47, fail `18_displacement`, med_dy 20.8, worst 328.3, n_out 274 — **byte-identical to HEAD**.
> Store restored to HEAD's bytes, `gverify.py --report` back to 244 verified / 49 clean / 0 refused.
>
> **What is left.** Google lays a table row 0.5 pt taller than it declares while LibreOffice lays it at
> 13.0 exactly (LO's table is pitch-exact, +3.99 uniform) — a `w:trHeight` cut that fixes Google breaks
> LO, the same two-renderer conflict as the face box. The 17.76 pt constant at the table top is the
> empty-exact-spacer family, already scoped to 2 anchors / 200 tw (attempt 136 landed 1 clean;
> widening to 23 anchors cost 59_shape_anchor on 2). The instrument defect in (D) is the one open item
> no attempt has ever addressed, and it is the cheapest thing on this list to fix.

### The run before this one said

> Stage C, class `18_displacement`. Google 49 of 244 clean, LibreOffice 81 of 244, page-count refusals 0 on both, snapshot CLEAR, .txt 243 of 244. Two sub-agents were sent to two measured questions; one refuted the only actionable constant, the other named a mechanism — and the attempt built on that mechanism was refuted by a full Google and LibreOffice measurement of every document it moved.
>
> **The class is at its measured ceiling and this run closed two more of its doors.**
>
> Sub-agent A refuted the one constant that looked actionable. Attempt 123 had reported the residual per-line box on 342_packing_list as 1.2946 em "against DejaVuSans's 1.2153 em the face table carries", which would have made the engine's face table wrong and one constant change the lever. Measured properly — from the stored verdicts, with an adjacent-paragraph estimator that solves r_face out of dy(b) − dy(a) = w:before(b) + box(b) − source pitch, admitted only where the two paragraphs are adjacent, single-face, single-size and both in the stored out_runs — the table is right: **DejaVuSans 1.2153 em, n = 15 pairs over 6 documents, sd 0.0008, 95 % CI [1.2149, 1.2157]**. The estimator's control reproduces the rest of the accepted table to four decimals (TNR 1.1499, Arial 1.1500, Courier New 1.1329, DejaVuSerif 1.1997). 1.2946 was a block total on a 31 Dec build contaminated by an exact spacer's +3.03 pt over-charge. The counterfactual build (1.215 → 1.2946) moves 22 of 244 word/document.xml, 4 of the 43 solo-18 — **not built, the constant is refuted**.
>
> Sub-agent B localised the +10..+20 pt offset the class has never attributed. It does **not** cluster on one element: 23 of the 43 solo-18 acquire it at an empty `w:lineRule="exact"` spacer (mean excess +4.75 pt), **16 at a text paragraph with `w:lineRule="auto"` (mean +0.48 pt per paragraph, accumulated — the 1.15 em the engine subtracts from `w:before` against the 1.2153 em Google lays)**, 1 at an exact-line text paragraph, 1 at a `w:trHeight` row, 2 with no crossing in the model. The declared-flow model reproduces the stored out_runs dy to a median |residual| of 2.92 pt over 42 documents. The spacer construct's ceiling is **1 of 43** — zeroing it everywhere leaves only `table-with-no-header-row` with no out-of-tolerance text — which matches the 02 Jan ceiling analysis and closes the spacer arm that attempts 112/114/119/120/122/131 spent.
>
> **Attempt 145 — the construct sub-agent B named, built and measured, and it is a loss.** Sub-agent B's 16 auto-line acquisitions have a mechanism already in the engine: the pitch-exact face box (`autoBoxFaceEm`, attempt 95/104/113) writes the reader's own line box into `w:before` instead of the 1.15 em guess, and it is gated by `autoBoxFaceDocOk = tallest <= 18 && autoDominant(documentXml)`. Counted off the built corpus, **`autoDominant` is false on 41 of the 43 solo-18 documents** — the class is the exact-line-spaced table-row family, so the engine's only pitch-exact mechanism for the auto branch is switched off on exactly the documents the class is about (autoBoxFaceDocOk true on 2 of 43). I opened the gate behind `-Dp2w.faceboxAllDocs=1`, built engine `e517ce593c09243b`, converted 244 of 244, **31 of 244 `word/document.xml` moved**, and measured all 31 in Google and LibreOffice (release `p2w-att145-facebox-alldocs-02jan`, suffix `att145fb2`, 31 of 31 scored, 0 refused).
>
> Result: **0 documents gained a check, 2 lost one** (`balance-sheet-and-profit-loss` 46 → 45 and `landscape-page-inside-portrait-document` 46 → 45, both `44_header_footer`). `med_dy` moved a median **+0.3 pt** and the wrong way on 19 of 31; `n_out` unchanged on 20 of 31. The face box is the right size for Google — sub-agent A confirmed DejaVuSans 1.2153 em — but the offset it removes is 0.48 pt at one paragraph on a page-wide 15 pt shift, so no verdict moves. Reverted: engine back to HEAD, corpus reconverted to the byte (0 of 244 differ), both stores restored, `regress.py --check` PASS.

Accounts share 23% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2027-01-02 14:21** - 7.2 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-04` | how much of the 18_displacement on the 43 solo-18 do | 21:31 | - | - |
| `18_dB-04` | is 341_shipping_manifest's reported displacement rea | 21:31 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 21:04 → running · 28 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 62 |
| Longest silence | **16.6 min** — from 21:11:14, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **19 min of 27 = 69%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **9 min** | `#######` |
| fix - diagnose and change the engine | **16 min** | `#############` |
| record - attempt, handoff, class rows | **2 min** | `##` |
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
