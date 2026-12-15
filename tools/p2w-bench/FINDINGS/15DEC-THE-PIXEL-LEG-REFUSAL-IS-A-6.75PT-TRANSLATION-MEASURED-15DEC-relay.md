# Is the LibreOffice `share@5` rise a real loss or a proxy artefact?

**Measured on the smallest recorded case: `25_signature_block_underscores_txtpos`, 2.05 → 22.62
(wrap charge `cellLinesIn`, attempt #43 in `FINDINGS/16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-VS-THE-15-google-refusals.md` §(c), written up in
`tools/p2w-bench/FINDINGS/THE-WRAP-CHARGE-CLEARS-ONE-REFUSAL-AND-THE-GATE-REFUSES-IT-15DEC-fixer.md`).**

Date of measurement: 15 Dec 2026. Repository: `kavopdf/app` @ `--depth 1`, tree unmodified
(read-only run: nothing written to the clone, nothing committed, nothing pushed).

---

## 1. Verdict

**PROXY ARTEFACT — the 2.05 → 22.62 rise is one rigid 6.75 pt (14.06 px) upward translation of a
single block (27 of the page's 39 text lines, 26.83 % of the page's ink) with every character,
line, x-position and page count preserved (1 557 chars / 227 words / 39 lines / 1 page on both
sides, text recall 100.00 %, 0 chars missing), and it disappears the moment that one translation is
compensated: shifting only that block back down 14 px returns the page to `share@5` = **2.05**,
exactly HEAD's score, and 17 px gives 0.04.**

---

## 2. What `share@5` actually measures — the code sites

Everything below is `benchmarks/p2w.py`, the one instrument that produces `RANKING.csv`.

| what | where |
|:--|:--|
| the ink threshold, the DPI, the pixel→point constant | `p2w.py:103` — `INK=68; DPI=150; PT=72.0/DPI` (so **1 px = 0.48 pt, 5 px = 2.4 pt**) |
| the comparison itself | `p2w.py:1114` `def position(src, our)` |
| the alignment | `p2w.py:1115-1116` — `H=max(src.h,our.h); W=max(src.w,our.w)`, then `p2w.py:264-267` `pad()` fills the shorter image **white, top-left, no centring, no registration, no scaling, no crop-box normalisation** |
| the ink masks | `p2w.py:1117` — `sm=pad(src)<INK`, `om=pad(our)<INK` |
| **the denominator** | `p2w.py:1117` `n=int(sm.sum())` — the **source page's ink pixel count**; never the render's, never the union |
| the distance field | `p2w.py:1121` `d,_=edt(om,sm.shape)` — for every source ink pixel, exact Euclidean distance to the **nearest render ink pixel** |
| **the number** | `p2w.py:1123` `shares={t:round(float((sm&(d>t)).sum())/n*100,2) for t in SWEEP}` — `share5` is the `t=5` member: **the percentage of the source page's ink pixels that have no render ink within 5 px** |
| the only registration in the function | `p2w.py:1137-1142` — a 180° rotation retry, "the better orientation is kept". Nothing else. No translation search. |
| which pages are compared | `p2w.py:1479` `a=_pix(ds[i],m); b=_pix(do[i],m)` — **page *i* against page *i***, `n=min(pages)` |
| the render | `p2w.py:1222` `_pix()` — `/Rotate` neutralised, 150 DPI grayscale |
| **the document's score** | `p2w.py:1526-1532` `worst=max(pages,key=...shares[5])` … `share5=worst["shares"][5]` — the **worst single page**, not a mean |
| what the score is read as | `p2w.py:1187` `if share5 <= 1.0: return "none"`; `regress.py:16-19` "a larger number is a worse document" |
| the gate's comparison | `tools/p2w-bench/regress.py:1093-1094` and `:1105-1106` — `c > pv + 1e-9` / `c > b + 1e-9`: **absolute, no tolerance at all** |
| the repo's own caveat | `tools/p2w-bench/COORDINATION.md:91` — "**`share@5px` is not a cross-renderer measure.**" |

So on this document: 26 489 source ink pixels at 150 DPI. `share@5` = 2.05 means 543 of them
(2.05 %) sat more than 2.4 pt from any ink in the LibreOffice render; 22.62 means 5 992 of them.
The metric has **no idea that a page can be translated as a block** — the denominator is the source
ink, and the 5 px radius is 2.4 pt, which is under one line pitch (this document's line pitch
measures 15.0 pt in the source, 14.5 pt in the render, check `23_line_pitch`).

