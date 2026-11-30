# P2W Fixer - Run Report

**30 Nov 2026 · slot 18:14 → running IST · 4 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 213 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - kept change: 3 code commit(s) in this window, first: findings: state the gate mechanism precisely ins vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; run window: RUN.json says this run began at 18:14 vs TIMELINE.jsonl records the claim at 18:01, so the window was reset and the duration is short |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (56 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:14 | **lead** | 0/1 | the parked annotation-hoist patch fixes t12_word_invention on 600 (7/8 -> 8/8 txt) but breaks verify_google 50_annotation_text on the same build (3/3 -> 1/3 docx): measured both directions, patch mark |

## Why nothing moved, in this run's own words

**Nothing landed because the one change that was ready to land turned out to be a trap, and I
measured that instead of shipping it.** The previous run's report ends with "Next run: apply it at
minute 5, then start the pass", pointing at `FINDINGS/annotation-hoist-600-182900-a7c1.patch`. I
applied it, rebuilt, converted the document and ran **both** instruments on the same build:

| instrument | unpatched | patched |
|:--|:--|:--|
| `verify_txt.py` (the `.txt`) | 7 of 8 applicable, **FAIL** `t12_word_invention` 83 surplus chars | 8 of 8 applicable, **PASS** |
| `verify_google.py` `50_annotation_text` (the `.docx`) | source=3 carried=3, **PASS** | source=3 carried=1, **FAIL** |

The patch is right about the `.txt` and wrong about the `.docx`. It skips annotation subtype `Text`,
and it makes `drawnByAppearance()` case-insensitive so `Approved` is suppressed as a duplicate of the
`/AP` glyphs `APPROVED` - while `50_annotation_text` compares case-**sensitively** and demands both
strings verbatim in `word/document.xml`. **Document 600 cannot be made clean by any engine change**
until someone rules on that check. The blast radius is measured, not inherited: I scanned all 214
corpus PDFs myself and exactly one carries a non-empty non-Link/Widget annotation `/Contents`
(`600`, 3 strings).

Had I followed the instruction, the slot would have gone to a 54-minute pass that could only have
produced a regression. The patch file now carries a DO-NOT-APPLY header so the next run cannot make
the same trip, and `FINDINGS/annotation-hoist-REFUTED-BY-CHECK-50-30NOV-fixer.md` carries the table.

### The two big classes are structurally blocked, and that is why no second attempt was started

- **`18_displacement`, 26 documents fail it and nothing else.** `FINDINGS/18-DISPLACEMENT-CENSUS-26-SOLO-ROW-HEIGHT-29NOV-agent.md`
  cross-tabs the two stores: of the 111 documents that fail it in Google, **69 pass it in LibreOffice
  on the identical bytes**. The displacement is created by Google's row layout, not by the writer, and
  the commit gate measures LibreOffice. The lever with the best Google evidence (the section top
  margin, proven 37/42 -> 40/42) returns untouched on **100%** of the solo set, because all of them
  are single-page documents and the patch guards on `pages.size() < 2`. The one proven writer-side
  fix yields **2 documents**. There is no change here that a 50-minute pass could certify.
- **`600_reviewed_invoice_with_annotations`** is blocked by the check contradiction above - 1 document,
  and no engine change reaches it.

The remaining `.txt` defects are all in `PdfToWord.java`, which owns both formats: a change there
invalidates the `.docx` cache and needs the full 50-minute pass. The falsification did not finish
until well past the midpoint of the slot, and guessing at a layout change with 82 documents already in
regression debt is how a slot turns a finding into a second regression.

### What I did land, and it is a measurement, not a claim

- The refutation above, with the before/after table for **both** instruments on the same build.
- A **fresh full `.txt` measurement** - the self-check has been flagging it as 9.2 h stale and
  "nothing re-measures it on a schedule". It is now current: **214 scored, 209 clean (97.7%), 5
  failing**, and `RANKING-TXT.csv` was rewritten with the ratchet reporting no document worse.
- A root cause for the smallest open `.txt` class: `601_fillable_admission_form` fails
  `t01_word_accuracy` at 97.6% because **exactly two glyphs are missing from its `.txt`, both the
  standalone digit `3`** at x=48.9, y=326.5 and 346.5 - list markers drawn at the left margin ahead of
  "Class X / Class XII marksheet". Its `.docx` text is complete. That is a one-document, two-glyph
  target for the next run, not a class.

### The self-check's two disagreements, answered

1. **"code commit(s) in this window ... vs ATTEMPTS.json has no kept record."** The commits are
   `FINDINGS/` prose and run state. No engine file changed - `git status` on `app/` is clean and
   `regress.py --check` passes on this tree. There is nothing to keep, so nothing is recorded as kept.
2. **"RUN.json says this run began at 18:14 vs TIMELINE.jsonl records the claim at 18:01."** A second
   fixer claimed the slot at 18:14 and reset `ROUND.json`; my rebase kept its claim record. The
   timeline's 18:01 is the real start of this run's work, and the header's "3 min" is that reset,
   not this run's length.

### What the next run should do first

Do not apply the parked annotation patch. Take `18_displacement`'s group B - the 10 documents that
fail it in **both** Google and LibreOffice, where a local measurement can judge the change - rather
than the 16 that only Google displaces.

### The run before this one said

>
>
> **Not blocked. Out of slot.** The finding is complete and measured; the pass that would let it be
> committed does not fit the 20 minutes this run had left after diagnosing.
>
> `PdfToWord.java` hoists every annotation's `/Contents` into the page as a body paragraph at the top.
> On `600_reviewed_invoice_with_annotations` - **the only document in the 214 that carries annotation
> `/Contents` at all**, by a PyMuPDF scan of every corpus PDF - that printed three blocks of text the
> page never drew, and printed two of them a second time (the stamp's `/AP` draws "APPROVED" and the
> hoist printed "Approved"; `drawnByAppearance()` compares case-sensitively, so it missed the duplicate).
>
> Measured with `verify_txt.py`, engine rebuilt twice from HEAD with only the patch differing:
>
> | document | unpatched | patched |
> |:--|:--|:--|
> | `600_reviewed_invoice_with_annotations` | 7/8 applicable, **FAIL** `t12_word_invention` 83 surplus chars | **8/8 applicable, PASS** |
> | 4 form documents + 3 stamp documents | - | `.txt` byte-identical |
>
> **Blast radius is one document**, proven by conversion rather than argued: no other corpus PDF has a
> non-widget annotation, and `drawnByAppearance()` returns false immediately when the appearance list is
> empty. Build 27 s, convert 3.8 s.
>
> It did not land because `PdfToWord.java` is in both engine fingerprints: `regress.py --check` refuses
> until `benchmarks/RANKING.csv` has been written by a pass on the patched engine, and `p2w.py`'s own
> note measures that pass at "~39 min of conversion at 11 s/document plus ~15-20 min of measurement" on a
> pod capped at 1.05 cores (parallelism measured at 1.10x). 55-60 minutes that must start at minute 5.
>
> **The patch is parked, not lost:** `tools/p2w-bench/FINDINGS/annotation-hoist-600-182900-a7c1.patch`,
> with the full measurement beside it. Next run: apply it at minute 5, then start the pass.
>
> **A falsification caught a real error in my own method.** The stored corpus in `/scratch/work/p2w/out`
> is stale relative to HEAD: rebuilding HEAD unpatched and converting `01_stamp_rotated_15deg_upright`
> produced a `.txt` that differs from the stored one by a moved line. My first no-regression sweep
> compared patched output against that stored corpus and reported three stamp documents as CHANGED. They
> were not - the diff was already there before my patch. The comparison that counts is
> unpatched-vs-patched on the same build, and that is what the table above reports.
>
>
> # Why nothing was kept, in this run's own words
>
> **The per-table unruled snap was built, converted across all 214 documents, and fully scored - every one of the 213 scored - and then refused by `rank.py` for 9 documents worse. I measured the refusal instead of accepting
> it, and the refusal is the instrument.**

## The txt

| | |
|:--|:--|
| Measured | **2 min ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 18:14 → running · 4 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 7 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 1 parked, with the evidence to re-open them |
| Still a wall | the agent returned an empty list of usable numbers - 57 of 213 documents scored in 1495 s, nothing measurable; |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| measure or build - a conversion, screen or compile writes no beacon | **1 min** | `##########` |
| record - attempt, handoff, class rows | **1 min** | `########` |
| report - the report and the chain | **0 min** | `####` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
