# `73_marksheet_subject_marks_grade` — the table HEADER ROW's vertical charge in Google Docs, measured

Repo cloned to `/scratch/work/CS` (`git clone --depth 1`, HEAD `2d149c4`). Engine built with
`jdk-fetch.sh` + `pod-prep.sh`; the corpus PDF is `73_marksheet_subject_marks_grade.pdf` from the
`corpus-v1` release, and the .docx is the engine's own output at `/scratch/work/p2w/out/`.
`word/document.xml` sha256 = `192e28678ed88f357c550f346f35f16a048bc959d8b601deaf1e677b2cb79232`,
which is the `docxml` stored in `benchmarks/gverify/73_marksheet_subject_marks_grade.json`
(2027-01-02 04:49) — so this is the exact build that scored 41/42.

Every number below is a text **baseline** (PyMuPDF span origin y) read from a PDF:

* source: `/scratch/work/p2w/corpus/73_marksheet_subject_marks_grade.pdf`
* Google: the Drive Doc `73spacerauto135` (the attempt-135 arm render, 2027-01-02 04:01) exported
  as PDF. It reproduces the stored check exactly (below), so it is the render the 41/42 was scored on.

Reproduction of the stored check from these two PDFs: 17 lines, only the header line out
(Google 162.348 vs source 158.000 = **+4.348**, tolerance `clamp(0.35*9,1.5,4.5) = 3.15`), 6 out-runs
(the 6 header cells), budget `max(2, ceil(0.05*64)) = 4`, `worst_over_tolerance = 1.38` — identical to
the JSON.

---

## 1. The exact arithmetic of the header row's laid height in Google

Bytes in `word/document.xml`, first `<w:tr>` (all 6 cells identical):

    <w:trPr><w:trHeight w:val="400" w:hRule="atLeast"/><w:cantSplit/></w:trPr>
    <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
               w:before="200" w:after="0" w:line="200" w:lineRule="exact"/>
    run: Times New Roman, <w:b/>, <w:sz w:val="18"/>  (9 pt)

**Two charges, and the CONTENT wins:**

| charge | declared | Google lays |
|---|---|---|
| `w:trHeight` floor | 400 tw = 20.00 pt, `atLeast` | **20.25 pt** (405 tw) — a declared height snaps to whole 0.75 pt (96-dpi) pixels |
| cell content | `w:before` 200 tw = 10.00 pt + 9 pt line | **20.35 pt** = 10.00 + 10.35 |

* `w:before` is charged **1:1** as declared (not snapped) — proved below.
* `w:line="200" w:lineRule="exact"` is **ignored inside a cell** (repo probe of 12 Dec: 0–300 tw flat),
  so Google supplies its own line box for 9 pt Times New Roman = **10.35 pt** (1.15 em).
* 20.35 > 20.25, so **the cell content sets the row**: laid row height **20.35 pt**. The `trHeight`
  floor sits 0.10 pt *below* it and does nothing.

**Measured confirmation** (the only way the pitch comes out right):
header baseline 162.348, row-2 baseline 179.398 → pitch **17.050**.
Row 2 declares `w:before="134"` = 6.70 pt; header 10.00 pt. So
`pitch = H − 10.00 + 6.70` → **H = 17.050 + 3.30 = 20.350 pt**, exactly the content figure.

The snapping rule is confirmed independently on the 8 body rows of the same table:
`trHeight 380` = 19.00 pt is laid at **18.75 pt** (25 px) — measured pitch 18.75 on all 7 body gaps
(179.398 → 198.148 → … → 310.648), and their content (6.70 + 10.35 = 17.05) is below it, so the
floor does govern there.

## 2. The one docx-visible change

**`w:before` on the six header cell paragraphs: `200` → `120` twips (10.00 pt → 6.00 pt).**

The baseline inside a top-aligned cell is `row_top + w:before + ascent`, so the baseline moves by
exactly the change in `w:before`: −80 tw = **−4.000 pt**.

Exact bytes — in `word/document.xml`, each of the six header cells' paragraph properties:

    <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="200" w:after="0" w:line="200" w:lineRule="exact"/>
    becomes
    <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="120" w:after="0" w:line="200" w:lineRule="exact"/>