The stored row is `benchmarks/RANKING.csv:141`:
`25_signature_block_underscores_txtpos, displacement, content-present-wholly-displaced,
37.48, 22.67, 12.01, 2.05, 0.01, 1.44, 1.92, 10.08, recall 100.0, missing 0, pages 1/1`.

---

## 3. What the arm changed — one XML attribute

`cellLinesIn(cv, sz, availTw)` lifted `cellWrapLines`' line count into the row model (row model
`:9565/:9569`). On this document the charge is spurious: a 4-character cell (`"2.40"`) is charged two
lines against a 3-character capacity, `cellGrow` rises, and the page's gap payer gives the growth
back out of the **first paragraph's `w:before`, 1734 → 1599** — 135 twips.

I verified that this is the *whole* document diff: a clean HEAD build of this document contains
exactly one `w:before="1734"`, and a byte-diff of the two `word/document.xml` parts is **one opcode**,
`'1734' → '1599'`, on identical-length files (23 058 bytes each).

135 twips = 6.75 pt = **14.06 px at 150 DPI** (the finding says "9 px" — that is the same 6.75 pt
at 96 DPI; at the instrument's own 150 DPI the shift is 14.06 px, i.e. **2.81× the 5 px tolerance**.
The finding understates the pixel shift by 1.56×, and that ratio is the whole mechanism.)

---

## 4. How this was reproduced (nothing in the repository was modified)

```
git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS
bash tools/p2w-bench/build-engine.sh                     # JDK + PDFBox fetched, engine built (11 s)
gh release download corpus-v1                            # p2w-batch-1.zip holds the document
java -cp out:libs/... ConvertOne 25_signature_block_underscores_txtpos.pdf /scratch/work/out
#   -> pages=1 paragraphs=14, and word/document.xml carries exactly one w:before="1734"
# the arm's document diff, applied to a COPY outside the clone:
sed -i 'w:before="1734" -> w:before="1599"'            (one attribute, 135 twips)
soffice --headless --convert-to pdf  head.docx  arm.docx   (same LibreOffice, 1.2 s)
# scored with the instrument itself: import p2w; p2w.position(p2w._pix(source), p2w._pix(render))
```

I did **not** rebuild the arm engine — the arm is reverted and its patch is not in the tree. Instead I
reproduced the arm's *document*, which the finding records as that one attribute. The substitution is
validated by its result: the two numbers the pipeline recorded come back **exactly**, 2.05 and 22.62,
to the last digit.

---

## 5. The measurements

### 5.1 The score, reproduced

| | `share1` | `share2` | `share3` | **`share5`** | `share10` | median_pt | p90_pt | max_pt | invent5 |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| source vs **HEAD** render | 37.48 | 22.67 | 12.01 | **2.05** | 0.01 | 1.44 | 1.92 | 10.08 | 2.05 |
| source vs **ARM** render | 54.25 | 42.07 | 33.43 | **22.62** | 12.31 | 1.92 | 7.68 | 12.96 | 22.88 |

Both match `RANKING.csv:141` (2.05) and the recorded arm figure (22.62) exactly. In pixels: HEAD
543 of 26 489 source ink px beyond 5 px; ARM 5 992. `invent5` — ink we produced that the source lacks
— rises in step (2.05 → 22.88), which is the signature of **displacement**, not of loss: the same ink
is present, just somewhere else.

### 5.2 What moved

- Page count: source 1, HEAD 1, ARM 1. No page change, no page refused.
- Text: 1 557 chars / 227 words / 1 322 non-space chars on source, HEAD and ARM. `content()`
  recall **100.00 %**, `chars_missing` **0** on both. HEAD's and ARM's extracted text are identical
  strings.
- Lines: 39 in HEAD, 39 in ARM. **27 moved, 12 did not.** Every moved line moved by the *same*
  amount (6.7 or 6.8 pt), and `dx = 0.00` for **all 39** lines. That is a rigid block translation,
  not a re-flow.
- The block is everything from `Annexure A — Rates per metre` down (the rate table and the signature
  block): **7 108 of 26 489 source ink px = 26.83 %** of the page's ink — the 22.62 % is this block
  minus the part of it still within 5 px of the ink above it.
- `Annexure A`'s top edge: source y 391.54 pt → HEAD 390.80 pt → ARM **384.10 pt**.
- The whitespace the shave ate: last body line bottom to `Annexure A` top **88.10 pt → 81.40 pt**.
  Still 81 pt of clearance; nothing touches.
