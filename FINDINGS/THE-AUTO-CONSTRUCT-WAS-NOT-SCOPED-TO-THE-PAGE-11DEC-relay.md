# The auto construct is a decision about ONE page and it was surviving every page after it

**11 Dec 2026, relay run. Measured, before and after, through Drive.**

## The defect, in the field's own words

`DocxWriter.Ctx#autoPage` is documented as:

> Write **THIS PAGE** in the auto construct ... The construct is scoped to the page and never to
> the document: a page that fits comfortably is written exactly as it was before this field
> existed, so its bytes - and therefore its LibreOffice score - cannot move.

The code did not do that. The squeeze ladder sets `ctx.autoPage = keepAuto` on every attempt
(`DocxWriter.java:2209`), and `keepAuto` is TRUE by default whenever the page was rewritten. The
page therefore ended with the flag still raised, and **nothing lowered it at the start of the next
page** - while every other per-page accumulator in the same reset block (`flowTw`, `googleExtraTw`,
`cellGrowTw`, `cellGrowPinnedTw`) is lowered there.

## What the leak did

A page written with the flag raised:

1. emits the auto construct (`spacing(..., autoFlowLines() || ctx.autoPage, ...)`, line ~5140);
2. charges **no** Google excess at all (`if (!ctx.autoPage) ctx.googleExtraTw += ...`, line ~5133);
3. skips **every** arm of the page test, because all three are gated on `!ctx.autoPage`
   (lines 1914, 1956, 2153).

So one rewritten page made every page after it invisible to the test that exists to rewrite such
pages - silently, and for the rest of the document.

## The measurement that named it

`-Dp2w.debugBudget=1` on the tree engine (`95951e6db636a513`), `041122-Account_Opening_Form`
(9 source pages, Google renders 15):

```
page 1  written=16742 extra=5925 pinned=4    cellGrow=553   budget=16836   -> rewritten
page 2  written=26760 extra=0    pinned=19   cellGrow=395   budget=16836   <- 496.2 pt over, nothing charged
page 5  written=33437 extra=0    pinned=0    cellGrow=0     budget=16836   <- 830.0 pt over, 91 lines charged nothing
```

Page 2 carries 49 flow lines and page 5 carries 91, and `extra=0` on both. The same build forced with
`-Dp2w.keepauto=0` reads page 2 `written=16778 extra=3871` (49 x 79) and page 5
`written=16728 extra=7189` (91 x 79). The pages were always over; only the leaked flag hid them.
The same leak hid `Prakashan_Print_Fidelity_Handbook` pages 8 and 9 (5565 and 7269 twips of table
growth never charged to the break test).

## The change

One statement, in the per-page reset block:

```java
ctx.autoPage = false;
```

## Before and after

Content-hash scoped (`docx-content-changed.py`): **3 of 244** documents moved. The other 241 are
byte-identical, so their verdicts cannot differ.

| document | Google before | Google after | LO before | LO after |
|:--|--:|--:|--:|--:|
| `041122-Account_Opening_Form` | 15 pages (source 9) | **12** | 10 | 10 |
| `Account_Opening_Form_Fillable_filled` | 15 (source 9) | **12** | 10 | 10 |
| `Prakashan_Print_Fidelity_Handbook` | 20 (source 10) | **13** | 11 | **10 = source** |

- Google refusals 23 -> **23** (all three still refuse, but 13 spurious sheets are gone).
- LibreOffice refusals 8 -> **7**: `Prakashan_Print_Fidelity_Handbook` now renders at its source
  page count on the secondary renderer.
- No document got worse: `regress.py --check` PASS, `docx: no document got worse, and no new one
  joined the debt`, `txt: no document worse than baseline`.

## What it does not fix, and the next lead

All three documents still refuse in Google, and the remaining overrun is not this leak. The
diagnosis on the same pages names it: every run in `041122` is written at `w:sz=2` (1 pt), so
`googleLineExcessTw` returns its **floor** of 79 twips per line on every line - `extra / flow lines
== 79.0` on all six charging pages - while the page draws a 239-twip (11.95 pt) pitch. A 1.18 em box
at that pitch is ~245 twips/line, ~3.1x what is charged. The engine's own model of Google's charge
is therefore ~3x too small on a document whose runs sit at the size floor, which is why pages 3, 8
and 9 clear the page test by 492.05, 2.10 and 218.50 pt while Google renders 15 sheets for 9. That
is the next run's first job.

## Addendum, same run: what `59_landscape_mixed_portrait`'s surplus sheet actually carries

`59_landscape_mixed_portrait` (2 source pages, Google renders 3) was probed through Drive on the
tree engine (`fd52b32025558764`) after the fix above, and its page counts are unchanged. The export
was kept and read with PyMuPDF:

| | pages | page 1 last ink | page 2 last text | page 3 |
|:--|--:|--:|--:|:--|
| source | 2 | 793.9 of 841.9 | 561.0 of 595.3 | - |
| Google | 3 | **842.2** of 842.0 | 387.0, last ink 595.5 | 14 words, last text y = 13.4 |

The surplus sheet carries no body: its 14 words are
`SVIT · Civil · Engineering · • · Site · visit · report · • · Page · 2 · (landscape) · Page · 2` -
the landscape page's **running header**, placed alone at the very top of sheet 3. Both Google pages
end in a drawing at exactly the sheet edge (595.5 of 595.3), i.e. a full-height frame/band.

So this document's overrun is **an anchored full-sheet frame plus a header block that Google puts on
a sheet of its own**, not the flow line box. The line-box arm is the wrong arm for it, and its
LibreOffice pixel score (share@5 0.01 -> 14.67 on the current bytes) is the price the page-scoped
rewrite pays for re-laying a page that this defect is not about. That is the next run's second job.