`w:before="200"` occurs **exactly 6 times** in the whole document (and only in the first table's row 0),
so a plain replace of `w:before="200"` → `w:before="120"` touches those six and nothing else.
(Engine side: that is the header row's `cellBeforeTw` in the row loop of `DocxWriter.java`.)

**Predicted Google result** (from the measured relations above):
header baseline 162.348 − 4.000 = **158.348** against the source 158.000 → **dy +0.348 pt** (tol 3.15);
`worst_over_tolerance` 1.38 → 0.11; out-runs **6 → 0**.

`w:before` is a 1:1 lever, measured: the Drive Doc `73_marksheet_subject_marks_grade__before23`
renders the same page with the header baseline at **169.898** = 162.348 + 7.550, its pitch to row 2
unchanged at 17.049 (so its row height grew by the same 7.550), every other baseline byte-identical.

`w:trHeight` is **not** the lever for a baseline: the cell is top-aligned, so the baseline is set by
`before + ascent` and the floor only sets the row's bottom edge. `w:line` is ignored in cells.
(110 tw would leave dy −0.15; 120 is preferred — it lands exactly on Google's 0.75 pt grid, 8 px.)

## 3. Is it safe? What moves, what does not

**Rows below the header — yes, by exactly 0.10 pt.** With `before = 6.00` the content becomes
6.00 + 10.35 = 16.35 < the 20.25 floor, so the header row becomes floor-driven and drops from
20.35 to **20.25 pt**. That 0.10 pt is carried to the 8 body rows and to the 3 paragraphs under the
table. Measured dy per line (Google − source, before the change):

| line | dy now | after (all below-header −0.10) | tol |
|---|--:|--:|--:|
| Name (above table) | +0.340 | +0.340 | 3.15 |
| **Code Subject Max Secured Grade Result** | **+4.348 OUT** | **+0.348** | 3.15 |
| BCO-401 … BCO-408 (8 rows) | +1.398 … −0.352 | +1.298 … −0.452 | 3.15 |
| Total: 600 marks … | −2.352 | −2.452 | 3.15 |
| The marksheet has no drawn rules … (8 pt) | −2.137 | −2.237 | 2.80 |
| Controller of Examinations | −2.354 | −2.454 | 3.15 |
| footer (footer part) | −1.270 | −1.270 (unaffected) | 2.80 |

Nothing below the header goes out (worst −2.454 against 3.15; the 8 pt note −2.237 against 2.80);
several runs get slightly *better*. Nothing above the table moves — the table top and the header
cell's ascent are untouched.

**Page count: unchanged, 1.** The whole page is 1 page before and after (Google export and LO
render), the table foot sits at ~389.6 pt on an 842 pt page with the footer at 804.6 pt, and the
change removes 0.10 pt of height, so no page break can move.

**LibreOffice leg, measured.** I built the variant (the 6-twip replace above) and rendered both
control and variant with `soffice`:

    header baseline  160.901 → 156.901   (-4.000 pt exactly)
    every other baseline identical: 178.001 / 311.001 / 338.201 / 390.201
    pages 1 → 1; header text present, no clipping

LO charges `before + w:line(exact) = 10 + 10 = 20.00`, which already equalled the row's 20.00 pt
`trHeight`, so in LO the variant leaves the row at 20.00 and moves **only** the header baseline.

**Not measured: the variant in Google itself.** This session has no way to stage a file for upload
(`GOOGLEDRIVE_UPLOAD_FILE` needs an s3key from the platform `upload` tool, which is not available
here), so the Google-side figures in §2 and §3 are *derived* from three relations measured on this
exact document — `before` charged 1:1 (the `before23` render), Google's 9 pt cell line box = 10.35 pt
(the header pitch), and a declared `trHeight` laid at the 0.75 pt pixel bucket below the content
(the 8 body rows at 18.75 for a 19.00 declaration). All three hold to 0.001 pt on the renders I have.

## 4. Where the measurement contradicts the numbers I was given

1. **The direction is inverted.** The header is already **4.348 pt too low** (Google 162.348 vs
   source 158.000; the check stores it as 4.3). The fixing change moves the baseline **up** 4.00 pt.
   A change that moved it *down* 4 pt (`w:before` 200 → 280 tw) would put dy at **+8.35**,
   `worst_over_tolerance = 8.35/3.15 = 2.65 > TAIL_FACTOR 2.0` — the page would still fail
   `18_displacement`, on the tail clause instead of the count.
2. **"laid 20.25" is the floor, not the row.** 20.25 pt is the snapped `w:trHeight`; the row is laid
   at **20.35 pt**, set by the cell content, 0.10 pt above the floor. The finding's own two numbers
   (20.25 and 20.35) are both right; which of them *is* the row was not.
3. **The engine's staircase law does not hold on this document.** `laidTw(d) = (round(d/15)+1)*15`
   (`DocxWriter.java:110`, FINDINGS 04DEC) predicts 390 tw = **19.50 pt** for the body rows and
   420 tw = **21.00 pt** for the header. Measured here: body rows **18.75 pt** on all 7 gaps, and the
   header pitch implies a floor **≤ 20.35** (i.e. 405 tw = 20.25). Both refute the +1 bucket: on
   these rows the laid height is the **round-to-nearest** 15-twip bucket (380 → 375 = 18.75;
   400 → 405 = 20.25). Worth knowing before anyone writes a rung on this table.
4. Everything else checks out exactly: source pitch 126.000 → 158.000 = **32.000 pt**; Google
   126.340 → 162.348 = **36.008 pt** (the finding's 36.01); `trHeight 400 atLeast`; cell content
   `before 200 tw + 9 pt line = 20.35`; n_out 6 against a budget of 4; 41 of 42 checks.
