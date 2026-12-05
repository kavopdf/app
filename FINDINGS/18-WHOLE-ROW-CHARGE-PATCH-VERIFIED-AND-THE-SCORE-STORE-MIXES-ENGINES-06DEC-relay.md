# 18_displacement: the below-baseline patch is verified on this tree - and the corpus pass that would land it was partly the PREVIOUS engine's numbers

**06 Dec 2026 · relay fixer slot 02:12 IST · engine in tree · 1 document measured end to end, 243-document
re-measure attempted · NOT LANDED**

## What was tested

`patches/whole-row-charge-paid-below-baseline-05dec.patch` was applied to `DocxWriter.java` and the engine
compiled (`javac`, 28 s). The one-document test the brief asks for was run first, on the document the
finding's table puts first:

| `price-list-2col-dense-right-aligned` | share5 | median_pt | max_pt |
|:--|--:|--:|--:|
| `benchmarks/RANKING.csv`, engine in tree before the patch | 27.89 | 2.40 | 8.64 |
| after the patch, converted and rendered on this pod | **2.69** | **0.96** | **7.20** |

That reproduces the finding's row to the decimal (27.89 → 2.69, 2.40 → 0.96, 8.64 → 7.20), so the patch
is not a theory on this tree: it moves the document it says it moves, by the amount it says.

## The 243-document re-measure, and the defect it exposed

`corpus-slice.py --status` reported 244 converted; `score-slice.py --status` reported `scored 0/243`.
Six slices of `score-slice.py --budget 250` took the count 0 → 54 → 102 → 156 → 211 → 235 → 243, and each
slice wrote a stamp naming the new engine `60d238854f23f0d5`. `rank.py` then printed
`STATE.json ... verdict 'OK: no regressions against baseline'`, and `regress.py --stamp --only docx`
stamped the table to the new engine.

**The table was not that engine's measurement.** `benchmarks/RANKING.csv` came out with
`price-list-2col-dense-right-aligned` at 27.89 - the pre-patch number - while the .docx on disk in
`/scratch/work/p2w/out` measured 2.69 when `measure_doc` was pointed at it directly.

    $ md5sum the corpus .docx vs a fresh convert of the same PDF with the patched engine   # differ
    $ unzip -p <corpus docx> word/document.xml | grep -c "<w:p>"                          # 495 = patched
    $ python3 -c 'measure_doc(corpus pdf, corpus docx)'                                   # share5 2.69
    $ grep price-list-2col-dense-right-aligned benchmarks/RANKING.csv                      # share5 27.89

The .docx was re-converted. The SCORE was not. Counted over `dist2/` after that pass: **63 of 243 records
held a `docx` key that did not match the .docx on disk**, i.e. they were the previous engine's numbers
carrying a stamp that named the new one.

**`corpus-changed.py --record` catches exactly this and did**, which is how the size was confirmed:

    REFUSED to record: 129 document(s) are listed as changed and have no verdict on
    engine 60d238854f23f0d5 - their verdict, if any, is from an older engine.

Two further `p2w.py --budget` slices closed it to **242 fresh / 1 stale**, and `price-list` then read
2.69 in `dist2/`. So the work is completable - it cost two more slices, about nine minutes - but the
first six slices reported `243 of 243 measured` while a quarter of the corpus was another engine.

**This is the same defect class `BLOCKERS.md` records for `GOOGLE-SAFE-MARK.json`** - a mark measured on
a corpus carrying this engine's stamp but not its binary. It was found in the construct mark on 05 Dec and
fixed there. It is in the SCORE STORE too, and the score store is the thing every `.docx` commit rests on.

## The second defect: rank.py refuses on mtime, the store is fresh by content key

With 242/243 fresh, `rank.py` still refused to publish:

    10_stamp_as_image (.docx newer than its score by 1923s)
    11_stamp_with_signature_image (.docx newer than its score by 2088s)
    14_stamp_chars_positioned_td (.docx newer than its score by 1911s)
    15_stamp_on_scanned_page (.docx newer than its score by 2126s)
    17_three_column_widths_txtpos (.docx newer than its score by 1780s)
    Nothing was written to benchmarks/. The published table is untouched.

Those five are fresh by the store's own test - their `docx` key matches the file on disk - but their
`.docx` mtime is later than the score's, because `p2w.py` batches the conversion (`prerender 12 docx in
soffice batches of 12`) after scoring earlier documents. Two definitions of "fresh" disagree: `_reusable()`
compares a content key, `rank.py` compares mtimes. A correct measurement is refused for the order the
files were written in, and re-running `p2w.py` does not fix it - the offsets were identical before and
after a further 210 s slice.

## Why it is not landed

`regress.py --check` printed **PASS** on this engine (`docx: no document got worse`, `google-safe : no
construct Google ignores has spread`), and the engine change was reverted anyway, because the table it
passed against was the old table: `rank.py` had refused to publish the new one. Committing the patch on a
stamped table that is not its measurement is the defect above, not a fix. The tree is back on `ef0f3dc7`.

`google_safe.py` did refuse the patch once, correctly by its own rule and for a reason that is benign:
the trailing zero-text paragraph writes `w:before="0"`, and `w:before-any` is defined in that file as
"ANY paragraph or cell before-gap - **not a defect on its own** (Google honours it 1:1 except at a page
top)". A re-mark with that reason was written and then reverted with the engine, so the next run meets the
refusal and must decide it with the patch in the tree.

## Next run, in order

1. Apply `patches/whole-row-charge-paid-below-baseline-05dec.patch`, compile.
2. `corpus-slice.py`, then `score-slice.py` **until `dist2/` has no record whose `docx` key differs from
   the .docx on disk** - `corpus-changed.py --record` is the counter that says when, and it refuses while
   any document has no verdict on the engine.
3. `rank.py`; if it refuses on mtime, the five documents it names must be re-scored, not the guard bypassed.
4. `regress.py --stamp --only docx`, `regress.py --check`, commit.
5. Google: `26_text_overlap` and `t04_structure` on the eight moved documents - the change writes an empty
   paragraph into every affected cell, and that is what would falsify it.
