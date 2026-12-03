# 18_displacement — the row-pitch dither is real, and the substitution is not yet safe

**Run:** fixer 03 Dec 2026, slot 22:02 IST. **Engine:** HEAD `9294be6e`, patch
`patches/18-row-pitch-uniform-grid-03DEC-UNMEASURED.patch` (NOT landed, NOT committed to the engine).

## The construct

`rowEdge[]` holds the row separators the model detects, and they arrive **snapped to whole points**.
`rowTw` is the same pitch measured the other way — the table's extent divided by its row count — and it
is exact. The engine wrote `rowTwHere = round(pitchPt * 20)` from the snapped separator, so a table
whose rows are all 18.40 pt apart went out with `w:trHeight` alternating 350 / 370 twips.

**This is now measured at the XML level, two arms, same tree, one build apart:**

| document | before (`w:trHeight`) | after | mechanism |
|:--|:--|:--|:--|
| `mobile-bill` | 350 ×15, 370 ×9 | **358 ×13, 357 ×11** | ±10 twip dither removed; 368 − rule 10 = 358 |
| `table-with-no-header-row` | 350 ×16, 370 ×10 | **358 ×26** | dither removed, uniform |
| `362_price_list_dense` | 168 ×28 | 168 ×28 | **byte-identical** — no exactRows grid, untouched |

On `mobile-bill` that is 24 rows × up to 10 twips = up to 12 pt of pure dither, which is the same
magnitude as the whole of `18_displacement`'s tolerance (clamp(0.35·size, 1.5, 4.5) pt).

## The refutation, and it is the useful half

The patch substitutes the average wherever a row's own pitch is within 20 twips of it. On
`03_stamp_vertical_90deg` that **mixes** the two: 310 ×16 → 291 ×16 while the three 240-twip rows keep
their own pitch. Corpus pass on the patched engine, 48 documents measured before the budget ran out:

    better 0   worse 1   same 47
    worst: 03_stamp_vertical_90deg  share@5px 34.38 -> 12.05

A table whose rows disagree with its own average is not a snapped grid. Substituting row-by-row is
therefore wrong **in principle**, not only on that document.

## What was tried to fix it, and why it still does not land

A `rowsAgreeWithAverage(rowEdge, keepRows, rowTw)` guard — substitute the average for the whole table
or for none of it — was built and rebuilt. It still changes `03_stamp_vertical_90deg` (310 → 291),
because `keepRows` covers only the **uniform prefix** of the table: the three 240-twip rows sit outside
the loop, so the guard sees a uniform table and says yes.

**So the guard must be evaluated over ALL of `t.rows`, not over `keepRows`.** That is one line, it was
not measured in this slot, and it is the first thing the next run should do.

## The measurement that is still missing

Every number above is XML or the LibreOffice proxy. **Google has not been run on this patch.** The
mechanism is confirmed; the pass is not. `18_displacement` is the check the change is aimed at and it is
worth 51.8 clean documents, so the next run's first move is:

    git apply patches/18-row-pitch-uniform-grid-03DEC-UNMEASURED.patch
    # change rowsAgreeWithAverage(...) to scan r < t.rows.size(), not r < keepRows
    bash tools/p2w-bench/build-engine.sh
    # Google-measure mobile-bill and table-with-no-header-row on both arms (4 docs, ~3 min)

`mobile-bill` and `table-with-no-header-row` are both in the 14 documents that fail `18_displacement`
**and nothing else** (recomputed this run from `RATCHET-GOOGLE.json`: 103 of 190 fail 18, 14 fail only
18). If the Google leg agrees, that is two clean documents from a one-line change.

## Corpus state left behind

`/scratch/work/p2w/out` is stamped for engine `858055cc82401c51` — the **patched** engine. The tree is
back at HEAD. The next run must `corpus-convert.py --force` before gating, or the gate will read the
patched corpus against an unpatched tree.
