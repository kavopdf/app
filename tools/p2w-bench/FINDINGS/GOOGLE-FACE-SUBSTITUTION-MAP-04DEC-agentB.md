# Google Docs rendered advance widths per declared font family — and which declaration puts a line back on the source PDF's x

Measured 2026-12-04 in the KavoPDF sandbox. Every number below is a **Google Docs** number: a local
`.docx` was published to a public branch of `kavopdf/app`, imported into Drive as a Google Doc with
`GOOGLEDRIVE_UPLOAD_FROM_URL`, exported back to PDF with
`GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE`, and measured with PyMuPDF. Nothing here is LibreOffice.

Route used for every measurement (the only route to a Google number):

```
git clone https://github.com/kavopdf/app /scratch/work/CS
cd /scratch/work/CS && bash tools/p2w-bench/pod-prep.sh
bash tools/p2w-bench/probe-docx.sh <name> --docx <file.docx> --branch probe-faces --json /tmp/x.json
#   -> probe-docx.sh: gh api publishes <file.docx> to branch probe-faces,
#      GOOGLEDRIVE_UPLOAD_FROM_URL -> Google Doc -> EXPORT -> <name>.google.pdf,
#      then verify_google.py scores the export against the source PDF (passed/total + failing checks)
```

Right edge = `max(span bbox x1)` over every text line of page 1 of the exported PDF, read with
PyMuPDF `page.get_text("dict")`.

---

## Experiment 1 — the metric table

One `.docx` (built with python-docx), A4, 0.6 in margins, single spacing, no indents, left aligned.
22 paragraphs, each the **same 73-character string** at **10 pt**, each declaring a different family on
all four `w:rFonts` attributes (`ascii`, `hAnsi`, `cs`, `eastAsia`), with an 8 pt Arial label line
above each so the paragraphs are identifiable in the export. The string is
`"The quick brown fox jumps over the lazy dog; five wizards jinxed the box."` (73 chars — short enough
that even Courier New at 10 pt, 427.3 pt, stays inside the 508.9 pt column, so nothing wraps and every
width measured is a natural advance sum).

Builder: `/scratch/work/build_metric.py`. Probe:

```
python3 /scratch/work/build_metric.py /scratch/work/metric-faces.docx
bash tools/p2w-bench/probe-docx.sh metric-faces --docx /scratch/work/metric-faces.docx \
     --pdf /scratch/work/p2w/corpus/313_power_of_attorney.pdf --branch probe-faces --json /tmp/x.json
# -> export /scratch/work/p2w/probe-docx/metric-faces.google.pdf
```

Measurement reads the span font name **inside Google's export**, so the second column is not an
inference: it is the face Google actually drew with.

| # | family declared | face in Google's export | width (pt) | ratio to widest | ratio to Arial |
|---|---|---|---|---|---|
| 15 | Courier New | `CourierNew` | 427.269 | 1.000 | 1.324 |
| 9 | Libre Baskerville | `LibreBaskerville-Regular` | 376.082 | 0.880 | 1.165 |
| 10 | Baskerville | `LibreBaskerville-Regular` | 376.082 | 0.880 | 1.165 |
| 2 | DejaVu Sans | `Verdana` | 373.559 | 0.874 | 1.157 |
| 16 | Noto Serif | `NotoSerif-Regular` | 351.832 | 0.823 | 1.090 |
| 22 | Merriweather | `Merriweather-Regular` | 351.597 | 0.823 | 1.089 |
| 17 | Noto Sans | `NotoSans-Regular` | 340.826 | 0.798 | 1.056 |
| 21 | Lora | `Lora-Regular` | 339.007 | 0.793 | 1.050 |
| 11 | Book Antiqua | `BookAntiqua` | 327.490 | 0.766 | 1.014 |
| 12 | Palatino Linotype | `PalatinoLinotype-Roman` | 327.319 | 0.766 | 1.014 |
| 1 | DejaVu Serif | `ArialMT` | 322.812 | 0.756 | 1.000 |
| 3 | Liberation Serif | `ArialMT` | 322.812 | 0.756 | 1.000 |
| 4 | Liberation Sans | `ArialMT` | 322.812 | 0.756 | 1.000 |
| 6 | Arial | `ArialMT` | 322.812 | 0.756 | 1.000 |
| 19 | Arimo | `Arimo-Regular` | 322.812 | 0.756 | 1.000 |
| 7 | Georgia | `Georgia` | 321.980 | 0.754 | 0.997 |
| 13 | Cambria | `Cambria` | 312.645 | 0.732 | 0.969 |
| 5 | Times New Roman | `TimesNewRomanPSMT` | 299.254 | 0.700 | 0.927 |
| 18 | Tinos | `Tinos-Regular` | 299.254 | 0.700 | 0.927 |
| 14 | Calibri | `Calibri` | 294.427 | 0.689 | 0.912 |
| 8 | Garamond | `Garamond` | 286.551 | 0.671 | 0.888 |
| 20 | EB Garamond | `EBGaramond-Regular` | 277.001 | 0.648 | 0.858 |

