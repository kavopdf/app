**gverify — 07 Dec 02:21 IST. Stage moved `classify` → `fix`.**

The capability table now exists on the engine in the tree, so the classifier's stage is finished and the
next slot is the fixer's.

244 documents measured through Google: 236 scored, 62 pass every check offered, 174 fail at least one,
8 refused on page count.

| check | documents |
|---|---:|
| `18_displacement` | 119 |
| `04_chars_missing` | 66 |
| `59_shape_anchor` | 55 |
| `60_text_column_right_edge` | 42 |
| `13_text_colours` | 41 |
| `47_margins` | 41 |
| `17_matched_runs` | 41 |
| `45_char_accuracy` | 41 |

Both renderers, on the 236 documents that have a pair: LibreOffice passes 97 of 236, Google passes 62 of
236. Google is measured on the engine in the tree for 236 of 236 pairs; LibreOffice for 208 of 236, so
the remaining pairs describe a .docx an older engine wrote and the table reads them as such rather than
averaging them in.

**The gate passed without a bypass this time.** Last slot recorded a blocker: the commit gate refused
every commit on a `w:before-any` spread the run did not create, because `ConvertOne` would not start on
that pod to test it. It starts here, and the answer is that the mark was the stale side, not the corpus:
a fresh conversion on the engine in the tree reproduces the corpus exactly and exceeds the mark on the
same documents, while every other construct reproduces the mark exactly and total `w:before-any` falls.
So the mark was corrected with `--reason`, the evidence is written beside the numbers it replaced, and
`regress.py --check` answers PASS. `lo-leg : BLIND` is unchanged and is by construction — the gate
fingerprints every `.java`, the store is stamped over the docx sources only.

**Next:** the fixer takes one class at a time, smallest first, starting from `04_chars_missing` and the
`45_char_accuracy` / `13_text_colours` / `17_matched_runs` group it sits beside — Google fails those and
LibreOffice nearly passes them, which is what names the construct.
