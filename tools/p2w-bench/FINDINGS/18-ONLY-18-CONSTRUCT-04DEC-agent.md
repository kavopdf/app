# `18_displacement` on the 24 documents where it is the only failing check: the page-break gap is NOT the construct, the row-height bucket is

**04 Dec 2026 · agent · engine built from HEAD `ffc0602ac3221d26` in the sandbox · 24 documents converted locally · no Google render taken**

Everything below is either read out of the source, or measured on the `.docx` this tree emits.
Nothing here is a Google measurement, and nothing here is a LibreOffice measurement either.

## 1. The page-break construct has no footprint on this class

The brief's hypothesis (i) — Google drops `w:before` on the first paragraph after a page break —
is a real engine construct and a real Google defect (measured at 61.35 pt on `412_page_labels_roman`
and 89.50 pt on `416_many_tiny_pages`). It is not what is failing these 24 documents.

Converted all 24 with `ConvertOne` on the tree at HEAD and read `word/document.xml`:

| fact | count |
|:--|--:|
| documents that are a SINGLE PDF page | **22 of 24** |
| documents with a hard page break (`w:br w:type="page"`) | **1** (`legal-pleading-us-01`) |
| documents with section breaks instead (`<w:sectPr>` > 1) | 1 (`landscape-page-inside-portrait-document`, 3 sections) |

A single-page document has no page break, so the `ctx.newPage` branch never runs after the first
line, and Google's page-top drop has nothing to drop. The named test document
`303_discharge_summary` is **one page** (`pages=1`, 0 `w:br w:type="page"`), so it cannot test
hypothesis (i) and cannot be fixed by it.

On the one document that does have a break, the break is emitted as its own paragraph and the first
thing after it is a table, not a paragraph:

```
<w:p><w:pPr><w:snapToGrid w:val="0"/><w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
  w:before="0" w:after="0" w:line="1" w:lineRule="exact"/><w:rPr><w:sz w:val="2"/></w:rPr></w:pPr>
  <w:r><w:br w:type="page"/></w:r></w:p>
<w:tbl> … 1 row …
```

## 2. What the 24 have in common instead

23 of the 24 emit at least one `w:trHeight` (only `70_magazine_drop_cap_photo_caption` emits none);
the residual on the ones that do is the row height, and
the tree has already measured the law that governs it
(`FINDINGS/18-LAID-HEIGHT-IS-THE-DECLARATION-ROUNDED-TO-PIXELS-04DEC-fixer.md`):

    laid_pt = (round(declared_pt / 0.75) + 1) * 0.75

`303_discharge_summary` is the clean worked example, and it is entirely arithmetic:

* the source PDF's table 1 draws five baselines at 277.8 / 292.8 / 307.8 / 322.8 / 337.8 pt — a
  pitch of **15.00 pt exactly**;
* the engine declares `w:trHeight w:val="300" w:hRule="atLeast"` = 15.0 pt on all five rows;
* the law lays 300 tw at **(20 + 1) × 0.75 = 15.75 pt**, so each row is **+0.75 pt** too tall and
  the excess accumulates: +3.75 pt by the foot of the table;
* the check names exactly the four runs below that table —
  `FOLLOW UP` **+2.73**, `WARNING SIGNS…` **+2.82**, `Resident Medical Officer` **+3.05**,
  `Dr. Meera Krishnan, Consultant` **+3.05** — against a budget of 3 and a worst-over-tolerance of
  1.24 pt. Every run above the table is inside tolerance. `med_dy` is **+0.9**.

The row loop's own accounting cannot see this: `writtenRowsTw += max(pitchTwHere, …)` charges the
flow the page's pitch (300 tw) while Google lays 315 tw, so the 0.75 pt a row is invisible to the
model that places the paragraphs below the table.

## 3. Why the existing rung does not fire

`ROW_RUNG_UNDER_TW = 10` would declare 290 tw, which the law lays at exactly **15.00 pt** — the
page's own pitch, zero residual. It is gated off by `FOOT_ROOM_MIN_TW = 100` (5 pt), measured
against the *declaration*: on 303 the page itself puts the baseline 10.89 pt down a 15 pt row and
leaves only **4.11 pt** under it, so the gate is false by 0.89 pt on every row of the table.

## 4. The patch

`18-trheight-bucket-snap.patch` (1 file, 3 hunks, no behaviour outside the row loop):

1. `laidTw(int)` — the measured law as code.
2. A second clause on `footRoom`: take the rung when the resulting **laid** height is no taller than
   the row's own pitch and the text fits inside that pitch. This replaces an absolute 5 pt of white
   with the question the page actually asks, and it keeps the rule where the page drew it, which is
   the property `46_text_crossing_rule` punishes.
3. `!rungToPitch` on the deficit-fill rule, so the cell's box is left exactly as the page measured
   it. Without this the rung also trips the fill and pushes the cell's text down 3.5 pt — measured,
   and the reason this hunk exists.

## 5. Local evidence of direction

Built the patched engine (40 s) and converted the same 24 PDFs. Byte-level comparison of
`word/document.xml`:

| document | what changed | differing chars |
|:--|:--|--:|
| `303_discharge_summary` | 5 × `w:trHeight` 300 → 290, + `w:before` 320 → 330 below the table | 11 |
| `325_demat_holdings_statement` | 8 × 300 → 290 | 17 |
| `71_invoice_space_aligned_no_rules` | 10 × 360 → 350 | 107 |
| `72_bank_statement_no_rules_right_amounts` | 1 × 360 → 350 | 11 |
| `price-list-2col-dense-right-aligned` | 1 of 41 rows, 240 → 230 | 19 |
| the other 19 documents | **nothing — `document.xml` byte-identical** | 0 |

Every edited declaration now lands in the bucket the law lays at the page's own pitch:
`laid(290) = 300`, `laid(350) = 360`, `laid(230) = 240`. Before, each landed one bucket up
(+0.75 pt a row). Predicted on 303: the 3.75 pt of accumulated table excess is removed and the gap
below the table grows 0.5 pt, so the four out-runs move from **+2.73 … +3.05** to about
**−0.5 … −0.2 pt**, inside the ±2.45 pt tolerance the check applies at size 7.

The `.txt` output is **byte-identical on all 24**, so the model's own pagination does not move.

## 6. What would make this fail

1. **The LibreOffice leg.** LibreOffice lays 290 tw at 14.5 pt, not 15.0 — so on 303 its table
   becomes 2.5 pt shorter than the page's pitch. This patch buys Google by charging LibreOffice, and
   that trade is exactly what non-negotiable 3 exists to refuse. It has to be measured on both legs
   before it lands; it is not measured on either here.
2. **`price-list-2col-dense-right-aligned`.** The blanket foot-room relaxation was measured to cost
   it `46_text_crossing_rule` 0 → 2. This patch touches 1 of its 41 rows, not all of them, but that
   is a prediction and not a measurement.
3. **A page whose table is already exactly full.** Charging a shorter table cannot add a page, and
   the `.txt` did not move, but the docx page count is a renderer property and was not checked.
