# P2W Fixer - Run Report

**30 Nov 2026 · slot 17:23 → running IST · 12 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 213 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - kept change: 1 code commit(s) in this window, first: findings: the annotation hoist invents 83 chars  vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; .txt age: measured 8.8 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (57 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |


## Why nothing landed, in this run's own words

**Not blocked. Out of slot.** The finding is complete and measured; the pass that would let it be
committed does not fit the 20 minutes this run had left after diagnosing.

`PdfToWord.java` hoists every annotation's `/Contents` into the page as a body paragraph at the top.
On `600_reviewed_invoice_with_annotations` - **the only document in the 214 that carries annotation
`/Contents` at all**, by a PyMuPDF scan of every corpus PDF - that printed three blocks of text the
page never drew, and printed two of them a second time (the stamp's `/AP` draws "APPROVED" and the
hoist printed "Approved"; `drawnByAppearance()` compares case-sensitively, so it missed the duplicate).

Measured with `verify_txt.py`, engine rebuilt twice from HEAD with only the patch differing:

| document | unpatched | patched |
|:--|:--|:--|
| `600_reviewed_invoice_with_annotations` | 7/8 applicable, **FAIL** `t12_word_invention` 83 surplus chars | **8/8 applicable, PASS** |
| 4 form documents + 3 stamp documents | - | `.txt` byte-identical |

**Blast radius is one document**, proven by conversion rather than argued: no other corpus PDF has a
non-widget annotation, and `drawnByAppearance()` returns false immediately when the appearance list is
empty. Build 27 s, convert 3.8 s.

It did not land because `PdfToWord.java` is in both engine fingerprints: `regress.py --check` refuses
until `benchmarks/RANKING.csv` has been written by a pass on the patched engine, and `p2w.py`'s own
note measures that pass at "~39 min of conversion at 11 s/document plus ~15-20 min of measurement" on a
pod capped at 1.05 cores (parallelism measured at 1.10x). 55-60 minutes that must start at minute 5.

**The patch is parked, not lost:** `tools/p2w-bench/FINDINGS/annotation-hoist-600-182900-a7c1.patch`,
with the full measurement beside it. Next run: apply it at minute 5, then start the pass.

**A falsification caught a real error in my own method.** The stored corpus in `/scratch/work/p2w/out`
is stale relative to HEAD: rebuilding HEAD unpatched and converting `01_stamp_rotated_15deg_upright`
produced a `.txt` that differs from the stored one by a moved line. My first no-regression sweep
compared patched output against that stored corpus and reported three stamp documents as CHANGED. They
were not - the diff was already there before my patch. The comparison that counts is
unpatched-vs-patched on the same build, and that is what the table above reports.

### The run before this one said

> # Why nothing was kept, in this run's own words
>
> **The per-table unruled snap was built, converted across all 214 documents, and fully scored - every one of the 213 scored - and then refused by `rank.py` for 9 documents worse. I measured the refusal instead of accepting
> it, and the refusal is the instrument.**


## The txt

| | |
|:--|:--|
| Measured | **8.8 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |


## Subagents

**Zero deployed, and the measured cost is why.** `BLOCKERS.md` records `delegate_task` blocking a
scheduled run every time it has been tried, most recently 2026-11-30 06:25, with the wall clock
measured: 27, 38.7, 30.6 and 49 minutes. A blocking agent at minute 3 of a 90-minute slot is how the
last three runs made one attempt and landed nothing. This run chose the engine instead and says so
rather than spending 30 of its 40 working minutes waiting.


## Timing

| | |
|:--|:--|
| Slot window | 17:23 → running · 12 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 19 |
| Longest silence | **4.8 min** — from 17:30:17, after `relay: 600 txt 7/8 FAIL -> 8/8 PASS; sweeping the other annotation/for` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 1 parked, with the evidence to re-open them |
| Still a wall | the agent returned an empty list of usable numbers - 57 of 213 documents scored in 1495 s, nothing measurable; |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#####` |
| build - compiling the engine | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **1 min** | `##` |
| report - the report and the chain | **5 min** | `#########` |
| other - not attributed to a tool | **2 min** | `#####` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `relay: pending list + classpick`
- `relay: investigating txt t12_word_invention (5 docs failing)`
- `relay: measuring annotation-hoist hypothesis (doc 600 vs 50_annotation_text)`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |


## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |


## Next run

1. `git apply tools/p2w-bench/FINDINGS/annotation-hoist-600-182900-a7c1.patch` **at minute 5**.
2. `python3 benchmarks/p2w.py --budget 250 --force` - two or three chunks, beating before each. Do not
   investigate anything until it finishes.
3. `python3 tools/p2w-bench/regress.py --check`; if it passes, commit the engine and the table together.
   Expected: 600 improves (three stray paragraphs leave page 1), 213 documents unchanged.
4. The `.txt` table is 8.8 h stale and nothing re-measures it on a schedule - `txt_gate.py --score 214`
   costs about 5 minutes and clears the self-check row.


---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*