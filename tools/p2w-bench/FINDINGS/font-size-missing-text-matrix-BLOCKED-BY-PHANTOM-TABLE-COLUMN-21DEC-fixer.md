# THE FONT SIZE IS MISSING ITS TEXT MATRIX — proven, and blocked by a phantom table column

**Run:** fixer, 21 Dec 2026. **Stage:** B (both refusal counts are 0; the pending list is the work).
**Rows worked:** pending row 1 `regression:Account_Opening_Form_Fillable_filled` and pending row 4
`regression:041122-Account_Opening_Form` — the same document family, the same cause.

**Outcome: the engine change is correct and measured, and it is REVERTED because it makes both
documents worse.** The cause of the regression is a second, independent defect in the table column
model, and it is named at the bottom of this file.

---

## 1. What the defect is

`PdfToWord.processTextPosition` set the glyph's size from `TextPosition.getFontSize()`:

```java
g.size = tp.getFontSize() > 0 ? tp.getFontSize() : tp.getFontSizeInPt();
```

`getFontSize()` is **Tfs exactly as the page wrote it into the graphics state, before the text
matrix scales it.** A page that sets `1 Tf` and then a text matrix of 6x reports `Tfs = 1.0` for
text that stands 6 pt tall on the paper. The engine took that 1.0 as the run's size, `DocxWriter`
wrote `halfPointsDown(1.0) = 2` half-points — the `w:sz` floor — and the page came out as a grey
smear at 1 pt.

`getFontSizeInPt()` carries the scale but is **rounded to a whole point** (6.5 -> 6.0,
5.82 -> 5.0), so it cannot simply replace the line. The product `getFontSize() x textMatrixScale`
is the size the reader sees, unrounded.

### Measured, not reasoned

`ProbeSize`/`P3` (see `tools/engine-verify/SweepTm.java`) on
`benchmarks/realworld/Account_Opening_Form_Fillable_filled.pdf` page 1:

```
Tfs=1.000 tmY=10.0000 inPt=10.000  -> trueOnPage=10.000      150 glyphs
Tfs=1.000 tmY= 6.0000 inPt= 5.000  -> trueOnPage= 6.000       18 glyphs
Tfs=1.000 tmY= 6.0000 inPt= 6.000  -> trueOnPage= 6.000     2824 glyphs
Tfs=1.000 tmY= 7.0000 inPt= 7.000  -> trueOnPage= 7.000      210 glyphs
Tfs=1.000 tmY= 8.0000 inPt= 8.000  -> trueOnPage= 8.000      101 glyphs
```

`getFontSize()` is 1.0 for every glyph on the page. The source PDF's own spans are 6.0 pt (890),
10.0 pt (300), 6.5 pt (213), 8.0 pt (30). The `.docx` the engine emitted carried:

```
BEFORE  {1.0pt: 1442,  7.0pt: 17,  10.0pt: 6}      <- 1442 runs on the w:sz floor
```

## 2. Blast radius, over all 244 corpus documents

`SweepTm.java` walks every page of every corpus PDF and counts glyphs whose text-matrix scale is
not 1.0:

```
HIT 041122-Account_Opening_Form.pdf             off=47477/47477  tmY=[3.50,5.00,5.82,6.00,6.50,6.57,7.00,7.94,8.00,9.00,10.00]
HIT Account_Opening_Form_Fillable_filled.pdf    off=47477/47477  tmY=[3.50,5.00,5.82,6.00,6.50,6.57,7.00,7.94,8.00,9.00,10.00]
HIT 38_faux_bold_italic_synthesised.pdf         off=   93/ 1117  tmY=[1.02]
HIT Prakashan_Print_Fidelity_Handbook.pdf       off=22053/22053  tmY=[-1.00]
TOTAL docs=244 with tmScale!=1: 4
```

**Exactly 4 of 244.** On the other 240 the factor is exactly 1.0 and the new line is the old line,
glyph for glyph. `Prakashan` is `-1.00`, whose magnitude is 1 — a flipped text matrix, not a
shrunken one; the helper returns the magnitude.

## 3. The change, and what it did

`g.size` becomes `getFontSize() x |textMatrixScale|`. `g.sizePt` is untouched.
`PdfToWord.tmScale()` reads the text matrix's column lengths — rotation-invariant, so a 90-degree
stamp is not mistaken for a shrunk one.

Full corpus rebuilt on the patched engine (244 documents, 3.1 min) and both documents measured on
the LibreOffice side with `gverify.py --lo`, which renders the bytes in `/scratch/work/p2w/out`:

| document | pass | `01_page_count` | `10_font_sizes` |
|---|---|---|---|
| Account_Opening_Form_Fillable_filled | 27/47 | 9 -> 9 **OK** | source 10, render 2 **FAIL** |
| 041122-Account_Opening_Form | 29/47 | 9 -> 9 **OK** | source 10, render 1 **FAIL** |

AFTER the patch:

