# P2W Fixer - slot 13:58 -> 14:46 IST

**Refusals 57 -> 57.** The gate the user set on 09 Dec did not move. No patch was in hand that could
land, so none was committed as an engine change: three builds were measured, all three are recorded
as refuted with numbers, and the finding that localises the remaining defect is committed.

## What this run established

The 57 refused documents are pages whose table growth the writer never adds to its own sum. On
`07_stamp_over_table` — the worst of the 57 — the writer's flow is 660 twips **under** the paper, so
it emits the page; Google lays 2597 twips **over**; and the only thing that tries to pay that is
`shaveLastGap`, which is asked for 1701 twips and finds **14**.

The patch put that growth into the squeeze ladder, charging only what the shave cannot pay and only
while the page is still over afterwards. Measured in Google by a real Drive round trip:

| `07_stamp_over_table` | Google pages | page 2 carries |
|:--|:--|:--|
| HEAD | 2 of 1 | **10 words**, 1 drawing, 18 images |
| patched | 2 of 1 | **0 words**, 1 drawing, 18 images |

The text overflow is closed. The refusal is not, and what is left on the surplus sheet is the
**stamp drawing** — the first time this class has been measured with an empty surplus sheet. That is
the lead for the next `[page-count]` run, and it is new: every census so far summed
`w:before + w:line + w:trHeight`, and a drawing is none of those.

Two earlier variants of the same idea are refuted with numbers: putting the growth in the rewrite
**trigger** moved **81** documents Google renders correctly today; charging it to the rewrite budget
**as well as** to the shave moved **72** because it double-counted the same twips.

## Scope, measured by hashing every unpacked `.docx` entry across all 244

    REFUSED changed      32 of 57
    NON-REFUSED changed  14

Those 14 are the second reason it is not committed: their LibreOffice leg is unmeasured, and a full
score is ~43 minutes.

## Attempts, skips and what remains

- **Attempts: 3 builds measured**, one recorded through the recorder on
  `regression:07_stamp_over_table` (now 1/5) — the gate row it accepts for this document. The frozen
  `page-count:` rows refuse a record from outside the gate's own list.
- **Skipped: 0. Rows closed: 0.**
- **Remaining: 278 in the pending list**, 219 deferred behind the gate; 57 still refused.
- **Documents moved clean: 0 .docx and 0 .txt.** The `.docx` clean number is Google's and it is
  unchanged. A run that moved no document but left the refusal count lower would have done the work
  asked for — this run did not lower it, and says so plainly.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **10** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 111 documents |

## Progress

| Check-instances passing | **7478** of 8145 (91.8%) on 187 documents |
| Check-instances still failing | **667** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **10** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 10 were scored on the full 47-check set; the other 10 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **42** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.40%** — mean 6.71 → 14.66 |
| Regressions | **131** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **10** of the **187** re-measured on this engine - **0** of the 187 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 12 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **57** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |
| Committed | **4** files in 1 commit(s) from `2c0b95b` — ...-IN-THE-LADDER-TEXT-FIXED-DRAWING-LEFT-fixer.md, ...WTH-IN-THE-LADDER-TEXT-FIXED-DRAWING-LEFT.patch, ATTEMPTS.json, FIXER-BRIEF.md |

## Why nothing moved, in this run's own words

> The 57 refused documents are pages the writer emits with 575 to 1711 pt of table growth that its own sum never sees. On 07_stamp_over_table the flow is 660 twips UNDER the paper, so the writer emits it; Google lays `exact + googleExtraTw` = 2597 twips OVER, and the only thing that then tries to pay the difference is `shaveLastGap`, which is asked for 1701 twips and finds 14.
>
> This run put that growth into the squeeze ladder — charging only the residue the shave cannot pay, and only while the page is still over after it. It was built three times and measured in Google on the worst document with a real Drive round trip: HEAD renders 2 pages with 10 words on the surplus sheet, the patched build renders 2 pages with **0 words, 1 drawing and 18 images**.
>
> So the text overflow is closed and the refusal is not. What is left on the surplus sheet is the stamp drawing, and that is the finding: no arm in this class has ever measured the anchored shape separately, because every census so far summed `w:before + w:line + w:trHeight` and a drawing is none of those.
>
> It is not committed. It clears no refusal, and it moves 14 documents that Google renders correctly today whose LibreOffice leg was not measured — a full score is 43 minutes and the conversion alone took the first hour. Two earlier variants are refuted with numbers: adding the growth to the rewrite trigger moved 81 non-refused documents, and charging it to the rewrite budget as well as to the shave moved 72 because it double-counted the same twips.
>
> The refusals are still 57. The gate the user set — Google refusals to zero — did not move, and saying otherwise would be a lie about the one number that matters.

## The txt

| | |
|:--|:--|
| Measured | **1.0 h ago** |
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
| Slot window | 13:58 → 14:46 · 48 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 53 |
| Longest silence | **28.0 min** — from 14:09:21, after `p2w.py: scoring 321_auditors_report (12 in this pass)` |
| Silences over 2 min | 4 |
| Time with no tool call | **44 min of 48 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **6 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **39 min** | `##################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 277 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.


---

*Engine in the tree reverted to HEAD `6e8d25367905235e`; corpus cache rebuilt canonically on it and the commit gate passes. Patch and numbers: `tools/p2w-bench/FINDINGS/10DEC-CELL-GROWTH-IN-THE-LADDER-TEXT-FIXED-DRAWING-LEFT-fixer.md`. Slot released.*
