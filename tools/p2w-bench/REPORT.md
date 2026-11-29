# Fixer report - 2026-11-29 12:57

```
# P2W Fixer - Run Report

**29 Nov 2026 · slot 12:57 → running IST · 1h 03m**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 4 vs ATTEMPTS.json history 3; kept change: 2 code commit(s) in this window, first: FINDINGS: the row-snap patch moves bytes on 16 a vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; run window: RUN.json says this run began at 12:57 vs TIMELINE.jsonl records the claim at 12:17, so the window was reset and the duration is short |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `none` - taken from the pending list (65 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `none` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 13:59 | **lead** | 0/None | row-snap patch applied, engine built, 214/214 documents converted on the patched engine (0 failed), but corpus-changed.py --record said '0 changed' because its manifest had already rotated past a patc |
| 14:00 | **lead** | 0/None | gate third leg gets its producer (no check class, recorded as none): regress.py --check compares ENGINE-STAMP to the tree and nothing wrote benchmarks/RANKING.csv+STATE.json outside a full gate.py --b |
| 14:00 | **lead** | 0/None | the 127 U+FFFD in 041122-Account_Opening_Form and its fillable twin are written into the PDF's own /ToUnicode CMap (<0123>/<0124>/<0126> -> FFFD) and the embedded subset carries no cmap and no post ta |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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
| Measured | **3.4 h ago** |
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
| Slot window | 12:57 → running · 1h 03m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 56 |
| Longest silence | **8.1 min** — from 13:42:58, after `corpus-slice: 12 of 14 converted` |
| Silences over 2 min | 7 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **21 min** | `#############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **12 min** | `########` |

The unattributed row is 8 distinct beat(s) that matched no phase. They said:

- `attempt 2: apply 15twip row snap, build`
- `checking gate after engine revert`
- `finishing corpus on HEAD for the gate (1/3)`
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
