# Fixer report - 2026-11-28 22:40

```
# P2W Fixer - Run Report

**28 Nov 2026 · slot 22:40 → running IST · 1 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8480** of 9011 (94.1%) on 213 documents |
| Check-instances still failing | **531** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - kept change: 1 code commit(s) in this window, first: findings: add the LibreOffice contrast - 539.12  vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; .txt age: measured 8.9 h ago vs nothing re-measures it on a schedule; run window: RUN.json says this run began at 22:40 vs TIMELINE.jsonl records the claim at 22:16, so the window was reset and the duration is short |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (62 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 22:39 | **lead** | 0/None | 60-P's load-bearing assumption tested in Google on a synthetic probe: Google normalises w:jc=distribute to w:jc=both on import (5x both, 0x distribute in its own export) and both leaves a one-line par |

## Why nothing moved, in this run's own words

> > **Because the run tested the one assumption a planned patch rests on, and the test came back "no" -
> > in Google, in one round trip, before the patch was built.**
>
> The open work this slot was pointed at is `60_text_column_right_edge`. The map left by the 25 Nov
> three-class root-cause run ends with a short ordered list, and its second item is a falsification, not a
> build: patch 60-P pins a text column's right edge with `w:jc="distribute"` plus a per-line right indent, it
> measured 42/42 on five documents in LibreOffice, and **nobody had ever asked Google whether it keeps the
> construct.** The finding says what to do about it in one sentence - if Google honours it, land it; if not,
> record the refutation and stop proposing it.
>
> Google does not honour it. A synthetic probe - six paragraphs of one line of text, the same page geometry as
> the corpus - was uploaded, converted, exported and measured. Google **rewrites every `w:jc="distribute"` to
> `w:jc="both"` on import**: the source file carries three `distribute` and two `both`, and Google's own export
> of the same document carries five `both` and no `distribute` at all. And `both` leaves a one-line paragraph at
> its natural width, so the line sits the same distance from the column edge as a plain left-aligned line.
>
> The same file through LibreOffice pins that line to within a point of the column edge and stretches even the
> last line of a multi-line paragraph. Same bytes, one renderer right at the edge and the other far from it -
> the proxy/phone disagreement in a single table, and the fifth construct in this repository where a
> LibreOffice pass was never evidence about Google.
>
> So 60-P is refuted before a line of it was written for the corpus, and the class's remaining avenue is a
> trade, not a fix: make the text itself the right width, which collides with `10_font_sizes`. That trade is
> now the first thing to measure, and the measurement is the same five calls this run used.
>
> Two things came out of it that outlive the class. **The Google loop is not blocked**: blocker 12:15 says a
> patched `.docx` cannot be rendered in Google in the slot it is built because the upload needs an `s3key`, and
> this run uploaded, converted, exported and measured a file that did not exist an hour before it, in one slot,
> in four calls - the `s3key` is what the platform `upload` tool returns, and the only trap is that the file
> must be copied to `/scratch/output` first. And the run leaves the mechanism of a construct written down, with
> both renderers measured on it, which is what the next slot needs to avoid rebuilding 60-P.
>
> Full numbers, both renderers, in
> `tools/p2w-bench/FINDINGS/60-P-ASSUMPTION-REFUTED-GOOGLE-NORMALISES-DISTRIBUTE-2310-relay.md`.

### The run before this one said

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

Accounts share 15% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **8.9 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 22:40 → running · 1 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 6 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| record - attempt, handoff, class rows | **1 min** | `######################` |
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

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
