# `65_two_col_full_width_figure_caption` measures 12.16 on this engine where the last commit reads 3.44

**23 Dec 2026 · fixer slot · NOTHING LANDED, and this is not this run's change**

## What happened

This run made no engine change (two arms built, measured, reverted; `git diff app/` empty). It then
did the thing OWNERSHIP asks for and brought the measurement up to date: the whole corpus was
converted and scored on the engine in the tree (`64b0ff96fafdab9b`), 243 of 243 scored in eight
`score-slice.py` slices, then `rank.py`.

`regress.py --check` refused:

    65_two_col_full_width_figure_caption    3.44 -> 12.16   share@5 up
    debt ratchet: 65_two_col... JOINED   4.91 -> 12.16

and the gate's own docx line explains why this is not a change anyone made:

    docx: NO BASELINE table-across-page-break-repeated-h HEAD verdict is on engine
    64b0ff96fafdab9b / document.xml dab66ccb, which this build does not emit -
    the new number is the first true one, not a regression

`rank.py` also stamped the table with `d891234b6`, not the engine in the tree, so the level it was
compared against (3.44) was produced by a different build.

## Why it was not committed

`benchmarks/RANKING.csv` and `STATE.json` were **restored to HEAD**. A table that is worse than the
last commit is not published by this run, and a debt is not frozen to hide it: freezing the level is
the mechanism for a debt a commit owns, and this run owns no engine change. The number is recorded
here instead, where the next run can act on it.

## What the next run must do

Measure `65_two_col_full_width_figure_caption` in **Google** before anything else. `share@5` is the
LibreOffice proxy (`renderer: lo-7.4.7.2-c2cb43f9c758a342`), and the charter's rule is that Google
decides. If Google agrees it is worse, the document is real debt and `DEBT-JUSTIFIED.json` is where
it goes, with this file as the reason. If Google does not, the gate's docx leg is comparing across
engines and the fix is in the comparison, not in the document.

The document's row on this engine: `signature content-loss`, `problem
content-missing-partly-replaced`, `text_recall 100.0`, `chars_missing 0`, `share5 12.16`,
`median_pt 1.92`, `p90_pt 9.12`, `max_pt 36.96`, 1 page.
