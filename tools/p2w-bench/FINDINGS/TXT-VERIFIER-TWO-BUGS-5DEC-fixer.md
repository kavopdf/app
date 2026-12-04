# Two verifier bugs cost the .txt table five documents; both are fixed and measured

**Run:** 05 Dec 2026, fixer slot 01:58 IST.
**Scope:** `tools/p2w-bench/verify_txt.py` only. No engine file, no document, no `.docx`.

The txt leg of the commit gate carried 7 regressions against `RANKING-TXT-BASELINE.csv`. Two of them
were not engine defects at all: the verifier was misreading two documents and crashing on a third.
Both are fixed here, and the corpus was re-scored before and after to show nothing moved the other way.

## 1. `error:rc2` on 600_reviewed_invoice_with_annotations - a missing dict key

`_src_pages()` appends FreeText (type 2) and Stamp (type 13) annotation notes to the page's line list
as `{text, x, y, right, size, upright}` - no `by`. `b8447c4a` (4 Dec) introduced `_src_row_count()`,
which sorts *every* line with `key=lambda l: (l["by"], l["x"])`. It walks into the annotation line and
raises `KeyError: 'by'`. `verify_txt.py:1939` turns that into `return 2`, and `txt_rank.py:score()`
turns a missing JSON into `error:rc2`.

It is engine-independent: the crash happens before the engine's `.txt` is read (verified with an empty
`.txt`), and a control document with no annotations scores normally.

**Fix:** the annotation line gets `"by": _r.y0`. A FreeText/Stamp note has no baseline in the content
stream; its rect top is the only vertical position it has.

**Measured:** `600_reviewed_invoice_with_annotations` went `0,0,-1,0,error:rc2` ->
`8,8,0,4,-`, which is exactly the row it held on 15 Nov (`RANKING-TXT-BASELINE.csv`). A PyMuPDF scan of
all 244 corpus PDFs finds exactly one document with a content-bearing FreeText/Stamp annotation, so this
path cannot reach another row.

## 2. `t02_position` on four equation documents - a one-character key in the ruler fit

`_ruler()` builds `by_text` - stripped line text -> the columns it was seen at - and keeps only keys
whose occurrences all agree on a column. A **one-character** key ("1", "+", "=", a Greek letter) has no
identity: the same character is set inside a sentence at one x and stands alone as a display equation
at another, so the (x, column) pair it produces carries one occurrence's x and another occurrence's
column, and it joins the least-squares fit with the pairs that mean something.

**Fix:** `len(k) > 1` in the same comprehension.

**Measured, whole corpus, one engine, 244 documents:**

| | before | after |
|---|---:|---:|
| documents failing `t02_position` | 4 | 0 |
| documents failing at least one check | 44 | 40 |
| documents newly failing | - | **0** |

`eq-mixed-06` was the gate regression (it is `t01 t02 t07 t12` now against a baseline of
`t01 t04 t07 t12`); `eq-display-02`, `eq-inline-01` and `eq-integral-04` were already failing and also
clear. `eq-inline-01` now **abstains** on `t02` and `t08` rather than passing them: with the
one-character keys gone its ruler has too few pairs and `_ruler()` returns None. That is a loss of
evidence, not a pass, and it is stated here rather than counted as a win.

## How the before/after was taken

The "before" is `before.csv`: 244 documents scored with `verify_txt.py` at `HEAD` on the current engine,
produced in a **separate sandbox by a separate process** from the "after". The "after" is
`restamp_txt.py --run` in this tree. Comparing them: 1 error row fixed, 4 documents better, **0 worse**,
238 unchanged. The published table was rewritten by `restamp_txt.py --apply`:
`tools/p2w-bench/txt/RANKING-TXT.csv`, 5 rows moved, 224 of 244 clean.

## What this does NOT fix

The gate still refuses, on five named engine regressions that are pre-existing damage from `b8447c4a`
and `5f025c38`, not from this change:

    t12_word_invention   601_fillable_admission_form, Account_Opening_Form_Fillable_filled
    t13_amount_columns   71_invoice_space_aligned_no_rules, price-list-2col-dense-right-aligned,
                         table-inside-two-column-page

- **t12, both rows:** the surplus is the single character `3`, twice on 601 and five times on Account.
  Both are fillable forms, and `5f025c38` is the commit that started emitting widget appearance text
  into the `.txt`. Either the writer is emitting a list number the page does not draw, or the source
  reader does not see the widget's appearance stream - the same shape as bug 1 above, and it should be
  settled on the source side first, because a form's option `3` is drawn by its widget, not by the
  content stream.
- **t13, all three rows:** a patch was built and measured this run and **refuted** - see
  `TXT-T13-PATCH-REFUTED-5DEC-fixer.md`. The guard at `TxtWriter.java:802` is load-bearing; raising the
  whole column clears `t13` and costs `price-list-2col-dense-right-aligned` its `t02_position`
  (88 -> 82 against a 90% bar). Do not apply it.

## 416_many_tiny_pages has no `.txt` on a fresh pod

`restamp_txt.py --apply` refused until it was scored, because `corpus-slice` treats it as docx-exempt and
never writes its `.txt`. `convert_one()` produced it in 10.4 s. Its row is unchanged (`9,9,0,3,-`)
although the `.txt` is 43,198 bytes rather than the 44 bytes the restamp log recorded - worth a look,
because a 44-byte `.txt` for a 300-page document was never a faithful description of it.
