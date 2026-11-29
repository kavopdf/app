# 60_text_column_right_edge on `302_radiology_report`: the left edges are perfect and the body text is 13% narrower, so this is a font metric

**29 Nov 2026, fixer slot 11:00 IST.** Engine `f4ce54f257d15f1c` (unpatched HEAD).
`302_radiology_report`, 41/42, the only failing check `60_text_column_right_edge`.

## Why this document

It is one of 13 documents in the store failing exactly one check that is not `18_displacement`, and one
of **5** whose single failure is `60_text_column_right_edge` — the second highest-leverage check in the
corpus at 17.1 clean documents (`classpick.py --leverage`). Four prior FINDINGS files on this check
(`60-FONT-NAME-HONOURED-JC-INERT`, `60-JUSTIFY-PIN-REFUTED-IN-GOOGLE`, `60-RIGHT-TAB-HONOURED-INSTRUMENT-BLIND`,
`60-text-column-right-edge-28NOV`) have already refuted the tab-stop and justification explanations.

## Measurement

`bash tools/p2w-bench/probe-docx.sh 302_radiology_report --docx …` → `41/42 FAIL`,
`60_text_column_right_edge source=0 render=1`, 17 s. Then an independent diff of the source PDF against
the exported Google PDF (PyMuPDF, `get_text('dict')`), page 1, **lines matched by normalised text**, not
by index — the two files have 33 and 34 lines, so an index zip is meaningless here:

| population | count | dx0 (left) | dx1 (right) |
|---|---|---|---|
| body prose | 5 | **−0.2** | **−59.3 to −70.0** |
| headings and labels (bold) | 4 | −0.2 | +6.2 to +12.1 |
| all lines | 22 of 33 | −0.2 | ≥3 pt out |

The worst body line is `The cerebral parenchyma shows normal grey/white …`: source spans 34.0 → 529.0,
render spans 33.8 → **459.0**. Same text, same left edge, **70 pt narrower**. A line that begins and ends
at the same words and is drawn 70 pt shorter is not a column, not a tab stop and not a justification
setting — the glyph advances differ. Across the body prose the shortfall is 59–70 pt on lines of roughly
500 pt, i.e. **12–13 % narrower**, and the bold headings are 6–12 pt *wider*, which is the opposite sign.

## What that rules out, and what it points at

- **Not a text-column width.** A narrower column re-wraps, and re-wrapping changes which words share a
  line. Every one of the 22 offenders is matched to a source line carrying the *same words*, so the
  wrapping is already identical; only the ink is shorter.
- **Not a right tab stop.** A tab moves one line's right edge, not 5 consecutive prose lines by a
  proportional amount.
- **Not justification.** 4 of the 22 are ragged-right prose that the source does not justify; the
  shortfall is proportional to line length, which is what a metric difference looks like and what
  justification does not.

It points at the body face the engine names and the face Google actually draws: the engine's font name is
honoured (that is what `60-FONT-NAME-HONOURED-JC-INERT` measured) and the *metrics* still differ, because
the face is not embedded, or is embedded under a name Google resolves to a different family. This is the
one explanation in the class that has not been tested.

## Next measurement, in this order

1. Read `word/fontTable.xml` and `word/styles.xml` in `/scratch/work/p2w/out/302_radiology_report.docx`:
   which family is named for the body, and is it embedded (`word/fonts/*.odttf`)?
2. Compare the source's actual embedded font program (PyMuPDF `page.get_fonts(full=True)` on the corpus
   PDF) with the name the engine writes. If they differ, that is the defect and it is a **naming** fix,
   not a metrics fix.
3. Only if the names match, measure the advance width of one string on both sides to confirm the metric
   difference, then decide.

Do not attempt a column-width or tab change on this class: the measurement above says it cannot work, and
the gate would refuse the re-wrap as a regression elsewhere.
