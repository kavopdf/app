# 18_displacement, attempt 111 (1 Jan 2027) — the DejaVuSans auto box ceilinged at the written `w:line` HEAD declares: STILL REFUSED on 300_prescription_rx

**One line.** Attempt 109's finding named the untried narrowing in its own words — "a scope that
refuses to apply where the page sum grows … was not tried". This run built exactly that scope
(written `w:line <= 240` twips, the value HEAD declares) and it does **not** close the refusal:
Google refused 0 -> 1 on `300_prescription_rx`, clean 46 -> 46.

## The change (reverted)

`DocxWriter.boxExactAutoEm`: the `size < 9.5f` floor moved below the DejaVuSans/Mono branch, and
that branch returns 1.215 only when the line the construct would write is no larger than HEAD's:

```java
if ("DejaVuSans".equals(fn) || "DejaVuSansMono".equals(fn)) {
    double nl = (1.215 + (LO_BOX_EM - AUTO_LINE_EM)) * size * TWIPS_PER_PT;
    return nl <= 240.0 ? 1.215f : 0f;      // ceiling: size <= 9.76 pt
}
if (size < 9.5f) return 0f;                 // DejaVuSerif / Courier New keep their floor
```

The written line of this construct is `(r_g + (LO_BOX_EM - AUTO_LINE_EM))*size*20`, so the ceiling
is size <= 9.76 pt — the 9.5 pt floor dropped and a measured ceiling put 0.26 pt above it.

## Measurement — engine `07d6f033fe7ffe7e`, 244/244 converted

**36 of 244 `word/document.xml` moved**, all 36 measured in Google (release
`p2w-att111-dvlineceiling-01jan`, suffix `att111ceil`, `gcheck.py`), 35 in LibreOffice.

| | before | after |
|---|---:|---:|
| Google clean | 46 | **46** |
| LibreOffice clean | 80 | 81 |
| Google page-count refused | 0 | **1** |
| LibreOffice refused | 0 | 0 |

* **Google refused: `300_prescription_rx` renders 2 pages against a 1-page source.** A primary
  refusal is a Stage A regression whatever else the arm does.
* 2 checks lost: `334_patent_document` 41/42 -> 40/42 (`59_shape_anchor`),
  `382_architecture_diagram` 40/42 -> 39/42 (`59_shape_anchor`).
* 1 check gained: `361_product_catalogue_grid` 40/42 -> 41/42 (`59_shape_anchor`).
* No document became clean in Google.

## Why the ceiling did not close it

`300_prescription_rx`'s 25 flow paragraphs are written by HEAD as `w:line="240" w:lineRule="auto"`
(the AUTOPAGE rewrite) and by the arm as `w:before="79" w:line="189" w:lineRule="exact"`. The
written line is 189 <= 240, so the ceiling admits it — and what `spacingTw()` reads falls from
`before' + 240` to `79 + 189 = 268`, 51 twips a paragraph. The squeeze that put the sheet back on
one page no longer fires, and Google lays 2 sheets.

**So the refusal direction attempt 109 measured is NOT the page's declared height growing above
240.** It is `spacingTw` changing its VALUE at all, in either direction. A scope that holds the
declared page sum fixed (the arm must leave `before + line` as HEAD had it) is the untried one.

## Restored

`DocxWriter.java` and both gverify stores from git; engine `0bb317f05f7da4c8` rebuilt, 244/244
reconverted; `gverify.py --report` 244 verified / **46 clean / 0 refused**; `regress.py --check`
PASS. Attempt recorded on `18_displacement` as reverted, 36 of 244 moved, 0 completed.

## Sub-agents

None deployed this run (the run was spent on the one construct the 109 finding named).