| document | pass | `01_page_count` | `10_font_sizes` |
|---|---|---|---|
| Account_Opening_Form_Fillable_filled | 26/47 | 9 -> **23** **FAIL** | source 10, render 9 **PASS** |
| 041122-Account_Opening_Form | 28/47 | 9 -> **23** **FAIL** | source 10, render 9 **PASS** |

The size fix **works exactly as predicted**: `10_font_sizes` goes from 2 and 1 distinct sizes to 9,
against a source of 10, and passes on both documents for the first time.

It also **turns both documents into page-count refusals**, which is the worst state a document can
be in. Net: one check gained, one check lost, and a refusal. **That is worse, so it does not land.**

## 4. Why the page count explodes — the second defect, named

The size is not the problem. The page that breaks is `Annexure-1` / `FORM NO.60`, which the engine
models as a 3-column table:

```
tblInd = 456 tw (22.8 pt)      grid = [363, 10636, 456] tw  =  [18.15, 531.80, 22.80] pt
```

so the column edges are `[22.80, 40.95, 572.75, 595.50]`. The source table's own left border is at
x = 40.9 and its right border is at x = 572.75. The engine therefore writes **two columns the paper
does not have**:

* column 0, `22.80 .. 40.95` — a sliver **left** of the table's left border, which is also why
  `tblInd` is 22.8 pt instead of 0;
* column 2, `572.75 .. 595.50` — a sliver **right** of the table's right border, created by
  `edge[edge.length - 1] = pw` ("the last one running to the paper's edge", `DocxWriter` ~4565).

Both slivers then receive a **copy of the row's full-width text**. In the emitted `.docx` row 1 is:

```
c0 (18.15 pt) ''                                                <- nothing
c1 (531.80 pt) 'Annexure-1 Income-tax Rules, 1962 FORM NO.60 …'  <- the real text
c2 (22.80 pt)  'Annexure-1Income-tax Rules, 1962FORM NO.60…'     <- the same text again
```

At 1 pt that duplicate wraps to a few characters a line and costs about two pages. At the correct
6 pt it wraps to **one character per line** and costs twelve. That is the whole of `9 -> 23`.

This defect is **pre-existing** — the `BEFORE` render already shows `Annexure-1 | Income-tax |
Rules, 1962 | FORM | NO.60` broken into narrow words — it is simply six times cheaper at the wrong
size. It is a defect in the column detector being applied to a table page (`colGeom` accepts 3
starts here), not in the size.

## 5. What the next run should do

1. **Do not re-test the size theory.** It is measured and settled: the text-matrix scale is missing
   from `g.size`, 4 of 244 documents are affected, and the fix repairs `10_font_sizes` on both.
2. **Fix the sliver columns first, on their own, and measure the pair.** A column that carries no
   glyph the page did not also put in a wider sibling column is not a column. Either drop it, or do
   not run the last edge to the paper's edge when the table's own right border is measurably inside
   it. That change is a page-count win on `Account_Opening_Form_Fillable_filled` and
   `041122-Account_Opening_Form` on its own, independent of the size.
3. **Then re-apply the size fix on top** and re-measure both renderers. If the page count holds at
   9, the pair goes from 27/47 and 29/47 to something well above that, and two of the top four
   pending rows close together.

The patch is reproduced below so it does not have to be rediscovered. It is the `g.size` line and
one new helper in `PdfToWord`'s text-position walker.

```java
// was: g.size = tp.getFontSize() > 0 ? tp.getFontSize() : tp.getFontSizeInPt();
float tmScale = tmScale();
g.size = (tp.getFontSize() > 0 ? tp.getFontSize() : tp.getFontSizeInPt()) * tmScale;
```

```java
private float tmScale() {
    try {
        com.tom_roush.pdfbox.util.Matrix m = getTextMatrix();
        if (m == null) return 1f;
        double a = m.getValue(0, 0), b = m.getValue(0, 1);
        double c = m.getValue(1, 0), d = m.getValue(1, 1);
        double col0 = Math.sqrt(a * a + c * c);
        double col1 = Math.sqrt(b * b + d * d);
        if (col0 <= 0 || col1 <= 0) return 1f;
        float s = (float) Math.sqrt(col0 * col1);
        return s > 0f ? s : 1f;
    } catch (Exception ignored) {
        return 1f;
    }
}
```

## 6. A measurement trap this run hit, and that the next run will hit too

`gverify.py --lo <name>` renders **`/scratch/work/p2w/out/<name>.docx`**, not
`benchmarks/gv-auto/<name>.docx` (`OUT = "/scratch/work/p2w/out"`, gverify.py:58). Replacing the
`gv-auto` copy and calling `--lo` measures the **old** bytes and stamps them with the **new** engine
hash — it answered "27/47, identical, nothing changed" twice before the directory was found. A run
that changes the engine must run `corpus-convert.py --ensure` **before** any `--lo`, or it will
compare the engine against itself.

Also: `corpus-convert.py -j 4` OOM-kills this pod (1607 MiB shared). `-j 1` with
`JAVA_TOOL_OPTIONS=-Xmx600m` converts all 244 in 3.1 min.