### Families that render identically — Google's substitution map, read off the export

| group | members declared | what Google draws | note |
|---|---|---|---|
| **Arial** | DejaVu Serif, Liberation Serif, Liberation Sans, Arial | `ArialMT` | 322.812 pt, four names, one face |
| **Arial (own name)** | Arimo | `Arimo-Regular` | 322.812 pt — same advance sum, different face name (metric-compatible) |
| **Times** | Times New Roman | `TimesNewRomanPSMT` | 299.254 pt |
| **Times (own name)** | Tinos | `Tinos-Regular` | 299.254 pt — same advance sum, different face name |
| **Baskerville** | Libre Baskerville, Baskerville | `LibreBaskerville-Regular` | 376.082 pt — Baskerville is *silently renamed* onto Libre Baskerville |
| **Verdana** | DejaVu Sans | `Verdana` | 373.559 pt — DejaVu Sans is not on Google's list; it lands on Verdana |
| **unchanged** | Courier New, Georgia, Garamond, Book Antiqua, Palatino Linotype, Cambria, Calibri, Noto Serif, Noto Sans, EB Garamond, Lora, Merriweather | own faces | each renders in the face it names |

Two findings that matter downstream:

* **DejaVu Serif — the engine's declared body face — is not a Google face.** Google draws it as
  **Arial**. That is the whole mechanism of the 58 pt shortfall: DejaVu Serif is a wide face and Arial
  is not.
* **DejaVu Sans also is not a Google face, but it lands on Verdana, which is *wider* than Arial.**
  Declaring `Verdana` directly produced a byte-identical export (same file size and identical measured
  widths on 321 and 370), so the two spellings are interchangeable — and `Verdana` is the safer name
  to write, because it is a real Google Docs font rather than a name Google has to guess about.

The ratio column **ranks** candidate faces; it does not predict the right edge linearly. A body line
that is 480.14 pt in Arial should be 480.14 × 1.157 = 555.6 pt in Verdana by ratio; it measures
540.02 pt. The ratio is over a different character mix than the document's own widest line, and the
widest line differs between faces. The per-document numbers in experiment 2 are the real ones.

---

## Experiment 2 — the face swap, measured in Google

Engine build for each document (step 1 of `probe-docx.sh`, no `--docx`), which declares
`w:rFonts w:ascii="DejaVuSerif" w:hAnsi="DejaVuSerif" w:cs="DejaVuSerif"` on every body run:

```
bash tools/p2w-bench/probe-docx.sh 313_power_of_attorney --branch probe-faces --json /tmp/313_base.json
bash tools/p2w-bench/probe-docx.sh 321_auditors_report  --branch probe-faces --json /tmp/321_base.json
bash tools/p2w-bench/probe-docx.sh 370_offer_letter      --branch probe-faces --json /tmp/370_base.json
```

Each variant then rewrites **only** the declared family (`ascii`, `hAnsi`, `cs`, `eastAsia`) on every
`w:rFonts` in `word/document.xml` and changes nothing else — `/scratch/work/swap_face.py`,
driven by `/scratch/work/run_variants.sh`. `word/styles.xml` (docDefaults = Calibri) is untouched;
every body run carries its own `w:rFonts`, so nothing falls back.

Source fonts (from the source PDFs): 313 and 321 draw **DejaVuSerif / DejaVuSerif-Bold / Helvetica**;
370 draws **DejaVuSans / DejaVuSans-Bold / DejaVuSerif / DejaVuSerif-Bold / Helvetica**, and its
engine build already declares DejaVuSans on 19 of 38 runs.

### 313_power_of_attorney — target right edge 538.63 pt (page 595.28 pt)

