# A Google sample of the documents the cell-box patch actually moves refutes landing it

**02 Dec 2026, fixer slot 19:58.** HEAD `2d7332b40254490c` (baseline docx engine), patched docx engine
`ffff788a45e8e14f`. Patch: `patches/18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC.patch`.

## Why this was measured

`FINDINGS/18-displacement-CELLBOX-PATCH-GATE-VERIFIED-ON-TODAYS-TREE-02DEC-relay.md` (14:29) reported the
patch gate-clean except for the score pass, and its own 18:56 correction withdrew the recommendation:
the patch rewrites `word/document.xml` on **67 of 214** documents while its Google proof covered **one**
document, so it "needs a Google sample of the documents it actually moves". That sample is what this run
built, and it refutes the patch.

## What the patch moves, re-measured independently

Method: convert the whole corpus on the patched engine, `sha256(word/document.xml)` for all 214, then
`git stash` the engine change, rebuild, convert again on the baseline engine, hash again, diff.

| | count |
|:--|--:|
| documents whose `word/document.xml` changes | **39** of 214 |
| the carried finding's count | 67 of 214 |

**The two measurements disagree and neither is refuted here.** 39 is what this run's method produced
(214/214 converted on each engine, `-j 4`, hash of the `word/document.xml` entry). The 67 was produced by
the same stated method on 02 Dec 18:56. One of the two conversions must have been mixed-engine, or the
two runs' patch application differed; a run that wants the true number should repeat the hash diff with a
stamp check on both sides (`corpus-convert.py --status`) before hashing. The Google result below does not
depend on which count is right: it was taken on documents that both counts agree the patch rewrites.

## The Google measurement - the part that decides it

Three documents that the patch rewrites were rendered in Google Docs from the `.docx` the engine emits,
exported to PDF, and run through `gverify.py --collect`. For two of them the **same document** was also
rendered from the baseline engine's `.docx`, in the same folder, in the same session, so the comparison is
before/after on identical content.

| document | half-row boxes in output | Google BEFORE (`2d7332b4`) | Google AFTER (`ffff788a`) | direction |
|:--|--:|:--|:--|:--|
| `74_balance_sheet_indented_subitems` | 30 | 41/42 (carried, 00:14 finding) | **42/42** | improved, 18_displacement cleared |
| `bus-timetable-station-left-times-right` | 165 | 41/42, fails 18_displacement | 41/42, fails 18_displacement | unchanged |
| `390_wide_data_appendix` | 399 | **44/47**, fails 47_margins, 59_shape_anchor, 66_table_cell_width | **43/47**, fails 18_displacement, 47_margins, 59_shape_anchor, 66_table_cell_width | **REGRESSED - a check it passed now fails** |

`390_wide_data_appendix` is the document with the most half-row boxes in the corpus (399). On the baseline
engine it passes `18_displacement`; on the patched engine it fails it. The patch's own comment argues the
half-row box is what Google wants; on this document the half-row box *is* the displacement, at 399 cells.

**Verdict: the patch does not land.** Non-negotiable 3 - no document may get worse - is violated in the
renderer the user opens, on a document the patch moves, by one check. The score pass was never the
blocker; the Google leg was, and the Google leg refuses the change.

## What would overturn this

- A Google render of `390_wide_data_appendix` on the patched engine that passes `18_displacement`. The
  two renders here are reproducible from the two `.docx` in `benchmarks/gverify/`'s sibling stage dir; the
  before render is the baseline engine's output for the same PDF.
- Evidence that the `390` regression is the *conversion* and not the patch: convert `390` twice on the
  same engine and confirm `word/document.xml` is byte-identical (writer determinism, 26 Nov finding),
  then re-render. Not done this run.

## The narrower, landable shape this suggests

The patch fires on 39-67 documents and helps one of the three sampled. The condition it applies
(`rowParts <= 1 && cellBoxTw * 2 < rowTwHere`) is a condition on the cell, not on whether the cell's row
is the *only* content on the page or whether the cell is in a wide numeric table. `390_wide_data_appendix`
and `74_balance_sheet` differ exactly there: 399 boxes in a wide data table versus 30 in a two-column
balance sheet. A version of this change scoped to narrow tables is untested and is the lead this run
leaves.

## Numbers a next run can check

- baseline docx engine `2d7332b40254490c`, patched `ffff788a45e8e14f`; txt engine unchanged `b8a50f77715f28d9`.
- `regress.py --check` on the patched tree: `ENGINE CHANGED (docx): table measured on 2d7332b40254490c,
  the tree is ffff788a45e8e14f` and `google-leg: BLIND` at 15:15, before these results were collected.
- corpus: 214/214 converted on both engines, `-j 4`, 2.2-3.2 min each, 0 failed.
