# P2W Fixer - Run Report

**28 Nov 2026 · slot 18:55 → running IST · 51 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8480** of 9011 (94.1%) on 213 documents |
| Check-instances still failing | **531** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 1 vs ATTEMPTS.json history 2; kept change: 5 code commit(s) in this window, first: 60_text_column_right_edge: font embedding refute vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 18:55 | **lead** | 0/1 | Term B measured in Google on bus-timetable with 4 renders (control +3 arms). Control reproduces the store exactly: med_dy +4.2. Arm1 (w:before 317->251, row kept 328) -> +1.4, i.e. 1:1 for 2.75 pt of |
| 19:44 | **lead** | 0/None | Font embedding measured in Google on 313_power_of_attorney: a verified-valid embedded DejaVu Serif renders identically to the control (Calibri, x1 480.14 pt both). Exporting the Google Doc back to .do |

## Why nothing moved, in this run's own words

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

### The run before this one said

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

Accounts share 20% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **6.0 h ago** |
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
| Slot window | 18:55 → running · 51 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 8 |
| Longest silence | **46.4 min** — from 18:59:28, after `lastmessage.py: running report.py for the numbers` |
| Silences over 2 min | 1 |
| Obstacles | 2 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| record - attempt, handoff, class rows | **1 min** | `#` |
| report - the report and the chain | **49 min** | `#####################` |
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
