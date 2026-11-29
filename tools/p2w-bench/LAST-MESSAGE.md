# Fixer report - 2026-11-29 12:44

```
# P2W Fixer - Run Report

**29 Nov 2026 · slot 12:44 → running IST · 8 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - attempts: RUN.json counter 5 vs ATTEMPTS.json history 4; kept change: 3 code commit(s) in this window, first: FINDINGS: 47_margins on 380 is a face substituti vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; run window: RUN.json says this run began at 12:44 vs TIMELINE.jsonl records the claim at 12:17, so the window was reset and the duration is short |
| Document-moves this run | **0** — 5 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `60_text_column_right_edge` - taken from the pending list (68 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `60_text_column_right_edge` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 12:44 | **lead** | None/None | three Google arms on 302 (baseline / rename to 'DejaVu Sans' / name-matched embedded fontTable+odttf): all 41/42, 60 FAIL, body right edge 400.0 pt in every arm - the embed is a no-op in Google; lette |
| 12:51 | **lead** | None/None | three Google arms on 302 (baseline / rename to 'DejaVu Sans' / name-matched embedded fontTable+odttf): all 41/42, 60 FAIL, body right edge 400.0 pt in every arm - the embed is a no-op in Google; lette |
| 12:52 | **lead** | None/None | 380_runbook_terminal_output: the 3-unregistered-run failure is NOT a duplicate-key mispair - the pairing is one-to-one on both sides (verify_google.py:5790, :5835-5837, :5984-5992) and 20 source runs |
| 12:52 | **error** | None/None | could not produce a known-good embedded-font .docx to settle whether Google honours embeds at all: LibreOffice with EmbedFonts+EmbedOnlyUsedFonts in a private profile wrote fontTable.xml with zero odt |

## Why nothing moved, in this run's own words

> Nothing moved because I took the one class where the missing measurement was a yes/no question, and the
> answer was no.
>
> `60_text_column_right_edge` is the only failing check on five documents, so it was the largest per-attempt
> prize on the board: clear the check and five documents become CLEAN. The 28 Nov run had already measured
> the mechanism - `DocxWriter` names `DejaVuSans`, writes no `word/fontTable.xml` and no embedded face, and
> Google substitutes a face 12.7% narrower, so body lines end 59-70 pt short - and it left one question
> unanswered because it ran out of slot: does Google honour an embedded font? That is a three-upload
> question, and this slot answered it.
>
> Three arms, one variable apart, on the engine's own `302_radiology_report.docx`: baseline as written;
> the same file with the family renamed to `DejaVu Sans` (the space form that matches the font's internal
> family); and the same file with a complete ECMA-376 embed - `word/fontTable.xml`, three obfuscated
> `odttf` parts carrying the PDF's *own* DejaVu subsets, the fontTable relationship, the `odttf` Default
> and `fontTable` Override in `[Content_Types].xml`, and `<w:embedTrueTypeFonts/><w:saveSubsetFonts/>` in
> `settings.xml`. Each was uploaded, converted and exported by Google, and scored by `verify_google.py`.
>
> All three came back 41/42, failing `60` and nothing else. Body right edge 400.0 pt mean, 572.0 pt maximum,
> 34 lines, in all three. The exported face in all three is Google's substitution - Verdana, Calibri,
> ArialMT. `53_embedded_faces` passes in all three, so the embed cost nothing and bought nothing. The arms
> are the same document to a tenth of a point.
>
> Then I checked the two levers that were left before writing any engine code, and both are closed by rules
> this project already paid for. `w:spacing` (letter-spacing) and `w:w` (character width) are on
> `google_safe.py`'s list of constructs Google ignores - that is non-negotiable 4, and a patch that spreads
> one is refused by the gate. And any rename that is not DejaVu breaks `53_embedded_faces`, which the 28 Nov
> run measured with Noto Sans.
>
> So the class has no engine-side fix on this evidence: the name is constrained by `53`, the advances are
> constrained by Google's substitution table, the two constructs that could widen text are constructs Google
> drops, and the embed measured as a no-op.
>
> What I will not claim is that font embedding is dead. It is unproven in one direction: I could not get a
> known-good embed onto the pod to test against, so "Google ignores embeds" and "Google ignored *my* embed"
> are still the same measurement. I tried to produce one - LibreOffice with `EmbedFonts` set in its user
> profile - and it wrote a `fontTable.xml` with zero `odttf` parts, and the setting was gone from the
> profile on the next launch. That is the exact next test, and it is worth one because 76 of 213 corpus
> PDFs draw a DejaVu face.
>
> That is the shape of the run: one question that needed three uploads, answered; one hypothesis that
> looked like a 76-document lever, measured as a no-op on the renderer that matters; two levers closed by
> the project's own rules rather than by a guess. Zero documents moved. Five documents are still one check
> away, and the check is now known not to be reachable from the name, the spacing or the embed as
> constructed.

## The txt

| | |
|:--|:--|
| Measured | **2.3 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `60_tA-01` | font embedding path + insertion points + subset metr | 12:49 | - | - |
| `47_mB-01` | is the 3-unregistered-run failure a duplicate-key mi | 12:51 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 12:44 → running · 8 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 27 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `######` |
| record - attempt, handoff, class rows | **0 min** | `##` |
| report - the report and the chain | **5 min** | `##############` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 38 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.


