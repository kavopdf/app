> Recorded by the 14 Dec 21:52 fixer slot. Measured by a sub-agent in this run; the numbers are its own, with what it could not establish stated at the end.

# Per-face line height instead of AUTO_LINE_EM = 1.15 — achievable, and where it breaks

Read-only investigation of `kavopdf/app` (clone at HEAD, engine not built, repo not modified).
Measurements below were made in this sandbox: LibreOffice 7.x via `soffice --headless`, pitches read
from the exported PDF with PyMuPDF; font metrics read with fontTools; AFM values read out of the
PDFBox-Android 2.0.27.0 AAR fetched from Maven Central.

---

## 1. The code, with line numbers

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`

```
  252|     private static final int LINE_MODE = lineMode();
  253|     private static int lineMode() {
  254|         String v = System.getProperty("p2w.lineRule", "exact");
  255|         if ("auto".equals(v)) return 2;
  256|         if ("autoflow".equals(v)) return 1;
  257|         return 0;
  258|     }
  259|     /** The reader's own single line height, in em, for the face it substitutes. */
  260|     private static final float AUTO_LINE_EM =
  261|             Float.parseFloat(System.getProperty("p2w.autoEm", "1.15"));
  262|     /** Paragraphs whose auto remainder had to be floored at zero: leading tighter than 1.15 em. */
  263|     private static int autoFloorHits = 0;
  264|     private static boolean autoFlowLines() { return LINE_MODE != 0; }
  265|     private static boolean autoCellBoxes() { return LINE_MODE == 2; }
  266|
  267|     /** One paragraph's {@code w:spacing}, in the construct the mode selects. */
  268|     private static String spacing(int beforeTw, int lineTw, float size, boolean auto, boolean pageFirst) {
  269|         if (!auto) {
  ...
  288|             return "<w:spacing w:beforeAutospacing=\"0\" w:afterAutospacing=\"0\" w:before=\""
  289|                     + beforeTw + "\" w:after=\"0\" w:line=\"" + lineTw
  290|                     + "\" w:lineRule=\"exact\"/>";
  291|         }
  292|         int boxTw = (int) Math.round(AUTO_LINE_EM * Math.max(1f, size) * TWIPS_PER_PT);
  293|         long b = (long) beforeTw + lineTw - boxTw;
  ...
  302|         if (pageFirst) b += Math.round((1f - LINE_BASE) * (boxTw - lineTw));
  ...
  311|         int lineOut = 240;
  312|         if (b < 0) {
  313|             lineOut = (int) Math.max(1L, (long) beforeTw + lineTw);
  314|             b = 0;
  315|             autoFloorHits++;
  316|         }
  317|         return "<w:spacing w:beforeAutospacing=\"0\" w:afterAutospacing=\"0\" w:before=\""
  318|                 + b + "\" w:after=\"0\" w:line=\"" + lineOut + "\" w:lineRule=\"auto\"/>";
  319|     }
