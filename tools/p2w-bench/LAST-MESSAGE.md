# P2W Fixer - Run Report

**04 Dec 2026 · slot 13:32 → running IST · 3 min**

> **Five documents reached every applicable check this run, all measured in Google through
> `probe-docx.sh`.** Three instrument defects, each committed separately, each one-directional so that
> no document can get worse: `26_text_overlap`, `61_blank_not_filled`, `32_stroke_lines`. The store rows
> for the five still carry their old verdicts until the gverify cron re-measures them, so the clean count
> below is the store's 53, not the 58 that these five renders show.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **53** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 27 documents |
| 3 or more | 73 documents |

## Progress

| Check-instances passing | **9648** of 10283 (93.8%) on 236 documents |
| Check-instances still failing | **635** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **53** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **10** of those 53 were scored on the full 47-check set; the other 43 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - attempts: RUN.json counter 3 vs ATTEMPTS.json history 2; .txt age: measured 7.9 h ago vs nothing re-measures it on a schedule; run window: RUN.json says this run began at 13:32 vs TIMELINE.jsonl records the claim at 13:00, so the window was reset and the duration is short |
| Document-moves this run | **1** — 3 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.44%** — mean 6.71 → 7.62 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **67** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `32_stroke_lines` - taken from the pending list (1 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `32_stroke_lines` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 13:32 | **kept** | 2/None | A fill that IS the page is not a fill OVER the page. Google's PDF export puts one white 596x842 pt rectangle on every page (coverage 0.999, measured on two clean documents); 61 only convicts when the |
| 13:35 | **kept** | 1/None | A rule inside a rasterised shape is not a band. Google exports the two card boxes of 407 as 320x201 px images at (39.5,69.5)-(280.25,220.25) and (39.5,249.5)-(280.25,400.25); the pixmap is dark 21/255 |

## Why these three, and why not 18

`classpick.py --leverage` puts `18_displacement` at 52.1 clean documents and 24 documents fail nothing
but it. A sub-agent censused all 24 on the built `.docx` and answered the question the previous run left
open: **no one-pass lever exists, 0 documents become clean.** Its new falsifier is the decisive one —
114 rows in 12 of the 53 currently-clean documents are declared exactly at their page's pitch, so firing
the rung blanket breaks twelve clean documents to reach twelve failing ones. The residual cannot come off
the PDF either: `341` and `320` T1 share the same 260 tw declaration, the same 13.0 pt pitch and the same
rule weight, and have residuals of +0.50 and +1.00. So 18 was left alone on evidence, and the run took
the three classes whose only remaining documents fail nothing else.

Each of the three was a document convicted of a mark it does not have:

* **26** — `purchase-order` and `invoice-line-items-qty-rate-amount`, both 46/47. The four counted runs
  are two U+200B and the two lines they touch. Google emits **one U+200B per `<w:tab/>`**, in a box
  1.2 pt taller than the line and 1.7 pt above it. The source has no U+200B and the `.docx` has none.
  Two arms that changed the document instead were built and measured and **both are refuted** — deleting
  the lone-space run before the tab, and merging that space into the preceding run, each leave the count
  at 4. The space is not the cause; the tab is.
* **61** — `hand-note-mixed-03` and `hand-note-stamp-04`, both 40/41. The one "invented fill" is a
  596x842 pt white rectangle at (0,0), coverage 0.999 of the page, and it is on **every** Google export:
  two clean documents carry the identical rectangle. It convicts only when the source's paper is cream
  (248,249,244), because then the white page is not `_near(rgb, paper)` and the 25-point grid reads the
  source as blank everywhere. Both documents are cream scans.
* **32** — `407_id_card_front_back`, 41/42, 8 of 46 rules lost. The two card boxes arrive as 320x201 px
  raster images, and the pixmap is dark 21/255 all along y=70 and x=40. The reader looks for thin picture
  bands (8.0 pt) and a 320x201 image is not a band. A pixel fallback for rules already called LOST takes
  8 -> 0; it samples every 0.5 pt because the second box's top edge sits at y=249.0 in the render against
  y=250.0 in the source.

Before and after, all in Google, all on the engine in the tree (`ffc0602ac3221d26`):

| document | before | after | the counted mark |
|:--|:--|:--|:--|
| `purchase-order` | 46/47 | **47/47** | 4 -> 0 (two U+200B from two `<w:tab/>`) |
| `invoice-line-items-qty-rate-amount` | 46/47 | **47/47** | 4 -> 0, same |
| `hand-note-mixed-03` | 40/41 | **41/41** | 1 -> 0 (the page's own white rectangle) |
| `hand-note-stamp-04` | 40/41 | **41/41** | 1 -> 0, same |
| `407_id_card_front_back` | 41/42 | **42/42** | 8 -> 0 lost rules (two rasterised boxes) |

`regress.py --check` passes after each commit. `measure_gate.py` reads READY.

## The txt

| | |
|:--|:--|
| Measured | **7.9 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|:--|:--|:--|
| `18_two-pass-design` | does 18_displacement have a one-pass lever, and what would the two-pass be | 07:31 | yes, `18-TWO-PASS-DESIGN.md` | 15 min |
| `47_margins_lever` | the engine lever for `47_margins`, and which documents become clean | 07:46 | yes, `47-MARGINS-LEVER.md` | 3 min |

Both returned inside the slot and both changed the plan. The first closed `18_displacement` as a
one-pass target with a falsifier the previous three runs did not have (114 rows in 12 clean documents
declared at their page's pitch). The second measured that `47_margins` compares **no margin at all** —
no `pgMar` is read, the engine writes `pgMar` 0/0/0/0 on every section, and the check is a left-ink
anchor plus an indent structure test — so `317`, `380` and `392` are not a margin construct and the
`380`/`392` pair is Google substituting a face for `DejaVuSansMono`, which is check 60's construct.

## Timing

| | |
|:--|:--|
| Slot window | 13:32 → running · 3 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 13 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| record - attempt, handoff, class rows | **1 min** | `######` |
| other - not attributed to a tool | **2 min** | `################` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `61_blank_not_filled -> kept`
- `probing 407 stroke_lines and 79 shape_anchor`
- `measuring 32 pixel fallback on 407`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 1 item(s) you can close - run pending.py and take them in its order before the class below. Land nothing new before measuring what 60 now closes at corpus scale. The face-substitution guard in verify_google.py (commit a234812c) took 302, 316, 321 and 370 to CLEAN in Google and cleared 60 on 335, 340, 317, 343 as well - SEVEN documents, measured on the engine's own output, not a probe. It refuses 313 and 301 (their ArialMT groups span 0.803-1.091, not one ratio) and those two are the reason to believe it. NEXT: run the ratchet - attempt.py --class 60_text_column_right_edge --ratchet <docs> - because the guard has never been seen at corpus scale, and re-measure the remaining 60-failing documents (313, 301) plus any of the 227 rows still on the old engine that carry 60. CORRECTION TO THE PREVIOUS HANDOFF: it says '60 is CLOSED - the face rename is a regression - do not reopen it'. The RENAME is still a regression and still closed; the INSTRUMENT is not the rename, and the instrument was wrong: it charged the document for a typeface Google substituted. Do not revert the guard. Its refutation is also measured: word/fontTable.xml declaring DejaVuSerif (family roman, panose1) plus its content-type and rels entries renders the identical ArialMT face list and the identical -68.13 pt, so no .docx construct stops the substitution. SEE FINDINGS/60-FACE-SUBSTITUTION-NOT-COLUMN-MOVE-04DEC-fixer.md.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
