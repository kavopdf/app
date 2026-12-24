# The downward auto box loses 18 clean documents - and collect() stamps an arm with the tree's docxml

**24 Dec 2026 · fixer slot 11:04 IST · engine `f909929be1cbc03c` · Stage B ·
`defect-group-big:text-position` attempt 7 of 10**

## The arm

Every `autoEm` arm in the ledger went UP (1.18 in the comment, 1.20 global, 1.20 per-face); none
went below 1.15. Five documents fail `18_displacement` with a ramp whose implied Google em is
1.112-1.132 (`legal-pleading-us-01`, `61_two_col_abstract_spanning`,
`27_two_column_left_short_txtpos`, `53_single_space_body_15_headings`,
`annual-review-2col-uneven-columns`, `report-2col-table-spanning-both-columns`), i.e. they need the
box SMALLER. So the arm is `-Dp2w.autoEm=1.12` - a property, no source edit.

`variant-convert.py /scratch/work/variant/out-autoem112` with `P2W_PROPS=-Dp2w.autoEm=1.12`:
**215 of 244 `word/document.xml` moved**.

## Measured through Google Drive

`gcheck.py`, release `p2w-autoem112-s72-24dec`, suffix `autoem112s72-24dec`, `--build-from`
the variant dir, 4 jobs. The 72 documents sent: the 28 currently clean (the regression set) plus the
44 that fail ONLY `18_displacement`. **54 of the 72 completed** before the 300 s call limit.

| | |
|:--|--:|
| gained clean | **3** - `27_two_column_left_short_txtpos`, `53_single_space_body_15_headings`, `61_two_col_abstract_spanning` (all 42/42) |
| clean documents LOST | **18** - 17, 18, 19, 24, 26, `315_gazette_notification`, 31, 32, 37, 44, 45, 47, 48, 49, 51, 62, 70, `checkbox-mixed-07` |
| stayed clean | 4 |
| net on the 54 measured | 28 -> 13 |

**REFUTED.** The upward arms traded the same cluster for the same loss; the downward direction is
not the missing sign, it is the same constant from the other side. Tree untouched (the property is
the arm).

## The instrument bug this arm exposed

`gverify.collect()` writes the record's `docxml` from the **tree build**
(`_docxml_sha(stem)`), not from the bytes it just rendered. With `--build-from` pointing at an arm,
the record therefore says: arm verdict, tree `word/document.xml`. `_record_current` then answers
True and `gverify.py --report` printed **"31 pass every check offered ... 244 of 244 current"**
over six documents whose tree bytes are 41/42. A verdict describing bytes nobody measured.

The 54 arm records were restored from git (`git checkout -- benchmarks/gverify benchmarks/gverify-lo`);
report back to **244 of 244 current, 28 clean Google, 74 clean LibreOffice, 0 refused**.

**Not fixed this run.** The fix is one line in `collect()`: when the measured .docx is known (the
`--build-from` path), hash THAT file, not the corpus build.

`regress.py --check` PASS.
