# 18_dA-98 — the 0.2/0.8 baseline split is REFUTED for a scaled `w:line` on the previous paragraph (Google, 31 Dec 2026)

**Question.** Does `baseline advance = 0.2*box_prev + w:before + 0.8*box_this` still hold when the
PREVIOUS paragraph's `w:line` is not 240 (`w:lineRule="auto"`, `w:line` in {12, 60, 120, 208, 240},
same `w:sz`)?

**Answer (one line).** **No.** The split is **0.184 / 0.816**, not 0.2 / 0.8 — the baseline sits at
**0.8157** of its own line box, not 0.8, so the law is exact only when `box_prev == box_this`
(where it degenerates to `advance = box` and cannot discriminate).

## The probe

Synthetic `.docx` built with `zipfile` (three parts: `[Content_Types].xml`, `_rels/.rels`,
`word/document.xml`), one page, **Arial 10 pt** (`w:sz` 20), `w:before="0" w:after="0"`,
`w:lineRule="auto"` on every paragraph. 26 paragraphs, all first baselines read off the Google
PDF's span **origins** (`pymupdf`, `span["origin"][1]`), not bbox tops.

Two blocks, every paragraph labelled so the PDF text identifies it:

* **`S<L>a/b/c`** — three consecutive paragraphs all at `w:line=L`. Their pitch **is** `box_L`
  (the law gives `0.2*box + 0.8*box = box`), measured independently of the split.
* **`M<L>p` → `M<L>q`** — `w:line=L` followed by `w:line=240`. The advance `y(M<L>q) - y(M<L>p)`
  **is** the mixed-box advance the law predicts.

Rendered through Google: release **`p2w-probe98-scaledprev-31dec`** (asset
`probe98-scaledprev-31dec.docx`, repo `kavopdf/app`), Drive name
`p2w98-scaledprev-31dec-agent`, exported to PDF. One render, one page, 26 spans, no reflow.
Drive files left in place (nothing deleted).

## Measured boxes (Google, Arial 10 pt, `lineRule="auto"`)

| `w:line` | `box_L` (pt) | `box_L / box_240` | proportional `L/240` |
|---:|---:|---:|---:|
| 12 | 0.6900 | 0.0600 | 0.0500 — **floored** |
| 60 | 2.8745 | 0.2500 | 0.2500 |
| 120 | 5.7495 | 0.5000 | 0.5000 |
| 208 | 9.9660 | 0.8667 | 0.8667 |
| 240 | 11.4995 | 1.0000 | 1.0000 |

`box_240 = 11.4995 pt = 1.14995 em`, identical to the earlier Google probe
(`18_dA-13`, 31 Dec). Scaling is proportional everywhere except `w:line=12`, which lays 0.690 pt
instead of 0.575 pt (a floor at the smallest multiple) — it is included below with its **measured**
box.

## The table the brief asks for

`w:before = 0`, so the law predicts `0.2*box_prev + 0.8*box_this`.

| `w:line` of prev | `box_prev` | `box_this` | **measured advance** | law `0.2*box_prev+0.8*box_this` | residual (measured − law) |
|---:|---:|---:|---:|---:|---:|
| 12 | 0.6900 | 11.4995 | **9.507** | 9.3376 | **+0.1694** |
| 60 | 2.8745 | 11.4995 | **9.910** | 9.7745 | **+0.1355** |
| 120 | 5.7495 | 11.4995 | **10.439** | 10.3495 | **+0.0895** |
| 208 | 9.9660 | 11.4995 | **11.216** | 11.1928 | **+0.0232** |
| 240 | 11.4995 | 11.4995 | **11.499** | 11.4995 | −0.0005 |

The residual is systematic, not noise: it is **zero at 240 and grows as `box_prev` shrinks**.

## The fitted coefficients

Least squares over the five points, no intercept, `advance = c1*box_prev + c2*box_this`:

    advance = 0.1842 * box_prev + 0.8157 * box_this        (max residual 0.0004 pt)

The equivalent single-parameter form — `advance = box_prev + k*(box_this - box_prev)`, i.e. **k is
the fraction of its own line box at which the baseline sits** — gives

    k = 0.8157   per point: 0.8157, 0.8157, 0.8156, 0.8151, —   (residual <= 0.0008 pt)

so the whole five-point table is one number: **LINE_BASE(Google, Arial 10 pt) = 0.8157**, not the
0.8 the engine writes. Pinning `k = 0.8` instead leaves residuals +0.169 / +0.136 / +0.090 / +0.023
pt — the 0.2/0.8 law is outside measurement error on every scaled row.

## Why the law looked right and what it costs

`advance = box_prev + k*(box_this - box_prev)` collapses to `advance = box` whenever the two boxes
are equal, whatever `k` is. So the 0.2/0.8 form is **unfalsifiable at `w:line=240` on both sides**
— every previous measurement of it was taken in that degenerate case.

For a scaled prev line the engine's model **under-predicts the advance**: by 0.169 pt at
`w:line=12`, 0.090 pt at 120, 0.023 pt at 208. Because the pitch is delivered as
`before + box`, this deficit accumulates down a column (a 20-line run of half-height prev lines
drifts ~1.8 pt).

## Caveats

* One face (Arial), one size (10 pt), one render, `w:before = 0`. `k` is a property of the face's
  ascent/descent split, so **0.8157 is an Arial-10pt value, not a universal constant** — it must be
  re-measured per face before it is written into the engine.
* Only the **advance between two paragraph first baselines** is measured; nothing is claimed about
  intra-paragraph line pitch beyond what the `S<L>a/b/c` block already shows (`box_L` itself).
* LibreOffice read the same file (`probe98-scaledprev-31dec.pdf`, LO build on the pod) and clamps
  the small multiples (its own boxes: 12→5.8, 60→5.7, 120→5.7, 208→9.9, 240→11.5 pt), so LO is a
  poor instrument for this question; the finding is a **Google** finding.
* Not tested: `w:lineRule="exact"`, `w:line > 240`, other faces, fractional multiples, and whether
  the 0.8157 offset survives a paragraph gap (`w:before > 0`).

## Next

Write `LINE_BASE` per face (measured, not the 0.8 constant) into `paraBeforeTw`'s
`Math.round(LINE_BASE * boxHere)` term — a per-face table, the same way `loFaceEm` carries the
LibreOffice boxes — and measure a document whose column mixes 240 and scaled `w:line` paragraphs
before believing the gain.