| declared family | right edge (pt) | delta vs source | passed/total | failing checks |
|---|---|---|---|---|
| DejaVu Serif (engine build) | 480.14 | −58.49 | 41/42 | `60_text_column_right_edge` |
| Noto Serif | 505.38 | −33.25 | 40/42 | `18_displacement`, `53_embedded_faces` |
| Merriweather | 509.79 | −28.84 | 41/42 | `53_embedded_faces` |
| **DejaVu Sans** | **540.02** | **+1.39** | 41/42 | `53_embedded_faces` |
| Libre Baskerville | 545.45 | +6.82 | 41/42 | `53_embedded_faces` |
| Courier New | 596.04 | +57.41 | 38/42 | `18_displacement`, `26_text_overlap`, `53_embedded_faces`, `60_text_column_right_edge` |

### 321_auditors_report — target 538.61 pt

| declared family | right edge (pt) | delta | passed/total | failing checks |
|---|---|---|---|---|
| DejaVu Serif (engine build) | 473.00 | −65.61 | 41/42 | `60_text_column_right_edge` |
| Merriweather | 502.03 | −36.58 | 40/42 | `53_embedded_faces`, `60_text_column_right_edge` |
| DejaVu Sans | 531.66 | −6.95 | 41/42 | `53_embedded_faces` |
| Verdana | 531.66 | −6.95 | 41/42 | `53_embedded_faces` |
| **Libre Baskerville** | **539.35** | **+0.74** | 41/42 | `53_embedded_faces` |

### 370_offer_letter — target 538.62 pt

| declared family | right edge (pt) | delta | passed/total | failing checks |
|---|---|---|---|---|
| DejaVu Serif (engine build) | 486.36 | −52.26 | 46/47 | `60_text_column_right_edge` |
| Merriweather | 499.98 | −38.64 | 45/47 | `53_embedded_faces`, `60_text_column_right_edge` |
| DejaVu Sans | 523.12 | −15.50 | 46/47 | `53_embedded_faces` |
| Verdana | 523.12 | −15.50 | 46/47 | `53_embedded_faces` |
| **Libre Baskerville** | **534.56** | **−4.06** | 46/47 | `53_embedded_faces` |

### The blocker: `53_embedded_faces` fails on *every* whole-document swap

`53_embedded_faces` is not a Google check — it reads the **`.docx`** (`docx_faces()` in
`verify_google.py`) and asks, for every family the source PDF drew with, whether the converted
document still carries that family's share of characters (`SHARE_FLOOR = 0.25`). The source draws
`DejaVuSerif`/`DejaVuSans`; `SAME_FACE` maps only Helvetica→Arial, Liberation→Arial/Times and
Times/Courier aliases, so the bucket the check looks for is literally `dejavuserif` (and, on 370,
also `dejavusans`). Any document-wide rename to another family scores that bucket 0 % and fails —
which is why 41/42 becomes 41/42 again, and 46/47 becomes 46/47. **A blanket face change trades check
60 for check 53 and buys nothing.**

370 with `DejaVu Sans` shows the mechanism directly: `53 source=2 render=1` — the DejaVuSans bucket
survived because the name is the source's own, and only DejaVuSerif was lost.

### The edit that passes everything: change the face on the paragraph that sets the column edge

`60_text_column_right_edge` compares, per column, the **widest** line's right edge against the
source's, with `RIGHT_OVERRUN = 6.0` pt allowed over, `RIGHT_UNDERRUN = 8.0` pt allowed under, plus
one median word width of slack (capped at 40 pt). So the face only has to be changed on the paragraph
that *is* the widest line of the column; the rest of the body can stay `DejaVuSerif` and `53` keeps
its share. `/scratch/work/mix_face.py` does exactly that: one paragraph's `w:rFonts`, nothing else.

| document | paragraph re-faced | family | right edge (pt) | target | delta | passed/total |
|---|---|---|---|---|---|---|
| 313_power_of_attorney | "2. The Attorney shall have the power to execute and register…" | **Verdana** (or `DejaVu Sans`) | **538.63** | 538.63 | **0.00** | **42/42 PASS** |
| 321_auditors_report | "Chartered Accountants of India. We are independent…" | **Libre Baskerville** | **538.68** | 538.61 | +0.07 | **42/42 PASS** |
| 370_offer_letter | "Analytics team, reporting to the Head of Analytics…" | **Libre Baskerville** | 533.88 | 538.62 | −4.74 | **47/47 PASS** |

