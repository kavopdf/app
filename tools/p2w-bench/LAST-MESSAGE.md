# P2W Fixer - Run Report

**05 Dec 2026 · slot 05:18 → 05:55 IST · 36 min**

> No document moved. The `.txt` leg stopped being unmeasured, and the gate lost one of its three refusals.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **4123** of 4372 (94.3%) on 100 documents |
| Check-instances still failing | **249** |
| Kept attempts vs documents clean | **8** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 11.6 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **44** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.23%** — mean 6.71 → 7.67 |
| Regressions | **79** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **100** re-measured on this engine - **136** of the 236 scored are still on an older engine, and **43** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **3** run(s) for the 136 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **31** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (54 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:59 | **lead** | 0/244 | Re-measured the whole `.txt` leg on the engine in the tree (244 documents, 33 s): 0 newly clean, 0 newly failing, 244 unchanged. Earned the `.txt` engine stamp the last two runs said could not be earned alone. |

## What moved, in this run's own words

**No document moved. The `.txt` leg stopped being unmeasured, which is a different thing and the
thing that was blocking every commit.**

The last report closed with a claim about the stamp:

> The stamp is earned only by `regress.py --stamp`, which refuses while any format in scope is
> unmeasured, so a both-scope change can never stamp its `.txt` half without also re-measuring
> the `.docx` half.

The first half is right. The conclusion is not: `regress.py --stamp` takes `--only`, and
`--only txt` refuses on the `.txt` half alone. Run against a table that has actually been
re-measured, it stamps:

    restamp_txt.py --run --budget 250      # 244 scored in 33 s
    restamp_txt.py --report                # 0 newly clean, 0 newly failing, 244 unchanged
    restamp_txt.py --apply                 # RANKING-TXT.csv written, baseline KEPT
    regress.py --stamp --only txt          # stamped txt to engine d9851b5a9c18b3a3

`txt/ENGINE-STAMP.json` went from `6a6b1c4d` to `d9851b5a` - the engine in the tree - and the
gate's `ENGINE CHANGED (txt)` refusal is gone. The refusal set before and after differs by that
one line and nothing else; the three `t13_amount_columns` regressions are still there, still
counted against the same baseline, because the baseline was kept rather than re-based.

### The three regressions are on the current engine, not stale

The stamp was old, so it was worth asking whether the three failures were an artifact of it. They
are not: on `d9851b5a` the re-measure prints **0 newly clean, 0 newly failing, 244 unchanged**.
All three fail today. That is what makes the gate's `txt : 3 REGRESSION(S)` line survive the
re-measure, and it is why this run does not claim the `.txt` leg is green - it is *measured*, not
*clean*.

### `416_many_tiny_pages` had no `.txt`, and converting it has a side effect

`--apply` refused at first with `416_many_tiny_pages errored (missing pdf or txt)`. The document
is exempt from the `.docx` measure, so `corpus-convert.py` never wrote it - and that meant it had
no `.txt` either, while `RANKING-TXT.csv` carried a row for it reading 9/9 passed. A pass it never
earned.

`ConvertOne` on the 300-page PDF writes both halves in seconds (`pages=300 paragraphs=900`). The
`.docx` it wrote then added a refusal that was not there before:

    REFUSED - a construct Google ignores has spread:
    w:drawing: 14034 instances, the mark is 13983
    wp:anchor: 14034 instances, the mark is 13983
    w:before-any: 22641 instances, the mark is 22595
    w:spacing-letter: 406 instances, the mark is 397
    w:spacing-letter: 27 documents carry it, the mark is 26

The deltas are the document itself, and the `.docx` population the marks were re-based on is 243
with 416 exempt. Removing the `.docx` this run had just created - a file minutes old, nothing
pre-existing touched - returned `google-safe : SKIPPED`, identical to HEAD, and kept the `.txt`.
So the correct shape for an exempt document is **a `.txt` without a `.docx`**, and
`corpus-convert.py` should skip the `.docx` for an exempt document while still emitting the
`.txt`. Anyone who converts the corpus cold will re-create it and inherit that refusal.
`FINDINGS/TXT-STAMP-IS-EARNED-INDEPENDENTLY-05DEC-relay.md`.

### What is still blocking the gate, said plainly

1. `ENGINE CHANGED (docx)`: `RANKING.csv` is on `070054f9`, the tree is `80af8cbf`. This needs the
   43-minute `score-slice.py` loop on a pod that has converted the corpus; 0 of 243 were scored
   here and the slot did not have the 43 minutes after the stamp work.
2. The three `t13_amount_columns` regressions. The previous run's agent built a reflow that clears
   two of three without paying `t02_position` - and shipped no patch file, only a description, so
   it has to be written from the description. That is the next run's first move and it is a
   written change, not a measurement problem.

Neither is caused by this run's change.

## The txt

| | |
|:--|:--|
| Measured | **11.6 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **217** (91.9%) |
| Failing at least one check | **19** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

**One deployed, at minute 12, and it earned its slot but not its shape.** It was given the
`18_displacement` lead (worth 52.9 newly-clean documents, the largest single lever in the table)
and told to produce a measured patch. It came back with the right answer and no measurement:

* the `cellBaseY / rowTopPagePt` hypothesis as written in the brief is **not** the defect - that
  block is per-line and correct; the whole-row charge is the 27 Nov rule that raises `w:before` to
  `rowHeightTw - cellBoxTw` and fires even when the cell's baseline was already placed from the
  page;
* instrumented on a 24-document sample: the rule fires on **892 of 1,806** table cells and moves
  the baseline by a median 1.6-3.2 pt, worst 3.68 pt, on 12 of the 13 documents that fail the
  check;
* a patch that pays the row's shortfall as an empty trailing paragraph instead of a `w:before`
  offset - and **no after-measurement on any document in any renderer**.

It is recorded as a lead, not a change: unmeasured, so it is not landed. It also cost 25 minutes
inline - the delegation ran inside the turn rather than in the background, which is 25 of this
slot's minutes spent waiting and the reason there was no second agent and no second attempt. A
run that deploys at minute 0 and works its own angle beside it gets this and its own attempt too.

## Timing

| | |
|:--|:--|
| Slot window | 05:18 → 05:55 · 36 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 36 |
| Longest silence | **25.9 min** — from 05:22:45, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `##` |
| build - compiling the engine | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **26 min** | `################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **2 min** | `##` |
| other - not attributed to a tool | **2 min** | `##` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `relay: fetching corpus`
- `relay: installing jdk`
- `restamp_txt: re-measuring the .txt leg on the current engine`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/TXT-STAMP-IS-EARNED-INDEPENDENTLY-05DEC-relay.md - the `.txt` leg is measured and stamped now, so the only engine-stamp blocker left is the `.docx` one. FIRST MOVE, and it needs the whole slot: `score-slice.py` until DONE (0 of 243 scored, ~43 min), then `rank.py`, then `regress.py --stamp --only docx` - that clears `ENGINE CHANGED (docx)` and leaves the three `t13_amount_columns` regressions as the only refusal. SECOND: write the t13 reflow from FINDINGS/T13-AMOUNT-COLUMNS-05DEC-agent.md (it ships no patch, only a description: `placeRow` / `rowFloor` / `forwardRow`, pull the label left rather than push the figure right, apply only if the whole deficit can be given). THIRD: FINDINGS/18-WHOLE-ROW-CHARGE-0CXE2G04878RY9AA-05DEC-agent.md - the whole-row charge is measured (892 of 1806 cells, 1.6-3.2 pt) and the diff is written, but its after-state is not; apply it and score it in the same pass as the docx stamp. ALSO: `corpus-convert.py` should skip the `.docx` for an EXEMPT document and still write the `.txt`.

> **1 item(s) parked** - each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
