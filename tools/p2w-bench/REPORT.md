# Fixer report - 2026-12-02 22:11

```
# P2W Fixer - Run Report

**02 Dec 2026 · slot 22:11 → running IST · 13 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **0** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 6.8 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (58 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> **Nothing moved on the corpus because the corpus pass did not run — and the two Google renders that did
> run say the change is worth running it for.**
>
> The patch in hand is the unscoped cell-box rewrite from 21:01, bounded to narrow tables
> (`cols <= 10 && totalTw <= 12000`). It was applied, built (`41 s`, engine `e3cd1f96ed3be97a`), and the
> whole corpus converted on it (`214/214`, `1.5 min`, `-j 8`). Then the two documents that decide it were
> uploaded to Google Docs, imported as Docs, exported as PDFs and scored against their sources:
>
> - `74_balance_sheet_indented_subitems` **41/42 → 42/42 PASS** — a document that becomes clean in the
> renderer the user opens.
> - `390_wide_data_appendix` **44/47 → 44/47**, failing exactly the three checks it failed at baseline. This
> is the document that refused the unscoped patch at 21:01 (44/47 → 43/47). On the scoped patch it does
> not move at all, which is what the predicate was written to buy.
>
> So the refutation that stopped the last run is answered, in Google, on both sides of the trade.
>
> **The gate was not asked, and that is the whole gap.** `score-slice` × 6 is ~28 minutes and the slot had
> 21 left when the second render landed. The expected answer is known and recorded: the patch fires on the
> same six narrow tables the unscoped one did, and the 04:24 slot measured `+0.03`–`+1.71` share@5 on them
> in LibreOffice — inside the 6.8 ratchet noise floor, outside the commit gate's zero tolerance. `rank.py`
> passed that engine; `regress.py --check` refused it.
>
> That leaves one decision for the next run, and it is a decision, not another attempt: land a patch that
> makes Google-clean documents out of `74` (and fires on `71`, `bus-timetable`, `price-list-2col-dense`,
> `341`, `306`, `320`, `325`, `342`, `303`) at a cost of 0.03–1.71 share@5 in a renderer the user does not
> open — or do not. If the answer is do not, the next lever is `60_text_column_right_edge`'s solo five, and
> the first thing it needs is one Google round trip on `302_radiology_report` to settle whether Google
> honours `w:jc` on a one-line paragraph before any extent-pinning is built.

## The txt

| | |
|:--|:--|
| Measured | **6.8 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 22:11 → running · 13 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 17 |
| Longest silence | **3.3 min** — from 22:11:11, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `#####` |
| build - compiling the engine | **5 min** | `#########` |
| other - not attributed to a tool | **4 min** | `########` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `relay: installing gate`
- `relay: corpus conversion for gate`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below. DO NOT land the unscoped cell-box patch - it is Google-refuted (390_wide_data_appendix 44/47 -> 43/47). Land the SCOPED one instead: git apply tools/p2w-bench/patches/18-displacement-CELLBOX-SCOPED-NARROW-TABLES-02DEC-relay.patch, build, corpus-convert --ensure -j 8 (1.5 min), score-slice x 6 (~28 min), rank.py, regress.py --check. Its Google proof is already done on both sides: 74_balance_sheet 41/42 -> 42/42 PASS, 390 unchanged check-for-check (FINDINGS/18-DISPLACEMENT-CELLBOX-SCOPED-TO-NARROW-TABLES-GOOGLE-CLEAN-ON-BOTH-SIDES-02DEC-relay.md). Expected blocker: the six narrow-table documents regress +0.03..+1.71 share@5 in LibreOffice, inside the 6.8 noise floor but outside the commit gate's zero tolerance - that is the decision the slot has to make, not a new idea. Second lead if refused: 60_text_column_right_edge solo five, one Google round trip on 302 first (FINDINGS/60_tB-02-SOLO-5-FIRE-UNDER-GOOGLE-HAS-NO-DEJAVU-02DEC-agentB.md).

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