- Line-box overlaps: **1 in HEAD and 1 in ARM, the same pair** (`____` underscore run over
  `Sri Lakshmi Fabrics`) — pre-existing in the HEAD document, not introduced by the arm.

### 5.3 The registration test — the decisive measurement

| transform applied to the ARM render | `share5` |
|:--|--:|
| none (as measured) | **22.62** |
| best single global rigid shift over ±40 px × ±20 px (FFT cross-correlation, then refined ±3) | 18.12 at dy +7 px (it cannot fix both halves, because only 27 of 39 lines moved) |
| **only the moved block shifted back down 14 px (6.72 pt)** | **2.05** ← exactly HEAD's score |
| the same at 17 px | 0.04 |
| HEAD, best global shift (control) | 0.03 at dy +3 px |

The 14 px that cancels the whole rise is the 135 twips the arm shaved (14.06 px). The rise is
therefore **fully accounted for by the translation**; nothing is left over for the metric to be
right about. The residual after registration is the same order as HEAD's own 2.05, which is itself
mostly a 1.4 pt residual offset (HEAD registers to 0.03).

---

## 6. What the user opens

A one-page agreement whose annexure table and signature block sit **6.75 pt (2.4 mm) higher** on the
sheet, with 81.4 pt instead of 88.1 pt of white space above the `Annexure A` heading. Every word,
every line break, every x-position, the table's internal geometry and the page count are unchanged.
In absolute terms the block is 7.44 pt above where the source draws it, where HEAD was 0.74 pt above
— so the arm did move the block *further from the source*, and `share@5` is not lying about the
geometry. What it cannot do is tell **"the block moved"** from **"the page got worse"**: with no
registration, a translation larger than its 5 px (2.4 pt) radius is scored as ink that "has no
counterpart", so any block shift above 2.4 pt produces a large `share@5` **regardless of whether
the document is intact**. Here the shift is 2.81× the radius and the document is intact.

`share@5` on this document is, in effect, a measurement of *vertical placement relative to the
source's top-left origin*, and the gate (`regress.py:1093-1106`, `c > pv + 1e-9`, no tolerance)
reads it as *document quality*. That is the proxy artefact: the number is arithmetically correct
and evidentially empty about the user's page.

---

## 7. What this does and does not prove

**Does prove.** For this document, on this leg, the 2.05 → 22.62 rise carries no content loss, no
line re-flow, no overlap, no page-count change and no horizontal movement; it is one rigid 14 px
block translation, and compensating that one translation returns the exact HEAD score. The
`regress.py --check` veto on this arm was fired by an artefact of unregistered comparison, not by a
document the user would call worse.

**Does not prove.** (a) That the wrap-charge arm was worth landing: the arm also changed 19 bodies,
and this run measured exactly one of them. (b) Anything about the *other* pixel-leg refusals in the
16DEC table (pitch-in-line 101 of 243, `autoEm` 197 of 243, even-shave 1.01 → 58.69): a per-document
registration test is what each of those needs, and only this one was run. (c) Anything about Google.
Google was not measured here — it needs a live Drive upload — so the claim is confined to the
LibreOffice leg, which is by the repo's own rule (`OWNERSHIP.md` §4, `COORDINATION.md:91`) the
secondary, non-authoritative renderer.

**Not measured / missing.** The arm engine itself was not rebuilt (patch not in the tree, and the
brief is read-only); the arm's document was reconstructed from the finding's own recorded diff and
validated by reproducing both numbers exactly. A next run that wants the full picture should
`git apply tools/p2w-bench/PATCHES/CELLWRAP-ROW-LINES-14DEC.patch`, rebuild, convert the 19 changed
bodies, and run the block-registration test on each — and then propose the fix that belongs in the
instrument rather than in the engine: either a registration pass in `position()` (report the
residual after the best rigid shift) or a two-column report (`share5` raw and `share5` registered),
because a gate that cannot separate "moved" from "damaged" will keep refusing arms on a proxy.

---

## 8. One-line answer

`share@5` = the percentage of the source page's 150 DPI ink pixels with no LibreOffice-render ink
within 5 px (2.4 pt), compared page *i* to page *i*, padded top-left with **no registration**, the
document scored on its **worst page** (`p2w.py:103, 264-267, 1114-1123, 1479, 1526-1532`); on
`25_signature_block_underscores_txtpos` a 135-twip `w:before` shave moved 27 of 39 lines up by
6.75 pt = 14.06 px = 2.81× that radius, which reads 22.62 while every character, line, page and
x-position is unchanged — **PROXY ARTEFACT**.