## What this run settled, beyond the table

**The embed was made and measured in Google, not reasoned about.** Three arms on `302_radiology_report`,
identical except for one variable: baseline (41/42, `60` FAIL), family renamed to the space form
`DejaVu Sans` (41/42, `60` FAIL), and a complete ECMA-376 embed - `fontTable.xml` plus three obfuscated
`odttf` parts carrying the PDF's own DejaVu subsets, the relationship, the content-type entries and
`<w:embedTrueTypeFonts/>` (41/42, `60` FAIL). Body right edge 400.0 pt mean and 572.0 pt maximum in all
three; Google's substitution face unchanged; `53_embedded_faces` passing in all three. The embed is a
no-op in the renderer the user opens.

**Two other levers are closed by the project's own rules, not by opinion.** `w:spacing` (letter-spacing)
and `w:w` (character width) are on `google_safe.py`'s ignore list - a patch that widens text with them is
refused by the gate. And any family name that is not DejaVu breaks `53_embedded_faces`, which the 28 Nov
run measured with Noto Sans.

**What is still open, and the one command that closes it.** Whether Google honours embedded faces *at
all* is unproven: no renderer on this pod could confirm that arm C's package decodes, because LibreOffice
resolves `DejaVu Sans` by name to the installed face and rejected a foreign-name build outright
(`RelayProbe1`, advances scaled 1.5x -> `NotoSans` fallback). A known-good embed would settle it. I tried
to make one with LibreOffice (`EmbedFonts` + `EmbedOnlyUsedFonts` written into a private
`registrymodifications.xcu`, then `--convert-to 'docx:MS Word 2007 XML'`); it wrote a `fontTable.xml`
with **zero** `odttf` parts and the profile setting was gone on the next launch. That failed attempt is
the next run's first step, and it is worth one attempt because **76 of 213** corpus PDFs draw a DejaVu
face.

## Next run

1. **Do not implement font embedding in `DocxWriter`.** Its effect on Google has now been measured as
   zero for the name-matched form. If it is revisited, revisit it as the known-good-embed test above, not
   as an engine change.
2. **`60_text_column_right_edge` is not reachable from the name, the spacing or the embed as
   constructed.** If it is taken again, take it as a table: for each of the five solo documents, which
   face Google substitutes, and whether any family name that still satisfies `53` matches those advances.
   Four of the five may not be this defect at all - only sources that draw a DejaVu face are.
3. **`47_margins` on `380` needs no instrument change** - it is the same face-substitution defect as
   `60`, charged by a different check. The mono-face map that gives it 42/42 trades `47` for `53`, so it
   cannot be shipped alone.
4. **`18_displacement`, the ruled arm** remains as the 28 Nov run left it: falsify on
   `330_cad_drawing_sheet` or `64_newspaper_uneven_columns_ad_boxes` before writing code.
