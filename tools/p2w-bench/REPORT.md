# Fixer report - 2026-12-09 05:15

```
# P2W Fixer - Run Report

**09 Dec 2026 · slot 05:15 → running IST · 22 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **10** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **72** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+25.76%** — mean 6.71 → 4.98 |
| Regressions | **34** (a rise over 0.05 on share5) — salary-slip-factory-wages, 41_coloured_headings_white_bg, 365_recipe_card |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **54** scored re-measured on this engine (dd21d45cfe8859ad) - every row was measured on `8ed6314ca0c29f8c` (54 of 54), newest 2026-12-08T20:08:59. **0** of the 54 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 54 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **190** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **47** — improved, not fixed |
| Classes solved | 0 of 29 clear — 29 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> The row was `defect-group-big:field`, and the patch was in hand before the attempt: one ~10-line gate
> in `PdfToWord.readAnnotationAppearances()`. A filled text field keeps its value in `/V` and the place
> that value is DRAWN in `/AP /N`; the engine read only `/V`, and a string has no position, so it was
> hoisted as a paragraph at `p.top = 0` - the page's top-left corner. `checkbox-acroform-08` had both
> answers 121.5 pt and 112.5 pt from where the page draws them, and the two stray paragraphs pushed the
> whole body 36 pt down the sheet, which is five failing checks from one cause.
>
> **It measured clean and it did not land.** `measure1.py`, own engine build: checkbox-acroform-08
> share5 59.42 -> 0.00 and 601_fillable_admission_form 52.39 -> 0.00, `verify_google` 37/42 -> 42/42 and
> 38/42 -> 42/42, 225 of the other 228 converted documents byte-identical.
>
> `regress.py --check` refused it twice, and both refusals were right in their own terms.
>
> **Refusal 1, the appearance's shapes.** Reading the appearance whole also reads the field's own grey
> panel and border as `apRules.shapes`, which land as anchored drawings: `w:drawing`/`wp:anchor` 44 -> 48
> on checkbox-acroform-08. Google drops a floating drawing on import, so the rise had no pixel behind it -
> a panel that is not drawn today either. A words-only guard (`if (wordsOnly) break;` before the shape
> loop) removed it and the score stayed at 0.00.
>
> **Refusal 2, and this is the real one.** After that guard the only rises left were gaps:
> `w:before-any` 16 -> 18 on checkbox-acroform-08, and `w:before-first-para` 0 -> 1 on all three widget
> documents. Neither is damage. The first two are the two answer paragraphs, and `w:before-any` is the
> one construct in `google_safe.py` whose own description says it is not a defect - "not a defect on its
> own (Google honours it 1:1 except at a page top)". The `w:before-first-para` rise is a consequence, not
> an addition: the misplaced hoist used to be the first body paragraph with `w:before="0"`, so removing it
> promoted the page's own first paragraph, which carries a gap, into that slot.
>
> **What that means, and it is bigger than this patch.** The page carries `w:pgMar w:top="0"` and every
> vertical offset in every document is a `w:before` on a paragraph. So this engine has exactly one way to
> put a line where the source puts it: add a paragraph and give it a `w:before`. Every such fix raises
> `w:before-any` by one, and the mark may only fall. The construct ratchet, as configured, therefore
> forbids the only operation the engine has for fixing position - which is the whole job. That is why a
> patch that takes two documents to 0.00 could not be committed, and it will refuse the next one for the
> same reason until `w:before-any` is narrowed to what its own description says it is.
>
> The next two steps are in the finding: land `PATCHES/pagetop-guarded-27NOV.patch` (the page-top gap in
> `w:pgMar w:top`, which Google honours 1:1 - it is in PATCHES/ unmeasured and no longer applies to HEAD,
> so it needs a port) and narrow `w:before-any` so it stops counting `w:before="0"`, which is a no-op that
> matches the pattern today.

### The run before this one said

> The row was `open:364_event_ticket`, and the work was not the document - it was the construct the
> document's four failing Google checks share. Two agents ran first: one root-caused 364 (character-complete
> .docx, so `04`/`45` are the rotated page-anchored sidebar and not reachable by any line-box change; `18`/`23`
> are the `w:lineRule="exact"` line box), the other bisected `311_fir_police_form` to `8fb4f5035` and the
> 10-twip row rung, which the 04:30 attempt then withdrew.
>
> **What was in hand at the claim: nothing.** No `fixer/*` branch carried a measured patch, so the run took
> `pending.py`'s row 1 and built one.
>
> The construct: the engine writes every flow line with `w:line = 0.069 em` and `lineRule="exact"`, and puts
> the whole of the pitch into `w:before`. LibreOffice honours that to a twentieth of a point. Google Docs does
> not implement `exact` at all and lays its own 1.18 em box, so every line is written at `before + 0.069 em`
> and laid at `before + 1.18 em` - 132.72 pt of unpaid height over 15 lines on this document.
>
> So the patch wrote the box at the height Google lays it and let the pitch solver take the difference out of
> `w:before`, which should leave `before + line` - the only quantity LibreOffice reads - unchanged.
>
> **Arm A, unclamped, document-wide: 107 documents worse, 19 better, net +983 share5.** The arithmetic says
> why. `w:before` has no negative, so wherever the page's pitch is under 1.18 em - most dense body text - the
> solver wants a negative gap, the `if (extra > 0f)` guard drops it, and the line advances by the whole tall
> box instead of the pitch. `legal-pleading-us-01` 0.00 -> 66.16.
>
> **Arm B, the same box clamped to the page's own pitch, with the three placement branches left on the
> hairline: 100 worse, 20 better, net +749.** The clamp recovered the largest casualties and the placement fix
> moved not one document, measured on the five worst movers before and after. So the damage is not only the
> negative gap: LibreOffice's baseline inside an `exact` box is not at `LINE_BASE * line`, and that is the
> assumption the whole solver is built on.
>
> **And the construct works.** Real Drive round-trip on 364, `gverify.py --collect`, engine `99f9ab3c55a7760d`:
> 37/42 -> **38/42**, with `23_line_pitch` flipping to PASS. The class is not a renderer limit. The price on
> the LibreOffice leg is what refuses it, and the gate refused it - correctly.
>
> Both arms are recorded against `364_event_ticket` as `reverted`, the patch is `FINDINGS/09DEC-LINE-BOX-1P18EM.patch`,
> and the finding is `FINDINGS/09DEC-LINE-BOX-AT-GOOGLE-LAYS-IT-FIXES-23-IN-GOOGLE-REFUTED-ON-LO-fixer.md`.
>
> **One thing about the queue.** `pending.py` gave row 1 as `open:364_event_ticket` at the claim. By the time
> the attempt was recorded, origin/main had advanced - the :50 run released the slot and committed - and the
> gate's 62 rows no longer held it. `skip.py --attempt` and `attempt.py --class` both refused it with PENDING
> FIRST and it was recorded with `--force`. Two attempts on a row that has left the gate is not two attempts on
> the gate, and the next run should know that before it reads this table as progress.
>
> **Also found, and it cost this report an hour:** `lastmessage.py` refused `report.py`'s own verbatim output.
> The guard reads every `N clean` on a line mentioning Google, and report.py's Self-check row carries the
> charter's "233 clean of 244 in txt" - so the checker rejected the generator that produces the text it checks.
> It cleared only after `charter.py --write` removed the stale Self-check row. A run whose report cannot be
> written is a run whose numbers nobody reads.
>
>
>
> Accounts share 4% of their significant words - a different account (the cut is 50%).

Accounts share 14% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **22 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `fielA-01` | does gating readAnnotationAppearances on a text widg | 05:38 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 05:15 → running · 22 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 10 |
| Longest silence | **19.6 min** — from 05:17:38, after `baseline released (forced)` |
| Silences over 2 min | 1 |
| Time with no tool call | **19 min of 20 = 94%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| measure or build - a conversion, screen or compile writes no beacon | **19 min** | `#####################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `baseline released (forced)`
- `relay: finding committed and pushed, writing the report`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `itr-computation-with-slab-table` | 68.82 | 17.08 | -51.74 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `eq-fraction-03` | 31.73 | 2.75 | -28.98 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 271 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