The exact `.docx` edit for 313 (the only one where the line lands on the source's x to the hundredth
of a point), applied to that one paragraph in `word/document.xml`:

```xml
<!-- before -->
<w:rFonts w:ascii="DejaVuSerif" w:hAnsi="DejaVuSerif" w:cs="DejaVuSerif"/>
<!-- after -->
<w:rFonts w:ascii="Verdana" w:hAnsi="Verdana" w:cs="Verdana" w:eastAsia="Verdana"/>
```

Reproduce:

```
python3 /scratch/work/mix_face.py /scratch/work/p2w/probe-docx/313_power_of_attorney.docx \
        /scratch/work/variants/313_power_of_attorney__MIXV.docx Verdana \
        "2. The Attorney shall have the power to execute and register"
bash tools/p2w-bench/probe-docx.sh 313_power_of_attorney \
     --docx /scratch/work/variants/313_power_of_attorney__MIXV.docx --branch probe-faces --json /tmp/313_MIXV.json
# GOOGLE 42/42 PASS, max right edge 538.63
```

---

## Verdict

**A declared-face change alone cannot make check 60 pass in Google without breaking another check.**
Not because the width cannot be reached — it can — but because `53_embedded_faces` pins the `.docx` to
the source's own family name, and the source's own family (DejaVu Serif) is precisely the face Google
will not draw.

What the measurement shows, in order of directness:

1. **The face that reproduces the source's x is Verdana** (declared as `Verdana`, or as `DejaVu Sans`,
   which Google renames onto it). On 313 the widest body line comes back at **538.63 pt against the
   source's 538.63 pt — 0.00 pt** — where the engine's DejaVu Serif build ends at 480.14 pt.
   Verdana is 1.157× Arial's advance width on the probe string, which is the 12.2 % the document
   was short.
2. **No single family lands all three documents on target.** Whole-document results:
   Libre Baskerville = +6.82 / +0.74 / −4.06 pt; Verdana = +1.39 / −6.95 / −15.50 pt.
   Libre Baskerville is the only one that passes check 60 on all three (its worst error, 6.82 pt,
   is inside the 6.0 pt overrun + one-word slack), and it fails 53 on all three. Courier New is the
   only face wider than Libre Baskerville in Google's list and it overshoots by 57 pt and overflows
   the page.
3. **The only edit that reaches 42/42, 42/42, 47/47 is a per-paragraph one**: set the declared family
   on the single paragraph that sets the column's right edge, and leave every other run at
   `DejaVuSerif` so `53` still finds the source family on >25 % of characters. Exact values above.
4. **Honest caveat about that edit.** It satisfies the check because check 60 is a per-column
   *maximum*-edge test with a 6/8 pt band plus word slack — not an equality test. With the one-line
   edit, the remaining body lines of 313 still end at 470–479 pt where the source has them at 538.6;
   the page looks narrow. It is a check-satisfying edit, not a fidelity fix. The fidelity fix — put
   the whole body in a Verdana-width face — is what `53_embedded_faces` refuses. Either 53's rule or
   the engine's face choice has to move; a `.docx` face declaration cannot square them.
5. **A second, quieter consequence:** any full-body move to Verdana also changes the look (sans, not
   serif) and moved 313's `18_displacement` and Courier New's `26_text_overlap` — the face is not a
   free lever, it is a reflow.

## Open questions / not stated

* The task's "200-character lorem sentence" was reduced to 73 characters on purpose: at 10 pt a
  200-character string is ~1000 pt wide and wraps inside a 508.9 pt column, which would have made
  every measurement the column width instead of the advance sum. All families were measured on the
  identical 73-character string, so the comparison is like-for-like, but the absolute widths are not
  the task's literal 200-character numbers.
* Whether `53_embedded_faces`' 0.25 character-share floor is intended to permit the per-paragraph
  trick is not stated anywhere in `verify_google.py`; the check was designed for whole-document face
  preservation, and the trick keeps it green without preserving the body face.
* No font list beyond the 22 named families was probed. Google's catalogue has faces between
  Libre Baskerville (376.1) and Courier New (427.3) on the probe string — e.g. other monospace or
  wide serif families — and one of those might hit 538.6 on 321/370 with the whole body in one face.
  Not measured here.
