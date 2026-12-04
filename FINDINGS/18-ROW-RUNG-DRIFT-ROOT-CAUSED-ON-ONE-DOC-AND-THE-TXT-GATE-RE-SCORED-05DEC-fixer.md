# `18_displacement`: the row rung drifts -0.50 pt a row, root-caused to one line; and the .txt gate was blind, not dead

**05 Dec 2026 · fixer · engine in tree `c14083d9f9959da4`**

## 1. The drift, measured on `table-across-page-break-repeated-header`

Method: build the tree's engine (`pod-prep.sh`), convert with `ConvertOne`, render the `.docx` with
LibreOffice 7.4.7.2 to PDF, and read every table row's baseline on both sides with PyMuPDF. 45 rows, three
pages. Artifact: `row-baselines-table-across-page-break-repeated-header.csv`.

| | source PDF | .docx |
|:--|--:|--:|
| row pitch, page 1 | **18.40 pt, exactly, every row** | 17.50 / 18.50 alternating |
| first row of a page | 93.69 | 94.20 (**+0.51**) |
| row 20 of a page | 461.69 | 451.70 (**-9.99**) |
| total table height, page 1 | 386.40 pt | **375.0 pt** |
| footer baseline | 816.38 | 806.40 |

So it is **(b) an accumulating drift at a constant -0.50 pt per row**, resetting at each page's header - not
a block shift and not a jump at a page break. The arithmetic closes: 386.4 true -> 386.0 after the 1 pt rule
grid -> 375.5 after 10 tw on 21 rows -> 375.0 after 5 tw on two rows. Measured 375.0.

## 2. The line

`DocxWriter.java:6750`, in `table(...)`, the ruled-table row loop:

```java
if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW) rowHeightTw -= ROW_RUNG_UNDER_TW;  // 10 tw
```

`ROW_RUNG_UNDER_TW = 10` (`DocxWriter.java:54`) is debited from **every** pitch-bound row with foot room,
unconditionally. Ten twips is 0.5 pt, and the debit accumulates because each row's y is the running sum of
`w:trHeight`.

Introduced by **`8fb4f503` (27 Nov)**, which is after the 15 Nov baseline - which is why this document's
`share5` reads 9.41 -> 33.52.

Upstream co-factor: `PdfToWord.pointKey` (`PdfToWord.java:7973`) rounds every rule y to a whole point before
the row grid is built, so a true 18.40 pt pitch reaches the writer as an 18/19 pt sawtooth and the rung is
applied on top of an already-quantised number.

## 3. What was measured, and what was NOT claimed

| build | page-1 dy, row 0 -> row 20 | footer |
|:--|:--|--:|
| tree at HEAD | +0.51 -> **-9.99** (monotone, -0.50/row) | 806.40 |
| `ROW_RUNG_UNDER_TW = 0` | **+0.51 flat**, max residual 0.91 | 816.90 |
| `8fb4f503~1` (pre-regression) | **+0.51 flat**, max residual 0.91 | 816.90 |

**This is a LibreOffice measurement and it is NOT sufficient to land the change.** The same rung is what
`FINDINGS/18-ROW-RUNG-RUNGS-ARE-COARSE-AND-THE-BOX-IS-LIVE-BUT-NOT-LINEAR-04DEC-fixer.md` measured **in
Google**: declared 350 tw lays 17.48 pt, 355/360/365 all lay 18.23 pt, 370 lays 18.98 pt. Against the page's
18.40 pt the rung's 360 is the *closest* declaration available (-0.17 pt a row), and 350 - which this
document ships on 16 of 26 rows - is the worst (-0.92). So the rung is not simply wrong: it is a constant
standing in for a step function, and removing it outright trades one drift for another on the documents it
was calibrated on (71 / 72 / mobile-bill).

Also unmeasured here: Google's magnitude on this document (median dy -39.1, worst run 399.6 pt,
`every_run_out`). No per-row debit measured in any renderer reaches -39 pt; that needs Google to lay these
rows near 16 pt or to break the table somewhere other than the two explicit page breaks. That is the
question the next run must answer before touching the constant.

## 4. The .txt gate was blind, not dead

`regress.py --check` refused a clean tree with `ENGINE CHANGED (txt): table measured on
6a6b1c4d50da1e4a, the tree is c14083d9f9959da4`. `txt_rank.py --all --rescore` re-scored the corpus on the
tree's engine in **2 min 36 s**. The refusal is now 7 named regressions instead of a stamp:

    600_reviewed_invoice_with_annotations   error:rc2          <- instrument, not a document
    601_fillable_admission_form             t12_word_invention
    Account_Opening_Form_Fillable_filled    t12_word_invention
    eq-mixed-06                             t02_position
    71_invoice_space_aligned_no_rules       t13_amount_columns
    price-list-2col-dense-right-aligned     t13_amount_columns
    table-inside-two-column-page            t13_amount_columns

**Cost of clearing it: 2 min 36 s, not 43.** Any run that believes the .txt leg is a corpus pass is wrong.

## 5. The lead: two of the seven are an instrument asymmetry

`5f025c38` taught the writer to resolve a widget's `/AP /N` **state dictionary** via `stateAppearanceOf()`,
so a ticked checkbox's tick reaches the `.txt`. The instrument did not learn it:
`verify_txt.py:843` calls `_ap_stream_text(d, w.xref)`, which matches only `/N N 0 R` and returns `""` for a
state dictionary. So the source side says the tick was never drawn and `t12_word_invention` charges the
writer for being right - the same class of error the 24 Nov annotation fix repaired for FreeText and Stamp.

`_ap_selected_xref(doc, widget_xref)` already exists at `verify_txt.py:445`, with a docstring saying
"reading only the `N N 0 R` form found nothing on any checkbox in the corpus". It is used at line 712 to
*drop* symbol characters from the declared page. The unlanded step is to let `_ap_stream_text` fall back to
it, and to check which unicode the writer actually emits for the ZapfDingbats tick so the source side
carries the same character.

**Falsifier for the next run:** after the change, `601_fillable_admission_form` and
`Account_Opening_Form_Fillable_filled` must both lose `t12_word_invention` and **no document may gain a
failing check**. Measure with `txt_rank.py --all --rescore` (2.6 min) and diff the failing set.
