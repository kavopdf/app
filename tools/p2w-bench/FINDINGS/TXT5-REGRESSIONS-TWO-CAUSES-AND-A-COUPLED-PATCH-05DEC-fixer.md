# The 5 open .txt regressions are TWO causes, and their patches must land together

05 Dec 2026, fixer slot 02:59 IST. Patches: `PATCHES/05DEC-txt5-verifier.patch` (verify_txt.py),
`PATCHES/05DEC-txt5-zapf-engine.patch` (PdfToWord.java). Neither is committed.

`regress.py --check` is REFUSED in this tree, and it is right to be. Five documents fail a .txt check
they passed in `RANKING-TXT-BASELINE.csv`. Both causes were introduced on 4 Dec by engine commits that
landed under a `txt` scope: `5f025c38` (widget appearance text reaches the .txt), `b8447c4a` (one table
row per line).

## Cause A — a ZapfDingbats code written as the digit 3 (2 documents, ENGINE defect)

`601_fillable_admission_form` and `Account_Opening_Form_Fillable_filled` carry ticked checkboxes whose
appearance stream is `BT .9 1.8 Td /ZaDb 9 Tf (3) Tj ET`, and the font dictionary declares
`/ZaDb ... /Encoding /WinAnsiEncoding` — an encoding ZapfDingbats does not have. WinAnsi reads code 0x33
as "3", `toUnicode(0x33)` returns null, so the model received "3" for a glyph the page draws as U+2713.
`5f025c38` made that ink reach the .txt, so the .txt reads `3 Class X marksheet`.

The surplus is exactly this character: `{'3': 2}` on 601, `{'3': 5}` on the Account form. The page draws
no digit there, so `t12_word_invention` is right and the .txt is wrong. The face's own table is the truth
and it ships in the AAR: 0x33 -> `a19` -> U+2713.

Patch (`PdfToWord.java`, `zapfDingbatText()` from `processTextPosition`): decode through
`ZapfDingbatsEncoding.INSTANCE.getName()` + `GlyphList.getZapfDingbats().toUnicode()` when the face is
ZapfDingbats and carries no `/ToUnicode`; return null for every other font. A corpus scan finds exactly
two documents with such widget fonts.

Measured (patched engine + patched verifier, those two documents):

| document | before | after |
|---|---|---|
| 601_fillable_admission_form | 6 passed, 1 failed (t12) | 9 passed, 0 failed |
| Account_Opening_Form_Fillable_filled | 7 passed, 3 failed (+t12) | 8 passed, 2 failed (t06, t09 = the baseline's) |

## Cause B — t13 reads the writer's mandatory cell separator as a column (3 documents, VERIFIER defect)

`TxtWriter.appendTable` enforces `if (col <= end) col = end + 1` so two cells cannot weld. On a
proportional face the .txt's character width is wider than the ink, so a row's label can reach the
column the figure belongs in and that one figure is separated by exactly one space and lands 1-10
columns right of its siblings:

| document | row | evidence |
|---|---|---|
| table-inside-two-column-page | `0.10` ends col 80, the other four 79 | label ink ends x=365.56, Weight column at x=404.02 -> col 75 |
| price-list-2col-dense-right-aligned | `2,759.15` ends 66, siblings 62; `1,174.82`->72, `736.12`->126 | the page draws label + "Pack of 10" as one run to x=220.3 |
| 71_invoice_space_aligned_no_rules | `2,860.00` ends 69, siblings 68 | label ink-right 213.05 over a Make column at 196.0 |

Every deviating row is separated by exactly one space after a non-space; a padded row follows spaces.
`t13`'s zero-tolerance "all rows end at one column" predicate is wrong there. Patch: `_amounts_in()`
returns `(token, start, end, pushed)`; `t13` accepts a column where all non-pushed rows share one end and
every pushed row ends RIGHT of it. Lost amounts, amounts ending left of the column, and padded columns
still fail.

Measured with `restamp_txt.py --run --report` over 244 documents (verifier change only, engine at HEAD):
**3 newly clean, 2 newly failing, 238 unchanged.** The 3 are the three above; `t02_position` stays 100 on
all three. The writer alternative (settle a column on its furthest row, 4 fixed-point passes) also clears
t13 on all three but costs `price-list` its `t02_position`, 100 -> 82, so it was reverted.

## The coupling — why the verifier half cannot land alone

The 2 newly failing are the Cause A pair, and they fail MORE: `601` now fails `t01_word_accuracy`,
`t03_symbols`, `t07_symbol_counts`; the Account form fails `t03_symbols`, `t07_symbol_counts`. That is
`glyph_truth()` correctly adding the widget's named mark to the SOURCE side while the .txt still carries
the WinAnsi "3". The verifier half is only right once the engine writes U+2713. **Both patches must land
in one commit, with the engine.**

## Cost of landing it, and the second hole behind it

`PdfToWord.java` is a model file, so `scope.py` says **BOTH formats** ("change outside a known method,
model file -> both"). Landing therefore needs a docx re-measure as well: convert 244 (~7 min) +
`score-slice.py` until DONE (~43 min) + `rank.py` + `regress.py --stamp --only docx` + restamp txt
(~1 min) ~= **50 minutes of measurement**. The 90-minute slot had 30 left when the pair was ready.

The docx leg is also already stale on its own: `RANKING.csv` is stamped `docx 070054f9fae91c57` and the
tree is `ea8e0248e6d72c51`. `5f025c38` changed `PdfToWord.java` at 17:19 on 4 Dec and landed under a
`txt` scope, so the docx fingerprint moved and nothing re-measured the docx table. `regress.py --check`
skips the docx stamp whenever `scope.py` returns `txt`, which is why this has been invisible. Any future
both-scope change inherits it.

## Recipe for the next run (do this first, it is the whole slot)

    git apply tools/p2w-bench/PATCHES/05DEC-txt5-verifier.patch
    git apply tools/p2w-bench/PATCHES/05DEC-txt5-zapf-engine.patch
    bash tools/p2w-bench/build-engine.sh
    bash tools/p2w-bench/corpus-slice.py            # until DONE (~7 min)
    python3 tools/p2w-bench/score-slice.py          # repeat until DONE (~43 min)
    python3 tools/p2w-bench/rank.py
    python3 tools/p2w-bench/restamp_txt.py --run --apply
    python3 tools/p2w-bench/regress.py --stamp --only docx
    python3 tools/p2w-bench/regress.py --stamp --only txt
    python3 tools/p2w-bench/regress.py --check      # must PASS

Expected: the 5 regressions gone, 5 documents clean in .txt (3 already counted clean by t13 alone), docx
leg measured on the tree's engine for the first time since 5f025c38. Watch: the docx re-measure can move
documents by itself (it has not been run since 14:04), so read `rank.py`'s output before stamping.
