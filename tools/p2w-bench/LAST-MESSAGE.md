# P2W Fixer - Run Report

**09 Dec 2026 · slot 06:15 → running IST · 30 min**

> **600_reviewed_invoice_with_annotations** improved — 49.97 → 8.22. Corpus ratchet clean across 244 documents.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **1** — 1 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **73** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+35.15%** — mean 6.71 → 4.35 |
| Regressions | **34** (a rise over 0.05 on share5) — salary-slip-factory-wages, 41_coloured_headings_white_bg, 365_recipe_card |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **54** scored re-measured on this engine (ab31fe10cec0a1c0) - every row was measured on `c89c268b3654d046` (28 of 54), newest 2026-12-09T01:09:43. **0** of the 54 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 54 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 27 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **190** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **46** — improved, not fixed |
| Classes solved | 0 of 29 clear — 29 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |

## The patch: what was in hand, and what landed

Two changes were in hand at the claim. **One engine change landed**, with its evidence, and one tool
bug that blocked every .txt stamp was fixed in the same commit (`68c53c86e`, pushed).

**Landed - `PdfToWord` stamp caption.** `600_reviewed_invoice_with_annotations`, the corpus's only
annotated document, hoisted the stamp's `/Contents` `Approved` as a paragraph at `p.top = 0` - the top
of the page - although the stamp's own `/AP /N` already prints the word. That one paragraph cost the
document twice: 8 characters the page never draws twice, and a 38 pt push on every run below it.

| 600, LibreOffice leg (`verify_google.py` on the converted .docx) | before | after |
|:--|--:|--:|
| checks passing | 39/44 | **40/44** |
| `05_chars_extra` | 8 extra | **0** |
| `18_displacement` runs out (budget 3) | 56 of 56 | **24 of 56** |
| `18_displacement` median / worst | 152.6 / 234.9 pt | **2.7 / 22.0 pt** |
| share5 (RANKING.csv) | 49.97 | **8.22** |

The case is taken from the `/Contents` on the glyphs, so the .docx carries the exact string
`50_annotation_text` asks for; each glyph keeps its drawn characters in `Glyph.origText` so the .txt
still says `APPROVED` and `txt-rows.py` keeps 600 at 21/21 rows. Without that, 600's row integrity
went to 20/21 on the case alone - measured, not assumed.

**Landed with it - `restamp_txt.py`.** `_stamp_engine()` read `.stamp`'s *docx* fingerprint, so
`STATE-TXT.json` could never equal `regress.engine_fingerprint("txt")` and `--stamp` refused every
.txt table it had just measured. It now asks `regress` for the .txt id.

**Not taken, and written down so the next run does not re-derive it:** rewriting the glyphs to the
`/Contents` case also satisfies `50_annotation_text` (2/3 -> 3/3) but moves the .txt row `APPROVED` to
`Approved`, and `txt-rows.py` compares a row case-sensitively - one document worse on the .txt leg for
a check the document cannot pass anyway (see the finding).

`regress.py --check`: **PASS**, both formats, full 244-document corpus, no document worse.
`txt-gate`: the 3 documents that differ from its 06 Dec baseline (`601_fillable_admission_form`,
`Account_Opening_Form_Fillable_filled`, `checkbox-acroform-08`) differ by population only, every
verdict unchanged, and the same 3 fail on the pristine HEAD engine - the baseline is stale, not this
change. 600 no longer appears in it.

**Google leg: blind.** No gverify result carries the engine in the tree, so every number above is the
LibreOffice proxy. The :20 gverify cron re-measures.

## Attempts and findings

**1 attempt, 1 kept.** `content-partly-lost-and-displaced`, recorded in `ATTEMPTS.json` as kept,
moved 1, completed 0 - 600 improved but is not clean (4 checks still fail).

**0 .docx and 0 .txt documents became CLEAN this run.** The .txt is unchanged at 233 of 244 clean; the
.docx gained one improved document, not a clean one.

**A finding, because two checks cannot both pass on this document.** `50_annotation_text` wants every
annotation `/Contents` in the .docx; the sticky note's `Rate for HSN 8536 confirmed with PO.` is 39
characters no page prints, and `05_chars_extra` charges exactly those 39 as invented. Measured both
arrangements: note hoisted -> 50 reads 3/3 and 05 reads 39 extra; not hoisted -> 50 reads 2/3 and 05
reads 0. Narrowing 50 to the subtypes a reader actually paints (`FreeText`, `Stamp`) - the allow-list
`annotationTextOf` and `verify_txt.py`'s `glyph_truth` already use - is what would take 600 to 3/3
without moving 05. Recorded in
`FINDINGS/09DEC-50-ANNOTATION-TEXT-AND-05-CHARS-EXTRA-CANNOT-BOTH-PASS-fixer.md`, not done: a check is
the measurement, not a fixer's to edit for a number.

The next row, `scan-receipt-07` (share5 20.00), was diagnosed but not attempted: its receipt image is
placed correctly and the failing ink is the source's own garbage OCR text layer, emitted as body
paragraphs beside the image. That needs its own run.


## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 06:44 | **kept** | 1/1 | 600: stamp /Contents was hoisted at page top although its /AP already prints the word; now skipped when the appearance draws the same words (case-insensitive for stamps, exact for free-text). share5 4 |

## The txt

| | |
|:--|:--|
| Measured | **2 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 06:15 → running · 30 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 161 |
| Longest silence | **13.1 min** — from 06:30:46, after `p2w.py: scoring Account_Opening_Form_Fillabl (2 in this pass)` |
| Silences over 2 min | 2 |
| Time with no tool call | **17 min of 28 = 64%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `####` |
| build - compiling the engine | **1 min** | `#` |
| fix - diagnose and change the engine | **13 min** | `##########` |
| measure or build - a conversion, screen or compile writes no beacon | **7 min** | `######` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `baseline released (forced)`
- `content-partly-lost-and-displaced -> kept`
- `600 landed (40/44, share5 49.97->8.22); next row: scan-receipt-07`

## Next run

1. `scan-receipt-07` - the scanned receipt whose text layer is garbage; the image is right, the text
   layer is emitted beside it as body paragraphs.
2. `hand-note-ruled-01`, `hand-note-plain-02` - the next two rows in the queue's own order.
3. 600 is one instrument change from clean (see the finding). Do not spend another attempt on its code.
