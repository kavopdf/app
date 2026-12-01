# Fixer report - 2026-12-02 03:24

```
# P2W Fixer - Run Report

**02 Dec 2026 · slot 03:24 → running IST · 7 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 8.2 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (57 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:24 | **lead** | 0/213 | Libre Baskerville rename applied, converted 214/214, proven to reach every .docx (302 DejaVuSerif->Libre Baskerville, 37 renamed, 0 DejaVuSerif left); scoring stopped at 196/213 because soffice exits |

## Why nothing moved, in this run's own words

> **The change was applied, converted, and proven to reach every document — and then the corpus could not be
> measured, because the renderer starves the last 18 documents.** Libre Baskerville is the strongest lead in
> the store: five documents measured clean in Google Docs on 01 Dec (41/42 → 42/42, 46/47 → 47/47). This run
> applied both patches, recompiled, converted 214/214 on engine `6379559daf7bdc6b` and checked the result
> independently of the tool that produced it: `302_radiology_report.docx` went from naming `DejaVuSerif` to
> naming `Libre Baskerville`, 37 of 214 documents now name it, and **zero** still name DejaVuSerif. The five
> Google-proven documents are all in that 37.
>
> **That refutes the previous run's diagnosis.** The 00:56 run concluded `corpus-convert.py` builds from the
> committed tree, so an uncommitted engine change cannot reach a `.docx`. It does. There is no `git` call in
> `corpus-convert.py` or `corpus-slice.py`; the compile is `javac` over the working tree. The likelier cause of
> its `0 of 214` is `pod-prep.sh` skipping `javac` when no source is newer than `out/.engine-ok` — a patch
> applied with a preserved mtime is invisible to that test.
>
> **Scoring reached 196 of 213 and would not go further** across five calls (budgets 250, 210, 180, 200, 1200,
> and a direct `p2w.py --budget 280`). The 18 documents left out are exactly the expensive ones — landscape
> pages, 5-page bank statements, very long tables. `p2w.log` shows the same line 43 times in one call:
> `soffice gave no render in 5s for: landscape-page-inside-portrait-document.docx`. The identical command by
> hand, cold profile, writes an 88,965-byte PDF in **6.1 s**. A 5 s window against a 6.1 s document is the
> whole defect; `PER_DOC` is 90 s, so the window the retry actually got was the budget's remainder, not
> `PER_DOC`. Two orphans from earlier killed calls were still converting when the last attempt ran; killing
> them changed nothing.
>
> **Nothing could be committed.** `rank.py` refuses below 212 measured, so the tables were never published and
> the engine patch could not pass leg 3. The patches are reverted in the tree and unchanged in
> `FINDINGS/PATCHES/`; the whole measurement is written up in
> `FINDINGS/LIBRE-BASKERVILLE-REACHES-THE-DOCX-AND-THE-LAST-17-CANNOT-BE-RENDERED-0330-fixer.md`.
>
> **Next run, in this order:** read `CONV_EVIDENCE` for one of the 18 (`granted` and `ran` are recorded per
> path) and find out why `soffice_pdf()` returns in 5 s when the same command writes a PDF in 6.1 s — the
> profile sweep killing its own launch, or `_settled()` accepting a still-growing file. Fix that, score 212,
> then `rank.py` → `regress.py --stamp --only docx` → `--check` → commit engine + instrument + tables in one
> commit. That is a 30-minute run, and it lands five Google-proven documents.

### The run before this one said

> **The one change worth landing this run is already measured in Google and I could not land it — and the
> reason is a pipeline defect, not a hard problem.** The `dejavuserif → Libre Baskerville` rename is five
> documents clean in Google (measured 01 Dec: 302, 313, 316, 321, 370 all 41/42→42/42 and 46/47→47/47). I
> applied both patches, converted 214/214 and scored 213/213 — and then found **0 of 214** outputs name Libre
> Baskerville while all 214 still name `DejaVuSerif`. `corpus-convert.py` builds its engine from a copy
> refreshed from **committed** HEAD; `regress.py` fingerprints the **working tree**. So an uncommitted engine
> change converts the OLD engine and is stamped with the NEW engine's id, and `--check` passed both legs on a
> corpus that did not contain the change. I reverted the commit rather than land a false green. The exact
> order that lands it in ~45 minutes is in
> `FINDINGS/CORPUS-BUILDS-FROM-COMMITTED-TREE-NOT-WORKING-TREE-02DEC-fixer.md` — commit the patch first, then
> convert, and grep one output for `Libre Baskerville` before spending a score on it.
>
>
>
>
>
>
> Two attempts, one kept and one refuted, both on the `.txt` instrument — the side where a change can be
> measured end to end in one slot without Google.
>
> **Kept.** The four remaining `.txt` failures were root-caused on 29 Nov and their fixes written down but
> never landed. The cheapest, P6, is "a span whose face is ZapfDingbats contributes no character".
> Implemented exactly that way it changed nothing: the two ticks in `601_fillable_admission_form` are not
> page content. The page's own `/Resources /Font` holds only Helvetica; the ZapfDingbats face is reached
> only from a checkbox widget's appearance, whose `/AP /N` is a **state dictionary** and whose tick is
> drawn by a 9x9 Form that the appearance invokes. `get_text()` paints annotation appearances into the page
> text, so the source carried two `3` characters the glyph walk never saw, and `_ap_stream_text` returned
> `""` for every checkbox in the corpus because it only understood `/N N 0 R`. With `/AS` selection and one
> level of `/XObject` recursion, `601` goes from `t01` 97.6 FAIL to **7/7 PASS**, and the full 214-document
> re-score moves **210 → 211 clean with zero documents worse** — compared row by row in `RANKING-TXT.csv`,
> not by the tool's own verdict.
>
> **Refuted.** P8, "an empty `/ToUnicode` destination contributes no character", looked like the same
> one-clause instrument change and is not. Deleting those characters from the source side alone makes
> `Prakashan` **worse**: `t01` 98.5 → 93.0 and `t12` 88 → **448**, while `t03` 421 → 392 and `t07` 1171 →
> 1121 improve. The 29 Nov note says "the `.txt` is right, the reference is not"; it is half right. The
> `.txt` does not carry the Malayalam or Urdu letter the glyph really is — it carries the **same
> `chr(code)` fallback**, because PDFBox has no better answer either. So the two sides agree today on those
> 43 codes, and removing one side's copy turns an agreement into 360 invented characters. P8 needs the
> engine half as well. Reverted; `git diff` on `verify_txt.py` is empty.
>
> **A third defect, found on the way.** `txt_rank.py` took the rotation cursor's modulus from the
> n-document slice it had just built, so the cursor was always 0. Twelve consecutive `--rescore` passes
> each printed `scoring 20 of 0` and the table still held the same four failures — the exact starvation the
> cursor was added on 30 Nov to stop. Fixed; the next pass reported `scoring 20 of 20`.

Accounts share 18% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **8.2 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 03:24 → running · 7 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 26 |
| Longest silence | **2.1 min** — from 03:26:22, after `corpus-slice: 40 of 214 converted` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **5 min** | `################` |
| measure or build - a conversion, screen or compile writes no beacon | **1 min** | `###` |
| record - attempt, handoff, class rows | **1 min** | `###` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below. 302_radiology_report is a 60_text_column_right_edge document, not 53: its stored row was stale. Next run: check 53 after any face rename on 313/316/321/370, and 53 reads the .docx so it needs no Google trip. 59-C (check-side, worth 15.1 clean) is still the largest unlanded move.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
