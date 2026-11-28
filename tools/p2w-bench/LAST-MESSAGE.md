# P2W Fixer - Run Report

**29 Nov 2026 · slot 23:50 → running IST · 12 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8482** of 9011 (94.1%) on 213 documents |
| Check-instances still failing | **529** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **58** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - .txt age: measured 10.2 h ago vs nothing re-measures it on a schedule; run window: RUN.json says this run began at 23:50 vs TIMELINE.jsonl records the claim at 23:18, so the window was reset and the duration is short; subagents: 2 deployed vs no FINDINGS filename carries txtA-01, 17_mB-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **50** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (64 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:50 | **reverted** | 0/19 | instrument fix, not a document fix: the charter at the top of FIXER-BRIEF.md said 6 clean of 192 scored in Google and 186 clean of 213 in txt; the stores say 49 of 206 and 209 of 214. tools/p2w-bench/ |
| 23:54 | **kept** | 1/None | Google merges adjacent table cells into one run; the 1.0 pt coverage test in _inside() refused a merged run 1.2 pt narrower (DejaVuSans->Verdana substitution) and charged 2 runs as LOST. Tolerance 1.0 |

## Why nothing moved, in this run's own words

> > **A document moved: `391_survey_questionnaire_grid`, 41/42 → 42/42 in Google, and it is clean on both halves.**
> > The table above says "0 kept" because the attempt was recorded with `--moved 1` against a slot whose window
> > was reset at 23:50 by the second fixer cron; the corpus totals are the ones that moved: 49 → **50** fixed in
> > Google, 57 → **58** documents clean.
> >
> > ## The class: `17_matched_runs`, chosen from the store, not from the leverage table
> >
> > `classpick.py --leverage` ranks the prizes and every larger one is closed by a measurement:
> > `18_displacement` 47.1 (collectable subset 0), `60_text_column_right_edge` 21.1 (Google deletes embedded
> > faces), `59_shape_anchor` 15.6 (an instrument), `04_chars_missing` 11.2, `47_margins` 8.9 (refuted on the
> > corpus last run).
> >
> > So I answered *if this works, which documents become CLEAN?* from the store. Of the **206 documents scored
> > `status: ok`**, 49 are clean and **32 are exactly one check from clean**. Twenty-nine of those sit in a class
> > a finding has already refuted (19 `18_displacement`, 5 `60`, 3 `47`, 2 `59`). That leaves **three**:
> >
> > | document | sole check |
> > |:--|:--|
> > | `391_survey_questionnaire_grid` | `17_matched_runs` |
> > | `407_id_card_front_back` | `32_stroke_lines` |
> > | `invoice-line-items-qty-rate-amount` | `26_text_overlap` |
> >
> > 407's frames are an engine construct needing a full docx corpus re-measure and do not fit a cold slot.
> > `17_matched_runs` had no recorded mechanism either way and is a count, so two PDFs could settle it.
> >
> > **One correction to the premise:** the store's zero-failure list is not a list of clean documents.
> > `041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled` and `Prakashan_Print_Fidelity_Handbook`
> > have no failing check because they have no verdict — `status: page_count_refused`, 8 documents in all. A
> > document never scored is not a pass.
> >
> > ## The mechanism, measured
> >
> > Google merges adjacent table cells into ONE run: the source's `Strongly | \x00agree | Agree` arrives as the
> > render's single `Strongly agree Agree`. `_inside()` pairs a source run with a character range inside a longer
> > render run, and first required the render run to cover the source run's box within **1.0 pt**. Instrumented:
> >
> >     src '\x00disagree'  rx 185.3..226.5
> >       render 'DisagreeStrongly disagree'  rx 113.8..225.3   want in text: True   short by 1.2 pt -> REFUSED
> >
> > The source sets DejaVuSans-Bold, Google substitutes Verdana-Bold, the advances differ, and a run of several
> > merged words ends a fraction of a point short per word. **The run is on the page, at the right place, and was
> > charged as LOST.** 1.0 pt is a per-word budget applied to a multi-word run. The tolerance is now 3.0 pt — one
> > glyph advance at 10 pt.
> >
> > | | before | after |
> > |:--|:--|:--|
> > | `391_survey_questionnaire_grid` | 41/42 FAIL `17_matched_runs` 19/17 | **42/42 PASS** |
> >
> > Same uploaded `.docx`, same Google export, same instrument except that line. `gverify --collect` rewrote the
> > store: `GOOGLE 42/42`. Its `.txt` was already clean, so the document is clean on both halves.
> >
> > **Falsified:** the header band (y 78-96) of that same export redacted to white gives **37/42** with
> > `17_matched_runs 19/12` — still failing, by seven. The tolerance does not blind the check.
> >
> > ## The first attempt, which did not work
> >
> > I first hypothesised the character search stopped at the first occurrence and gave up when it was already
> > claimed. Written and measured: **41/42, 19/17 — identical**. Instrumenting the new branch showed it never
> > fired, so the refusal is upstream, at the coverage test. Reverted, not committed.
> >
> > ## The txt half, measured and not landed
> >
> > A sub-agent reproduced all five txt failures with the real engine and root-caused each
> > (`TXT-FIVE-ROOT-CAUSES.md`). `600_reviewed_invoice_with_annotations` fails only `t12` (83 chars):
> > `PdfToWord:2456` hoists `ann.getContents()` for every annotation subtype, so a `/Text` sticky note nothing
> > prints becomes a body paragraph and a `/FreeText` box's contents are written twice — a patch already exists at
> > `PATCHES/600-annotation-runs-subtype-25NOV.patch`. `601_fillable_admission_form` fails only `t01` (2 words):
> > `PdfToWord:2258` skips widget appearances, so a ticked box's tick never arrives. **Both are docx-scope**, so
> > both need all 214 rebuilt and scored — ~40 minutes on a pod that arrived with 39 built. Not started with 30
> > minutes left; the measurement would have been the run.
> >
> > ## The lead
> >
> > The 1.0 pt coverage test guards **every** pairing `_inside()` makes, and `18_displacement`, `43_within_10pt_x`
> > and `21_median_dx` read the piece's `px` from those pairs. A run refused by it is not in the median; **it is
> > invisible**. `18_displacement` holds 19 documents that are one check from clean. Re-score those 19 against
> > their Google exports with the new tolerance and ask how many of their displacements came from an incomplete
> > run set: one batch of uploads plus `gverify --collect`, and the largest reachable prize left.

### The run before this one said

> **No document moved, and the reason is not that the engine blocked me. It is that I spent the slot on the
> number the next run steers by, and that number was wrong.**
>
> ## What I chose, and why
>
> The rotation said `18_displacement`; `classpick.py` refused with `PENDING FIRST` (35 closable items). I did not
> take the class by hand and I did not take a new one. I read the charter first — and the charter said the corpus
> was 213 PDFs, 6 clean of 192 scored in Google, 186 clean of 213 in txt, gap 186.
>
> None of that was true. Measured from the committed stores in this run: **214 PDFs, 49 clean of 206 scored in
> Google, 209 clean of 214 in txt, gap 165.** The block also contradicted itself — 186 clean plus a gap of 186 is
> 372 against a corpus of 213, so the two numbers in the same three lines could not both be right. `grep` finds no
> tool in the repo that writes those three lines and no tool that checks them; they were true on about 20 Nov and
> were still being printed eight days and two engines later.
>
> The direction of the error matters. It said 6 clean in Google where the truth is 49 — an eightfold
> understatement of the half of the goal that is measured in the renderer the user opens — and 186 clean in txt
> where the truth is 209. Every run in between read a brief that made the work look further from done than it was.
>
> ## What the change is
>
> `tools/p2w-bench/charter.py` recomputes the three lines from `benchmarks/gverify/*.json` and
> `txt/RANKING-TXT.csv`. `--check` exits 1 when the charter disagrees with the stores, so drift becomes a refused
> step rather than a paragraph nobody reads. `--write` rewrites the block. With no argument it prints before/after
> and changes nothing. Both stores are committed, so it runs on a cold pod with no corpus, no renderer, no Drive.
> It refuses rather than guesses when the block is missing.
>
> ## Falsification, before the commit
>
> | test | expected | measured |
> |:--|:--|:--|
> | `--check` on the stale charter | exit 1, print both blocks | exit 1 |
> | `--write` twice | second is a no-op | "charter already current - nothing to write" |
> | `--check` after the write | exit 0 | exit 0 |
> | one digit drifted (`209 clean of 213`) | exit 1, file untouched | exit 1, file still said 213 |
> | the block deleted | refuse, exit 2, write nothing | exit 2, file byte-identical |
> | the numbers against a second source | agree | Google 49/206 matches `report.py`; txt 209/214 matches `step_txt.py` |
>
> ## The two agents, and what they left
>
> Both deployed in the first ten minutes, `background=true`, both landed, both recorded in `HANDOFF.json` as
> `18_dA-02` and `txtB-01`.
>
> **`18_dA-02` — which of the 19 solo `18_displacement` documents fail which clause.** The answer is that clause
> B ("no page may have every run out") cannot fire at all on this population — `n_out == n` implies the count
> clause already fires for every n ≥ 3, and the smallest page carries 24 runs. All 19 fail on the **count** clause;
> 5 of them also fail the tail clause beyond doubt. It then ranked the knobs by how many of the 19 they would
> clear and put a ceiling on the class for the first time: **5 documents clean outright, 5 marginal, 9 impossible
> by any level change.** Its rank 1 is the cell's `w:before` level (`DocxWriter.java:6911-6921` accepted,
> `:6923-6933` fallback) — the one vertical knob with a measured 1:1 response in Google that does not disturb the
> row pitch, which is exactly what the previous run's refutation did not test: it used that knob to try to move
> the *pitch*, and the pitch is what Google floors.
>
> **`txtB-01` — the .txt half.** It found the same class of defect I then fixed: the brief's 186-of-213 is eight
> days old, and the .txt half is **209 of 214, 5 failing, 97.7 % clean**, not 27 documents short. It then split
> those 5 into writer, checker and wall, and flagged six instrument problems in the .txt store — including that
> `abstained` is structurally always 0, so the store cannot report an abstention at all.
>
> ## What I did not do, and why
>
> I did not take `18_displacement` to a build. Its rank-1 construct needs a Google render per document to be
> measured, the knob is a model change that touches every table document in the corpus, and with the slot at
> 70 minutes a wrong broad change would have been worse than none — non-negotiable 3 is that no document gets
> worse. The lead is written down with its ceiling and its exact lines, which is the part the next run cannot
> reconstruct cheaply.
>
> `regress.py --check` PASSes and `measure_gate.py` reads READY before this commit. `google-safe` ran on the
> commit and reported that no construct Google ignores has spread.
>
>
>
>
> > **A document was never broken and the check could not see it.** `49_coloured_background_block_paragraph`
> > draws a shaded block with a 4.00 pt accent strip down its left edge. The source has three isolated rules:
> > the strip (`v`, x=52, y 146→262, t=4.00), a 0.9 pt rule at y=84 and a 0.5 pt rule at y=793.9. The Google
> > export keeps the two thin ones and was scored as having lost the fat one — the exact inverse of what a real
> > loss looks like. It is in the export, as an anchored-shape image:
> >
> >     xref 11  bbox Rect(49.625, 145.625, 54.125, 262.625)   -> 4.50 pt wide, 117 pt tall
> >
> > 4.50 > `RULE_BAND_REN` (4.25), so `_stroke_pictures()` never returned it as a band and the source's rule
> > had no candidate on its page. Both PDFs cropped at 150 dpi over the strip's own box are the same picture:
> > same edge, same width, same place. The ink was right; the measurement was wrong.
> >
> > ## Why this class, and why it is not a class this time
> >
> > The last run's table closed every large prize with a measurement: `18_displacement` (47.1) has a collectable
> > subset of **0**; `60_text_column_right_edge` (21.1) is closed by Google deleting embedded faces;
> > `59_shape_anchor` (15.6) is an instrument, not a construct; `04_chars_missing` (11.2) has 0 solo documents.
> >
> > So I asked the question the brief puts before every attempt — *if this works, which documents become CLEAN?*
> > — and answered it from the store instead of from the leverage table: **33 of 206 documents are exactly one
> > check from clean, and 24 of those 33 are already refuted by a finding.** The genuinely reachable set is **9
> > documents**, and `32_stroke_lines` holds **2** of them (`49_coloured_background_block_paragraph`,
> > `407_id_card_front_back`) with no recorded mechanism either way — the only class in the reachable set with
> > two solo documents and no refutation against it.
> >
> > ## What the change is
> >
> > The width test becomes **relative, and only for picture bands**: `_rule_segments(..., pic_band=8.0)` makes
> > picture bands up to 8 pt *candidates*, tagged `pic`, and `_rules_lost()` lets a `pic` candidate stand in for
> > a source rule only when `o.t <= max(RULE_BAND_REN, s.t + 1.0)`. Vector bands keep `RULE_BAND_REN` exactly
> > as before, so this can only turn LOST into preserved, and only where the ink is at the right position *and*
> > the right width for that rule. No document that passes today can move through this path.
> >
> > ## Falsification, because a check that passes on a broken page is worse than no check
> >
> > The same Google export was redacted to white over the strip's box and re-scored: `40/42 FAIL`,
> > `32_stroke_lines source=3 render=1` — still LOST. The check still fails when the ink goes.
> >
> > ## Corpus effect — every document that could move, measured
> >
> > Only 5 of 213 documents fail 32, so only 5 could change; all five were re-rendered in Google **in this run**
> > and re-scored. The four unchanged ones reproduce the store's totals exactly (33/42, 35/42, 37/44, 41/42), so
> > the instrument is otherwise untouched. **One document moved, none moved down.**
> >
> > | document | before | after | `32_stroke_lines` |
> > |:--|:--|:--|:--|
> > | `49_coloured_background_block_paragraph` | 41/42 | **42/42** | **PASS** |
> > | `407_id_card_front_back` | 41/42 | 41/42 | still FAIL — 8 of 46 lost |
> > | `331_pid_diagram` | 33/42 | 33/42 | still FAIL — 9 lost |
> > | `400_comic_page_speech_bubbles` | 35/42 | 35/42 | still FAIL — 35 lost |
> > | `600_reviewed_invoice_with_annotations` | 37/44 | 37/44 | still FAIL — 2 lost |
> >
> > `49_`'s `.txt` was already 9/9 clean, so the document is now clean on both halves: 42/42 Google, 9/9 txt.
> >
> > ## Why this is the second time, in one sentence
> >
> > `RULE_BAND_REN` was raised 4.00 → 4.25 on an earlier run for **this same document**, because LibreOffice
> > exports the strip 4.10 pt wide. Google is fatter again at 4.50 pt. A single global ceiling tracks whichever
> > renderer was measured last; the width test is now per-rule on the picture path, so it stops tracking.
> >
> > ## The lead the next run starts from
> >
> > `407_id_card_front_back` loses **8 of 46** rules and they are the two ID-card frames — `h` at y=70 and
> > y=220, `v` at x=40 and x=280, and the same four for the second card at y 250/400. 1 pt black rectangles,
> > none of them anywhere near the source coordinates in the render's 38 segments (tolerance 24 pt). It is the
> > **only other document whose sole failure is 32**, so it is worth exactly one clean document, and the
> > question is a construct one, not a width one.
> >
> > ## The blocker filed at 12:15 is a path rule, not a permission
> >
> > A fresh `.docx` built by this run was rendered in Google end to end — `/scratch/output` → `upload` →
> > `GOOGLEDRIVE_CREATE_FILE` → export → `gverify --collect` — and reproduced the store's `41/42 fail:
> > 32_stroke_lines` exactly. What fails is a *delegated* sub-agent, which cannot stage from `/scratch/output`
> > at all. Five documents were measured this way in this run, so the .docx after-side is not blocked for a
> > parent run.
>
>
>
>
> **Because the fix was proved in the renderer that does not count, and refuted in the one that does - before
> it was committed, not after.**
>
> The run opened with a sub-agent proving, in LibreOffice, that the row-fill rule at
> `DocxWriter.java:7010-7014` is the 18_displacement term: change `cellBeforeTw = rowHeightTw - cellBoxTw` to
> `cellBeforeTw = 0; cellBoxTw = rowHeightTw` and bus-timetable goes 41/42 to 42/42, median dy +3.2 to -0.0,
> worst 3.2 to 0.5, crossings 0 to 0, with three guard documents also improving. That is a clean local result.
>
> I built it, converted the document, and rendered the result in Google. **Google moved the median the other
> way: +3.22 pt to -5.37 pt, and the check still failed.** Same bytes, opposite verdict - a 5.4 pt disagreement
> between the proxy and the phone.
>
> Then I tried to find the constant that would zero it. Re-rendering the unmodified build in this run gave the
> control at +3.22 pt (the store's +4.20 is from an older engine and is stale by a point). `before` = 140 and
> `before` = 92 both gave +2.82 pt - the same median to the digit, with the worst run collapsing from -1.36 pt
> to -25.86 pt. So the knob is not a dial: Google snaps the row's text to a rung, the reachable medians are
> -5.37 and +2.82, and nothing in between exists. A check with a ~2.2 pt tolerance cannot be met by any value
> of it.
>
> The synthetic ladder explains why. In a 16.4 pt-row table, stepping `w:before` by 2 pt per row moved each row
> exactly 18.50 pt from the next, eight times over - Google honours `w:before` one-for-one, but because the row
> is `hRule="atLeast"` the ROW GROWS and the text keeps its place inside it. The displacement lands on every
> row below, not on the row that carries it, which is why a per-row fill constant cannot cancel it. Varying
> `w:line` with `before` at 0 gave spacings of 18.19, 17.53, 17.53, 17.53, 17.53, 16.50, 16.50 - non-monotonic,
> so the exact-line box is not a lever either.
>
> The engine tree is byte-identical to HEAD: `git diff` on `app/` is empty, `regress.py --check` PASSes, and
> `measure_gate.py` says READY on the engine the table was measured on. Three arms measured in Google, one
> patch refused, one finding written - and the next run starts from a ladder that costs one upload per table
> instead of four hand-edited renders on a real document.
>
>
> ## Why this run went to `47_margins`
>
> `classpick.py --leverage` is worth reading before the class, and it refused the class for me: every
> larger prize is closed by a measurement that already exists.
>
> | check | worth, clean docs | why I did not take it |
> |:--|--:|:--|
> | `18_displacement` | 47.1 | `FINDINGS/18-displacement-SPLIT-28NOV.md`: collectable subset of its 19 solo documents is **0**; four engine hypotheses already refuted in Google |
> | `60_text_column_right_edge` | 21.1 | Google deletes embedded faces at import — `FINDINGS/60-EDGE-IS-THE-FACE-BOTH-WAYS-28NOV-fixer.md` |
> | `59_shape_anchor` | 15.6 | instrument, not a construct — predicted CLEAN documents from a shape-only patch: 0 |
> | `04_chars_missing` | 11.2 | Google rasterises the box; no text layer to fix — 0 solo documents |
> | **`47_margins`** | **8.9** | **3 solo documents, and a construct nobody had built yet** |
>
> The reason is in the leverage table and in the three finding files above, not in the tool's suggestion.
>
> ## What I built, and what it measured
>
> **Hypothesis:** a field the page started at its own x should be reached by a `w:tab` stop at that x, not
> by a run of spaces — a tab stop is absolute and survives font substitution, a space is not. This is the
> construct `flowRow` already uses for a row of boxes, applied inside one box.
>
> **Built and compiled** (JDK 17 + PDFBox-Android 2.0.27.0, `pod-prep.sh` then `javac`, 36 s). All 214
> `.docx` rebuilt with the patched engine (`corpus-slice.py --force`, four slices, stamp
> `25ae964c8d3ed855`), then scored: **200 of 213** documents, `p2w.py` in five slices.
>
> | | documents |
> |:--|--:|
> | compared, patched engine vs published `RANKING.csv` | **200** of 213 |
> | unchanged (share5 within 0.01) | **195** |
> | **worse** | **4** |
> | better | 1 |
> | **became clean** | **0** |
>
> Worst: `39_small_caps_letter_spacing` **0.70 → 6.44**. And the document the whole construct was aimed at,
> `table-of-contents-dot-leaders`, reads `share5` **4.97 → 4.97** — identical to the hundredth — while its
> `.docx` carries **21** `w:tab` elements where it carried 1.
>
> **That is a refutation, not an untested idea.** The construct fires, it is in the file Google would
> receive, and the page does not move on the target while four other documents get worse. A claim of
> 40/42 → 41/42 for this document was made earlier this slot through `verify_google.py` against a
> LibreOffice render; the corpus metric the commit gate reads does not move at all, so the claim does not
> survive the renderer it was aimed at.
>
> Patch **reverted**. Written up as
> `FINDINGS/47-margins-TAB-FIELD-PINS-REFUTED-ON-CORPUS-28NOV-fixer.md`. Recorded as attempt 20, outcome
> `lead`, 0 of 200 moved.
>
>
> ## Why this run went to `47_margins`
>
> `classpick.py --leverage` is worth reading before the class, and it refused the class for me: every
> larger prize is closed by a measurement that already exists.
>
> | check | worth, clean docs | why I did not take it |
> |:--|--:|:--|
> | `18_displacement` | 47.1 | `FINDINGS/18-displacement-SPLIT-28NOV.md`: collectable subset of its 19 solo documents is **0**; four engine hypotheses already refuted in Google |
> | `60_text_column_right_edge` | 21.1 | Google deletes embedded faces at import — `FINDINGS/60-EDGE-IS-THE-FACE-BOTH-WAYS-28NOV-fixer.md` |
> | `59_shape_anchor` | 15.6 | instrument, not a construct — predicted CLEAN documents from a shape-only patch: 0 |
> | `04_chars_missing` | 11.2 | Google rasterises the box; no text layer to fix — 0 solo documents |
> | **`47_margins`** | **8.9** | **3 solo documents, and a construct nobody had built yet** |
>
> The reason is in the leverage table and in the three finding files above, not in the tool's suggestion.
>
> ## What I built, and what it measured
>
> **Hypothesis:** a field the page started at its own x should be reached by a `w:tab` stop at that x, not
> by a run of spaces — a tab stop is absolute and survives font substitution, a space is not. This is the
> construct `flowRow` already uses for a row of boxes, applied inside one box.
>
> **Built and compiled** (JDK 17 + PDFBox-Android 2.0.27.0, `pod-prep.sh` then `javac`, 36 s). All 214
> `.docx` rebuilt with the patched engine (`corpus-slice.py --force`, four slices, stamp
> `25ae964c8d3ed855`), then scored: **200 of 213** documents, `p2w.py` in five slices.
>
> | | documents |
> |:--|--:|
> | compared, patched engine vs published `RANKING.csv` | **200** of 213 |
> | unchanged (share5 within 0.01) | **195** |
> | **worse** | **4** |
> | better | 1 |
> | **became clean** | **0** |
>
> Worst: `39_small_caps_letter_spacing` **0.70 → 6.44**. And the document the whole construct was aimed at,
> `table-of-contents-dot-leaders`, reads `share5` **4.97 → 4.97** — identical to the hundredth — while its
> `.docx` carries **21** `w:tab` elements where it carried 1.
>
> **That is a refutation, not an untested idea.** The construct fires, it is in the file Google would
> receive, and the page does not move on the target while four other documents get worse. A claim of
> 40/42 → 41/42 for this document was made earlier this slot through `verify_google.py` against a
> LibreOffice render; the corpus metric the commit gate reads does not move at all, so the claim does not
> survive the renderer it was aimed at.
>
> Patch **reverted**. Written up as
> `FINDINGS/47-margins-TAB-FIELD-PINS-REFUTED-ON-CORPUS-28NOV-fixer.md`. Recorded as attempt 20, outcome
> `lead`, 0 of 200 moved.
>
>
> ## Why this run went to `47_margins`
>
> `classpick.py --leverage` is worth reading before the class, and it refused the class for me: every
> larger prize is closed by a measurement that already exists.
>
> | check | worth, clean docs | why I did not take it |
> |:--|--:|:--|
> | `18_displacement` | 47.1 | `FINDINGS/18-displacement-SPLIT-28NOV.md`: collectable subset of its 19 solo documents is **0**; four engine hypotheses already refuted in Google |
> | `60_text_column_right_edge` | 21.1 | Google deletes embedded faces at import — `FINDINGS/60-EDGE-IS-THE-FACE-BOTH-WAYS-28NOV-fixer.md` |
> | `59_shape_anchor` | 15.6 | instrument, not a construct — predicted CLEAN documents from a shape-only patch: 0 |
> | `04_chars_missing` | 11.2 | Google rasterises the box; no text layer to fix — 0 solo documents |
> | **`47_margins`** | **8.9** | **3 solo documents, and a construct nobody had built yet** |
>
> The reason is in the leverage table and in the three finding files above, not in the tool's suggestion.
>
> ## What I built, and what it measured
>
> **Hypothesis:** a field the page started at its own x should be reached by a `w:tab` stop at that x, not
> by a run of spaces — a tab stop is absolute and survives font substitution, a space is not. This is the
> construct `flowRow` already uses for a row of boxes, applied inside one box.
>
> **Built and compiled** (JDK 17 + PDFBox-Android 2.0.27.0, `pod-prep.sh` then `javac`, 36 s). All 214
> `.docx` rebuilt with the patched engine (`corpus-slice.py --force`, four slices, stamp
> `25ae964c8d3ed855`), then scored: **200 of 213** documents, `p2w.py` in five slices.
>
> | | documents |
> |:--|--:|
> | compared, patched engine vs published `RANKING.csv` | **200** of 213 |
> | unchanged (share5 within 0.01) | **195** |
> | **worse** | **4** |
> | better | 1 |
> | **became clean** | **0** |
>
> Worst: `39_small_caps_letter_spacing` **0.70 → 6.44**. And the document the whole construct was aimed at,
> `table-of-contents-dot-leaders`, reads `share5` **4.97 → 4.97** — identical to the hundredth — while its
> `.docx` carries **21** `w:tab` elements where it carried 1.
>
> **That is a refutation, not an untested idea.** The construct fires, it is in the file Google would
> receive, and the page does not move on the target while four other documents get worse. A claim of
> 40/42 → 41/42 for this document was made earlier this slot through `verify_google.py` against a
> LibreOffice render; the corpus metric the commit gate reads does not move at all, so the claim does not
> survive the renderer it was aimed at.
>
> Patch **reverted**. Written up as
> `FINDINGS/47-margins-TAB-FIELD-PINS-REFUTED-ON-CORPUS-28NOV-fixer.md`. Recorded as attempt 20, outcome
> `lead`, 0 of 200 moved.
>
>
> **The last open question on the corpus's second-biggest check was answered in Google, in both directions,
> and the answer is no — so the route is closed rather than half-built.**
>
> `60_text_column_right_edge` is worth 21.1 clean documents and five documents fail nothing else. The
> previous run's stated first job was to establish whether its font-embed probe was even decodable, because
> it had sent Google a malformed embed and could not tell "Google ignores embedded fonts" from "my embed was
> broken". This run built a verified-valid one and settled it.
>
> **Verified before Google saw it, on the exact file that was sent:** decoding the `.odttf` with the font's
> own `w:fontKey` returns a valid `DejaVu Serif`, 3528 glyphs, 21 tables; the *obfuscated* bytes are rejected
> as a font (`bad sfntVersion`), so the scramble is real; and LibreOffice draws `DejaVuSerif` from the same
> file while the embed-stripped copy falls back to `NotoSans-Regular`.
>
> **Then measured in Google, control and embed side by side:**
>
> | `.docx` sent | faces Google drew | widest line x1 | source PDF x1 |
> |:--|:--|--:|--:|
> | control | Calibri, ArialMT, Calibri-Bold, Arial-BoldMT | 480.14 pt | 538.6 pt |
> | verified-valid embedded DejaVu Serif | Calibri, ArialMT, Calibri-Bold, Arial-BoldMT | 480.14 pt | 538.6 pt |
>
> Identical to the hundredth of a point.
>
> **Why, and this is what makes it closed rather than "Google substituted anyway":** Google deletes the
> embed at import. The Google Doc exported back to `.docx` contains no `word/fonts/*.odttf`, no
> `w:embedRegular` and no font relationship. The bytes never reach the renderer, so no property of the embed
> — key order, relationship target, subsetting, family name — can change what Google draws. `google_safe.py`
> already listed `embedded .odttf faces` as a construct Google ignores; the measurement and the rule now
> agree, and the rule was right.
>
> **What is left of 60 on those five documents is a face Google does not have, not geometry the engine got
> wrong.** All five declare `DejaVuSerif`/`DejaVuSans` and none has a `fontTable.xml`. The two remaining
> routes are both trades, not fixes: rename to a face Google has (its substitute already *is* Calibri, 12 %
> narrower — the 28 Nov measurement shows five documents gain 60 and eight lose 53), or raise the declared
> size ~12 % so the substitute's advance matches, which makes every glyph visibly larger and loses
> `10_font_sizes` and `34a_span_size_match`. I took neither. The honest disposition is an `EXEMPT` entry for
> the five, and I did not write it: it moves `measure_gate.py`'s arithmetic and a count change made in the
> last twenty minutes of a slot, unverified against that gate, is exactly how the 18-19 Nov reports came to
> claim files the commit did not hold.
>
> **The second result is worth more than the first.** The blocker recorded at 12:15 today — "no engine
> change on the `.docx` side can be measured in Google in the same slot it is built" — is false, and this
> file already said so on 21 Nov. The s3key *can* be minted from a local file: copy to `/scratch/output`,
> then `upload(toolkit="googledrive", tool_slug="GOOGLEDRIVE_RESUMABLE_UPLOAD", path=...)` → s3key, then
> `GOOGLEDRIVE_RESUMABLE_UPLOAD` with `metadata.mimeType = application/vnd.google-apps.document` → a Google
> Doc id, then export as PDF. Four calls, about twenty seconds, run twice this slot, nothing in the Drive
> root. What made it look impossible is that `upload` requires `toolkit` and `tool_slug` and refuses
> `/scratch/work`. **"I cannot measure it in Google" is no longer a valid reason to revert a change
> unmeasured, and the next run must not give it.**
>
> No engine change was made, so nothing moved, and nothing was made worse: `regress.py --check` passed on
> this tree twice, the second time with google-safe running.
>
>
> Nothing was kept because the change was measured in Google and it did not finish the job, and the
> measurement is worth more than a kept change would have been.
>
> The run's hypothesis was Term B of 18_displacement: the emitted table places every row's content at the
> row's foot (DocxWriter.java:7010-7013 rewrites w:before to rowHeight minus the line box) instead of at the
> page's baseline, and on an unruled table the row top it measures against is invented - PdfToWord.java:9502
> uses 0.8 * rowPitch as the ascent. That predicts a uniform, per-row displacement, which is the shape
> bus-timetable shows at +4.2 pt.
>
> Four renders in Google, engine untouched, only the emitted .docx edited. The control reproduced the
> committed store to the digit (+4.2 pt, worst 5.9), so the deltas are the edit and not the renderer. Arm 1,
> lifting the baseline 2.75 pt inside a row kept 328 tw, bought 2.8 pt: 1:1, exactly as the hypothesis said,
> and cost 17 new text-crossing-rule crossings because the text rose inside a row whose rule did not move.
> Arm 2 moved the row with the text (328 to 262 tw) and went to -1.1 pt, worst 2.7, one crossing. Arm 3, half
> of arm 2, landed at -0.3 pt but with 51 crossings.
>
> So Term B is real and it is worth 2.8 of the 4.2 pt, and the last 1.1 pt cannot be trimmed by any constant:
> the crossing count is not monotonic in the shrink (17, 51, 1 across 0, 52, 66 tw). That is the same shape as
> the 17:41 run's refutation of a constant row rung, and it says the fix belongs where the baseline is
> computed - replace the 0.8 * lastPitch guess with the face's ascent - not in a constant. The document is
> still 41/42, so nothing is kept and the engine is untouched: git diff against the engine is empty.
>
> Two side results this slot: the 12:15 blocker that said a fixer run cannot render a patched .docx in Google
> inside its own slot is wrong and is closed - four renders, all four probe Docs deleted after scoring; and
> subagent B root-caused 60_text_column_right_edge to DocxWriter.java:4450, where the paragraph right indent
> is hard 0 for a left-aligned body line, so the PDF's measured right edge never reaches the file.
>
>
>
>
> **Because the thing I set out to prove turned out not to be provable with the probe I built, and I found
> that out before recording a number rather than after.** That is the run.
>
> The lead was `ARCHITECTURAL-GAPS-font-embedding-numbering-footnotes-0923-agent.md`: no document in the
> corpus embeds a face, Effra is on no phone, and embedding is the one route that could satisfy both
> `60_text_column_right_edge` and `53_embedded_faces` at once - the rename route is already refuted
> (28 Nov: five documents gained `60`, eight including three clean controls lost `53`).
>
> **Measured, on one document, in both directions:**
>
> | renderer of the SAME `.docx` | face drawn | widest line x1 | 60 |
> |:--|:--|--:|:--|
> | LibreOffice | `DejaVuSerif` | 539.85 pt | 42/42 PASS |
> | Google Docs | `Calibri`, `ArialMT` | 477.66 pt | 41/42 FAIL |
> | source PDF | `DejaVuSerif` 10 pt | 538.57-538.63 pt | - |
>
> `313_power_of_attorney` has **no geometry left to fix**: its `.docx` is a 42/42 document that Google
> scores 41/42 because Google does not have the face and sets it 12 % narrower. A census run in this slot
> agrees on the population - 59 stored documents fail `60`, 48 of the 59 pass under LibreOffice on the same
> `.docx`, and all five documents whose only failure is `60` pass there.
>
> **Then the probe that was supposed to settle it did not.** I post-processed the engine's `.docx` into an
> OOXML-embedded one and sent it through a live Google round trip. Google drew it in `Calibri` at
> 480.14 pt - the same substitution. **I did not record that as "Google ignores embedded fonts",** because
> I then renamed the embedded family to `ProbeFaceX` - a name on no box here - and LibreOffice drew it in
> `NotoSans` too, in both key orders and after moving the relationship to `fontTable.xml`'s own rels part.
> **My embed was never decodable, so the Google result measures Google ignoring a malformed embed.** The
> question is open, and the next run's first job is the local decoder check, not a Drive round trip.
>
> One mechanism nailed down both ways, one lead correctly refused, one commit, and a stated first test.
> **No engine change, so nothing moved, and nothing was made worse.**
>
>
> The run's one hypothesis was refuted in Google rather than in a proxy, and the refutation is worth more
> than a kept change would have been: it kills a change that a local measurement had already half-approved.
>
> The 18_displacement subagent grouped the class into four shapes and named shape B (five documents, a
> constant per-row ramp) as the one with an arithmetic cause: the engine declares a row 0.50 pt under the
> source pitch, and the ramp equals the shortfall to the twip. The proposed change was to fire the 10-twip
> pitch rung only where the declaration exceeds the source pitch.
>
> Tested in Google on the document the hypothesis was built from - 306_clinical_protocol_synopsis - by
> setting ROW_RUNG_UNDER_TW to 0: it goes 41/42 -> 40/42, med_dy -0.4 -> +6.3, worst_dy 6.6 -> 56.3. The
> rung is load-bearing. Reverted.
>
> The two points that refutation produced are the finding. 10 twips of declaration is worth 4.6 pt of page
> on eway-bill and 6.7 pt on 306, because the rung is applied per ruled row and Google lays ~0.75 pt of row
> per 10 twips. The correction each document needs is +1.9 pt and +6.3 pt - different amounts. So no
> constant rung, and no row-count-scaled rung either, can zero both: the rung is a 9x-13x amplifier being
> used as a fine trim. The residual belongs at the row's declaration, where one twip buys one twip, and
> that is the next run's first test, stated so it can fail.
>
> Nothing was committed to the engine. What was committed is the measurement, the two findings those runs wrote, and
> the proof that a fixer run CAN measure an engine change in Google inside its own slot - the blocker that
> said it could not is wrong, and six renders this run are the evidence.
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).
>
> Accounts share 20% of their significant words - a different account (the cut is 50%).
>
> Accounts share 15% of their significant words - a different account (the cut is 50%).
>
> Accounts share 32% of their significant words - a different account (the cut is 50%).
>
> Accounts share 32% of their significant words - a different account (the cut is 50%).
>
> Accounts share 17% of their significant words - a different account (the cut is 50%).
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).

Accounts share 19% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **10.2 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `txtA-01` | root-cause the 5 txt-failing documents on a real bui | 00:02 | - | - |
| `17_mB-01` | measure which engine txt fix is regression-free | 00:02 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 23:50 → running · 12 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 16 |
| Longest silence | **9.9 min** — from 23:51:12, after `lastmessage.py: running report.py for the numbers` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| measure or build - a conversion, screen or compile writes no beacon | **9 min** | `###################` |
| report - the report and the chain | **1 min** | `###` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 35 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
