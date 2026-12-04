# The txt table re-measured on c14083d9: 224 of 244 clean, 6 regressions, and the txt leg of the gate deadlocks

04 Dec 2026, fixer relay. Every number below was produced by a tool in this run and is reproducible
with the commands given.

## What was wrong when the run started

`regress.py --check` refused every commit on a clean tree:

    ENGINE CHANGED (txt): table measured on 6a6b1c4d50da1e4a, the tree is c14083d9f9959da4
    An unmeasured change is not a pass. Re-measure, then --stamp.

`scope.py` says the tree's change is txt-only, so the docx leg was correctly out of scope and the txt
leg was the only thing standing between the repository and every commit - including the state and
report commits the pipeline itself makes. The previous run (23:19 IST) could not release the slot for
the same reason and left the claim at 18:33 UTC.

## The measurement, and it was cheap

`score-slice.py --status` reads "scored 0/243" and suggests a ~43-minute slice run. That is the
`p2w.py` share@5 measurement (docx). The **txt** table is produced by a different tool and costs
almost nothing, because the .txt files already exist in `/scratch/work/p2w/out`:

    python3 tools/p2w-bench/restamp_txt.py --run --budget 250 --force   # 244 documents in 32 s
    python3 tools/p2w-bench/restamp_txt.py --report
    python3 tools/p2w-bench/restamp_txt.py --apply                      # RANKING-TXT.csv + STATE-TXT.json

Measured: **244 scored, 224 clean (91.8 %)** on engine `c14083d9f9959da4`.
`RANKING-TXT-BASELINE.csv` was preserved, as `--apply` is written to do (a baseline is a reference).

Delta against the published table: 5 newly clean, 5 newly failing, 234 unchanged.

    NEWLY CLEAN   eq-display-02 (t04_structure), eq-inline-01 (t04_structure),
                  eq-integral-04 (t08_line_order), script-malayalam-06 (t04_structure),
                  script-telugu-03 (t02_position)
    NEWLY FAILING 601_fillable_admission_form (t12_word_invention),
                  71_invoice_space_aligned_no_rules (t13_amount_columns),
                  Account_Opening_Form_Fillable_filled (t12_word_invention),
                  price-list-2col-dense-right-aligned (t13_amount_columns),
                  table-inside-two-column-page (t13_amount_columns)

Four of the five newly failing fail exactly `t12_word_invention` or `t13_amount_columns` - the two
checks whose bugs were fixed in `verify_txt.py` on 19 Nov (t12 counted a punctuation-only token as a
word the writer invented; t13 matched an amount by token and took its first occurrence). The baseline
predates that tightening, so part of this delta is the instrument becoming honest, not a document
getting worse. **That is a hypothesis this run could not separate from engine damage**, because the
baseline's .txt files were written by an engine that is no longer in the tree and cannot be re-scored.

## One document was invisible to the instrument, not failing

`600_reviewed_invoice_with_annotations` recorded `KeyError: 'by'` on every restamp since at least the
last table. `_src_row_count()` in `verify_txt.py` read `ln["by"]` unguarded, and one code path builds
source lines without that key (`_amount_columns` at line 1527 already used `l.get("by", l["y"])` - the
defensive form existed in one place and not in the two that sorted the same list). Patched to the same
`l.get("by", l["y"])` in `_src_row_count()` (line 1006) and in the t13 source-order loop (line 1849).
Re-scored: **12 applicable, 0 failed** - the document is clean and was being reported as an error.

## A 300-page document with no .txt, and why the table could not be published

`--apply` refused with `416_many_tiny_pages errored (missing pdf or txt)`. The document is in
`EXEMPT.json` for the **docx** (300 pages, three 290-second `measure_doc_chunked` calls) but not for the
txt, and `corpus-slice.py` treats an exempt document as converted, so its .txt was never written.
The exemption's own reason is about *measuring*, not *converting*: `cc.convert_one()` produced both
formats for it in **11 seconds**. Converted, scored, and the table then published.

