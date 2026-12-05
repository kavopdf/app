# Fixer report - 2026-12-05 06:02

```
# P2W Fixer - Run Report

**05 Dec 2026 · slot 06:02 → running IST · 1h 13m**

> No change was kept this run. The numbers below say what was tried.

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
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt age: measured 12.9 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  217 clean of 236 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  219 clean of 236 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **100** re-measured on this engine - **136** of the 236 scored are still on an older engine, and **43** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **3** run(s) for the 136 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `t13_amount_columns` - taken from the pending list (55 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `t13_amount_columns` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:14 | **lead** | 0/244 | TxtWriter placeRow reflow applied and measured on the whole .txt corpus: 2 newly clean (71_invoice_space_aligned_no_rules, table-inside-two-column-page), 0 newly failing, 242 unchanged. price-list-2co |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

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

## The txt

| | |
|:--|:--|
| Measured | **12.9 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **219** (92.8%) |
| Failing at least one check | **17** |
| Moved since the last commit | **2** improved, 0 worse |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 06:02 → running · 1h 13m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 175 |
| Longest silence | **24.1 min** — from 06:02:52, after `pending.py: reading the pending gate` |
| Silences over 2 min | 6 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **7 min** | `##` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **49 min** | `###############` |
| report - the report and the chain | **1 min** | `#` |
| other - not attributed to a tool | **10 min** | `###` |

The unattributed row is 17 distinct beat(s) that matched no phase. They said:

- `t13: testing PULL_MAX boundary`
- `restamp txt on patched engine`
- `restamp txt --force on patched engine`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 109 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
