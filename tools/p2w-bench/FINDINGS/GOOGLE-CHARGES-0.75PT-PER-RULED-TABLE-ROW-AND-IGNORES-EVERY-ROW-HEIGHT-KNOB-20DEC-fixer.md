# Google charges 0.75 pt for every RULED table row and ignores every row-height knob — the table drift is 0.75 pt a row, not a line-box charge

**20 Dec 2026 · fixer slot claimed 03:02 IST · engine in tree `76ea28c21e01ef34`**
**Stage at the time: STAGE B.** `gverify.py --report`: Google refused **0**, LibreOffice refused **0**,
pending **193**. Every number below came out of a tool this run, on a live Google Docs render.

---

## 1. Why this row, and why the table is the right place to look

Measured on `benchmarks/gverify/*.json`, all 244 records:

    documents failing exactly ONE Google check     49
    of those, the check they fail                  18_displacement   49 of 49
    documents failing 18_displacement in Google   217 of 244
    documents failing 18_displacement in LibreOffice 147 of 244

So the whole of the near-miss population is one check, and 40 of the 49 are ruled tables
(`table-with-no-header-row`, `bus-timetable-station-left-times-right`, `mobile-bill`,
`purchase-order`, `eway-bill`, `insurance-policy-schedule`, `341_shipping_manifest`,
`362_price_list_dense`, `marksheet-university-consolidated`, ...).

`18_displacement` is SKIPPED at 3/3 and carries 23 historical attempts. It was re-opened for this
run on a **new instrument**, not on a new opinion: the previous 23 attempts all steered by a
`med_dy` summary. This run put the docx through Google Docs itself and read the **row pitch** —
the distance between consecutive table rows in the exported PDF — which no earlier attempt on this
class had measured.

## 2. The control: the Google loop reproduces the committed verdict

`table-with-no-header-row`, HEAD docx (`docxml 0253ddb4…`, engine `76ea28c21e01ef34`), staged,
uploaded, converted, exported, scored:

    GOOGLE 46/47  fail: 18_displacement    med_dy 11.1  worst_dy 371.7  n_out 196  bad_pages [0]

which is the committed `benchmarks/gverify/table-with-no-header-row.json` to the digit. The loop is
a live control, not a new variable.

## 3. The mechanism, read off three renders of the same page

Row pitch, measured as the baseline distance between consecutive date cells in the left column
(PyMuPDF, `span["origin"][1]`):

| render | row pitch (pt) |
|---|---|
| **source PDF** | **18.40, 18.40, 18.40, 18.40, 18.40** |
| **LibreOffice** | 18.00, 18.00, 19.00, 18.00, 19.00 (follows the declared `w:trHeight` 360/360/380 tw; mean 18.4) |
| **Google, HEAD** | 19.15, 19.15, 18.90, 19.15, 18.90 |

LibreOffice lays the row heights the engine declares, and the engine declares them so that the
**mean** is the page's 18.40 — which is exactly why LO reads `med_dy 0.5, n_out 2 of 215` on this
document and passes the table. Google lays **+0.75 pt on every row**, uniformly, so the drift
accumulates down the table: 0.75 × 40 rows is the 30 pt `med_dy 11.1` / `worst_dy 371.7` reads.

**The 0.75 pt is the table's RULES, and it is a flat allowance, not a width.** Eight arms, each a
byte change to the same HEAD docx, each rendered through Google Docs and exported:

| arm (only the named bytes differ from HEAD) | Google row pitch | verdict |
|---|---|---|
| HEAD | 19.15 / 18.90 | the state being fixed |
| `<w:tcMar>` 0 on all 208 cells (cell margins) | 19.15 / 18.90 | **refuted** — render identical to HEAD; Google ignores cell margins here |
| `w:trHeight val=368 hRule="exact"` on all 26 rows | 19.90 / 18.90 | **refuted, worse** — Google does not implement exact row height |
| `w:before="0"` in all 208 cell paragraphs | 18.75 / 19.50 | content stops binding; Google = declared + 0.75 |
| `w:line="1"` in all 208 cell paragraphs | 18.75 / 19.50 | **identical to the arm above** — `w:line` moves nothing once content is under the floor |
| `w:trHeight val=353 (17.65) hRule="atLeast"` | 19.15 / 18.15 | **refuted** — lowering the declared height does not pull the row down; content binds |
| `w:tblBorders w:sz="2"` | 19.15 / 18.90 | not proportional to width |
| `w:tblBorders w:sz="8"` | 19.15 / 18.90 | **identical to sz=2 and to HEAD's sz=4** |
| `w:tblBorders` all `nil` | **18.40 / 18.15** | the source pitch, exactly |

Three conclusions, all measured:

1. **Google honours no row-height knob the engine has.** `hRule="exact"` is ignored (and costs
   0.75 pt more); `hRule="atLeast"` is a floor Google never reaches, because the content is what
   binds; `w:tcMar` is ignored; `w:before` and `w:line` only move the row while content is above the
   declared floor.
2. **Google adds a flat 0.75 pt to a row that carries a rule.** sz=2, sz=4 and sz=8 all lay 19.15;
   `nil` lays 18.40. The charge is for the rule's *presence*, not its width — which is why every
   attempt to trade the rule's thickness failed.