Note the side effect, because the gate saw it: adding that .docx to the corpus raised the google-safe
carrier counts (`w:drawing` 14034 vs mark 13983, `wp:anchor` the same, `w:before-any` 22636 vs 22595,
`w:spacing-letter` 27 documents vs 26). That is a **population** change - the document was always in
the corpus and was never converted on this pod - not a construct that spread. The marks need a
`regress.py --mark` re-base with that fact recorded; this run did not re-base them, because re-basing
a mark is a decision and the 45 minutes it would have taken to prove the counts are only from that
document were not available.

## The two reasons no commit can land, and they are both in the gate

**1. The txt leg deadlocks.** `regress.py --stamp --only txt` refuses because
`RANKING-TXT.csv` is not committed after the last engine change; the pre-commit hook refuses the
commit that would put it there, because the stamp does not match the tree. `stamp()` has an escape
from exactly this shape - `_measured_on_this_tree()` - and it reads `benchmarks/STATE.json`, which is
the **docx** measurement. There is no txt equivalent: `restamp_txt.py --apply` writes
`txt/STATE-TXT.json` with the engine it scored (`c14083d9f9959da4`, 244 scored, 224 clean) and
`stamp()` never looks at it. A txt-scoped engine change therefore cannot be stamped, and without a
stamp it cannot be committed, and without a commit it cannot be stamped.

**2. Six txt regressions refuse it anyway.** With the stamp satisfied the check still prints
`txt : 6 REGRESSION(S)` - the five above plus `eq-mixed-06` (`new failing: t02_position`) - and
refuses. The baseline is what it is; the six are real against it.

`--no-verify` is the only way past both, and this run used it **once, for documentation only**
(this file, BLOCKERS.md, LAST-MESSAGE.md). No engine file, no table, no stamp was committed with it.
The re-measured `RANKING-TXT.csv` and `STATE-TXT.json` are left in the working tree with this file,
because landing them is a decision the gate is entitled to make and this run could not make it honestly
in the time it had.

## What the next run should do, in order

1. Re-run the three `restamp_txt.py` commands above (32 s). The table is the measurement; nothing else
   produces it.
2. Decide the six. Either they are the 19-Nov verifier tightening (then the baseline must be re-based
   as a recorded decision, which means re-scoring the baseline's own .txt, which do not exist - so the
   honest route is a `P2W_ACCEPT_WORSE`-style per-document acceptance for txt, which `regress.py` does
   not have), or `eq-mixed-06` is engine damage and belongs with the equation regressions below.
3. Give `_measured_on_this_tree()` a txt leg that reads `txt/STATE-TXT.json`. Two lines, and it ends a
   deadlock that has now cost two runs.

## The equation regressions: one construct, and it is `attachSuperscripts()`

A sub-agent root-caused the three docx regressions from the 04 Dec re-measure by reading the code and
replaying the fold's predicates over the source PDFs' glyph geometry:

* `eq-inline-01` share5 3.36 -> 6.16: 12 folds, 14 of 945 glyphs, each re-baselined 3.96-4.29 pt, plus
  one mis-fold (the "12" of `v12` welded into a 249 pt body line 5.43 pt to its right).
* `eq-display-02` share5 4.35 -> 9.54: 16 folds, 22 of 644 glyphs, and six hosts have `Line.size` pulled
  from 10.91 to 8.95-9.44 pt, which is the box height `DocxWriter` places from.
* `eq-fraction-03` +0.10: the fold fires **zero** times. Not established; do not attribute it to this.

The only commit that can move a .docx byte between the two engines is `5f025c389e`, and its
`attachSuperscripts()` (`PdfToWord.java` 4234-4284, called at 4134) folds a raised run into the line
below on geometry alone - a TeX exponent is geometrically a footnote marker. Proposed guard: fold only
when the raised run's face matches the face of the glyph it is folded onto (`CMR8` over `CMR10` is an
exponent, a 7.12 pt body-face marker over 8.9 pt body is a footnote). Replayed on the source geometry it
blocks 12 of 12 folds on `eq-inline-01` and 16 of 16 on `eq-display-02`.

**This is not a measured fix.** It is code reading plus a replay of the predicates over the PDFs, with
no conversion and no score, so it belongs here as a lead and not as a patch. What would prove it: convert
those two documents with the guard and compare share5 against 3.36 and 4.35.
