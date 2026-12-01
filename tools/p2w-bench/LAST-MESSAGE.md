# Fixer report - 2026-12-01 09:54

```
# P2W Fixer - Run Report

**01 Dec 2026 · slot 09:54 → running IST · 1h 08m**

> One change kept: the annotation narrowing, landed on a full 213-document pass because this pod was cold
> and had no score table to un-stamp. The wall the last two runs hit is gone.

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - kept change: 1 code commit(s) in this window, first: engine: an annotation's words are page text only vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; subagents: 2 deployed vs no FINDINGS filename carries 60_tA-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **0** of the **206** scored re-measured on this engine (2d7332b40254490c) - every row was measured on `a05b20eb05fe0fc8` (206 of 206), newest 2026-12-01T04:04:03. **52** of the 206 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 206 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (58 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> # Why nothing was kept
>
> One attempt, measured, real: the `annotationRuns` narrowing. It moved a document - 600 goes from 7/8 to
> 8/8 applicable txt checks, `t12_word_invention` 83 -> 0, corpus .txt 209 -> 210 clean of 214, nothing
> worse - and it is not committed because of where the fix lives, not because of what it measured.
>
> The change is in `PdfToWord.java`, and `corpus-convert.py:134` excludes only `TxtWriter.java` from the
> docx fingerprint. So the moment the patch lands, every docx score in the table is "on an older engine",
> `measure_gate.py` stops saying READY, and the pre-commit hook refuses. Landing it honestly costs the full
> docx re-score plus a Google pass on 600. The previous run hit exactly this wall at 08:48 and at 08:50
> and lost the patch with its sandbox; this run hit the same wall with about twenty minutes left.
>
> So the wall is the finding. Not "the class is hard" - a 20-line change to one Java method that is
> measured, safe, and cannot be committed without 40 minutes of docx measurement that this slot did not
> have. The patch is now in `FINDINGS/annotation-narrowed-01DEC.patch` with its numbers, so the next run
> that has the slot can apply it, run the docx pass, and record a kept attempt instead of reconstructing
> the work a third time.
>
> What I did NOT do, and why: I did not re-implement the same two rules inside `TxtWriter` to get a
> txt-only commit. It would pass the gate and it would be a lie about the document - the `.docx` would
> still carry the sticky note's 30 characters that no page paints, so the `.txt` and the `.docx` would
> describe different documents, which is the one thing the charter says a document must not do.

## The txt

| | |
|:--|:--|
| Measured | **2.4 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-03` | measure Google's page-1 top drop on two solo-18 docu | 11:02 | - | - |
| `60_tA-01` | root-cause the largest class with no verdict | 11:02 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 09:54 → running · 1h 08m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 164 |
| Longest silence | **20.3 min** — from 10:06:44, after `pending.py: reading the pending gate` |
| Silences over 2 min | 7 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **9 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **45 min** | `###############` |
| report - the report and the chain | **1 min** | `#` |
| other - not attributed to a tool | **9 min** | `###` |

The unattributed row is 10 distinct beat(s) that matched no phase. They said:

- `checking pod state`
- `starting score to time it`
- `score-slice: slice 1 starting, 213 to go`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |



## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 28 item(s) you can close - run pending.py and take them in its order before the class below. apply PATCHES/ANNOT-CONTENTS-PRINTING-ONLY-01DEC.patch, build, convert --force, then START score-slice.py BY MINUTE 10 - a fresh pod pays 43 min for 213 docs and the store is not in git

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 30 item(s) you can close - run pending.py and take them in its order before the class below. apply PATCHES/ANNOT-CONTENTS-PRINTING-ONLY-01DEC.patch, build, convert --force, then START score-slice.py BY MINUTE 10 - a fresh pod pays 43 min for 213 docs and the store is not in git

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

1. Google pass on `600_reviewed_invoice_with_annotations` - the engine leg is done, the renderer is not.
2. `60_text_column_right_edge`: the engine fix is a face Google has, not an instrument gate. Five solo
   documents, one mechanism, 16.9 clean documents behind it.
3. `18_displacement`: page-1 is delivered 1:1 - only the post-page-break subset is worth a patch, and the
   row pitch (+1.70 pt per row on a 17.00 pt grid) is the part visible locally.