3. **The engine's row-height model is calibrated for LibreOffice only, and it charges the rule
   exactly once.** `ruleTwHere` is subtracted from the cell's `w:line` only (`DocxWriter.java:9576-9577`);
   `w:trHeight` is written as the full pitch (`rowHeightTw = Math.max(rowTwHere, rowLineTw)`, line 9677).
   LibreOffice lays `max(pitch, content)` = the pitch, so LO is right. Google lays pitch + 0.75 because
   the row carries a rule — a charge on top of a model that is not double-counting. **Correction, this
   run, from sub-agent B:** an earlier draft of this section repeated the comment at 9390-9392 ("a rule
   short, in BOTH places"); that comment is stale and superseded by 9563-9574. See
   `FINDINGS/THE-W-AFTER-ROW-HEIGHT-ARM-IS-SELF-DEFEATING-AND-THE-RULE-IS-CHARGED-ONCE-20DEC-subagent.md`.

## 4. The arm that fixes the pitch, and why it still does not land

`w:tblBorders` → `nil` puts Google's table pitch on the source's 18.40 pt. Measured on three
documents through Google Docs, scored with `verify_google.py`:

| document | HEAD med_dy / worst_dy / n_out | nil-borders med_dy / worst_dy / n_out | checks |
|---|---:|---:|---|
| `table-with-no-header-row` | 11.1 / 371.7 / 196 | **3.9** / 207.1 / **210** | 18 still fails |
| `bus-timetable-station-left-times-right` | 10.1 / 536.8 / 174 | 10.1 / 536.8 / 174 | 18 still fails — **no change at all** |
| `mobile-bill` | 16.4 / 164.3 / 104 | **9.7** / **182.3** / 110 | 18 still fails **and gains 59_shape_anchor** |

`mobile-bill` fails `18_displacement` alone in the committed store; under nil-borders it fails
`18_displacement` **and** `59_shape_anchor`. That is a document made worse on a check, which
OWNERSHIP §4d does not allow to land for any reason. `table-with-no-header-row` improves `med_dy`
but its `n_out` rises 196 → 210, and `bus-timetable` does not move at all — so the arm is not even
a consistent improvement inside the class.

**Nothing was landed. The engine is byte-identical to HEAD.** `regress.py --check` was not run
because there is no change to check; nothing in `app/` was edited this run.

## 5. What this tells the next attempt on the class

The drift is **0.75 pt × (ruled rows)**, a per-row constant, and the two renderers differ by exactly
that constant. A fix therefore cannot be a single number written into `w:trHeight`: LO needs the
declared height to equal the pitch, Google needs declared + 0.75 to equal the pitch, and the same
attribute cannot be both. The two shapes that could satisfy both, neither tried yet:

* **Draw the rules somewhere Google does not charge for.** The charge is for `w:tblBorders`
  membership. A horizontal rule emitted as a paragraph bottom border (`w:pBdr`) on the cell's
  paragraph, or as an anchored line shape, is not a table border. Untested — and the engine already
  has a shape/anchor path, so it is a real option, not a wish.
* **Give the row its height through content, not through `w:trHeight`.** With `w:before` and
  `w:after` split so that `before + line` is the source's row-top→baseline distance and `after`
  carries the remainder, LO's content equals the pitch while the baseline stays put. Whether Google
  then lays `content + 0.75` or `content` alone is unmeasured; the `before=0` arm (18.75 = declared
  + 0.75) says the 0.75 survives even when content is tiny, so this arm is likely refuted too — but
  it is refutable for the price of one render.

The instrument to use is the one this run used: `gverify.py --stage` → upload →
`GOOGLEDRIVE_CREATE_FILE` (as `application/vnd.google-apps.document`) →
`GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` (PDF) → `verify_google.py <source.pdf> <export.pdf>`,
and read the **row pitch** from the export with PyMuPDF. `med_dy` alone cannot tell a per-row
charge from a page move; the pitch can.

## 6. What this run did NOT do, said plainly

* No engine change, no rebuild of the corpus, no `regress.py --check` — because no patch survived
  measurement. The only tree changes are this finding and the attempt record.
* The nine probe Google Docs created by this run are still in the `KavoPDF-Verify` folder
  (`11-mkegjnnIOmVdO7c44nDSgxrw2qkWn6`); the no-delete rule stopped this run removing them, and
  `VERIFY-GOOGLE.md`'s delete-after-each-document step is left to a run that may take it.

---

## 7. A ninth arm: the rule as a paragraph border escapes the charge, and does not reproduce the rule

`w:tblBorders` all `nil` **plus** a `w:pBdr` bottom border on all 208 cell paragraphs — the rule moved
from the table to the paragraph, which is the first of the two shapes section 5 named:

| arm | Google row pitch | 18_displacement | horizontal strokes on the page |
|---|---|---:|---|
| HEAD | 19.15 / 18.90 | med_dy 11.1, worst 371.7, n_out 196 | 27 segments, total width 13 797 pt, median 511 |
| `tblBorders` nil | 18.40 / 18.15 | med_dy 3.9, worst 207.1, n_out 210 | **0** |
| `tblBorders` nil + `w:pBdr` bottom on 208 cells | **18.40 / 18.15** | med_dy **3.9**, worst 207.1, n_out 210 | 148 segments, total width **7 598 pt**, median **59** |
| source | 18.40 / 18.40 | — | 29 segments, total width **14 797 pt**, median **510** |

Two things are now measured and one is refuted.

* **The charge is specifically `w:tblBorders` membership.** A paragraph border carries the same rule
  at the same 18.40 pt pitch with no 0.75 pt added. That is the lever, and it is now proven rather
  than hypothesised.
* **It still cannot land, and this time on geometry, not on the check.** A per-cell paragraph border
  draws one segment per cell: 148 segments whose total width is 7 598 pt against the source's 29
  full-width strokes totalling 14 797 pt — a median segment of 59 pt against the source's 510. The
  rule is no longer a rule, so `32_stroke_lines` and the margin checks would see a different page.
  A paragraph border can only reproduce a full-width rule if it is written on a paragraph that spans
  the row, and a table row has no such paragraph.
* The 18.40 pitch is reached, so the row-height half of the defect is solved; the residual
  (`n_out` 210 against a budget of 11) is not the row pitch any more — it is the first-row offset and
  the running foot, which is the next arm's question and not this one's.

The third shape section 5 named — carrying the height in `w:after` rather than `w:trHeight` — was
priced in the same run and is **closed without a render**: the file has already measured that a
paragraph whose content equals the pitch makes the renderer lay `pitch + rule` in LibreOffice too
(`DocxWriter.java:9372-9376`), which is the defect the current form exists to prevent. See
`FINDINGS/THE-W-AFTER-ROW-HEIGHT-ARM-IS-SELF-DEFEATING-AND-THE-RULE-IS-CHARGED-ONCE-20DEC-subagent.md`.

## 8. What is left after the pitch, measured from the store and the three PDFs

A second sub-agent decomposed the residual on the arm that does fix the pitch. Full write-up:
`FINDINGS/RESIDUAL-AFTER-THE-ROW-PITCH-IS-A-CONSTANT-3.9PT-STEP-AT-THE-TABLE-TOP-20DEC-subagent.md`.
The load-bearing result: on `table-with-no-header-row` with the borders removed, **213 of 215 matched
runs sit between +2.91 and +5.16 pt — a constant offset, not a scatter** — and it begins as a
**+7.07 pt step at the table's top edge** (the prose above the table is already right at −1.84 / −1.91
while the first row jumps to +5.16), decaying to +4.8 by the last row. `n_out` rose 196 → 210 because
a uniform offset puts *every* run out at once where a y-dependent accumulation left a few accidentally
near their baseline — a smaller median with a larger count. The only other large run is the running
foot, flowed **207 pt too high** (2 runs of 215).

