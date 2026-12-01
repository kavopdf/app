
  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
# P2W Fixer - Run Report

**02 Dec 2026 · slot 05:01 → running IST · 13 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - .txt age: measured 9.9 h ago vs nothing re-measures it on a schedule; run window: RUN.json says this run began at 05:01 vs TIMELINE.jsonl records the claim at 04:00, so the window was reset and the duration is short |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:01 | **lead** | 0/None | instrument fix committed (9a3843f0): score-slice.py now sets P2W_ENGINE_SRC=ROOT, so a score measures the working tree the corpus was converted from instead of a clone of committed HEAD. Proven: score |

## Why nothing moved, in this run's own words

> The class was `18_displacement` — worth 48.3 clean documents, the largest single check in the
> leverage table, and the only class in the repository with two patches carrying a Google proof that
> the current store still reproduces as their before-state. Both patches applied cleanly, the engine
> built, the corpus converted, and I read the construct back out of the `.docx` bytes before spending
> a score: 412, 416 and 74 carry the exact `w:pgMar w:top` values the 02 Dec run measured, so the
> change reached the output.
>
> It then died at the score, and not for the usual reason. The scorer and the converter disagreed
> about which engine they were building. `corpus-convert.py` runs the compiled engine in the working
> tree. `p2w.py`, which `score-slice.py` drives, takes its engine from a clone of committed HEAD —
> and it re-converts the corpus from that clone, so it throws an uncommitted patch away as well as
> scoring the wrong engine. Four slices, each one building the clone, each one measuring nothing.
>
> That is the mechanical reason two hundred and eighteen attempts have produced no kept change: the
> step that would earn the commit could never see the change it was meant to measure. I fixed it in
> `score-slice.py` and proved the fix by watching the same command build from the working tree
> instead of the clone.
>
> What I would do differently: read `p2w.py`'s engine source before applying a patch, not after four
> slices. What the next run must do: build the engine, convert, record the manifest, then score — in
> that order — and the two displacement patches are already sitting in `tools/p2w-bench/patches/`
> with their proof attached.

## The txt

| | |
|:--|:--|
| Measured | **9.9 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 05:01 → running · 13 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 34 |
| Longest silence | **6.8 min** — from 05:02:13, after `testing the four-step order end to end` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `##################` |
| report - the report and the chain | **1 min** | `###` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `18_displacement -> lead`
- `testing the four-step order end to end`
- `score-slice: slice 1 starting, 155 to go`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below. 302_radiology_report is a 60_text_column_right_edge document, not 53: its stored row was stale. Next run: check 53 after any face rename on 313/316/321/370, and 53 reads the .docx so it needs no Google trip. 59-C (check-side, worth 15.1 clean) is still the largest unlanded move.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## What landed, and the one order the next run needs

**Committed** — `score-slice.py` now sets `P2W_ENGINE_SRC=ROOT`. It changes no document, so the gate
passes on it unchanged, and it is the step where every uncommitted engine change has been dying:
`corpus-convert.py` converts the working tree, `p2w.py` scored a clone of committed HEAD and
re-converted the corpus from it. Proven by the same command printing
`engine -- building from /scratch/work/CS` / `local tree, not syncing to origin` where it printed
`/scratch/work/p2w/repo` before. Detail: `FINDINGS/SCORER-BUILT-COMMITTED-HEAD-NOT-WORKING-TREE-FIXED-02DEC-fixer.md`.

**The lead, with the expensive half already done.** Both Google-proven `18_displacement` patches
applied cleanly at HEAD, built in 34 s, converted 214/214, and the construct was read back out of
the bytes before any score was spent: `412_page_labels_roman` `w:pgMar w:top="1227"`,
`416_many_tiny_pages` `"1790"`, `74_balance_sheet_indented_subitems` `"1190"` — the same three
values the 02 Dec run measured. Their Google proofs are 40/42 to 42/42, 40/42 to 42/42 and 41/42 to
42/42. The engine patch is reverted so the tree is clean; the patches are in
`tools/p2w-bench/patches/`.

**The order, which is the whole finding.** With the fix in place, `p2w.py` rebuilds the engine
inside its own pass, which makes the compiled class newer than every `.docx`, so it treats all 213
as stale and spends the slice re-converting. So:

    build-engine.sh                  # engine first
    corpus-convert.py --ensure -j 8  # then the .docx, all newer than the class
    corpus-changed.py --record       # then the manifest
    score-slice.py                   # nothing stale; the slice measures

**Measured, not inferred.** Running exactly those four in that order, one 240 s slice moved the
corpus from 58 measured documents to 111 — 53 documents in one slice, where four slices in the wrong
order had moved it by zero. The remaining 102 did not fit the slot; two more slices finish it, then
`rank.py`, `txt_rank.py`, `regress.py --stamp`, commit.
