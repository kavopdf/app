# P2W Fixer - Run Report

**07 Dec 2026 · slot 02:56 → running IST · 1h 33m**

> No change was kept this run. The numbers below say what was tried.


## What landed this run

**`ecc5c1fc` - the google-safe mark held the PREVIOUS engine's numbers, and it was refusing every
commit.** On a clean clone of HEAD, `regress.py --check` refused on `w:before-any` in five documents;
`scope.py` scopes a clean tree to the last engine commit, so the refusal was a `docx` one and **no run
behind this one could have landed a .docx change either.**

Cause, measured by building the previous engine (`53cf3289^`) and running it over the twelve documents
that differ from the mark: the mark held the PREVIOUS engine's counts for seven of them
(`312_affidavit` 80, `352_certificate` 69, `69_two_col` 84, `delivery-challan` 82, `eq-inline-01` 42,
`property-tax-receipt` 117, `08_two_overlapping` 30) - the 06 Dec re-base read a stale `out/` and
stamped the old bytes with the new engine's hash. The tick commit **lowers** all seven; the other five
are stale from an engine older than that and are identical on both. Two `ConvertAll` runs are
byte-identical, so the corpus is not the nondeterministic side. Total 22682 -> 23016 (+442 stale-low,
-105 stale-high), and `regress.py --check` then PASSES on the unchanged tree.

**The patch in hand that did not land: the text-box hoist.** Ported from the 04 Dec census, compiled,
converted over the whole corpus and scored 243 of 243. It works - the boxes go (25 -> 0 on
`65_two_col`) and every source character stays (6 documents / 98 characters missing, the same six and
the same 98 as HEAD). Four defects were found by measuring and fixed in the port: recursion through
`anchorBox` (JVM out of memory, no file written), the `columnPage` early return skipping the flush
(103 + 72 characters), the duplicate drop reading the box's own markup and the budget guard's second
pass (14 + 7 characters), and equations drawn one box per glyph.

It is not committed: **12 documents are worse on `share@5`** - `legal-lineno-table-04` 0.00 -> 15.18,
`eq-display-02` 9.54 -> 21.10, `11_stamp_with_signature_image` 2.77 -> 12.70, `eq-matrix-05`
25.79 -> 34.38, `eq-inline-01` 6.16 -> 13.04, `04_stamp_180deg_upside_down` 0.00 -> 5.08,
`311_fir_police_form` 5.59 -> 9.67, `03_stamp_vertical_90deg` 23.28 -> 27.09,
`69_two_col_legal_numbered_clauses` 2.53 -> 6.31, `05_round_company_seal_curved_text` 0.19 -> 2.60,
`08_two_overlapping_stamps` 0.11 -> 2.34, `331_pid_diagram` 0.00 -> 0.68. Five of the twelve are
stamps, which must never be hoisted - a stamp is a mark on the paper, not a line of the flow - and the
hook cannot yet tell `stampBox` from `anchorBox`. The patch is committed as a file
(`FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch`), not left in a stash that dies with the sandbox.

The proxy is structurally the wrong instrument for this class: LibreOffice honours `wps:txbx` and
Google drops it, so the change can only look worse on the gate and better in the renderer the user
opens (04 Dec census: 42/42 in Google against 35/42 without it). `probe.py` is the Google instrument
and it cannot reach Drive from this sandbox - `sarvam_tools` here exports `call_raw` only.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **62** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **35** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 107 documents |

## Progress

| Check-instances passing | **9646** of 10283 (93.8%) on 236 documents |
| Check-instances still failing | **637** |
| Kept attempts vs documents clean | **4** classes with a kept attempt, **62** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 62 were scored on the full 47-check set; the other 48 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - .txt age: measured 10.9 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       62 clean of 236 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **62** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (53 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:27 | **reverted** | 3/243 | textbox hoist ported from the 04 Dec census: boxes go, every source character stays (6 docs / 98 chars missing, identical to HEAD), but 12 documents regress on the LibreOffice proxy (worst legal-linen |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> > One patch was in hand and it was the whole job: `patches/whole-row-charge-paid-below-baseline-05dec.patch`,
> > pending item 3, verified on one document by the 06 Dec run and never landed because the corpus pass it
> > needed had never been done on a single engine. This run paid that pass: patch applied, engine compiled,
> > **244 documents converted and 243 of 243 scored on engine `dbeb88f53cc9e7b5`** - the first single-engine
> > measurement of this patch in the ledger.
> >
> > It is a large proxy win and a net zero in the renderer that counts. `share5` falls on **40 documents**
> > (11 by 5 pt or more, **27 of them to under 1 %**) and rises on **6**: marksheet-subject-left-marks-right
> > 10.71 -> 17.93, 68_journal_wide_table_spanning 5.29 -> 9.60, salary-slip-corporate 2.45 -> 4.04,
> > 326_itr_computation 2.38 -> 3.81, purchase-order 14.34 -> 15.14, 600_reviewed_invoice 51.25 -> 51.95.
> > `rank.py` published it and `STATE.json` answered `REGRESSION: 1 document(s) worse than baseline`.
> >
> > In Google the same diff was already measured on 05 Dec over the 15 documents carrying fired cells:
> > `74_balance_sheet_indented_subitems` 41/42 -> **42/42**, `362_price_list_dense` **42/42 -> 41/42**, the
> > rest unmoved - including `price-list-2col-dense-right-aligned` and `bus-timetable-station-left-times-right`,
> > the two the proxy improves most. So the proxy's best rows are exactly the documents Google does not move,
> > and one clean document breaks. Rule 3 refuses it and "which documents become CLEAN" answers *none*.
> >
> > The patch is reverted and the tree is back on the HEAD engine; the corpus was re-converted on it and
> > `regress.py --check` PASSES. What the run bought is the measurement: 243 documents of before/after, six
> > named falsifiers for the next attempt, and a finding that says the 27 Nov whole-row charge is
> > load-bearing and that `share5` and `18_displacement` are not the same question for this construct.

## The txt

| | |
|:--|:--|
| Measured | **10.9 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 02:56 → running · 1h 33m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 229 |
| Longest silence | **11.9 min** — from 03:13:10, after `pending.py: reading the pending gate` |
| Silences over 2 min | 10 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `#` |
| build - compiling the engine | **35 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **46 min** | `###########` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **6 min** | `##` |

The unattributed row is 8 distinct beat(s) that matched no phase. They said:

- `gate mark corrected and committed; pushing, then the queue`
- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 183 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 54 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
