# P2W Fixer - Run Report

**26 Dec 2026 · slot 15:56 → running IST · 45 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 86cd59adce42ed88 |
| Age of that measurement | 74 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9819** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **820** |
| Kept attempts vs documents clean | **42** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | gate watermark: 9 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-121.97%** — mean 6.71 → 14.90 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 16:27 | **reverted** | None/None | ATTEMPT 7/10 (26 Dec, 15:56 IST slot) - THE PAGE-SLACK GUARD ON THE HOIST IS REFUTED IN GOOGLE: IT ADDS TWO NEW PAGE-COUNT REFUSALS AND DOES NOT CLEAR PRAKASHAN. Change: the attempt-6 arm reconstructed from prose (FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch + Ctx.inStamp around stampBox's anchorSha |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
> Stage B: Google refused 0 of 244 and LibreOffice refused 0 of 244, so the gate is the frozen
> snapshot: 68 frozen, 10 still open at the start of the run and 10 at the end.
>
> One frozen row was worked and its attempt LANDED. defect-group:colour attempt 5/6, kept.
>
> What it was. Attempt 4 (26 Dec 05:20) ranked the "behind" colour marks in
> PdfToWord.ColourWalker.colourAt() by across-baseline distance |perp| and cleared 13_text_colours
> on text-held-twice-shadow-text in both renderers, but the p2w table read share@5 56.12 -> 59.95
> and regress.py --check refused it. A read-only sub-agent this run isolated the cause by
> rebuilding the HEAD word/document.xml with one subset of the six w:color flips at a time: the
> 14 pt heading is drawn twice 0.35 pt along / 0.20 pt across the baseline (one operator redrawn,
> not two lines). The bare perp rule flips run 6 #111111 -> #FFFFFF, the two heading copies are
> adjacent inline runs of ONE paragraph, so the visible heading moves 291 pt right and wraps.
> Heading flip alone reads share@5 69.74; body flips alone 46.33; heading + body 59.95.
>
> The landed change: colourAt() keeps behindPerp / samePerp (and their |perp|) and prefers the perp
> answer only when the mark it prefers and the mark the along rule prefers are more than 1.0 pt
> apart on the page - two marks closer than that are one mark redrawn. The three pairs this
> document turns on: heading 0.40 pt (must not fire), price block 1.58 pt, body block 2.83 pt
> (both must fire). Engine 86cd59adce42ed88, corpus 244/244, word/document.xml moved on 5 of 244.
>
> Measured. Google (gcheck on release p2w-colour5-26dec, 5 of 5 scored, 0 refused):
> text-held-twice-shadow-text 42/47 -> 43/47 (+13_text_colours), other four unchanged, 0 lost.
> LibreOffice (244/244 restamped): text-held-twice-shadow-text 42/47 -> 44/47 (+13_text_colours,
> +25_invisible_text), 305_vaccination_certificate 45/47 -> 46/47 (+59_shape_anchor), 0 lost.
> p2w table (gate.py, 243 of 243 scored on the arm engine): share@5 56.12 -> 46.33 (-9.79),
> regressions [], verdict OK. regress.py --check PASS, txt gate PASS.
>
> Then the measurement was carried to the engine it describes: LO store restamped for all 244
> (gverify --lo-stale 239 -> 0 stale) and the Google leg re-measured for all 244 (gcheck on
> p2w-restamp-26dec, suffix rs26dec-a, 8 chunks). Before that gverify read "0 measured on this
> engine + 28 carried"; now it reads 28 measured on THIS engine + 0 carried, and truthnow.py
> agrees (clean 28 of 244, engine 86cd59adce42ed88).
>
> What remains: the 10 frozen rows. defect-group:colour is at 5/6 - one attempt left, and 33 of
> the 34 13_text_colours failures are the anchored-wps:wsp text-box text Google does not export
> (every construct that puts it back has been measured and refused). The second sub-agent read the
> stamp row (defect-group-big:stamp, 1/10): the rot_only arm (carry the angle in wps:spPr/a:xfrm
> @rot on the existing AABB box, 2-line change in DocxWriter.stampBox) clears 35_rotation on
> 03/04 with zero LibreOffice check lost (03 38 -> 39/44, 04 39 -> 40/42, measured), but Google
> honours a:xfrm rot on a text box and LibreOffice does not, so the box would turn about its
> centre in Google (text displaced 32.9/72.0/82.4 pt on 03, 106.9/169.0 pt on 04, all still
> on-page, and both documents already fail 18_displacement in Google). That arm is NOT landed -
> it is named for the next run with its falsifier (a Google round trip of the rot_only bytes).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-26 15:34** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **241** (98.8%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 15:56 → running · 45 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 25 |
| Longest silence | **21.9 min** — from 16:05:05, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **40 min of 45 = 91%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **40 min** | `###################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 139. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 139 item(s) you can close - run pending.py and take them in its order before the class below. defect-group-big:chars-missing (3/10): build the scoped wps:txbx text hoist from FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch with the hoistable stamp flag; take the Google verdict on the same documents (gcheck) before regress.py --check so the LO-proxy allowance at regress.py:1734-1743 can fire

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

---

## Stage

**STAGE B — the frozen snapshot.** Google refused **0 of 244** and LibreOffice refused **0 of 244**
(page count), so Stage A is clear; the gate is the snapshot, which reads **9 of 68 frozen rows still
open** (10 at the start of this slot — `defect-group:colour` closed at its 6/6 limit by the 15:40 IST
run).

| | |
|---|---:|
| Google clean | **28 of 244** (engine 86cd59adce42ed88, measured on this engine) |
| LibreOffice clean | **75 of 244** |
| .txt clean | **241 of 244** |
| Google refused | **0 of 244** |
| LibreOffice refused | **0 of 244** |

## Attempts this run

One attempt, on `defect-group-big:chars-missing` (6/10 -> **7/10**, outcome `reverted`).

* **The arm** — the attempt-6 hoist arm reconstructed from prose (07 Dec hoist patch + `Ctx.inStamp`
  + in-place flush + `hoistRuns` rPr carry) **plus the page-slack guard** the refusal-discriminator
  agent named: `if (ctx.budgetTw > 0 && ctx.flowTw + beforeTw + lineTw > ctx.budgetTw) return false;`
  in `hoistTxbx()`. Engine `4e055ca1eb8e10d9`, corpus 244/244, **34 of 244** `word/document.xml` moved.
* **Google, all 34 measured** (release `p2w-hoist-slack-26dec`, suffixes sl26a/b/c): **27 documents
  gained a check** (`20_numbered_list_separate_column_txtpos` 36 -> 42/42 CLEAN, 322 35 -> 45,
  323 36 -> 45, academic-paper 38 -> 42, 311 42 -> 45, 69 31 -> 36 …), **2 lost** (`60_page_border`
  39 -> 38, `eq-matrix-05` 31 -> 30) and **3 newly page-count REFUSED**: `330_cad_drawing_sheet`
  (43/47 -> 2 pages for 1), `Prakashan_Print_Fidelity_Handbook` (29/47 -> 11 pages for 10),
  `magazine-2col-pullquote-spanning` (33/42 -> refused). **Refusals 0 -> 3** — reverted.
* **What it proved, and the correction.** A second rebuild of the same arm prints **0 `SLACK skip`**
  on 330 and on magazine (guard operand 11650 tw against a 11904 tw budget on 330; 15796 against
  16836 on magazine), and reproduces the refused docxml `00179ac9…` for 330. So the guard is **inert**
  on those two and the refusals come from the arm's own bytes — and an independent rebuild of the same
  prose recipe produced a *different* 330 docxml (`f7ef3e44…`). The attempt-4/5/6 arm is **not
  uniquely determined by the prose**; the exact bytes this attempt measured are saved as
  `FINDINGS/26DEC-HOIST-ARM-ATTEMPT7-RECONSTRUCTED.patch` (394 lines) so the next run starts from a
  patch, not from prose.

## Patches in hand

**None landed this run.** No fix patch was kept: the one arm built was refuted on the primary gate
(Google refusals 0 -> 3) and reverted (source at HEAD, engine `86cd59adce42ed88`, corpus 244/244
reconverted, the 34 Google records restored from HEAD, `regress.py --check` PASS, `gverify --report`
28 Google clean / 75 LO clean / 0 refused both gates).

## Rows closed

**0 closed by this run.** `defect-group-big:chars-missing` moved 6/10 -> 7/10 and is still open;
the snapshot went 10 -> 9 only because the 15:40 IST run closed `defect-group:colour` at its 6/6
limit.

## What remains

9 frozen rows: `defect-group-big:chars-missing` (7/10), `:column` (3/10), `:encoding` (2/10),
`:field` (3/10), `:font` (3/10), `:table` (5/10), `defect-group:image` (2/6), `:margin` (5/10),
`:stamp` (2/10).

## Sub-agents (2)

1. **"Is there a property that separates the 7 hoist losers from the 10 gainers?"** — **No.** 20
   candidate properties over 17 documents, **0 exact single-property separators**, best 15/17 and
   wrong in both directions. The row's second blocker cannot be closed by a narrower per-document
   guard; it needs a per-line placement test inside the flush (a construct, not a dose).
2. **"Why do 330 and magazine refuse under the page-slack guard?"** — **The refusal does not
   reproduce: the guard withholds none of either document's hoists** (0 of 10 offers on 330, 0 of 74
   on magazine), and the engine's own page model never leaves 1 page in any state. That read is what
   forced the correction above.

## Other work landed (no engine change)

* `benchmarks/DOCX-HASHES.json` rotated — it was never rotated after the colour attempt-5 landing,
  so 5 documents (041122, 305, 350, Account_Opening_Form_Fillable_filled, text-held-twice-shadow-text)
  read as "changed" while all 5 already carry a current Google verdict; `corpus-changed.py --list`
  is now 0.
* `charter.py --write` — `FIXER-BRIEF.md`'s charter said "0 clean of 5 scored in Google"; the stores
  say 28 clean of 244. report.py's own self-check named the disagreement; it now agrees.
* `selfcheck.py --save` exit 0 (the revert leg is clean).

## Timing

Slot claimed 15:56 IST, released about 50 minutes later.
