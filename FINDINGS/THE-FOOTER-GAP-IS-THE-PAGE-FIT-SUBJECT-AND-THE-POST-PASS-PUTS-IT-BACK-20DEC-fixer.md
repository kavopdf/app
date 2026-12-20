# The running footer is what pays the page-fit debt, and the Python post-pass puts it back

**20 Dec 2026 · fixer (relay, :10 slot) · engine in tree `52aee07e3fb0f26f`**
**Row worked: `regression:table-across-page-break-repeated-header`, attempt 5 of 5. Outcome: REFUTED
in Google, reverted. Engine and store are at HEAD; `regress.py --check` PASS.**

---

## 1. What the document's defect actually is

`table-across-page-break-repeated-header`, 3 pages, 45 table rows. The stored verdicts on this
engine say 45 of 47 on **both** renderers, failing `18_displacement` and `44_header_footer`.

The table body is **not** the defect. Pairing every source line to the render line on the same page
by ordinal y, on a LibreOffice render of a raw `ConvertOne` build:

| page | lines | median dy | worst dy |
|:--|--:|--:|--:|
| 1 | 215 | **+0.59** | -164.01 |
| 2 | 216 | **+0.29** | -164.31 |
| 3 | 37 | **+0.09** | -17.61 |

Every worst case is the **running footer**: the page draws `Nirvaan Packaging Industries · stock
register · page N` and `Page N of 3` at y = 811.4; the render puts them at 647.4 and 651.4 on pages 1
and 2, and at 793.8 on page 3. The body of the table is inside 0.6 pt.

So this document's whole defect is **a footer 160 pt too high on pages 1 and 2**, and it is not the
row-rung drift that `18-ROW-RUNG-DRIFT-ROOT-CAUSED-ON-ONE-DOC-AND-THE-TXT-GATE-RE-SCORED-05DEC-fixer.md`
root-caused — that mechanism is gone from this document (rows land 18.0/19.0 on an 18.4 pitch and
the body measures 0.6 pt).

## 2. Why the footer is high: the engine intends 816.38 and writes 3611 instead of 6920

`-Dp2w.traceLines` on this document, page 1:

    LINE ... p=1 flowRow y=816.38 before=6920 line=9 flowBefore=470.00 flowAfter=816.36
                Nirvaan Packaging Industries  ·  stock regis

The engine's own model is right: the table ends at 470.00, the footer's own y is 816.38, and the gap
it wants is 6920 tw (346 pt). The bytes it ships carry **`w:before="3611"`** — 165 pt short — and page
2 the same (6760 intended, 3451 written).

`-Dp2w.debugFlow` names the payer:

    FOOTERGAP grow=3171 gave=3171 auto=13169 budget=16836
    AUTOPAGE exact=16319 google=17002 extra=683 budget=16836 auto=13169
    FLOW page=1 flowTw=16539 budgetTw=16836 overTw=-297 needTw=16539 writtenTw=13169

`cellGrowTw` is 3171 tw. `shaveBandGap` is skipped because the pinned part is zero
(`cellGrowPinnedTw * 4 >= cellGrowTw` fails), so `shaveLastGap` pays the whole 3171 out of the
footer's 6920-tw gap — the only top-level `w:before` on the page big enough to hold it.

