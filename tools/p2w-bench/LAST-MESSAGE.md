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

Two attempts, one kept and one refuted, both on the `.txt` instrument — the side where a change can be
measured end to end in one slot without Google.

**Kept.** The four remaining `.txt` failures were root-caused on 29 Nov and their fixes written down but
never landed. The cheapest, P6, is "a span whose face is ZapfDingbats contributes no character".
Implemented exactly that way it changed nothing: the two ticks in `601_fillable_admission_form` are not
page content. The page's own `/Resources /Font` holds only Helvetica; the ZapfDingbats face is reached
only from a checkbox widget's appearance, whose `/AP /N` is a **state dictionary** and whose tick is
drawn by a 9x9 Form that the appearance invokes. `get_text()` paints annotation appearances into the page
text, so the source carried two `3` characters the glyph walk never saw, and `_ap_stream_text` returned
`""` for every checkbox in the corpus because it only understood `/N N 0 R`. With `/AS` selection and one
level of `/XObject` recursion, `601` goes from `t01` 97.6 FAIL to **7/7 PASS**, and the full 214-document
re-score moves **210 → 211 clean with zero documents worse** — compared row by row in `RANKING-TXT.csv`,
not by the tool's own verdict.

**Refuted.** P8, "an empty `/ToUnicode` destination contributes no character", looked like the same
one-clause instrument change and is not. Deleting those characters from the source side alone makes
`Prakashan` **worse**: `t01` 98.5 → 93.0 and `t12` 88 → **448**, while `t03` 421 → 392 and `t07` 1171 →
1121 improve. The 29 Nov note says "the `.txt` is right, the reference is not"; it is half right. The
`.txt` does not carry the Malayalam or Urdu letter the glyph really is — it carries the **same
`chr(code)` fallback**, because PDFBox has no better answer either. So the two sides agree today on those
43 codes, and removing one side's copy turns an agreement into 360 invented characters. P8 needs the
engine half as well. Reverted; `git diff` on `verify_txt.py` is empty.

**A third defect, found on the way.** `txt_rank.py` took the rotation cursor's modulus from the
n-document slice it had just built, so the cursor was always 0. Twelve consecutive `--rescore` passes
each printed `scoring 20 of 0` and the table still held the same four failures — the exact starvation the
cursor was added on 30 Nov to stop. Fixed; the next pass reported `scoring 20 of 20`.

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

One, `general-purpose`, on the table row-pitch question. It ran **inside** the turn (a scheduled run
has no later turn for an agent to answer in) and took 15.9 min — the longest silence in the table above.
Its measurement is real and it is in the report: the engine declares 17.000 pt exactly, Google lays each
row on a 0.75 pt grid and 17.000 is 0.25 below the same grid point on all seventeen rows, so the error
sums instead of cancelling. `FINDINGS/18-LOOK-THE-PITCH-IS-A-GRID-01DEC` territory — but the row-pitch
patch is already measured as a LibreOffice regression (5 of 6 solo-`18` documents worse), so the finding
does not unblock it.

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
