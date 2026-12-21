# Fixer report - 2026-12-21 14:21

```
# P2W Fixer - Run Report

**21 Dec 2026 · slot 14:21 → running IST · 29 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **63** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 127 documents |

## Progress

| Check-instances passing | **9785** of 10637 (92.0%) on 244 documents |
| Check-instances still failing | **852** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 1 deployed vs no FINDINGS filename carries acco-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 157 restamped row(s): 157 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-18T08:55:19 (72 h ago); gate watermark: 26 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:Account_Opening_Form_Fillable_filled` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 14:41 | **reverted** | 2/2 | drawn size from text-matrix scaleY: both Account forms 99.02->92.33 on share@5 and 10_font_sizes/34a fixed, but LO page count 9->22 (page_count_refused, 27/47 -> 25/47). Reverted: page-count refusal forbidden. Leg 2 is the page-fit squeeze model (DocxWriter:1834-1890), which emits w:line of 1-8 twip |
| 14:44 | **reverted** | 2/2 | drawn size from text-matrix scaleY: both Account forms 99.02->92.33 share@5 and 10_font_sizes/34a fixed, but LO page count 9->22 (page_count_refused, 27/47 -> 25/47). Reverted: page-count refusal forbidden. Leg 2 is the page-fit squeeze model DocxWriter:1834-1890 which emits w:line of 1-8 twips for  |

## Why nothing moved, in this run's own words

> The change was right and it could not land, and both halves of that are measured.
>
> Row 1, `regression:Account_Opening_Form_Fillable_filled`, and its sibling `041122`. The engine
> takes a run's size from the `Tf` operand, which is the drawn size only when the text matrix does not
> scale it. A page writing `1 Tf` with a `6.5 0 0 6.5 Tm` draws 6.5 pt and reports 1.0, which is why
> both forms emitted 1442 runs at 1 pt. The drawn size is the text matrix's own vertical scale, checked
> against PyMuPDF on four documents: scaleY matched the span size exactly in every case, including the
> 6.565 that PyMuPDF calls 6.53 and the 16 on `411_nested_xobject_transforms` that `Tf` misses.
>
> It measured: both forms 99.02 -> 92.33 share@5, the emitted `w:sz` set became the source's own, and
> `10_font_sizes` and `34a_span_size_match` were fixed. `392`, `360` and `411` measured identical - the
> gate is the geometry, not a guess about documents, so the change is inert wherever the text matrix
> does not scale, which is 240 of 244.
>
> It could not land because it turns both documents into page-count refusals: 9 pages becomes 22-23
> against the source's 9, and the pair goes 27/47 -> 25/47. A refusal is the state Stage A forbids and
> this run opened with both counts at zero.
>
> The second leg is one page, not a model. `Annexure-1` / `FORM NO.60` is written as a three-column
> table, grid `[363, 10636, 456]` twips at `tblInd 456`, so the outer columns are 18.15 pt and 22.80 pt
> slivers outside the paper's own borders at x 40.95 and x 572.75 - and the row's heading is written
> into the right sliver as well as the wide column. Verified in the committed
> `benchmarks/gv-auto/Account_Opening_Form_Fillable_filled.docx`: row 1 carries the same 271-character
> heading in cell 1 and cell 2. At 1 pt that duplicate costs two pages; at the drawn 6.5 pt it costs
> twelve. That is the whole of 9 -> 23.
>
> So the next move is to kill the duplicate on its own, measure the page count on the pair, and only
> then re-apply the size. Two commits, not one.
>
> Two more things this run has to say about itself, because both are its own defects:
>
> * The attempt was recorded twice, at 14:41 and 14:44. The first `attempt.py` call was OOM-killed by
>   the pod's 1607 MiB limit *after* it had written its row; the retry wrote it again. They are one
>   attempt on one change, not two, and nothing here should be read as two.
> * `gverify.py --lo` renders the shared `/scratch/work/p2w/out`, which a second run on these same rows
>   had rebuilt on its own engine. My "22 pages" is a reading of a directory I did not write; that
>   run's 23 is the number measured on a corpus it built. The conclusion is the same either way, but
>   the number in this run's attempt row is not mine to stand behind and the finding says so.

