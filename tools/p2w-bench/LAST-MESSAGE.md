# P2W Fixer - Run Report

**30 Nov 2026 · slot 15:23 → running IST · 1h 23m**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 213 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; kept change: 3 code commit(s) in this window, first: finding: 30 of 67 RANKING movers have a byte-ide vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; .txt age: measured 8.0 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (57 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 16:44 | **lead** | 0/None | per-table unruled snap measured on a full 213/213 patched-engine pass: 67 documents move in the proxy (58 better, 9 worse) but all 9 'worse' and 30 of the 67 have a byte-identical .docx to HEAD - the |

## Why nothing moved, in this run's own words

# Why nothing was kept, in this run's own words

**The per-table unruled snap was built, converted across all 214 documents, and fully scored - every one of the 213 scored - and then refused by `rank.py` for 9 documents worse. I measured the refusal instead of accepting
it, and the refusal is the instrument.**

## What I did

1. Applied `PATCHES/UNRULED-SNAP-PER-TABLE-30NOV.patch` - the drift-budgeted per-table form the 30 Nov
   `SNAP-COSTS-8` finding asked for by name. It applied clean and compiled.
2. Converted the whole corpus on the patched engine (214/214), then scored it in nine `score-slice.py`
   calls: **every scored document measured, 0 remaining**.
3. `rank.py` published and said **`REGRESSION: 8 document(s) worse than baseline`** - nine documents,
   up to +6.80 share@5px. Under non-negotiable 3 that is a refusal, and it is the third time this patch
   family has been refused.

## What I did about it

The patch cannot move a document whose `.docx` is byte-identical, so I hashed `word/document.xml` (content,
not the zip) for both engines. Determinism was controlled first: the same HEAD build converted
`01_stamp_rotated_15deg_upright` three times in three JVMs and produced the same sha1 each time.

| | |
|:--|--:|
| documents compared, HEAD vs patched | **105** (the HEAD conversion ran out of slot at 106 of 214) |
| byte-identical `document.xml` | **91** |
| different | **15** |
| of those, `trHeight` actually changed | **2** - `16_right_aligned_amounts_txtpos`, `22_invoice_four_columns_txtpos` |

Against `HEAD:benchmarks/RANKING.csv` the patched table moved **67 documents: 58 better, 9 worse**.
**All 9 "worse" documents are byte-identical to HEAD**, and **30 of the 67 movers are**. A document the
writer produced the same bytes for cannot have moved. Thirty of them did.

On the two documents where the patch does bite, the ladder is exactly what it intends: `16_right_aligned_
amounts_txtpos` goes `380,380,380,...` → `375,390,375,390,375,...` - the 0.75 pt Google ladder, cumulative
and drift-budgeted.

## What that means

* **The 9-document "regression" is not attributable to the patch**, or to any engine change. It is the
  scorer moving.
* **`share@5px` is not reproducible at the level the gate refuses on.** The noise floor on documents that
  did not change is at least **+6.80 points**. Every refusal smaller than that is unsound, and every
  "kept" claim smaller than that is unearned - which is a much larger statement than this one patch.
* The patch is **left in `PATCHES/`, not landed**: landing it asserts "no document got worse" on a
  measurement that just showed a 6.8-point swing on an unchanged file.

## What would overturn this, and is the next run's cheapest test

Score the same documents **twice on the same engine** with `p2w.py --force` and get the same
`share@5px`. Twenty byte-identical documents are enough and it costs one slice. If that passes, the
movers are the patch and this finding is wrong.

## Cost and where the slot went

* 8 `score-slice.py` calls (~35 min) for a full stamp over the 213 scored documents, which is the only way `rank.py` can
  produce a verdict at all - the previous two runs refused this patch without one.
* 2 corpus conversions (patched, then HEAD) and one engine rebuild each.
* The HEAD conversion did not finish: 106 of 214 in two 290 s calls. A full both-ways conversion is
  ~10 min and does not fit beside a full score in one slot; `verify-change.py` does both and is the
  tool to use next time rather than hand-rolled `ConvertOne` loops.

## Class

`18_displacement`, taken from the pending list, not a new class - the same class the 30 Nov
`SNAP-COSTS-8` finding and the previous two runs worked. The reason it is still the class: the
construct is Google-proven at 42/42 on two documents, and the only thing standing between it and a
landed fix is a gate that cannot yet tell a 6.8-point instrument swing from a regression.

### The run before this one said

>
>
> # The .txt tail is two PdfToWord defects, and the docx restamp is 213-from-zero on a cold pod
>
> Measured 30 Nov, slot 14:17 IST, engine `94a1bbbf417eb7d0`, gate PASS on the tree as it stands.
> Nothing was landed. What follows is the measurement, so the next run starts from a number and not
> from a guess.
>
> ## 1. The five .txt failures are all model-side, so no TxtWriter change can clear one
>
> `tools/p2w-bench/txt/RANKING-TXT.csv`, 209 of 214 clean, read here and re-derived with
> `verify_txt.compare()` on the converted corpus:
>
> | document | failing checks | what the characters are |
> |:--|:--|:--|
> | `041122-Account_Opening_Form` | t06_encoding, t09_page_furniture, t12_word_invention | t12: 14 chars |
> | `Account_Opening_Form_Fillable_filled` | t06_encoding, t09_page_furniture, t12_word_invention | t12: 14 chars, the same 14 |
> | `600_reviewed_invoice_with_annotations` | t12_word_invention | t12: 83 chars |
> | `601_fillable_admission_form` | t01_word_accuracy | t01 97.6 %, the word `3` missing **twice** |
> | `Prakashan_Print_Fidelity_Handbook` | t01, t03_symbols, t07_symbol_counts, t12 | t12: many |
>
> Every one of these is a defect in the `Para` model that `PdfToWord.convert()` builds, not in the
> writer that prints it. `TxtWriter.java` is the one file excluded from the docx fingerprint
> (`regress.py:105 DOCX_EXCLUDES = ("TxtWriter.java",)`), so it is the only cheap door left - and it
> does not reach any of these five.
>
> The two that are one check away from clean are both **appearance-stream text**:
>
> * **`601`** - the two missing characters are ZapfDingbats `3` (the tick glyph) at
> `(48.9, 326.5)` and `(48.9, 346.5)`, drawn by two `Btn` widgets whose `/V` is `Yes`. `PdfToWord`
> already says so in its own comment at line 2564: *"the two tick marks (ZapfDingbats "3", the check
> glyph) still did not arrive at all"*. `widgetValue()` returns `null` for `Btn` by design and
> nothing else reads the widget's `/AP /N`. So the page's ink is lost and the `.txt` is two
> characters short.
> * **`600`** - measured, patched and reverted this run (see §2).
>
> ## 2. The annotation double-draw, measured before and after
>
> `PdfToWord.java:956` walks `annotationRuns(pdPage)` and guards only against the string already
> being in the page's own text layer. The loop two lines above it - the form-value loop - also calls
> `drawnByAppearance(apDrawn, v)`, because `readAnnotationAppearances()` has already put what the
> annotation's `/AP /N` draws onto the page. The annotation-run loop is missing that guard, so a
> `/FreeText` box arrives twice.
>
> Patch: `PATCHES/ANNOTATION-AP-GUARD-30NOV.patch` (21 lines, one guard plus its note). Built in 36 s,
> converted through `ConvertOne`, scored with the committed `verify_txt.compare()`:
>
> | | t12 invented chars | .txt md5 |
> |:--|:--|:--|
> | before | **83** | `d393e04c85c11c030c049ca68014fb61` |
> | after | **30** | `31feedd9659154a1e7d1528f9677a8b1` |
>
> The 53 characters removed are exactly the sentence `Checked against PO 4471. Quantity on line 3
> raised from 20 to 25.`, which the page draws once through the `/AP /N` and which the annotation loop
> appended a second time. **The patch is correct and it is not sufficient**: `600` stays open at 30
> characters, and those 30 are a different thing - see §3.
>
> ## 3. What the last 30 characters are, and why they need a ruling, not a patch
>
> After the guard, the `.txt` still carries, at lines 1-2 of the page:
>
> ```
> Rate for HSN 8536 confirmed with PO.
> Approved
> ```
>
> `Rate for HSN 8536 confirmed with PO.` is the `/Contents` of a `/Text` (sticky-note) annotation. Its
> appearance stream draws an **icon**, not words. The writer hoists the `/Contents` to the top of the
> page as a body paragraph, so the `.txt` contains a sentence the page never drew, and `t12` counts
> every character of it.
>
> There are two ways to make `600` clean and they are not the same decision:
>
> 1. **Stop hoisting a `/Contents` that the annotation's own appearance does not draw.** `600` becomes
> clean. The reviewer's note is gone from the `.txt` and from the `.docx`.
> 2. **Teach `verify_txt._src_text()` to read `/Text` `/Contents`** so the reference side contains the
> words the document actually carries. `600` becomes clean without losing content, but it changes
> the instrument that grades 214 documents, and every `.txt` number would then need re-scoring
> (`restamp_txt.py`, which works).
>
> This run did not choose. Deleting a reviewer's comment to satisfy a character count is a product
> decision, not a bug fix, and the brief's rule is that a document matches **its original** - the
> original does hold that sentence, in the annotation. Recorded for the classifier: `600` needs
> ruling (1) or (2), and whichever is chosen, the guard in §2 is a prerequisite for both.
>
> ## 4. The docx wall, quantified on a cold pod
>
> The gate's second leg is a **global** engine fingerprint (`regress.py:108 engine_fingerprint`, one
> sha256 over every `engine/*.java` minus `TxtWriter.java` for the docx table), and `RANKING.csv`
> carries no per-row engine id (`engine` column absent; 213 rows, 0 blank). So a change to
> `PdfToWord.java` invalidates **all 213** rows, not the ones whose bytes moved.
>
> On this pod, `/scratch/work/p2w/dist2` holds **0 of 214** per-document measurement files: the
> measurement state does not travel between pods, only the published table does. A restamp is
> therefore 214 conversions (~10 min, `corpus-slice.py`) plus 213 measurements from zero, and the
> 29 Nov measurement of a full pass was **54 minutes**. That is more than the slot has left after the
> diagnosis, so `PATCHES/ANNOTATION-AP-GUARD-30NOV.patch` stays a lead: measured on its document,
> priced at one restamp.
>
> ## 5. `P2W-COMPLETE-213-30NOV.patch` does not rescue a short window - measured
>
> The patch exists (written by an agent, never applied) and it applies cleanly and compiles. Its
> stated claim is that a chunk whose `prerender()` spends the whole window then measures nothing, so
> a document soffice will not render keeps the corpus at 204 of 213 for ever.
>
> A/B on the real `run()` loop, one document (`01_stamp_rotated_15deg_upright`), fresh `PRE` and
> `DIST`, driven through `benchmarks/p2w.py` itself:
>
> * **neutrality, proven.** Patched and unpatched produce a **byte-identical** result file -
> `md5 f4faae76c2b0e9a34ddccf03237146f6` both - `share5 0.0`, `n 68963`, 13 s each. The patch
> changes no number for a document that renders.
> * **the rescue, not proven.** With a two-document corpus where one `.docx` is deliberately
> unrenderable, a **60 s** budget measures **0 of 2 on the patched code** - `prerender()` now stops
> at 65 % of the window, and the loop's own `end - 25` guard then refuses to start the one document
> that did render. At 150 s the probe did not finish inside one call. So the patch's headline
> number is **unmeasured**, and the 25 s start-guard, not the prerender share, is what binds on a
> short window. Anyone who lands this patch expecting 204 -> 213 on a 150 s window should measure
> that first.
>
> Nothing was deleted, no probe document was pushed to Drive, and the engine tree is back at
> `94a1bbbf417eb7d0` with the gate PASSing.
>
>
> # Why this run's change is a lead and not a kept fix
>
> **Because the change works and the gate is right, and the two cannot both be satisfied in one slot.**
>
> The attempt was the one the 30 Nov `SNAP-COSTS-8` finding asked for by name: take the 15-twip unruled
> row snap that is Google-proven at 42/42 on `16_right_aligned_amounts_txtpos` and
> `22_invoice_four_columns_txtpos`, and scope it **per table** instead of per row - the per-row form was
> built and refused twice, costing 8 documents in the proxy for 2 it helped.
>
> Three variants were built and converted this slot, and the corpus told me each time:
>
> * **never-lengthen clamp** - one row per table moved 0.25 pt and the accumulation the snap exists to
> remove was untouched. The clamp freezes the drift at +5 after the first row, so the ladder never
> pays it back. Refuted by reading the emitted `w:trHeight`, before any render.
> * **unclamped cumulative snap** - 10 documents change, and 8 of them GROW, up to +9.5 pt on
> `390_wide_data_appendix`. The type-floor clamp rounds a row UP past the ladder and the deficit then
> compounds. This is the same failure the 30 Nov finding recorded for the other guard.
> * **drift-budgeted snap** - the carried error is refused if it would leave +/-7 twips, and a refused
> row keeps the page's own height. 9 of 214 documents change, worst table-total drift is 6 twips
> (0.30 pt), and `390_wide_data_appendix` does not change at all.
>
> Then the measurement: `verify-change.py` on the nine changed documents, both ways, gives
> **better 8, worse 0, same 1** - and four of them at `share@5 = 0.00`:
> `02_stamp_rotated_15deg_upleft` 3.68 → 0.00, `16_right_aligned_amounts_txtpos` 3.83 → 0.00,
> `22_invoice_four_columns_txtpos` 3.49 → 0.00, `42_table_coloured_header_alternating_rows` 2.39 → 0.00,
> plus `bus-timetable-station-left-times-right` 11.40 → 0.27 and
> `price-list-right-aligned-amounts` 12.37 → 1.89.
>
> **So why is it not committed?** Because `regress.py --check` refuses an engine the docx table was not
> measured on, and stamping the table means scoring all 214 in the proxy - `score-slice.py` puts that at
> ~43 minutes. The slot spent its time on the two refuted variants and on three full corpus conversions
> (214 documents each, ~3 minutes a pass). There was no 43 minutes left, and an unmeasured engine is
> exactly what the gate exists to stop. The tree was reverted to HEAD and the corpus rebuilt on it, so
> `regress.py --check` passes and nothing unmeasured is left in `app/`.
>
> **What the next run does, in order:** apply `PATCHES/UNRULED-SNAP-PER-TABLE-30NOV.patch`, run
> `corpus-convert.py --ensure`, run `score-slice.py` to a stamp, then `regress.py --check`. If that
> passes, it is 9 documents moved and 4 clean in the proxy. Then `gverify.py` on the eight candidates in
> `FINDINGS/18-DISPLACEMENT-PER-TABLE-SNAP-8-BETTER-0-WORSE-30NOV-relay.md` §3, the four at 0.00 first.
>
> **The one thing this run does not claim.** That 16 and 22 are clean in Google. This patch lays 16 as
> `380, 375, 390, 375, 380, ...` where the unguarded patch laid `375, 390, 375, ...`, because the budget
> refuses a row whose snap would leave the drift out of hand; on 22 the two agree exactly. Whether the
> refused rows cost 16 its 42/42 is a Google question, and the Google path is still the open blocker of
> 28 Nov 12:15 - there is still no way to render a new engine's output in Drive from inside a slot.
>
> **Also true of this run, and worth the next one's time:** `regress.py --check` passes at HEAD, so the
> "gate's third leg has no producer" blocker of 29 Nov 09:07 is stale - `rank.py` and
> `benchmarks/RANKING.csv` both exist and the gate now runs end to end. That pending row can be closed
> without a decision from anyone.
>
> **The agent deployment the brief requires, and why this run did not do it.** The 06:25 blocker of
> today is still the answer: `delegate_task` on a scheduled run returns with no delegation id and no
> later turn for an agent to answer in, and the measured cost of the agent rule on an unattended slot is 25 of its 90 minutes (`afefd28a`). This slot spent those minutes on three engine builds and three
> 214-document conversions instead, and got a measured 8-better-0-worse result out of them. The slot is
> released with `--force` for that reason and not because the work stopped early.
>
>
> # Why this run's change is a lead and not a kept fix
>
> **Because the change works and the gate is right, and the two cannot both be satisfied in one slot.**
>
> The attempt was the one the 30 Nov `SNAP-COSTS-8` finding asked for by name: take the 15-twip unruled
> row snap that is Google-proven at 42/42 on `16_right_aligned_amounts_txtpos` and
> `22_invoice_four_columns_txtpos`, and scope it **per table** instead of per row - the per-row form was
> built and refused twice, costing 8 documents in the proxy for 2 it helped.
>
> Three variants were built and converted this slot, and the corpus told me each time:
>
> * **never-lengthen clamp** - one row per table moved 0.25 pt and the accumulation the snap exists to
> remove was untouched. The clamp freezes the drift at +5 after the first row, so the ladder never
> pays it back. Refuted by reading the emitted `w:trHeight`, before any render.
> * **unclamped cumulative snap** - 10 documents change, and 8 of them GROW, up to +9.5 pt on
> `390_wide_data_appendix`. The type-floor clamp rounds a row UP past the ladder and the deficit then
> compounds. This is the same failure the 30 Nov finding recorded for the other guard.
> * **drift-budgeted snap** - the carried error is refused if it would leave +/-7 twips, and a refused
> row keeps the page's own height. 9 of 214 documents change, worst table-total drift is 6 twips
> (0.30 pt), and `390_wide_data_appendix` does not change at all.
>
> Then the measurement: `verify-change.py` on the nine changed documents, both ways, gives
> **better 8, worse 0, same 1** - and four of them at `share@5 = 0.00`:
> `02_stamp_rotated_15deg_upleft` 3.68 → 0.00, `16_right_aligned_amounts_txtpos` 3.83 → 0.00,
> `22_invoice_four_columns_txtpos` 3.49 → 0.00, `42_table_coloured_header_alternating_rows` 2.39 → 0.00,
> plus `bus-timetable-station-left-times-right` 11.40 → 0.27 and
> `price-list-right-aligned-amounts` 12.37 → 1.89.
>
> **So why is it not committed?** Because `regress.py --check` refuses an engine the docx table was not
> measured on, and stamping the table means scoring all 214 in the proxy - `score-slice.py` puts that at
> ~43 minutes. The slot spent its time on the two refuted variants and on three full corpus conversions
> (214 documents each, ~3 minutes a pass). There was no 43 minutes left, and an unmeasured engine is
> exactly what the gate exists to stop. The tree was reverted to HEAD and the corpus rebuilt on it, so
> `regress.py --check` passes and nothing unmeasured is left in `app/`.
>
> **What the next run does, in order:** apply `PATCHES/UNRULED-SNAP-PER-TABLE-30NOV.patch`, run
> `corpus-convert.py --ensure`, run `score-slice.py` to a stamp, then `regress.py --check`. If that
> passes, it is 9 documents moved and 4 clean in the proxy. Then `gverify.py` on the eight candidates in
> `FINDINGS/18-DISPLACEMENT-PER-TABLE-SNAP-8-BETTER-0-WORSE-30NOV-relay.md` §3, the four at 0.00 first.
>
> **The one thing this run does not claim.** That 16 and 22 are clean in Google. This patch lays 16 as
> `380, 375, 390, 375, 380, ...` where the unguarded patch laid `375, 390, 375, ...`, because the budget
> refuses a row whose snap would leave the drift out of hand; on 22 the two agree exactly. Whether the
> refused rows cost 16 its 42/42 is a Google question, and the Google path is still the open blocker of
> 28 Nov 12:15 - there is still no way to render a new engine's output in Drive from inside a slot.
>
> **Also true of this run, and worth the next one's time:** `regress.py --check` passes at HEAD, so the
> "gate's third leg has no producer" blocker of 29 Nov 09:07 is stale - `rank.py` and
> `benchmarks/RANKING.csv` both exist and the gate now runs end to end. That pending row can be closed
> without a decision from anyone.
>
>
>
>
> # Why nothing moved
>
> **Because the one change the last three runs carried was measured this run, and it is a trade, not a
> fix. The run was not blocked and it did not stop early.**
>
> The lead was the guarded row-pitch correction (`PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch`): four
> documents Google-proven CLEAN, corpus cost never measured in either renderer. Measured here, end to
> end, on engine `072b500a4f61de28` against the committed table on `f4ce54f257d15f1c`:
>
> * the population is **31 of 214** documents, settled by hashing zip **entries** - not the 34 of the
> census, not the 78 engaged, not the 129 the byte-hash reported (that was the zip wall clock);
> * **15 of those 31 get worse** in the LibreOffice proxy by more than the noise floor, up to
> **+12.63 pt** on `370_offer_letter` and +10.38 on `23_timetable_grid_txtpos`;
> * one gets better (`333_datasheet_spec_tables`, 1.23 -> 0.32).
>
> Rule 3 is "no document gets worse" and the gate's second leg reads `share@5px` going up. It goes up
> on 15. Two of the four Google-proven CLEANs (`342_packing_list`, `320_balance_sheet_statutory`) are
> among them, so the Google evidence was not wrong - it was measured on 9 documents and is true of
> those 9. The population was never measured, and the population says no.
>
> **Why the number is trusted.** A regression claim is worthless if the instrument cannot reproduce a
> document it did not touch. Six unchanged documents were rescored on the patched engine: three
> reproduce to the digit, none moves more than 0.45 pt. The noise floor is ±0.5 pt and every regression
> but one (+0.53) is far outside it.
>
> The patch was reverted and the engine rebuilt back to the committed fingerprint. Nothing was
> committed with it and no document was deleted.
>
> **What the run kept.** `tools/p2w-bench/docx-content-changed.py` - a content hash (zip entries, not
> file bytes) driving `P2W_CHANGED_ONLY`. The 31-document restamp scored in **9 minutes across three
> slices instead of 43**. That is the wall that has cost this pipeline three runs, turned into a door:
> the next run can afford four attempts where this one could afford one.
>
> **What the next run starts from.** The 31-document list is committed beside the finding. The only
> version of this patch still worth measuring is one guarded on the corrected table's **page position**
> (last block of the last page) rather than on "no table follows" - `370_offer_letter` and
> `23_timetable_grid_txtpos` have no following table and still lose 10+ points. With the new hash that
> measurement costs 9 minutes, not a slot.
>
>
> # Why nothing moved
>
> Because every change that would move a document requires a full 214-document restamp, and this slot
> spent the only window it had finding that out to the minute.
>
> The chain is arithmetic, not opinion, and each number was measured here or is cited with its source:
>
> 1. A `.docx` fix needs a field on `Para`, which lives in `PdfToWord.java`. `corpus-convert.py:134`
> excludes exactly one engine file — `DOCX_EXCLUDES = ("TxtWriter.java",)`. `PdfToWord.java` is not
> in it, so the docx fingerprint moves and all 214 `.docx` go stale.
> 2. The restamp is `corpus-slice.py` (~440 s, measured 29 Nov) + `p2w.py` completing all 213 documents it measures + the Google
> score pass (23 min in the run before this one, 43 min in the 29 Nov measurement) + `rank.py` +
> `regress.py --stamp`. **~50 minutes before a commit is even legal.**
> 3. The diagnosis that a document-moving `.txt` fix was possible closed at 12:53. The slot had 60
> minutes then, and 50 of them were the restamp — with no room for the measurement of the restamp
> itself, which is the one thing that cannot be skipped.
>
> So the run did not stop early and it did not guess. It measured the construct exactly, wrote down the
> expected after-number, and left the patch and its price for the run that has the 50 minutes.
>
> **What was measured instead, and it is not nothing:**
>
> * `600_reviewed_invoice_with_annotations` fails `t12_word_invention` by **83 characters, not 30** —
> the 29 Nov finding is short by 53. The extra 53 are a sentence the page already draws through a
> `/FreeText` annotation's `/AP /N`, appended a second time by `PdfToWord.java:956` because that
> loop is missing the `drawnByAppearance(apDrawn, …)` guard the form-value loop two lines above it
> has. That is a real fidelity defect: the same sentence twice, in the `.docx` as well as the `.txt`.
> * The **expected after-number was measured, not assumed**: deleting the three annotation paragraphs
> from the `.txt` re-verifies **8/8 applicable, PASS**. `600` becomes CLEAN and the `.txt` table goes
> **209 → 210 of 214**.
> * The **population was measured over all 214 PDFs**: exactly **one** document carries a `/FreeText`,
> `/Stamp` or `/Text` annotation. So the annotation door is worth 1 document, and the one-liner alone
> is worth 0 — it should be bundled with the row-pitch patch (2 documents, already measured in
> Google 30 Nov at 46/47 → 47/47) into one restamp that pays for three.
>
> The gate was checked before blaming it: `regress.py --check` **PASS** on this tree, all three legs,
> including `google-safe`, which used to skip. The wall is the cost of the stamp, not a broken gate.
>
> **One deviation, disclosed:** the state files under `tools/p2w-bench/` were stashed to rebase past a
> push that landed while this run held the claim, and restored after. No tracked content was rewritten;
> `git stash pop` reported no conflicts.
>
>
>
> # Why nothing moved
>
> Because every change that would move a document requires a full 214-document restamp, and this slot
> spent the only window it had finding that out to the minute.
>
> The chain is arithmetic, not opinion, and each number was measured here or is cited with its source:
>
> 1. A `.docx` fix needs a field on `Para`, which lives in `PdfToWord.java`. `corpus-convert.py:134`
> excludes exactly one engine file — `DOCX_EXCLUDES = ("TxtWriter.java",)`. `PdfToWord.java` is not
> in it, so the docx fingerprint moves and all 214 `.docx` go stale.
> 2. The restamp is `corpus-slice.py` (~440 s, measured 29 Nov) + `p2w.py` completing all 213 documents it measures + the Google
> score pass (23 min in the run before this one, 43 min in the 29 Nov measurement) + `rank.py` +
> `regress.py --stamp`. **~50 minutes before a commit is even legal.**
> 3. The diagnosis that a document-moving `.txt` fix was possible closed at 12:53. The slot had 60
> minutes then, and 50 of them were the restamp — with no room for the measurement of the restamp
> itself, which is the one thing that cannot be skipped.
>
> So the run did not stop early and it did not guess. It measured the construct exactly, wrote down the
> expected after-number, and left the patch and its price for the run that has the 50 minutes.
>
> **What was measured instead, and it is not nothing:**
>
> * `600_reviewed_invoice_with_annotations` fails `t12_word_invention` by **83 characters, not 30** —
> the 29 Nov finding is short by 53. The extra 53 are a sentence the page already draws through a
> `/FreeText` annotation's `/AP /N`, appended a second time by `PdfToWord.java:956` because that
> loop is missing the `drawnByAppearance(apDrawn, …)` guard the form-value loop two lines above it
> has. That is a real fidelity defect: the same sentence twice, in the `.docx` as well as the `.txt`.
> * The **expected after-number was measured, not assumed**: deleting the three annotation paragraphs
> from the `.txt` re-verifies **8/8 applicable, PASS**. `600` becomes CLEAN and the `.txt` table goes
> **209 → 210 of 214**.
> * The **population was measured over all 214 PDFs**: exactly **one** document carries a `/FreeText`,
> `/Stamp` or `/Text` annotation. So the annotation door is worth 1 document, and the one-liner alone
> is worth 0 — it should be bundled with the row-pitch patch (2 documents, already measured in
> Google 30 Nov at 46/47 → 47/47) into one restamp that pays for three.
>
> The gate was checked before blaming it: `regress.py --check` **PASS** on this tree, all three legs,
> including `google-safe`, which used to skip. The wall is the cost of the stamp, not a broken gate.
>
> **One deviation, disclosed:** the state files under `tools/p2w-bench/` were stashed to rebase past a
> push that landed while this run held the claim, and restored after. No tracked content was rewritten;
> `git stash pop` reported no conflicts.
>
>
>
>
>
>
>
> The run opened the lead the previous report left: a 29 Nov patch that took `16_right_aligned_amounts_txtpos`
> and `22_invoice_four_columns_txtpos` from 41/42 to 42/42 in Google, blocked only by a table measured on an
> older engine. The table was the excuse, so this run cleared it - a full 213-document score, five slices,
> 23 minutes - and then measured the patch properly instead of trusting the two documents it was proved on.
> =======
> | 09:00 | **lead** | 2/3 | guarded row-pitch correction measured in Google: 303 46/47->47/47, 342 46/47->47/47, 314 44/47 unchanged (same three checks). Unlanded: the patch moves 129 docx and 3 of them exceed the 120KB upload c |
>
> Accounts share 17% of their significant words - a different account (the cut is 50%).
>
> Accounts share 18% of their significant words - a different account (the cut is 50%).
>
> Accounts share 45% of their significant words - a different account (the cut is 50%).
>
> Accounts share 26% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **8.0 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

One Explore agent deployed (read `FINDINGS/DOCS-ROOT-CAUSES-24NOV.md`, ranked the open docx defects by
documents turned clean). It ran inline and returned in 42 s; its top recommendation, the 120 pt gap cap,
is already priced at ~8 documents by the brief's 25 Nov correction, so it was not taken.

## Timing

| | |
|:--|:--|
| Slot window | 15:23 → running · 1h 23m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 187 |
| Longest silence | **14.3 min** — from 16:25:53, after `relay: decisive test - HEAD engine vs patched, docx byte compare` |
| Silences over 2 min | 5 |
| Obstacles | 0 cleared · 1 parked, with the evidence to re-open them |
| Still a wall | the agent returned an empty list of usable numbers - 57 of 213 documents scored in 1495 s, nothing measurable; |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **11 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **50 min** | `#############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| report - the report and the chain | **1 min** | `#` |
| other - not attributed to a tool | **16 min** | `####` |

The unattributed row is 14 distinct beat(s) that matched no phase. They said:

- `relay: applied UNRULED-SNAP-PER-TABLE patch, building engine`
- `score-slice: slice 1 starting, 213 to go`
- `score-slice: slice 1 starting, 170 to go`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 28 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