`cellGrowTw` charges Google `googleLineExcessTw(cp.size)` for **every paragraph in every cell**: on
this table, 6.9 pt of growth per 6.4 pt cell line, 21 rows, = 145 pt. The row is `w:trHeight
"atLeast"` at the page's own pitch and the cell's text is shorter than that, so the renderer cannot
grow the row by any of it. **The pinned growth is 0.** The comment at `DocxWriter.java:2636` already
says exactly this for the CELLGAP arm ("the charge is cellGrowPinnedTw, not cellGrowTw … where
cellGrowTw invents 6191 twips and the pinned growth is 0"); the FOOTERGAP/AUTOSCOPE arm four hundred
lines below still spends `cellGrowTw`.

## 3. The change that was tried, and what it measured

Gate the FOOTERGAP/AUTOSCOPE charge on the pinned growth (`p2w.footgapPinned`), at the four places
the block uses `cellGrowTw` as a **charge**: the gate, `owedTw`, `autoUnpaidCellGrowth`,
`autoScopeTw` (`DocxWriter.java:2766-2876`). Build 7 s, conversion 1.6 s.

| | before | after |
|:--|--:|--:|
| `writtenTw` on page 1 | 13169 | 16340 (`needTw` 16539) |
| page-1 footer `w:before` | 3611 | 6920 |
| LibreOffice, raw build, `verify_google.py` | 45/47 | **47/47** |
| page-1 footer dy | -164.01 | **-5.41** |
| page-2 footer dy | -164.31 | **-5.81** |
| **Google, `probe-docx`, shipped bytes** | 45/47 | **43/47** |
| LibreOffice, shipped bytes | — | 44/47 |

Google gained `23_line_pitch` (render 16.3 against the source's 18.4) and `59_shape_anchor` (render
30 against 450). **Google is primary, so the arm is refuted and reverted.**

## 4. Why Google and LibreOffice disagreed — and this is the part that matters

`corpus-convert.py` runs **three** post-passes before it writes the cache key:
`_merge_carriers`, `_merge_baselines`, and **`_page_fit`**. `_page_fit` shaves a further
**`fit=2533tw` (126.6 pt)** out of this document after the engine has written it:

    postpass: table-across-page-break-repeated-header.docx carriers=0 baselines=0 fit=2533tw 12942 bytes

Scored on those shipped bytes, the arm is **44/47 on the LibreOffice instrument too** — the 47/47
above is a document the pipeline does not ship. `postpass.py`'s own docstring records the same trap
from the other direction (19 Dec: a raw `ConvertOne` build of `041122-Account_Opening_Form` renders
14 pages in Google where the corpus build renders 11).

`_page_fit`'s docstring says it touches **5 of 244** documents, and this document is one of the three
it names (`table-across-page-break-repeated-header` 3). Its subject is the same white space the
engine's own footer arm had just stopped spending. So:

* an engine-side repair of a footer's position on this document **cannot land**, because
  `_page_fit` re-spends the same gap afterwards and the engine never sees the result;
* and `_page_fit` is measured on Google page **count** only — nothing measures where its shave puts
  the footer, which is what `18_displacement` and `44_header_footer` read.

**Falsifier for the next run, in this order:** run `_page_fit` on the raw build with the pinned gate
in place and score **the shipped bytes** in Google, not the raw build. If the shipped bytes still read
43/47, the arm is dead and the subject is `_page_fit` itself — its shave should come out of a gap that
is not a running footer, or it should not fire on a page whose last gap is a foot band. That is a
Python-side change in `corpus-convert.py`, needs no engine build, and its 5-document scope makes a
full-corpus byte diff cheap (`corpus-convert.py` already reports which documents move).

## 5. What must not be rebuilt

* `cellGrowTw` is not the debt of a ruled table declared at the page's own pitch. Its pinned part is
  the only honest charge, and on this table that is 0.
* Do not re-derive the row-rung drift for this document: the rows land 18.0/19.0 on an 18.4 pitch and
  the body measures 0.6 pt.
* Do not score a `ConvertOne` build in Google and call it the document — run `postpass.py` first.

## 6. Evidence left on the pod (not committed; the sandbox does not survive)

`/scratch/work/mA` (HEAD build), `/scratch/work/mC` (pinned gate), `/scratch/work/post/pp.docx`
(mC after `postpass.py`), `/scratch/work/mC-google.json` (the Drive verdict), and the traces under
`/scratch/work/trace.txt`. The numbers in §1-§4 are copied from those runs.

---

## 7. Row 2, diagnosed and NOT attempted: `regression:06_rect_paid_stamp_red_transparent`

Taken after row 1's budget was spent, and left as a diagnosis because the change it needs is not one
that can be measured and regression-checked in the time this run had left. The numbers are measured.

Raw build + `postpass.py` (`carriers=0 baselines=0 fit=0tw`) + LibreOffice render, scored with
`verify_google.py`: **39/42**, failing `18_displacement`, `35_rotation`, `59_shape_anchor`. The stored
verdict on the corpus build is 37/42 and adds `04_chars_missing` and `13_text_colours`.

`35_rotation` is a one-line defect with a named cause:

    35_rotation: 0 of 1 rotated run(s) kept their angle in the .docx (need 1, |d angle| <= 2.0 deg).
    Lost: -8.0 deg 'PAID'

The `PAID` run is written inside a `wps:wsp` text box whose `wps:spPr/a:xfrm` carries **`a:off` and
`a:ext` and no `rot` attribute at all**; the -8 degrees is expressed instead as a `a:custGeom`
parallelogram. So the outline tilts and the text does not. `anchorShape(...)` in
`DocxWriter.java:8591` does write `rot` from its `rotDeg` argument, so the caller passed `0` — the
non-stamp branch at `:5831` ("the line is placed on its own origin with no rotation"). The repair is
to route this line through `stampBox()`'s one rotated text box, which is the construct the engine
already uses for `01_stamp_rotated_15deg_upright` and which Google renders tilted and in place.

Why it was not done here: it is a placement change on the stamp path, which every stamp document in
the corpus shares, and a change to it must carry a full-corpus `regress.py --check` plus a Google
page-count leg before it can land. Two attempts on this row are already spent
(`-Dp2w.autoEm=1.10` refuted, collapsed line box refuted); this diagnosis is attempt 3's starting
point, not its result.
