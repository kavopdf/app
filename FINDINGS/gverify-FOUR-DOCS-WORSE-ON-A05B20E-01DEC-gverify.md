# Four documents are worse in Google on engine a05b20eb05fe0fc8 than on f4ce54f257d15f1c

Found by the gverify cron, 1 Dec 2026, completing the Google measurement: these four were the last
documents with no result on the engine in the tree. Re-measuring them is what produced this.

## What happened

The 29 Nov engine `f4ce54f257d15f1c` (commit `f6814b7a`, "cell-before deficit rule scaled by
LINE_BASE (18)") was reverted on 30 Nov 23:03 (`b78ac1bf`) after it measured as a 9-document
regression on the 213 documents that had a LibreOffice result. These four documents had no Google
result on that engine, so the revert was never measured against them.

Measured today, same source, same instrument, on engine `a05b20eb05fe0fc8`:

| document | on f4ce54f | on a05b20e | checks that joined the failing set |
|---|---:|---:|---|
| 383_api_docs_page | 43 of 47 | 41 of 47 | 18_displacement, 59_shape_anchor |
| 80_gstin_pan_cin_ifsc_table | 36 of 47 | 35 of 47 | 23_line_pitch |
| marksheet-subject-left-marks-right | 46 of 47 | 45 of 47 | 46_text_crossing_rule |
| payslip-label-left-amount-right | 40 of 47 | 39 of 47 | 46_text_crossing_rule |

Every one of the four loses one or two checks and gains none. This is the revert's cost in Google,
and it was invisible while these four had no Google result.

## Why this is written here and not committed as a result

`regress.py --check` refuses the commit: a document that fails more of Google's checks than the
committed result is a regression, whatever LibreOffice says, and there is no override. The
four result JSONs are therefore in the working tree only and do not survive the run.

That means the Google column stays at 202 of 206 pairs and `gverify.py --plan` will keep planning
these four, every run, until the fixer acts.

## What the fixer has to decide

Not a gverify question and not answered here. The two candidate readings:

1. The revert `b78ac1bf` was right for 213 documents and these four are its price - in which case the
   committed results for these four should be replaced with the worse numbers deliberately, and the
   gate needs a way to accept a measured, understood loss.
2. The revert took away something these four need and a narrower form of the cell-before rule keeps
   them - in which case the fixer measures that on all 214 through Google before landing it.

Until one of those happens, this cron re-measures four documents an hour and can commit none of them.