```

`LINE_BASE` (line 364) is `0.8f`. Two further Google-side constants share the same assumption and
would have to move with any per-face value: `GOOGLE_LINE_EM = 1.18f` (line 192, used by
`googleLineExcessTw` line 5824 and `autoBoxDeficitOfParagraph` line 775) and `HAIRLINE_EM = 0.069f`
(line 226).

## 2. What face information is in scope at the four `spacing(...)` call sites

The signature carries a `float size` and nothing else. All four sites nonetheless already have the
**written face name** in scope, as a `String`:

| site | enclosing method | size argument | face in scope |
|---|---|---|---|
| 5523 | `flowRow(StringBuilder, PdfToWord.Para, Ctx)` (5281) | `float size` = max of `PdfToWord.Box.size` over `cols` (5295-5296) | `List<PdfToWord.Box> cols` -> `Box.runs` -> `PdfToWord.Run.font` (`String`, PdfToWord:77) |
| 6449 | `flowFromBox(..., PdfToWord.Box b, ...)` (6178) | `b.size` (`float`) | `b.runs` -> `Run.font` |
| 9474 | `table(..., PdfToWord.Table t, ...)` (8087) | `float cellSz` (9202) | `String face` (9065) from `t.fonts` (`List<List<String>>`, PdfToWord:524) |
| 9779 | `cellParaXml(..., PdfToWord.Table.CellPara cp, ..., float cellSz)` (9774) | `float sz` (9776) | `cp.face` (`String`, PdfToWord:357) |

So a **name-keyed** per-face table needs no plumbing from `PdfToWord`: `Run.font` and
`CellPara.face` are already populated from `font.getName()` at PdfToWord:2240, and
`DocxWriter.faceName(String)` (9953) is in the same class as `spacing(...)`.

What is **not** in scope is the resolved substitute face, or any metric of it. `Run.font` is the
PDF's own name (subset tag stripped later by `faceName`, Base-14 renamed to Arial / Times New Roman /
Courier New by `BASE14`, 10022-10039); which physical face the reader picks for that name is decided
by the reader's fontconfig, not here. A *descriptor-derived* number is a different matter: that does
need plumbing — `PDFontDescriptor` is read once in `PdfToWord` (2250-2251) and never reaches the
writer, which is exactly the field the 11 Dec run added (`PdfToWord.FACE_LINE_EM`) and reverted.

## 3. AFM metrics: what is loaded, and whether lineGap exists

* `KavoPdfApp.kt:16` calls `PDFBoxResourceLoader.init(applicationContext)`; the AFM files live in the
  AAR at `assets/com/tom_roush/pdfbox/resources/afm/` (14 files: Helvetica, Times-Roman, Courier,
  Symbol, ZapfDingbats and their styles). They are loaded by PDFBox's own
  `Standard14Fonts.getAFM(String)` (pdfbox 2.0.27 `Standard14Fonts.java:169`) and are used for
  **widths**, not for line height. **The engine itself never calls `Standard14Fonts`, `getAFM` or any
  AFM API** — grep over `app/src/main` finds no reference; the only descriptor read is
  `font.getFontDescriptor()` at PdfToWord:2251, for `getFlags()` only.
* Per-face vertical metrics available from the AFM object: `com.tom_roush.fontbox.afm.FontMetrics`
  has `getAscender()` (539), `getDescender()` (559), `getCapHeight()` (499), `getXHeight()` (519),
  `getFontBBox()`. **There is no lineGap field and no LineGap key**: `AFMParser` defines constants for
  Ascender/Descender/CapHeight/XHeight only (lines 113-125), and `grep LineGap *.afm` returns 0 hits
  in all 14 files. So "(ascent + descent + lineGap)" **cannot be formed from the AFM** — the AFM term
  is (Ascender + |Descender|)/1000, with 1000 the AFM's fixed em.
* `PDFontDescriptor` likewise has `getAscent()` (481) and `getDescent()` (501) and **no
  `getLineGap()`**. A lineGap exists only in fontbox's TrueType tables —
  `HorizontalHeaderTable.getLineGap()` (159) and `OS2WindowsMetricsTable.getTypoLineGap()` (556) —
  reachable only by parsing the embedded font program yourself; `PDTrueTypeFont` does not expose it.

## 4. The numbers per face

### 4a. From the AFM files actually shipped in the AAR (unitsPerEm = 1000)

| AFM face | Ascender | Descender | (A+\|D\|)/1000 |
|---|---:|---:|---:|
| Helvetica (all 4 styles) | 718 | -207 | **0.925** |
| Times-Roman (all 4 styles) | 683 | -217 | **0.900** |
| Courier (all 4 styles) | 629 | -157 | **0.786** |
| Symbol, ZapfDingbats | (no Ascender/Descender keys) | — | not stated |

### 4b. What LibreOffice actually lays for the auto construct — measured here

Probe: one face, `w:line="240" w:lineRule="auto" w:before="0"`, 12 lines, rendered with `soffice`,
baseline-to-baseline pitch read from the PDF.

The laid line height is **exactly `(hhea.ascent + |hhea.descent| + hhea.lineGap) / unitsPerEm`** of the
face the reader resolves the name to, quantised to whole twips (0.05 pt):

| face | upem | hhea asc/desc/gap | hhea ratio | measured pitch @10 pt |
|---|---:|---|---:|---:|
| Liberation Serif | 2048 | 1825 / -443 / 87 | 1.1499 | 11.50 (1.150) |
| Liberation Sans | 2048 | 1854 / -434 / 67 | 1.1499 | 11.50 (1.150) |
| Liberation Mono | 2048 | 1705 / -615 / 0 | 1.1328 | 11.30 (1.130) |
| DejaVu Sans / Serif / Mono | 2048 | 1901 / -483 / 0 | 1.1641 | 11.70 (1.170) |
| Noto Sans Devanagari | 1000 | 896 / -408 / 0 | 1.3040 | 13.00 (1.300) |
| Noto Serif Devanagari | 1000 | 930 / -625 / 0 | 1.5550 | 15.60 (1.560) |
| Noto Sans (fallback) | 1000 | — | 1.3620 | 13.70 (1.370) |

Liberation Serif/Sans prove the lineGap term is in: without it the ratio is 1.1074/1.1172, and the
measured 1.150 matches the hhea figure, not the OS/2 `typo` (1.059/1.088) or `win` (1.107/1.117) one.

### 4c. The faces this engine actually writes, and what LO lays for each (measured)

Census of `w:ascii` over the 58 `.docx` present in the clone (`tools/p2w-bench/**`), then each name
rendered in the auto construct:

| written `w:rFonts` | LO resolves to | ratio LO lays | runs in sample |
|---|---|---:|---:|
| Effra | Noto Sans | **1.37** | 2369 |
| Noto-Serif | Noto Sans | **1.37** | 660 |
| Noto-Sans | Noto Sans | **1.37** | 238 |
| Libre Baskerville | Noto Sans | **1.37** | 120 |
| CMR10 | Noto Sans | **1.37** | 43 |
| DejaVuSans | DejaVu Sans | **1.17** | 2085 |
| DejaVuSerif | DejaVu Serif | **1.17** | 94 |
| DejaVu-Sans-Mono | (DejaVu-family metrics) | **1.17** | 75 |
| Times New Roman | Liberation Serif | **1.15** | 1245 |
| Arial | Liberation Sans | **1.15** | 395 |
| Courier New | Liberation Mono | **1.13** | 77 |
| NotoSerifDevanagari | Noto Serif Devanagari | **1.56** | 41 |

Error the constant makes today, per line at 10 pt, `(r_face - 1.15) * size`:

| group | error/line | over 40 lines |
|---|---:|---:|
| Noto Sans group (Effra, Noto-Serif, ...) | +2.20 pt | +88 pt |
| Noto Serif Devanagari | +4.10 pt | +164 pt |
| DejaVu group | +0.20 pt | +8 pt |
| Arial / Times New Roman | 0.00 pt | 0 pt |
| Courier New | -0.20 pt | -8 pt |

### 4d. The AFM ratio is not the number either renderer uses

| AFM face | AFM ratio | LO lays | err/line @10 pt | Google's measured r | err/line @10 pt |
|---|---:|---:|---:|---:|---:|
| Helvetica | 0.925 | 1.1499 | +2.25 pt | 1.223 | +2.98 pt |
| Times | 0.900 | 1.1499 | +2.50 pt | 1.170 | +2.70 pt |
| Courier | 0.786 | 1.1328 | +3.47 pt | 1.049 | +2.63 pt |

(Google's `r` values are the ones recorded in `DocxWriter.java:200-201` / `calibrate.py`'s docstring;
they could not be re-measured here — no Drive access.)

## 5. Does a per-face ratio leave LibreOffice's laid pitch unchanged?

**Yes, exactly — if and only if the ratio is the hhea ratio of the face LO resolves the written name
to.** Two facts measured here:

* `w:before` is charged 1:1 in auto mode (before 100 tw + `w:line=240` -> 16.50 pt = 5.0 + 11.5).
* LO's auto line = hhea ratio x size, ±1 twip.

So `before' + readerLine = (before + line - r*size) + r*size = before + line`, i.e. the page's own
pitch, to within the twip quantisation (measured 11.5/11.6 alternating around 11.4999 on a 12-line
probe). Control: `w:line=200 w:lineRule="exact"` gives exactly 10.000 pt, so the exact arm is exact.

**What still differs after that substitution (the emitted XML):**

1. `w:line` — `1.38*size` twips (clamped at 12.97 tw by `hairlinePt`, 5829-5840) versus `240`.
2. `w:lineRule` — `exact` versus `auto`.
3. `w:before` — `beforeTw` versus `beforeTw + lineTw - round(r*size*20)`, a different number, and it
   can go negative.
4. The **floor path** (312-316): when `b < 0`, `w:line` is rewritten to the pitch and `before` to 0 —
   a third construct, with `w:lineRule="auto"`, where `w:line` is read by Google as a *multiple* of the
   line height, not as twips. `autoFloorHits` changes, so the diagnostic differs.
5. The **page-first correction** (302), present only in auto, and computed with `LINE_BASE = 0.8` and
   the constant box: `(1-0.8)*(box - hairline)`. Measured residual with `before' = 0`: the whole text
   block sits **+0.2 pt** (Liberation Serif), **-0.1 pt** (DejaVu Sans), **-3.2 pt** (Noto Serif
   Devanagari) below/above the exact arm's baselines at 10 pt — because LO places an auto baseline at
   the hhea ascent from the box top, not at `0.8 * box`. A per-face ratio does not fix this; a
   per-face *baseline* term would be needed (`ascent_ratio`, not just the sum).
6. Mode coverage: `autoFlowLines()` / `autoCellBoxes()` / `ctx.autoPage` mean a document can hold both
   constructs at once, and the engine's own accounting stays on the exact model (292-302 comments;
   `spacingTw`, `resync`, `fitPage`), so `googleExtraTw` / `shaveToFit` / `autoBoxDeficitTw` see a
   different `w:line` in the two modes.
7. Nothing else: runs, `rPr`, `w:ind`, `w:tabs`, `w:snapToGrid` are written identically. Measured
   separately: the paragraph-mark size does **not** drive LO's auto line height (a 7.5 pt run with no
   `rPr` in `pPr`, with a 7.5 pt mark and with a 10 pt mark, all lay 8.60 pt), so the auto construct
   does not silently inflate a small paragraph to the style's 10 pt.

## 6. Verdict

Per-face line height is achievable and is the right next arm for the **LibreOffice** leg, but the
number must come from the *renderer's resolved face*, and it cannot be the AFM ratio: the AFM says
0.925 / 0.900 / 0.786 for Helvetica / Times / Courier while LO lays 1.1499 / 1.1499 / 1.1328 for the
faces it substitutes for those names (+2.25, +2.50, +3.47 pt per line at 10 pt, 90-139 pt over forty
lines), and Google's own measured ratios (1.223 / 1.170 / 1.049) match neither. Where the engine's
`w:rFonts` names are the *dominant* ones in the corpus — Effra, Noto-Serif, Noto-Sans, Libre
Baskerville, CMR10, all of which LO resolves to Noto Sans at 1.37 em — today's 1.15 is 2.2 pt per
line wrong, and on `NotoSerifDevanagari` (1.56) 4.1 pt per line wrong, which is exactly the direction
and the size of the reported 4-of-6 LO regressions; a name-keyed table (measured on LO's own
fontconfig, which is reproducible in this sandbox to ±1 twip) fixes the pitch exactly and needs no
plumbing from `PdfToWord`, since `Run.font` and `CellPara.face` are already at every call site. What
refutes "per-face and done", and what a future run must budget for, is (a) the two renderers disagree
about the same name — LO 1.1499 for Arial against Google's 0.9583, 1.9 pt per line apart, so one table
serves one renderer and mis-serves the other, and it is the Google leg that is the primary metric;
(b) a per-face ratio fixes the *pitch* but not the *baseline inside the box*, where `LINE_BASE = 0.8`
is off by 3.2 pt at 10 pt on Noto Serif Devanagari and `share5` measures exactly that displacement;
and (c) the ratio is a property of the reader's font set, so a table calibrated on this sandbox's
fontconfig (Liberation/Noto/DejaVu) says nothing about Word on Windows, where the same names resolve
differently. So: not refuted, but it is a fix for one leg of a two-legged defect, and it must be
scored Google-first — the 11 Dec run already measured that ordering the other way around produced a
revert.
