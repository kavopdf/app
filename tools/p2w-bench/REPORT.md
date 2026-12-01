# Fixer report - 2026-12-01 23:24

```
# P2W Fixer - Run Report

**01 Dec 2026 · slot 23:24 → running IST · 32 min**

> **601_fillable_admission_form** improved — 1.00 → 0.00. Corpus ratchet clean across 214 documents.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **1** — 2 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `t12_word_invention` - taken from the pending list (57 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `t12_word_invention` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:53 | **kept** | 1/214 | txt instrument: a ZapfDingbats appearance has no Annex D table and the declaration reads code 0x33 as the digit 3; glyph_truth now contributes nothing for a character drawn through a face with no Anne |
| 23:55 | **lead** | 0/214 | P8 refuted: an empty /ToUnicode destination contributes no character - instrument-only it makes Prakashan WORSE (t01 98.5->93.0, t12 88->448) because the .txt carries the same chr(code) fallback, so d |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> The class is `60_text_column_right_edge`, worth 16.9 CLEAN documents and the second-largest prize on the
> board. Five documents fail nothing else, and all five draw **DejaVu Serif** — a face Google Docs does not have,
> so Google substitutes Arial, which is 13.06 % narrower over real prose, and every line the PDF drew to the
> column edge stops short of it. The engine's `BASE14` table had no DejaVu entry, so the name went into
> `w:rFonts` whole.
>
> **The face was measured, not guessed.** 1,049 Google Fonts families, `fontTools` advance widths over printable
> ASCII, then re-weighted by letter frequency on three real prose samples. Libre Baskerville is **-2.92 % on
> ASCII and +0.00 % on prose (worst sample +0.46 %)**, x-height 0.530 against DejaVu Serif's 0.536. Noto Serif is
> -6.62 % on prose; Arial is -13.06 %; Gelasio (Georgia clone) and Tinos (Times clone) are the *worst* candidates
> at -14.16 % and -22.26 %, because metric compatibility with Georgia and Times says nothing about a face far
> wider than both. The Regular figure was re-measured here from `fonts.gstatic.com` and reproduces to four
> decimals (57.0950), so the table is not one tool's opinion of itself.
>
> **Measured in Google, on the engine's own output**, with `SAME_FACE` admitting the rename so `53` still reads
> the face as surviving:
>
> | document | before | after | widest line's right edge, src -> render |
> |:--|:--|:--|:--|
> | `302_radiology_report` | 41/42 - `60` | **42/42** | 567.29 -> 572.01 (+4.72) |
> | `313_power_of_attorney` | 41/42 - `60` | **42/42** | 538.63 -> 544.77 (+6.15) |
> | `316_contract_with_schedules` | 46/47 - `60` | **47/47** | 538.61 -> 536.59 (-2.02) |
> | `321_auditors_report` | 41/42 - `60` | **42/42** | 538.61 -> 538.68 (+0.07) |
> | `370_offer_letter` | 46/47 - `60` | **47/47** | 538.62 -> 533.88 (-4.73) |
>
> Page counts match on all five. Before the change the same page read 475.60 against 543.74 — 68.1 pt short.
>
> **Why it is not committed, and this is the finding.** `regress.py --check` refuses it on **29 LibreOffice
> regressions**, worst `302_radiology_report` 1.36 -> 5.28, median +0.24. The reason is arithmetic: Libre
> Baskerville is 2.92 % narrower than DejaVu Serif and LibreOffice *has* DejaVu Serif, so every line in the proxy
> now ends a little short. In Google the same substitution is a 68 pt gain. **The two renderers disagree about
> which face is right and the gate can only see the one that is wrong.** Weakening the gate is not mine to do;
> both patches are saved under `FINDINGS/PATCHES/` and the next run lands them by settling that disagreement.
>
> **Two obstacles cleared on the way.** `fc-match "Libre Baskerville"` returned **Noto Sans** — the font was not
> on the pod, so LibreOffice would have rendered a serif document in a sans; the three faces were fetched from
> the Google Fonts CSS API and installed under `~/.fonts`, which belongs in `pod-prep.sh`. And PENDING item 1
> (2026-11-28, "the upload call needs an s3key") is answered: the platform `upload` tool mints an `s3key` from a
> file in `/scratch/output`, and `upload -> GOOGLEDRIVE_CREATE_FILE -> EXPORT -> artifacts[0].workspace_path` is a
> working loop. Five documents went through it with no 403.
>
> **What the next run starts from.** (1) Land the patch. (2) DejaVu Sans is the same defect at 68 documents —
> Work Sans is -1.81 % on prose against Arial's -13.06 %, unmeasured in Google, deliberately not attempted here.
> (3) `--changed-only` is broken: `corpus-changed.py --record` refuses with "129 document(s) are listed as
> changed" when only 37 `.docx` actually differ, forcing a full 30-minute re-score the tool exists to avoid.
>
>
>
>
>
>
> `18_displacement` is the largest prize left and it has been worked nine times. This run took the two
> leads the previous run left open and built both of them into the engine, converted the corpus on each,
> and measured them in Google on the four documents that fail this check and nothing else. Both are
> refuted, and the refutation is worth more than either would have been: it removes the two hypotheses
> that have been absorbing slots.
>
> **The first is the rung ladder.** Google does lay a table row at the nearest 15 twips to its
> `w:trHeight`; that is measured and it is not in question. But writing the declaration so the rungs
> alternate around the page's pitch — the fix the law implies — moves 72_bank_statement the wrong way
> by 2.5 pt in the median and fixes nothing. On 74 and price-list it moves the right way by 0.9 and
> 1.5 pt of `worst_dy` and neither reaches tolerance. Two documents did not change their declaration at
> all and are identical to a tenth of a point, which is the control that says the pipeline is stable.
>
> **The second is the header's 75 twips.** The previous run measured that 72's first row is laid
> 3.75 pt short of its declaration and called it "worth more than the ladder fix". Giving those 75
> twips back makes the document worse, and so does giving them back on 74. The number that was never
> read is the source's own header pitch: 17.91 pt on 72, not 18.00. The row is not short of the page —
> it is short of its own declaration, and the page is not at the declaration either.
>
> **And the gap that is left is the useful part.** `dy.py` on 72's base render shows the error is a
> slope, `dy = +3.26 + 0.00952*y` with a 0.60 pt residual, +0.12 at the top of the page and +4.19 at
> the bottom against a 3.0 pt tolerance — exactly what seventeen rows of +0.25 pt predicts. So the
> arithmetic of the class is right. But when the engine writes declarations whose mean is 16.985 pt
> against a page pitch of 17.00 — a quarter of a point over the whole table — the render moves 2.5 pt.
> **The render moves five times further than the declarations say.** That gap is not the cell
> placement: the declaration-only build shifts 72 by exactly the same 2.5 pt. It is not the flow
> charge. It is produced by the declaration alone, and nobody has measured where it comes from.
>
> That is what the next run starts from, and it is a cheaper question than either of the two this run
> closed: one document, the engine's own output, `w:trHeight` edited one row at a time, and the render
> read back — which is the measurement the 17:55 probe made for five single rows and never made for a
> table whose declarations were written by the engine.
>
> One measurement worth inheriting besides that: `score-slice.py` does **36 documents per 200 s slice**
> on this pod, so a full 213-document re-score is about 20 minutes, not the 43 the brief quotes. A built
> engine change is landable inside one slot. What this run did not have was a change worth landing.

## The txt

| | |
|:--|:--|
| Measured | **4.6 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 23:24 → running · 32 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 18 |
| Longest silence | **15.9 min** — from 23:24:58, after `gaps.py: reading the timeline` |
| Silences over 2 min | 4 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `###` |
| fix - diagnose and change the engine | **4 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **20 min** | `##############` |
| record - attempt, handoff, class rows | **2 min** | `##` |
| report - the report and the chain | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 26 item(s) you can close - run pending.py and take them in its order before the class below. 302_radiology_report is a 60_text_column_right_edge document, not 53: its stored row was stale. Next run: check 53 after any face rename on 313/316/321/370, and 53 reads the .docx so it needs no Google trip. 59-C (check-side, worth 15.1 clean) is still the largest unlanded move.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
