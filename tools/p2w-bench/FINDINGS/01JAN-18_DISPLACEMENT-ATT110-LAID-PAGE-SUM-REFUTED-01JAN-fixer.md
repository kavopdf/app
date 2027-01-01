# 18_displacement attempt 110 — the page's own sum charged at the reader's advance — REFUTED

**1 Jan 2027** · fixer run (slot 05:02 IST) · Stage C (Google refused 0, LO refused 0, snapshot CLEAR)

## The question

Attempt 108 left one lead and the residual census ranked 334_patent_document the cheapest untried
lever (its 18_displacement is clause 3 only: n_out 2 = budget, worst_over_tolerance 10.58). The
chain was measured this run and confirmed, with corrections, by sub-agent
`18_334-SHAVE-SQUEEZE-CHAIN-01`:

| step | value |
|---|---:|
| source baseline pitch (PyMuPDF baselines 499.174957 → 781.889771) | 282.7148 pt |
| extra beforeTw the writer computes | 5644 tw |
| squeeze f = 0.97146136 → beforeTw | 5483 tw |
| spacing() auto writes before' = 5483 + 10 − 161 | 5332 tw |
| shaveToFit takes 394 tw off the page's largest w:before | 4938 tw |
| advance Google then lays = 4938/20 + 1.215·7 | 255.405 pt |
| dy = 282.7148 − 255.405 (+1.38 drift) | **−25.93 pt** (measured) |
| tolerance = clamp(0.35·7, 1.5, 4.5) | 2.45 pt |

So the whole displacement is the squeeze (161 tw = 8.05 pt) plus the shave (394 tw = 19.7 pt).

## The construct that was built (attempt 110)

`spacingTw()` charges `w:before + w:line` for every top-level paragraph. A paragraph written
`w:line="240" lineRule="auto"` is charged 240 twips (12 pt) whatever its face and size, while the
auto construct writes `w:before = before + line − box` and the reader lays `before' + its own box`
= `before + line`. New `spacingTwLaid()` charges `before + round(em(face)·size·20)` for an auto
paragraph (DejaVuSans 1.215, DejaVuSerif 1.2002, Arial/TNR 1.1499, Courier New 1.1328) and gates
the squeeze (`if (writtenTw > pageBudgetTw && spacingTwLaid(pg) > pageBudgetTw)`) and the shave
(`&& spacingTwLaid(pg) > pageBudgetTw − fitReserveTw`) on it.

On 334 the squeeze and the shave then do not fire: `w:before` is 5493, the advance Google lays is
283.155 pt against the source's 282.715 — **inside tolerance**.

## What it measured

Engine `167f3f17cafb3885`, 244/244 converted, **21 of 244 word/document.xml moved**, all 21 measured
in Google (release `p2w-att110-laidpage-1jan`, suffix `att110laid`):

| | before | after |
|---|---:|---:|
| Google clean | 46 | **46** (0 gained) |
| Google refused (page count) | 0 | 0 |
| LibreOffice clean | 80 | 83 |

| document | before → after | |
|---|---|---|
| 334_patent_document | 41 → **40** | 18_displacement dy −25.93 → −15.7 but **n_out 2 → 31, med_dy 1.2 → 10.2**, and it **LOST 59_shape_anchor** |
| boq-horizontal-rules-only | 39 → 41 | cleared 18_displacement and 23_line_pitch (still fails 45_char_accuracy) |
| academic-paper-ieee-2col-abstract | 39 → 41 | cleared 23_line_pitch, 26_text_overlap |
| 34_monospace_document | 40 → 41 | cleared 23_line_pitch |
| journal-2col-with-footnotes | 38 → 39 | cleared 23_line_pitch |
| admission-form-labels-left-boxes-right | 39 → 40 | cleared 23_line_pitch, 59_shape_anchor but GAINED 25_invisible_text |

## Why it failed — the negative result

**The squeeze was not a defect.** The written sum's over-count of an auto line is what the squeeze
is calibrated against, and removing it moved the whole of 334 down by ~10 pt (med_dy 1.2 → 10.2,
n_out 2 → 31): the page the writer had squeezed was where Google lays it. Only the shave that lands
on top is wrong, and sub-agent `18_334-SHAVE-SQUEEZE-CHAIN-01` measured that removing the shave
alone leaves 334 at dy **−6.23 pt = 2.54× its 2.45 pt tolerance** — still failing. Removing the
squeeze alone is worse (≈ −39.8 pt). Both together clear the run but need the page-sum model
itself changed.

Also measured by that sub-agent: `shaveToFit` fires on 29 of 244 documents, and only **3** are both
shaved and have their largest top-level `w:before` on the last paragraph — 334 (394 tw),
balance-sheet-and-profit-loss (86), gst-invoice-multipage-item-table (643). A shave-only scope is
therefore a 3-document lever that buys nothing.

**Reverted**: DocxWriter.java restored, engine `0bb317f05f7da4c8` rebuilt, 244/244 reconverted,
`gverify.py --report` 244 verified / 46 clean Google / 80 LO / 0 refused.

## Sub-agents this run (2)

| id | question | answer |
|---|---|---|
| `18_417-ROTATED-FRAME-01` | is the rotated/mirrored frame on 417 the lever? | **no** — the writer emits plain flow paragraphs (no drawing/txbx/rotate); the frame is carried by w:ind; the drift is 12.0 pt/line from `w:line="13" exact` under Google's 1.1499 em box plus a 61.35 pt lost page-top gap; no docx-visible predicate isolates it (tightest selects 4) |
| `18_334-SHAVE-SQUEEZE-CHAIN-01` | verify the 334 chain; is there a narrower construct? | the chain is right in every twip (three inputs corrected: baseline pitch 282.7148, squeeze 161 tw, code constant 1.215); **no** narrower construct by editing shave or squeeze; the box-exact arm does not fire on 334 (7 pt < its 9.5 pt floor) |
