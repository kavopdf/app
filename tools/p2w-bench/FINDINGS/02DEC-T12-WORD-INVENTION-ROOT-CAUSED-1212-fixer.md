# t12_word_invention root-caused to the engine: a table welds a body line's glyphs into a cell, and the row pass cannot see the ruled grid

**02 Dec 2026, fixer slot 10:58, measured by a sub-agent (24 min), recorded here by the fixer.**
Engine HEAD `2d7332b40254490c`. Patch: `02DEC-T12-WORD-INVENTION-PdfToWord-glyph-claiming.patch`
(applies clean against HEAD, verified with `git apply --check`).

## The three documents, and what is invented

`txt_gate.py --report` → 214 scored, 211 clean, 3 failing `t12_word_invention`. Read the live store
`tools/p2w-bench/txt/RANKING-TXT.csv` (the top-level `RANKING-TXT.csv` is marked STALE).

| document | src chars | txt chars | invented |
|---|---:|---:|---:|
| `041122-Account_Opening_Form` | 48845 | +14 | `(Authorised signatory)` once more, plus one `Y` |
| `Account_Opening_Form_Fillable_filled` | 48939 | +14 | the same 14 |
| `Prakashan_Print_Fidelity_Handbook` | 23240 | +88 | eight label/value rows written twice |

Context, measured: `041122` .txt line 629 is `(Authorised signatory)Y` and line 631 is
`(Authorised signatory)`; the page draws the label once. `Prakashan` .txt lines 869-876 repeat lines
854-868 verbatim (`CLASSIFICATION` source 2 / txt 3, `REVIEW DUE` 1 / 2, `11:42` 12 / 13).

## Mechanism, two distinct faults in `PdfToWord.java`

**(a) Account forms.** The date boxes are a ruled grid; the label's first glyphs fall inside the last box,
and `tableFromCells`' run-continuation fallback (`PdfToWord.java` ~7946-7956, `if (hit < 0 && prevCell >= 0
&& ...) hit = prevCell;`) carries the rest of the run in, welding the box's `Y` onto it. The body-side
dedup (~1440-1490) keys on `(text, face)` plus a vertical band, so `(Authorised signatory)` cannot match
the cell's `(Authorised signatory)Y`, and both writers emit the label.

**(b) Prakashan.** `buildTables` finds nothing on the page; `findTables` (the pdfplumber edge grid) finds
the bordered panel; `rowTables` then re-cuts the same label/value lines into two borderless tables. All
three structures coexist in the model. The line is `PdfToWord.java:1061`:
`rowTables(rawLines, firstPass, pageWidth)` — `firstPass` is only `buildTables`, while the page's ruled
tables are built at `:1307` by `findTables`. On a page where the first finds nothing and the second finds
the panel, the row pass is blind to it, and the `(text,face)+band` guard cannot help because both
structures are tables.

## Engine, not instrument — the deciding measurement

The surplus is real characters (14 / 14 / 88), not re-tokenisation; the **`.docx` carries the same
duplication** (`CLASSIFICATION` x3, `(Authorised signatory)` x2 in `word/document.xml`), which a txt-only
artefact cannot do; and the source draws each string once. `PdfToWord` owns both `convert()` and
`writeTxt()`, so both writers inherit it.

## What was measured, and what was not

Measured with the real instrument (`verify_txt.compare`), engine rebuilt, the three PDFs re-converted:

| document | t12 before | t12 after |
|---|---|---|
| `041122-Account_Opening_Form` | 14 invented — FAIL | **0 — PASS** |
| `Account_Opening_Form_Fillable_filled` | 14 — FAIL | **0 — PASS** |
| `Prakashan_Print_Fidelity_Handbook` | 88 — FAIL | **0 — PASS** |

Their other failures are untouched (t06, t09, t01/t03/t07) and remain.

**Not measured, and this is why it is a lead and not a landing:** the 214-document before/after count, and
`regress.py --check`. Change (B) hands `findTables` results to `rowTables`, which suppresses row-pass lines
on any page where the ruled grid overlaps them — exactly the population the row pass exists for (BOQ, bank
statement, ITR schedule). It also removes glyphs from body paragraphs, so it moves the `.docx` too.

## What the next run does, in order

    git apply tools/p2w-bench/FINDINGS/02DEC-T12-WORD-INVENTION-PdfToWord-glyph-claiming.patch
    bash tools/p2w-bench/build-engine.sh
    python3 tools/p2w-bench/corpus-convert.py --force -j 4
    python3 tools/p2w-bench/restamp_txt.py --run --budget 150   # 214 txt in ~2.5 min
    python3 tools/p2w-bench/restamp_txt.py --report             # the 214-document count
    # then the docx leg, because (B) edits body paragraphs:
    python3 tools/p2w-bench/score-slice.py --budget 250         # x6-7, ~28 min
    python3 tools/p2w-bench/rank.py && python3 tools/p2w-bench/regress.py --stamp --only docx
    python3 tools/p2w-bench/regress.py --check

The txt leg is the cheap half and it is 3 of the 3 remaining txt failures: measure it first, because if the
patch breaks the row-pass population it will show up there in 2.5 minutes rather than in a 28-minute score.
