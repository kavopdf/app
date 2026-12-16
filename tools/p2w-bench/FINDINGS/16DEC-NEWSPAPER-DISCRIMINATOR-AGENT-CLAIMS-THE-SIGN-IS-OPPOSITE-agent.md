# Why the auto-floor clamp helps 14 documents and hurts `newspaper-2col-fullwidth-headline`

Read-only clone; no commits. I took the source PDFs from the `corpus-v1` release and re-rendered
the **committed** auto-mode `.docx` (`benchmarks/gv-auto/*.docx`) in LibreOffice 7.4.7.2, scored
with `benchmarks/p2w.py`'s own metric (150 DPI, `INK=68`, source-ink denominator, `n=min(pages)`).

## 1. What the floor's `before+line` measures

`spacing()` receives five scalars and nothing else — `DocxWriter.java:285`
`spacing(int beforeTw, int lineTw, float size, boolean auto, boolean pageFirst)`.
`boxTw = AUTO_LINE_EM * size * TWIPS_PER_PT` (`:309`, `AUTO_LINE_EM = 1.15` at `:260`), then
`long b = (long) beforeTw + lineTw - boxTw;` (`:321`), then

```java
int lineOut = 240;
if (b < 0) { lineOut = (int) Math.max(1L, (long) beforeTw + lineTw); b = 0; autoFloorHits++; }
```
(`:348-353`). At the flow call sites `lineTw` is a hairline — `float linePt = hairlinePt(b.size);`
(`:6649`), `≤ 0.6485 pt` — and `beforeTw` is the drawn gap
`extra = pitch - (1f - LINE_BASE) * ctx.lastLinePt - LINE_BASE * linePt` (`:6736`, `:6750`), or, for
a page's first line, the absolute top gap `b.y - LINE_BASE * linePt` (`:6725`); `LINE_BASE = 0.8f`
(`:401`).

So `before+line` is **the paragraph's drawn baseline-to-baseline pitch in twips** (or the whole
top gap for a page-first line): a *length*. Under `lineRule="auto"` the paragraph is declared
`(pitch/240)·r·size`, over-charging by `pitch·(r·size − 240)/240`, which rises with `size`. The
clamp declares one line (`r·size`), leaving the smaller residue `r·size − pitch`.

## 2. `newspaper-2col-fullwidth-headline`'s 440/441/521

From the committed docx: `child#1 line=521 sz=62` ("THE MORNING LEDGER", 31 pt),
`child#3 line=441 sz=46`, `child#4 line=440 sz=46` (23 pt headlines) — top-level flow
paragraphs, `before=0`, none in a cell, none page-first (`child#0` is). With `before=0` the pitch
*is* the value written: `521−13 = 508 tw = 25.4 pt` gap → **26.05 pt pitch on 31 pt type
(0.84 em)**; `440/441 → 22.05 pt on 23 pt (0.96 em)`.

The source page is *tighter* still: blocks at `40.04–79.18` (masthead), `89.94–145.24`
(kicker+headline), `148.36–157.96` (standfirst), `163.94–171.34` (byline) — the standfirst sits
**3.1 pt** under the headline block.

**Verdict: 440/441/521 are the same over-charge, not a leading the page draws.** The 16DEC
finding's claim that "clamping them removes leading the page really does draw there" is REFUTED.

Rendering the committed docx and the arm's exact edit (`521/441/440 → 240`):

| band top (source) | HEAD | arm |
|---|---:|---:|
| kicker 89.94 | 139.20 | **97.50** |
| standfirst 148.36 | 249.20 | **163.60** |
| byline 163.94 | 265.40 | **179.80** |
| share@5 / pages | 89.42 / 2 | **22.14 / 1** |

The arm is closer on every band and **−67.28** on the metric — the opposite sign to the recorded
`30.14 → 34.39`. The cause is pagination, not leading: the body is one row of
`w:trHeight 11667 tw = 583.35 pt`, `hRule="exact"`, `w:cantSplit`, and the clamp lifts the flow
above it by `41.75 + 22.05 + 22.10 = 86.05 pt`, which puts the body on page 1 here. The pixel
leg's HEAD `.docx` is **not committed**, so `30.14` could not be reproduced; it must come from a
build whose HEAD already drew that row on page 1, where `share@5` pays nothing for content newly
present and sees only the 86.05 pt lift.

## 3. Is there a non-fitted discriminator?

| candidate | verdict |
|---|---|
| size vs `boxTw` | **REFUTED** — newspaper 0.731 (521/713) and 0.832 (440/529) straddle 300's 0.798 (477/598); 341 = 0.946 is better |
| `pageFirst`, first in column/page | **REFUTED** — 341 and 390 are body `child#0` (page-first) and *better*; 300 (`#6`) and newspaper (`#1,#3,#4`) are not, opposite outcomes |
| next sibling a table | **REFUTED** — all four are followed by `w:p` |
| inside a table cell | **REFUTED** — none of the four is in a `w:tc`; the cell sites `:10100`, `:10405` pass `pageFirst=false` |
| `ctx.cols` / multi-column | **REFUTED, not visible** — `spacing()` (`:285`) gets no column, cell or sibling; the newspaper's columns are a `w:tbl` the clamp never touches |

Across the ten clamped paragraphs `beforeTw = 0`, `lineTw = hairlinePt(size)` and `auto = true`:
the only free input is `size`/pitch, and it overlaps.

**Answer to (3).** No such property exists: there is nothing left to discriminate. The
newspaper's three are the *worst* instances of the same defect (over-charge `r·size − 240`
maximised at 31 pt) and the clamp moves all three *toward* the page they came from. The `+4.25`
is not a property of these paragraphs; it is what an 86.05 pt lift does to a `cantSplit`,
`hRule="exact"` row at the page boundary. What would settle it is the per-run `dy` of
`18_displacement` for the **pixel leg's own** HEAD and arm `.docx`, banded as in §2, plus the
row's top-edge y in each render.

## Open questions

- The pixel leg's HEAD `.docx` is not committed, so `30.14 → 34.39` could not be re-measured; the
  same one-line edit on the committed docx gives `89.42 → 22.14`.
- Whether `regress.py --check` should exempt a document whose arm changes its LibreOffice page
  count is a policy call I cannot make.