### The run before this one said

>
>
>

Accounts share 4% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-21 09:35** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `acco-01` | account-form-size | 14:50 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 14:21 → running · 29 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 52 |
| Longest silence | **4.8 min** — from 14:22:39, after `stage B: pending row 1 regression:Account_Opening_Form_Fillable_filled` |
| Silences over 2 min | 6 |
| Time with no tool call | **19 min of 29 = 65%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `####` |
| build - compiling the engine | **9 min** | `#######` |
| fix - diagnose and change the engine | **4 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **2 min** | `##` |
| record - attempt, handoff, class rows | **2 min** | `##` |
| other - not attributed to a tool | **4 min** | `####` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `stage B: pending row 1 regression:Account_Opening_Form_Fillable_filled`
- `row1: screen pass 2 docs -6.69 each, checking LO page count`
- `regression:Account_Opening_Form_Fillable_filled -> reverted`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 180. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 180 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

---

## What this run did, in one paragraph

Stage B: both refusal counts zero (Google 0 of 243, LibreOffice 0 of 244), so the pending list is the
work. Pending row 1 `regression:Account_Opening_Form_Fillable_filled` and its sibling
`041122-Account_Opening_Form`: one attempt, **reverted**. The engine takes a run's size from the `Tf`
operand, which is the drawn size only when the text matrix does not scale it; the drawn size is the
text matrix's own vertical scale, verified against PyMuPDF on four documents (scaleY matched the span
size exactly in every case, including 6.565 where PyMuPDF says 6.53 and the 16 on
`411_nested_xobject_transforms` that `Tf` misses). It measured: both forms 99.02 -> 92.33 share@5, the
emitted `w:sz` set became the source's own, `10_font_sizes` and `34a_span_size_match` fixed, and `392`,
`360`, `411` identical - inert on 240 of 244 by geometry, not by a guess. It could not land because it
turns both documents into page-count refusals: 9 pages becomes 22-23 against the source's 9 and the
pair goes 27/47 -> 25/47. The second leg is one page, not a model: `Annexure-1` / `FORM NO.60` is a
three-column table, grid `[363, 10636, 456]` twips at `tblInd 456`, whose outer columns are 18.15 pt and
22.80 pt slivers outside the paper's own borders - and row 1 carries the same 271-character heading in
cell 1 and cell 2 of the committed docx. At 1 pt that duplicate costs two pages; at the drawn 6.5 pt it
costs twelve. Kill the duplicate on its own, measure the pair's page count, then re-apply the size.

**Patches in hand, landed: 0. Rows closed: 0. Attempts: 1** (recorded twice at 14:41 and 14:44 - the
first call was OOM-killed after it had written and the retry wrote again; one attempt, one change).
**Pending 180.** Engine untouched at `52aee07e3fb0f26f`; `regress.py --check` PASSES on the full corpus,
debt frozen at 170, no document worse in either format.

## Three disagreements this run resolved rather than printed

1. **The charter was stale** - `report.py`'s self-check said `FIXER-BRIEF` reads "8 clean of 27 scored in
   Google" while the stores read "8 clean of 28". Ran `charter.py --write`: the brief now reads 28.
2. **Another run's finding outranks mine on the second leg.** It was pushed to `main` while I measured,
   it reached the same size conclusion and then found the sharper root cause (the sliver columns). I
   verified its grid and its duplicated cell myself, corrected my own finding to cite it, and put the
   next move in `BLOCKERS.md`.
3. **A number I withdrew.** `gverify.py --lo` renders the shared `/scratch/work/p2w/out`, which that run
   had rebuilt on its own engine - so my "22 pages" was read from a directory I did not write. Their 23
   is the number measured on a corpus they built; the finding says so.

**Two runs held the slot at once.** I claimed at 14:21 because `ROUND.json` showed a claim at 08:31:15Z
with `fixer_last_beat` at 08:13:33Z - a beat older than its own claim, which is what
`CLAIM_NO_BEAT_GRACE_MIN` reaps. The owner was alive. The reap cannot tell "claimed and died" from
"claimed, not beaten yet, working"; `BLOCKERS.md` now carries the check that would have caught it -
`git log origin/main` for commits newer than the claim, before starting.
