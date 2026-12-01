# P2W Fixer - Run Report

**01 Dec 2026 · slot 09:30 → 09:42 IST · 12 min**

> No change was kept this run. Two agents came back with measured work and both findings are committed;
> the reason neither is a kept attempt is a measurement cost, and it is written down below.

## Progress

| Check-instances passing | **8494** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **517** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 3 vs ATTEMPTS.json history 2; subagents: 2 deployed vs no FINDINGS filename carries T12--01, 18-D-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `t12_word_invention` - taken from the pending list (59 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `t12_word_invention` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 09:29 | **lead** | 1/214 | annotationRuns narrowed to FreeText/Stamp allow-list + drawnByAppearance dedupe on FreeText; measured .txt 209->210 clean of 214, 600 t12 83->0, 0 worse, google_safe clean; NOT committed - PdfToWord i |
| 09:39 | **lead** | 0/214 | code reading + local measurement: the emitted ask already sits on the PDF baseline to 0.02 pt (71 matched runs, 3 solo-18 docs), so no local instrument can price a page-top fix; the displacement these |
| 09:41 | **lead** | 1/214 | independent verification, different instrument: verify_txt.py run directly on the two files the agent returned for 600 - unpatched 8/12 applicable, 7 passed, FAIL, t12 source=785 txt=83; patched 8/12 |

## Why nothing moved, in this run's own words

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
>
>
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
>
>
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
>
> Accounts share 100% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 90% of their significant words - **the same blocker, named twice** (the cut is 50%).

Accounts share 90% of their significant words - **the same blocker, named twice** (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **1.1 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `T12--01` | T12-ANNOTATION-NARROWED-01DEC: rebuilt the annotatio | 09:40 | - | not recorded |
| `18-D-01` | 18-DISPATCH-01DEC: 18_displacement code reading + 3- | 09:40 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 09:30 → 09:42 · 12 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 32 |
| Longest silence | **8.0 min** — from 09:31:38, after `deploying the second agent: 18_displacement mechanism` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| fix - diagnose and change the engine | **8 min** | `###############` |
| report - the report and the chain | **3 min** | `#######` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 29 item(s) you can close - run pending.py and take them in its order before the class below. apply PATCHES/ANNOT-CONTENTS-PRINTING-ONLY-01DEC.patch, build, convert --force, then START score-slice.py BY MINUTE 10 - a fresh pod pays 43 min for 213 docs and the store is not in git

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## What this run did

Two agents, both deployed before this run's own attempt, and both came back with something the next run
can use.

### Angle 1 - `t12_word_invention`: the annotation patch, rebuilt, narrowed, measured

The previous run measured this fix twice and lost it with its sandbox. An agent rebuilt it from the engine
source, narrowed it to two rules, and measured it corpus-wide on the `.txt` leg.

`PdfToWord.annotationRuns`: (1) an annotation has words of its own only when a reader paints them -
allow-list `FreeText`/`Stamp`, the same allow-list `verify_txt.py`'s `glyph_truth()` already reads its
source truth with, so writer and instrument now agree on what an annotation prints; (2) do not hoist what
the annotation's own `/AP /N` already drew - `drawnByAppearance`, the test the form-value loop next door
has carried since 21 Nov, applied to `FreeText` only because a `Stamp`'s `/Contents` is a caption the
`.docx` must keep exactly for `50_annotation_text`.

Measured: 209 clean of 214 before, 210 after, one document changed in either direction, none worse. The
document is 600_reviewed_invoice_with_annotations, where `t12_word_invention` goes from 83 invented
characters to 0 and it passes all 8 checks it was given. One door at a time on 600: allow-list alone
leaves t12 at 30, dedupe alone at 53, both together reach 0 - a conjunction, as the 28 Nov finding said.
A census of all 214 corpus PDFs finds exactly one document carrying any annotation `/Contents`;
`google_safe.py --corpus --check` exits 0.

### Angle 2 - `18_displacement`: the prize, and why no local instrument can price it

The largest open class (48.8 clean documents of leverage). The agent read the engine and measured three
documents that fail `18_displacement` alone, and the result refutes the cheap version of the fix: the
ask the engine writes already sits on the PDF's own baseline to 0.02 pt (71 matched runs across 3
documents, max |dy| 0.180 / 4.280 / 5.100), so a local comparison cannot price a page-top change at all
- the change is invisible until Google renders it. What those documents do carry locally is displacement
inside the rows: +4.28 pt on 72's header and +1.70 pt per row on a 17.00 pt grid, +5.10 worst on 403.

It named the two construct sites, both in `DocxWriter`: an empty spacer paragraph whose height is a
`w:line` with `lineRule="exact"` (6186-6199), where the engine's own comment records that Google lays
about 21.6 % of the ask; and `w:before` on a sheet's first paragraph (4521-4533, duplicated in
3638-3646, 4187-4195, and both page-break paths 3690-3696 / 4604-4610). The rule that would fix both: a
drawn vertical distance is never written into a line box and never onto a sheet's first paragraph - carry
whole lines of it at the page's own measured pitch and the remainder in `w:before`, which Google honours
1:1.

The open question it leaves, and it is the one that decides the size of the prize: whether Google's page-1
drop is as large as the drop it measured after a hard page break (0.33 of 55.15 pt). That needs a Drive
render, not a local one.

### Independent check of the agent's number

I did not take the agent's harness as the measurement. `verify_txt.py`, the repo's own instrument, run
directly against the two `.txt` files it returned for 600: the unpatched one is 8/12 applicable, 7
passed, FAIL, `t12_word_invention source=785 txt=83`; the patched one is 8/12 applicable, 8 passed,
PASS. Same document, same source, two instruments, one answer.

## Why the annotation fix is a lead and not a kept attempt

`PdfToWord.java` is inside the docx fingerprint; `corpus-convert.py:134` excludes only `TxtWriter.java`.
Applying it un-stamps all 213 docx rows, `measure_gate.py` stops saying READY, and the commit hook
refuses - correctly. Landing it needs the full docx re-score plus a Google pass on 600, about 40 minutes
this slot did not have after two agents. The patch and its numbers are committed to
`FINDINGS/annotation-narrowed-01DEC.patch` and `FINDINGS/T12-ANNOTATION-NARROWED-MEASURED-01DEC.md`, and
the 18_displacement reading to `FINDINGS/18-DISPATCH-01DEC.md`.

I did not re-implement the annotation rules inside `TxtWriter` to earn a txt-only commit. It would pass
the gate and it would be false: the `.docx` would still carry the 30 characters no page paints, so the
two formats would describe different documents.

## The gates, checked first, as the prompt asks

`regress.py --check` PASS - nothing worse in either format, table matches this engine
(a05b20eb05fe0fc8). `measure_gate.py` READY, docx 213/213 scored, 1 exempt, 0 blocking. Neither gate is
what stopped this run; the cost of a legitimate measurement is.

## Next run

1. Apply `FINDINGS/annotation-narrowed-01DEC.patch`, run the docx pass, record `--moved 1 --outcome kept`.
   Do not rebuild it a third time.
2. `18_displacement`: the local instrument is exhausted - the ask is already on the baseline. Either
   render one solo-18 document's page 1 through Drive and read the actual drop, or take the row pitch
   (+1.70 pt per row on a 17.00 pt grid) which is visible locally and therefore priceable.