So the next arm is not the pitch and not the rule: it is the **first-row step** — the baseline distance
from the last pre-table paragraph to the first table row — which accounts for about 208 of the 210
out-runs, plus the running foot for the other 2.

## 9. The third arm, and the one that actually moves the document: the spacer before the table

Sub-agent A localised the residual to a step at the table's top. This run then measured it directly,
as the baseline distance from the last prose line (`Vehicle log sheet — October 2026`) to the first
table row (`01-10-2026`):

| render | prose y | first row y | gap |
|---|---:|---:|---:|
| source | 74.52 | 97.12 | **22.60** |
| Google, HEAD | 72.61 | 103.03 | **30.42** |
| Google, `tblBorders` nil | 72.61 | 102.28 | 29.67 |
| Google, HEAD with the pre-table spacer's `w:before` 172 → 31 tw | 72.61 | 95.98 | **23.37** |

The engine writes a spacer paragraph immediately before the table:

```xml
<w:p><w:pPr><w:snapToGrid w:val="0"/>
  <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="172" w:after="0"
             w:line="75" w:lineRule="exact"/>
  <w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>
```

LibreOffice honours `exact` and lays `172 + 75` tw = **12.35 pt**. Google does not, and lays the
paragraph mark's own line box instead, which for a 1 pt mark is larger than the 3.75 pt hairline it
replaced — the gap comes out **7.8 pt** too big, and everything below the spacer moves down with it.

Taking 141 tw (7.05 pt) out of that one `w:before` on the HEAD docx, measured on a live Google render:

    gap          30.42 -> 23.37 pt   (source 22.60)
    18_displacement  med_dy 11.1 -> 5.3, worst_dy 371.7 -> 193.9, n_out 196 -> 164   (budget 11)

**This is the first arm in the run that moves the document's own geometry without breaking anything**,
and it is a different mechanism from the border charge: the border charge is per row and accumulates
(0.75 x rows), this one is a single step at every table's top. They are additive and independent, and
neither alone clears the check.

It is not landed, for the same reason as the rest: it is a per-document constant here (141 tw is this
document's measurement), and a general rule has to be derived from how the engine sizes its spacers
against what Google charges a spacer paragraph — which is the next run's job, not a number to guess.
