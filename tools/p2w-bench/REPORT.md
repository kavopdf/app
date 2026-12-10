# Fixer report - 2026-12-11 02:54

```
# P2W Fixer - Run Report

**11 Dec 2026 · slot 02:54 → running IST · 13 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **33** documents - one class fix finishes each outright |
| 2 checks from clean | 35 documents |
| 3 or more | 141 documents |

## Progress

| Check-instances passing | **8791** of 9660 (91.0%) on 222 documents |
| Check-instances still failing | **869** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 1 deployed vs no FINDINGS filename carries gene-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-119.75%** — mean 6.71 → 14.75 |
| Regressions | **134** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **222** re-measured on this engine - **0** of the 222 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **22** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 40 clear — 40 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> No document moved because the 22 remaining Google refusals are not, on this engine, pages the
> guard believes are full: every one emits a page under its own budget, by +158 to +4907 twips. So no
> existing lever can fire on them — there is nothing for the guard to squeeze or shave. The defect is
> in the model, not in the guard's setting.
>
> The run measured where the model and Google actually part company, on 300_prescription_rx, block by
> block. The model puts the last body line at 739.0 pt of 841.9; Google puts it at 836.4 pt. The 97 pt
> is accumulated entirely across the two tables, and this page's cellGrowTw is 1535 tw = 76.8 pt.
> Google's own line-to-line pitch is SHORTER than the model's (11.5 pt against 13.8), so the line box
> is not the cause.
>
> Two engine arms followed from that and both were measured through Drive and reverted:
>
>   - shaveLastGap() skips a zero gap. It read the page's LAST w:before, which is the hairline
>     carrier's 0, so the FOOTERGAP arm could never fire on this page. Fixed, it then picks the
>     nearest non-zero gap (31 tw) instead of the 1371 tw one paragraph up. Google: still 2 pages.
>     10 of 244 .docx change.
>   - the rewrite's budget minus cellGrowTw. FOOTERGAP grow=1535 gave=781, the rewrite lands at 15031
>     instead of 16664. Google: still 2 pages. 10 of 244 .docx change.
>
> Seven byte-level arms were also refuted on the same document in Google: docGrid linePitch 240, the
> grid removed, w:line 240->160, w:before scaled 0.995/0.990/0.980, and 300/500/800/1200 tw taken out
> of the 7754-twip gap. Every one leaves 2 pages, though 1200 tw does move page 1's content up 60 pt -
> so the bytes are being read, and the residue is the foot band's own w:before rather than the page
> being merely a little too full.
>
> The run also found and fixed a stale number: FIXER-BRIEF.md's charter said "0 clean of 38 scored in
> Google" against the stores' 13 of 222. report.py's self-check caught it and charter.py --write
> refreshed it.
>
> Next: charge cellGrowTw into the rewrite's fitted height AND its post-rewrite shave test (budget
> alone was measured and is not enough), fix shaveLastGap to take a gap that can pay, and give a
> rewrite that lands just under the paper the 400 reserve instead of 96.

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
> No document moved because every arm that closed a refusal also broke others, and the gate is right
> to refuse that.
>
> The one arm with a real Google close — the foot band as a `word/footer1.xml` part — took
> `01_stamp_rotated_15deg_upright` from refused to 1 page at 36/42 with LibreOffice unchanged at 4.05.
> Built over the corpus it fires on 114 of 244 documents and costs 17: `63_three_column_brochure`
> 0.00 -> 93.83, `393_spectrum_peak_table` 0.01 -> 25.37, `07_stamp_over_table` 2.70 -> 79.16. It is
> saved as a patch with those numbers, not landed.
>
> The three arms that came before it were refuted on the bytes in Google, one Drive round trip each on
> `07_stamp_over_table`: stripping all 18 anchored page-relative drawings leaves 2 pages, removing the
> 9 `atLeast` row heights leaves 2 pages, zeroing the second foot pre-gap leaves 2 pages. The last
> run's named lever — what Google charges for an anchored drawing — is not the charge.
>
> What the bytes do say: page 1's text ends at 569.2 pt of an 842 pt sheet and page 2 carries only the
> two foot lines, each a body paragraph with its own `w:before="6078"` (303.9 pt of a 16838-tw sheet).
> 6078 tw below a body ending at 569 pt is 873 pt on an 842 pt sheet — the first line is already off
> the paper. The next attempt must set the section's bottom margin to the footer's own height when it
> takes the foot out, or scope the transform to documents where body plus band still fits, and measure
> that guard on the full corpus rather than on the one document it was proved on.
>
> The run did land one thing: the ledger now admits a `page-count` row while a refusal stands, so the
> row HARD RULE 0 orders can be recorded. Before it, 42 of the 52 refused documents could not have an
> attempt written down at all.

Accounts share 13% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **46 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `gene-01` | general-purpose | 03:07 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 02:54 → running · 13 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 40 |
| Longest silence | **5.5 min** — from 02:58:27, after `Stage A: measuring why 370_offer_letter spills - model says 322tw slac` |
| Silences over 2 min | 2 |
| Time with no tool call | **9 min of 13 = 71%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `#########` |
| build - compiling the engine | **2 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `#########` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 249 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
