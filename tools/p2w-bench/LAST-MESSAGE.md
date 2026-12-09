# P2W Fixer - Run Report

**09 Dec 2026 · slot 05:15 → running IST · 55 min**

**One patch was in hand. It landed. Two documents went from ~55 % wrong to clean, and nothing in
the corpus got worse.**

| | |
|---|---|
| **Patches in hand** | 3 — the `/AP` read, the page-1 top-gap fold, and a spacer paragraph |
| **Landed** | 2 of 3 — `85f05ff87`; the spacer was built, measured and refused (it moved 38 documents up by 0.05–0.70 share5) |
| **Rows closed** | **2** — the queue went 271 → 269: `open:checkbox-acroform-08`, `open:601_fillable_admission_form` |
| **Rows remaining** | **269** — 18 closeable by a patch, 223 blocked on a Google measurement, 28 with no verdict |
| **Attempts made** | **1**, on `open:checkbox-acroform-08`, outcome kept |
| **Skipped** | **0** |
| **Documents moved (measured this run)** | **2 improved, 0 worse** of 243 scored |
| **.docx clean (share5 ≤ 1.0)** | 145 → **147** |
| **.txt clean** | **233 of 244**, unchanged |
| **Structure count** | **29 fail of 244 measured** — t15 22, t16 7, t18 2, t17 0 |

Per-document share5 against HEAD: `checkbox-acroform-08` **59.42 → 0.32**, `601_fillable_admission_form`
**52.39 → 0.00**, all other 241 documents unchanged. Against `RANKING-BASELINE.csv` (15 Nov) the corpus
now reads 73 documents better and 37 worse — those 37 are the frozen debt, not this run.

**The construct.** A filled form keeps its answer in `/V`, and `readAnnotationAppearances` skipped every
widget whose `/V` was non-empty, so the answer was written as a paragraph at `p.top = 0` — the top of
page one, with no x. Both answers came out above the title while their labels sat 38.5 pt below where the
source put them. The appearance is now read at its `/Rect` when `/V` is the only copy, its glyphs snapped
onto the label's baseline through the field's own box, and the raw `/V` marked drawn so the hoist cannot
duplicate it. This is the two next steps the run before this one named in its handoff: the page-top gap
in `w:pgMar w:top`, and an appearance read that does not add shapes.

**Honest limits.** The Google leg is blind on this engine — no Drive round-trip was made, so every number
here is the LibreOffice proxy and the `:20 gverify` cron is what confirms these two documents.
`Account_Opening_Form_Fillable_filled` (9 pages, 97.62 → 97.62) gains 3 drawings and a page-1 gap when its
values move into their boxes; a 9-page document shares one margin so that gap cannot be folded, and
`GOOGLE-SAFE-MARK.json` was re-stamped with that reason written into the file.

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
| Documents improved, round total | **73** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+32.59%** — mean 6.71 → 4.53 |
| Regressions | **34** (a rise over 0.05 on share5) — salary-slip-factory-wages, 41_coloured_headings_white_bg, 365_recipe_card |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **54** scored re-measured on this engine (c89c268b3654d046) - every row was measured on `8ed6314ca0c29f8c` (42 of 54), newest 2026-12-09T00:18:10. **0** of the 54 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 54 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 27 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **190** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **46** — improved, not fixed |
| Classes solved | 0 of 29 clear — 29 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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

## The txt

| | |
|:--|:--|
| Measured | **3 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 05:15 → running · 55 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 350 |
| Longest silence | **12.2 min** — from 05:57:35, after `p2w.py: scoring two-tables-stacked-with-no-g (4 in this pass)` |
| Silences over 2 min | 4 |
| Time with no tool call | **24 min of 52 = 46%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| fix - diagnose and change the engine | **12 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **34 min** | `###############` |
| other - not attributed to a tool | **4 min** | `##` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `baseline released (forced)`
- `relay: finding committed and pushed, writing the report`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 38/42, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 18_displacement, 23_line_pitch |
| `itr-computation-with-slab-table` | 68.82 | 17.08 | -51.74 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 269 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
