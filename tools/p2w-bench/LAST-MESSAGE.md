**12 Dec 2026 · slot 19:19 → running IST · 18 min**

**Stage A. Google refused 20, LibreOffice refused 7. Google clean 13 of 244. LibreOffice passes every check on 66 documents in the matrix's 42-check set.**

I took a dead slot first: the :50 run claimed at 17:56 and its last heartbeat was 15:10, more than five hours stale against a 45-minute limit, so it was released with `--force` and re-claimed at 19:19.

**What moved: nothing in the tree, and that is a measured decision.** One row closed by proof, one lever refuted, no patch in hand.

`[page-count] 401_trifold_brochure` is not a page-count defect. Its last open hypothesis - that the empty trailing paragraph carrying 21 anchored drawings IS Google's page 2 - was refuted by deleting that paragraph and all 21 of its anchors: Google still answers two pages, page 2 still empty. What it actually does is lose the whole contact block, 102 of 444 characters, in Google. That row belongs with content loss.

The second experiment, the digest's open item 3 (size the auto line box to the ratio Google lays): `-Dp2w.autoEm=1.30` on all 20 refused documents moved LibreOffice page counts from 16 of 20 correct to 17 of 20 with nothing worse, and moved Google not at all on `300_prescription_rx` (2 pages before, 2 after). Not landed - one LibreOffice page count does not pay for a full Google re-measure.

That re-measure cost was verified, not assumed: a one-word comment edit to `DocxWriter.java` moved `gverify.py --report` from `google 244 of 244` to `0 of them measured on the engine in the tree`. The verdict is stamped per engine, so any engine commit resets all 244 Google verdicts at once. The tree is left exactly as it was measured.

`regress.py --check` PASS on the full corpus; txt leg clean; `google-safe` clean.

# Fixer report - 2026-12-12 19:19

```
# P2W Fixer - Run Report

**12 Dec 2026 · slot 19:19 → running IST · 18 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 39 documents |
| 3 or more | 140 documents |

## Progress

| Check-instances passing | **8946** of 9749 (91.8%) on 224 documents |
| Check-instances still failing | **803** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 7.3 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.01%** — mean 6.71 → 14.64 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **224** re-measured on this engine - **0** of the 224 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **20** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:401_trifold_brochure` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:36 | **reverted** | 0/1 | The carrier hypothesis is REFUTED through Drive, and the document is not a page-count defect at all. Three variants built from the HEAD .docx and each rendered in Google: (A) the 21 anchored runs move |

## Why nothing moved, in this run's own words

> The refusal count did not move because the one row this run was given, page-count:401_trifold_brochure,
> turned out not to be a page-count defect at all, and the second experiment measured a lever that
> LibreOffice rewards and Google ignores.
>
> 1. 401_trifold_brochure. The last open hypothesis was that its empty trailing paragraph, carrying 21
>    anchored drawings, IS Google's page 2. Three variants were built from the HEAD .docx and each was
>    rendered through Drive: anchors moved onto the last text-bearing paragraph -> 3 pages with an empty
>    page 1; both full-sheet anchors shrunk 595.3 -> 594.3 pt -> 2 pages; the carrier paragraph and all
>    21 anchors deleted -> 2 pages, page 2 still empty. Deleting the thing that was supposed to be page
>    2 does not remove page 2. What the document actually does is lose text: source page 1 is 444
>    characters, the .docx carries 421, Google page 1 carries 342, page 2 carries none, and the whole
>    contact block is in the .docx and absent from the render. That is content loss, and no page-count
>    arm can close it.
>
> 2. The auto line box at the ratio Google lays. -Dp2w.autoEm=1.30 on all 20 refused documents moved
>    LibreOffice page counts from 16 of 20 correct to 17 of 20 (newsletter 2 -> 1) with nothing worse,
>    and moved Google not at all on 300_prescription_rx (2 pages before, 2 after; the .docx delta is 252
>    twips of w:before out of 17,802). It was not landed: it costs a 244-document Google re-measure for
>    one LibreOffice page count.
>
> No engine change was committed, and that was verified rather than assumed: a one-word comment edit to
> DocxWriter.java moved gverify.py --report from "google 244 of 244" to "0 of them measured on the engine
> in the tree". The verdict is stamped per engine, so any engine commit resets all 244 Google verdicts at
> once. OWNERSHIP 4b forbids landing a change that leaves the tree unmeasured, so the tree is left exactly
> as it was measured: 244 of 244 on 30b5fab92ee3657c.

### The run before this one said

> The refusal count did not move because this run measured two hypotheses on the one row the order
> gives it (page-count:newspaper-2col-fullwidth-headline) and both came back negative, with numbers.
>
> 1. The auto line box. Built -Dp2w.lineRule=auto -Dp2w.autoEm=1.18 and pushed three refused
> documents through Drive: Google 2 -> 2 (newspaper), 2 -> 2 (newsletter), 14 -> 14 (041122).
> The construct reached them (12, 22 and 240 distinct w:spacing values changed) and the pitch it
> controls is already correct - Google lays the body at a 12.1 pt median line gap against the
> source's 12.4. So the line box is not what sets this document's page count.
>
> 2. The band row. New tool tools/p2w-bench/rowband.py reads -Dp2w.debugRow=1 for every document and
> compares each column-band row's top+height against the sheet. Over all 23 refused documents: 19
> have no band row at all, 4 have one, 1 overflows (Prakashan by 5.8 pt). Refuted as the class
> explanation - and that is worth the run, because a band-model change for the whole class would
> have been built on a mechanism that 19 of the 23 do not have.
>
> No engine change was committed because an engine commit resets all 244 Google verdicts to
> "unmeasured" and the Google leg costs one Drive upload per document; 244 uploads do not fit this
> slot. OWNERSHIP 4b forbids landing a change that leaves the tree unmeasured, so the tree is left
> exactly as it was measured (244 of 244 on 30b5fab92ee3657c).

Accounts share 23% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **7.3 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 19:19 → running · 18 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 22 |
| Longest silence | **15.1 min** — from 19:19:28, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **15 min of 17 = 85%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `###` |
| fix - diagnose and change the engine | **15 min** | `###################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 242 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

## The evidence, in full

`FINDINGS/401-IS-NOT-A-PAGE-COUNT-DEFECT-GOOGLE-DROPS-THE-CONTACT-BLOCK-12DEC-relay.md` - the four Drive renders, the character counts, and the two cost facts (an engine edit costs a full Google re-measure; 185 of 244 documents carry an auto-construct paragraph, so `autoEm` is a broad knob).

## What remains

Google 20 refused, LibreOffice 7 refused, 242 pending rows of which 16 are `[page-count]`. The line box is exhausted as a lever - the ledger records that 17 of the 20 refused pages are already over budget in the writer's own model before the rewrite, the rewrite fires, and Google still answers two pages. The work left on this class is the writer's model of where a page ends, and 401 should be reclassified out of the class first.

**Slot.** A second run claimed the fixer slot at 19:36 while this run was still working, so the tree's claim record is no longer mine and this run did not release it - `round.py --release-fixer` declined, and forcing it would have killed a live claim. That overlap is the pipeline's own defect and it is recorded here rather than hidden.
