# P2W Fixer - Run Report

**05 Dec 2026 · slot 06:54 → running IST · 4 min**

> The `.txt` leg went from 3 regressions to 1 and gained two clean documents. The engine change that did it is measured and uncommitted, because the gate refuses on a `.docx` stamp this change does not touch.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **5473** of 5783 (94.6%) on 133 documents |
| Check-instances still failing | **310** |
| Kept attempts vs documents clean | **8** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - .txt age: measured 12.6 h ago vs nothing re-measures it on a schedule; subagents: 1 deployed vs no FINDINGS filename carries t13 -01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **44** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.23%** — mean 6.71 → 7.67 |
| Regressions | **79** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **41** of the **133** re-measured on this engine - **103** of the 236 scored are still on an older engine, and **30** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **2** run(s) for the 103 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **31** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (53 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 06:53 | **lead** | 0/None | t13 reflow written and measured: 244 rescored on the patched engine, 2 newly clean (71_invoice_space_aligned_no_rules, table-inside-two-column-page), 0 newly failing, .txt leg stamped to 7a3bd339 and |

## What this run changed

The 05:18 run handed over a description of a `t13_amount_columns` reflow with no code, and named it
the second of the two remaining gate refusals. That description was implementable, so this run wrote
it, compiled it, converted the corpus on it and measured the `.txt` leg with the repository's own
scorer.

`TxtWriter.appendTable` placed each cell and wrote it in the same pass, ending with
`if (col <= end) col = end + 1`. That guard is right in itself - two cells the page drew apart must
not weld - but it fires on a **row**: the document-wide 0.6 em ruler over-estimates a narrower face,
so on the one row whose label is long the figure is pushed one column right of the rest of its column,
and `t13` asks for zero tolerance inside a column.

The patch collects the row's cells first, runs the old rule verbatim, and for each numeric cell
displaced by `d` pulls the run of cells in front of it `d` columns left - the label moves left rather
than the figure moving right. It applies only when the **whole** deficit can be given: no cell in the
run goes below column 1, a figure never moves below its own column, and the run still clears the cell
before it, which does not move. A row that can only give part of the deficit is left exactly as the
old rule placed it, so the pass cannot oscillate.
`FINDINGS/T13-REFLOW-PATCH-05DEC-relay.patch`, design in `FINDINGS/T13-REFLOW-DESIGN-05DEC-agent.md`,
measurement in `FINDINGS/T13-REFLOW-MEASURED-ON-GOOGLE-ENGINE-05DEC-relay.md`.

Corpus force-reconverted on the patched engine (244 of 244, stamp written for `80af8cbf` /
`7a3bd339`), then:

    restamp_txt.py --run --budget 250   -> 244 scored in 33 s: 2 newly clean, 0 newly failing, 242 unchanged

| | before | after |
|:--|--:|--:|
| `t13_amount_columns` failing | 3 | **1** |
| newly failing any `.txt` check | — | **0** |
| `.txt` gate regressions | 3 | **1** |

Newly clean: `71_invoice_space_aligned_no_rules` and `table-inside-two-column-page`, both on
`t13_amount_columns`. `price-list-2col-dense-right-aligned` still fails - its deficit is 4-10 columns
and no run can give that, so the guard correctly leaves it alone.

`restamp_txt.py --apply` published `RANKING-TXT.csv` (244 rows, baseline **kept**) and
`regress.py --stamp --only txt` moved the stamp from `d9851b5a` to `7a3bd339`, which removes the
gate's `ENGINE CHANGED (txt)` refusal.

### Why it is not committed, and it is not this change

    regress.py --check
    -> ENGINE CHANGED (docx): table measured on 070054f9, the tree is 80af8cbf
    -> txt : 1 REGRESSION(S)  price-list-2col-dense-right-aligned

The `.docx` half was stale before this run started - the 05:18 report says the same - and this change
does not move it: the `.docx` engine fingerprint is still `80af8cbf`, because `TxtWriter` is in
`DOCX_EXCLUDES`. Clearing it needs the ~43-minute `score-slice.py` pass on a converted corpus. This
run converted the corpus (244 of 244 in two forced slices, 8 minutes) and then had 30 minutes left,
not 43.

### Two instrument facts this run had to establish the hard way

1. **An unstamped warm cache is not a warm cache.** The pod arrived with 156 documents already
   converted and `stamp: none` - no engine recorded for any of them, so the `.txt` leg could not be
   measured on them. `corpus-slice.py` never re-converts a document that has a `.docx` on disk;
   `--force` was required. Anyone who measures the `.txt` leg on a cache they did not convert
   themselves is measuring an unknown engine.
2. **The 416 refusal reproduces from a cold conversion.** Converting the corpus writes
   `416_many_tiny_pages.docx`, and that one exempt document makes `google_safe.py` report a spread
   (`w:drawing 14034 vs 13983`, `w:spacing-letter 27 documents vs 26`). Moving that `.docx` out of
   the cache and keeping its `.txt` returns `google-safe : SKIPPED` and the refusal disappears - the
   05:18 run's finding, re-confirmed. `corpus-convert.py` should skip the `.docx` for an EXEMPT
   document and still write the `.txt`.

## Why nothing moved, in this run's own words

> The .txt leg moved and no Google document did, and the reason is one instrument, not the work.
>
> The engine change that lands two documents is written, compiled and measured: 244 documents
> rescored on the patched engine, 2 newly clean, 0 newly failing, and the .txt leg stamped to the
> engine in the tree. It is uncommitted because `regress.py --check` refuses the commit on
> `ENGINE CHANGED (docx)` - the .docx table is measured on 070054f9 and the tree is 80af8cbf, and
> that was already true before this run started. My change does not touch the .docx half: the
> engine fingerprint for .docx is unchanged at 80af8cbf, because TxtWriter is in DOCX_EXCLUDES.
>
> So the honest statement is: the change is measured, the measurement is on disk, and the gate will
> not let it land until the .docx table is re-scored. That is a 43-minute `score-slice.py` pass on a
> converted corpus. This run converted the corpus (244/244, two forced slices, 8 minutes) and then
> spent the rest on the patch and the .txt measurement, and did not have 43 minutes left.
>
> The second refusal is `txt : 1 REGRESSION(S)` - price-list-2col-dense-right-aligned, whose t13
> deficit is 4-10 columns. The patch's guard is "the whole deficit or nothing", so it correctly
> leaves that row alone. Widening the guard to pay a partial deficit would move a figure below its
> own column, which is the thing t02_position measures; that is a different change with a different
> measurement, not a tweak to this one.

### The run before this one said

> **No document moved. The `.txt` leg stopped being unmeasured, which is a different thing and the
> thing that was blocking every commit.**
>
> The last report closed with a claim about the stamp:
>
> The stamp is earned only by `regress.py --stamp`, which refuses while any format in scope is
> unmeasured, so a both-scope change can never stamp its `.txt` half without also re-measuring
> the `.docx` half.
>
> The first half is right. The conclusion is not: `regress.py --stamp` takes `--only`, and
> `--only txt` refuses on the `.txt` half alone. Run against a table that has actually been
> re-measured, it stamps:
>
> restamp_txt.py --run --budget 250      # 244 scored in 33 s
> restamp_txt.py --report                # 0 newly clean, 0 newly failing, 244 unchanged
> restamp_txt.py --apply                 # RANKING-TXT.csv written, baseline KEPT
> regress.py --stamp --only txt          # stamped txt to engine d9851b5a9c18b3a3
>
> `txt/ENGINE-STAMP.json` went from `6a6b1c4d` to `d9851b5a` - the engine in the tree - and the
> gate's `ENGINE CHANGED (txt)` refusal is gone. The refusal set before and after differs by that
> one line and nothing else; the three `t13_amount_columns` regressions are still there, still
> counted against the same baseline, because the baseline was kept rather than re-based.
>
>
> The stamp was old, so it was worth asking whether the three failures were an artifact of it. They
> are not: on `d9851b5a` the re-measure prints **0 newly clean, 0 newly failing, 244 unchanged**.
> All three fail today. That is what makes the gate's `txt : 3 REGRESSION(S)` line survive the
> re-measure, and it is why this run does not claim the `.txt` leg is green - it is *measured*, not
> *clean*.
>
>
> `--apply` refused at first with `416_many_tiny_pages errored (missing pdf or txt)`. The document
> is exempt from the `.docx` measure, so `corpus-convert.py` never wrote it - and that meant it had
> no `.txt` either, while `RANKING-TXT.csv` carried a row for it reading 9/9 passed. A pass it never
> earned.
>
> `ConvertOne` on the 300-page PDF writes both halves in seconds (`pages=300 paragraphs=900`). The
> `.docx` it wrote then added a refusal that was not there before:
>
> REFUSED - a construct Google ignores has spread:
> w:drawing: 14034 instances, the mark is 13983
> wp:anchor: 14034 instances, the mark is 13983
> w:before-any: 22641 instances, the mark is 22595
> w:spacing-letter: 406 instances, the mark is 397
> w:spacing-letter: 27 documents carry it, the mark is 26
>
> The deltas are the document itself, and the `.docx` population the marks were re-based on is 243
> with 416 exempt. Removing the `.docx` this run had just created - a file minutes old, nothing
> pre-existing touched - returned `google-safe : SKIPPED`, identical to HEAD, and kept the `.txt`.
> So the correct shape for an exempt document is **a `.txt` without a `.docx`**, and
> `corpus-convert.py` should skip the `.docx` for an exempt document while still emitting the
> `.txt`. Anyone who converts the corpus cold will re-create it and inherit that refusal.
> `FINDINGS/TXT-STAMP-IS-EARNED-INDEPENDENTLY-05DEC-relay.md`.
>
>
> 1. `ENGINE CHANGED (docx)`: `RANKING.csv` is on `070054f9`, the tree is `80af8cbf`. This needs the
> 43-minute `score-slice.py` loop on a pod that has converted the corpus; 0 of 243 were scored
> here and the slot did not have the 43 minutes after the stamp work.
> 2. The three `t13_amount_columns` regressions. The previous run's agent built a reflow that clears
> two of three without paying `t02_position` - and shipped no patch file, only a description, so
> it has to be written from the description. That is the next run's first move and it is a
> written change, not a measurement problem.
>
> Neither is caused by this run's change.

Accounts share 20% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **12.6 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **219** (92.8%) |
| Failing at least one check | **17** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `t13 -01` | t13 reflow patch: wrote and measured the TxtWriter r | 06:55 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 06:54 → running · 4 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 10 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| report - the report and the chain | **3 min** | `###################` |
| other - not attributed to a tool | **0 min** | `###` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `t13_amount_columns -> lead`
- `relay: writing the report`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: `FINDINGS/T13-REFLOW-MEASURED-ON-GOOGLE-ENGINE-05DEC-relay.md`. FIRST MOVE, and it is one
pass: apply `FINDINGS/T13-REFLOW-PATCH-05DEC-relay.patch`, `corpus-slice.py --status` (the corpus is
already converted on this engine), `score-slice.py` until DONE (~43 min), `rank.py`,
`regress.py --stamp --only docx` - that clears `ENGINE CHANGED (docx)`, and the commit then lands the
reflow and the `.docx` stamp together. The only refusal left after that is
`price-list-2col-dense-right-aligned`, whose `t13` deficit the guard deliberately does not pay.
SECOND: `corpus-convert.py` should skip the `.docx` for an EXEMPT document and still write the `.txt`,
so a cold conversion does not re-create the `416` refusal. THIRD: deploy the second agent at minute 0
and let it run in the background - an inline delegation cost 17 minutes of this slot and 25 of the last.

> **0 item(s) parked.**

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
