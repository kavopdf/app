# P2W Fixer - Run Report

**30 Nov 2026 · slot 18:34 → running IST · 1 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 213 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - run window: RUN.json says this run began at 18:34 vs TIMELINE.jsonl records the claim at 18:01, so the window was reset and the duration is short |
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
| Working on | `-` - taken from the pending list (55 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:34 | **lead** | 0/None | six Google renders of 302 split the check's 13 documents into 10 whose source face DejaVu is absent from Google (no available face within 13% of its width; embedded odttf and w:spacing both measured a |

## Why nothing moved, in this run's own words

> **Nothing was kept because the class I picked turned out to be two classes, and ten of its thirteen
> documents cannot be fixed by any construct the engine can write.** That is a measurement, not a shrug,
> and it retires most of a check priced at 17.1 clean documents.
>
> I took `60_text_column_right_edge` rather than the rotation's `18_displacement`, for one reason: it is
> the highest-leverage check that had no finding of its own, and its five solo documents were small enough
> to see whole. I put one document through Google six times - `302_radiology_report`, whose stored verdict
> is 41/42 on this check alone - changing one thing per render:
>
> | variant | what I changed in the `.docx` | face Google's export drew | widest body line | vs source 543.74 |
> |:--|:--|:--|--:|--:|
> | as written | nothing | `ArialMT` | 478.09 | −65.65 pt |
> | B | `DejaVu*` → `Verdana` / `Georgia` | `Verdana` / `Georgia` | 475.43 | −68.31 |
> | C | `DejaVu*` → `Arial` / `Times New Roman` | `ArialMT` / `TimesNewRomanPSMT` | 433.46 | −110.28 |
> | D | `Arial` + `w:spacing` (rPr order invalid) | `ArialMT` | 478.09 | −65.65 |
> | E | `DejaVu` **embedded** (`odttf` + `fontTable.xml` + `w:embedTrueTypeFonts`) | `ArialMT` / `Verdana` | 478.09 | −65.65 |
> | F | `DejaVu` names + `w:spacing`, valid rPr order | `ArialMT` / `Verdana` | 478.09 | −65.65 |
>
> The cause is arithmetic. The source draws that line in `DejaVuSerif` at 8.5 pt and it measures 495.04 pt
> on the page; `DejaVuSerif` computed from its own font file at 8.5 pt gives 495.02. Google has no
> `DejaVu`, substitutes Arial, and Arial metrics give 423.31 for the same string - a 14 % narrower column,
> which is exactly what the check reads. The widest substitute Google does have (Georgia, measured in
> variant B) still lands 66 pt short. **No face Google has is within 13 % of the width the source asks
> for**, so the check is telling the truth about a defect the writer cannot reach.
>
> Both engine-side levers exist in OOXML and Google ignores both, measured rather than assumed: the
> embedded faces (variant E, 1.1 MB package, imported without error) change the render by **0.00 pt**, and
> character tracking in the schema-valid position (variant F) changes it by **0.00 pt**. `google_safe.py`
> already lists both constructs as ignored; what was missing was the measurement of what each would have
> bought here, and it is nothing.
>
> So the class splits, and the split is the deliverable. Of its 13 documents, **10** have `DejaVu` sources
> and are renderer-limited; **3** - `balance-sheet-two-columns-of-figures`,
> `boq-tender-bill-of-quantities`, `question-paper-marks-right-margin` - have `LiberationSans` /
> `LiberationSerif` sources, which the `.docx` maps to `Arial` / `Times New Roman`, and **those faces are
> metric-exact in Google**. A narrower column in their render therefore cannot be a font substitution. The
> 17.1 of leverage is in those three, and the next run can start there instead of re-deriving this.
>
> The population backs the mechanism up rather than resting on one document: of the 68 corpus documents
> that name a `DejaVu` face, 29 fail this check (42.6 %) and 8 are clean (11.8 %); of the other 146, 19
> fail (13.0 %) and 40 are clean (27.4 %). A document whose face Google lacks is 3.3 × as likely to fail
> it.
>
> I did not touch the check's tolerance. Its slack is one word of the column's own text, which assumes the
> render carries the source's face; on these ten that assumption fails. But loosening it would make ten
> documents pass while looking no more like their originals, which is the one thing the charter forbids -
> so it is written up as a ruling for the owner, not shipped as a patch.
>
> **What I did close is a blocker, by measurement.** The 28 Nov row says a patched `.docx` cannot be
> rendered in Google because the upload call "needs an s3key the sandbox cannot produce". It does not: the
> platform `upload` tool returns one for any file already under `/scratch/output`, and six full round trips
> ran this slot with every step `ok`. `302_radiology_report` reproduced its stored verdict exactly, so the
> loop is measuring the right bytes. All six probe documents were trashed afterwards **by exact file id**,
> never by a name query.

### The run before this one said

> **Nothing landed because the one change that was ready to land turned out to be a trap, and I
> measured that instead of shipping it.** The previous run's report ends with "Next run: apply it at
> minute 5, then start the pass", pointing at `FINDINGS/annotation-hoist-600-182900-a7c1.patch`. I
> applied it, rebuilt, converted the document and ran **both** instruments on the same build:
>
> | instrument | unpatched | patched |
> |:--|:--|:--|
> | `verify_txt.py` (the `.txt`) | 7 of 8 applicable, **FAIL** `t12_word_invention` 83 surplus chars | 8 of 8 applicable, **PASS** |
> | `verify_google.py` `50_annotation_text` (the `.docx`) | source=3 carried=3, **PASS** | source=3 carried=1, **FAIL** |
>
> The patch is right about the `.txt` and wrong about the `.docx`. It skips annotation subtype `Text`,
> and it makes `drawnByAppearance()` case-insensitive so `Approved` is suppressed as a duplicate of the
> `/AP` glyphs `APPROVED` - while `50_annotation_text` compares case-**sensitively** and demands both
> strings verbatim in `word/document.xml`. **Document 600 cannot be made clean by any engine change**
> until someone rules on that check. The blast radius is measured, not inherited: I scanned all 214
> corpus PDFs myself and exactly one carries a non-empty non-Link/Widget annotation `/Contents`
> (`600`, 3 strings).
>
> Had I followed the instruction, the slot would have gone to a 54-minute pass that could only have
> produced a regression. The patch file now carries a DO-NOT-APPLY header so the next run cannot make
> the same trip, and `FINDINGS/annotation-hoist-REFUTED-BY-CHECK-50-30NOV-fixer.md` carries the table.
>
>
> - **`18_displacement`, 26 documents fail it and nothing else.** `FINDINGS/18-DISPLACEMENT-CENSUS-26-SOLO-ROW-HEIGHT-29NOV-agent.md`
> cross-tabs the two stores: of the 111 documents that fail it in Google, **69 pass it in LibreOffice
> on the identical bytes**. The displacement is created by Google's row layout, not by the writer, and
> the commit gate measures LibreOffice. The lever with the best Google evidence (the section top
> margin, proven 37/42 -> 40/42) returns untouched on **100%** of the solo set, because all of them
> are single-page documents and the patch guards on `pages.size() < 2`. The one proven writer-side
> fix yields **2 documents**. There is no change here that a 50-minute pass could certify.
> - **`600_reviewed_invoice_with_annotations`** is blocked by the check contradiction above - 1 document,
> and no engine change reaches it.
>
> The remaining `.txt` defects are all in `PdfToWord.java`, which owns both formats: a change there
> invalidates the `.docx` cache and needs the full 50-minute pass. The falsification did not finish
> until well past the midpoint of the slot, and guessing at a layout change with 82 documents already in
> regression debt is how a slot turns a finding into a second regression.
>
>
> - The refutation above, with the before/after table for **both** instruments on the same build.
> - A **fresh full `.txt` measurement** - the self-check has been flagging it as 9.2 h stale and
> "nothing re-measures it on a schedule". It is now current: **214 scored, 209 clean (97.7%), 5
> failing**, and `RANKING-TXT.csv` was rewritten with the ratchet reporting no document worse.
> - A root cause for the smallest open `.txt` class: `601_fillable_admission_form` fails
> `t01_word_accuracy` at 97.6% because **exactly two glyphs are missing from its `.txt`, both the
> standalone digit `3`** at x=48.9, y=326.5 and 346.5 - list markers drawn at the left margin ahead of
> "Class X / Class XII marksheet". Its `.docx` text is complete. That is a one-document, two-glyph
> target for the next run, not a class.
>
>
> 1. **"code commit(s) in this window ... vs ATTEMPTS.json has no kept record."** The commits are
> `FINDINGS/` prose and run state. No engine file changed - `git status` on `app/` is clean and
> `regress.py --check` passes on this tree. There is nothing to keep, so nothing is recorded as kept.
> 2. **"RUN.json says this run began at 18:14 vs TIMELINE.jsonl records the claim at 18:01."** A second
> fixer claimed the slot at 18:14 and reset `ROUND.json`; my rebase kept its claim record. The
> timeline's 18:01 is the real start of this run's work, and the header's "3 min" is that reset,
> not this run's length.
>
>
> Do not apply the parked annotation patch. Take `18_displacement`'s group B - the 10 documents that
> fail it in **both** Google and LibreOffice, where a local measurement can judge the change - rather
> than the 16 that only Google displaces.
>
>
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

Accounts share 14% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **20 min ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

*None deployed this run.* The slot's bounded task was the six-render experiment on
`302_radiology_report`, which needs the Drive round trips in sequence and a judgement between each;
delegating it would have moved them out of my sight without making them faster. `pending.py` row 7
still records that `delegate_task` has no answerable later turn on a scheduled run, and that row is
not this run's to close.

**What is still a wall, in this run's terms.** Ten of `60_text_column_right_edge`'s thirteen
documents draw their text in `DejaVuSerif`, Google has no face within 13 % of that face's advance
width, and the two OOXML constructs that would restore the width - an embedded `odttf` face and
`w:spacing` - are both ignored on import, each measured at 0.00 pt of change on the same document.
The other three have metric-exact faces and are the next run's target.

**On the header's window.** `RUN.json` says this run began at 18:34 and the header reads a minute;
the claim was taken at 18:20 and `TIMELINE.jsonl` shows the previous claim at 18:01. `attempt.py`
reset the window when it recorded the attempt, so the header's start is that reset, not this run's
length. The work between the claim and this report is six Google round trips, six document
variants, the font-metric computation and the corpus cross-tab.

## Timing

| | |
|:--|:--|
| Slot window | 18:34 → running · 1 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 8 |
| Silences over 2 min | 0 |
| Obstacles | 1 cleared · 1 parked, with the evidence to re-open them |
| Still a wall | the agent returned an empty list of usable numbers - 57 of 213 documents scored in 1495 s, nothing measurable; |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| other - not attributed to a tool | **0 min** | `######################` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `relay: recording the attempt and closing the stale blocker`
- `60_text_column_right_edge -> lead`
- `relay: writing the report`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 25 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
