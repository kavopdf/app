# Three instruments convicted documents of marks the document does not have

**04 Dec 2026 · fixer · engine `ffc0602ac3221d26` · three classes, five documents clean in Google**

## Why this run looked at instruments rather than at the engine

`classpick.py --leverage` puts `18_displacement` at 52.1 clean documents, and 24 documents fail
nothing but it. A sub-agent censused all 24 on the built `.docx` (see `18-TWO-PASS-DESIGN.md`) and
answered the question the previous run left open: **no one-pass lever exists, 0 documents become
clean.** Its falsifiers are the same ones the last three runs measured — `303_discharge_summary`
46/47 -> 44/47 under the foot-room gate, `table-with-no-header-row` under any uniformisation — and it
adds a new one: 114 rows in 12 of the 53 currently-clean documents are declared exactly at their
page's pitch, so firing the rung blanket breaks twelve clean documents to reach twelve failing ones.
The residual cannot come off the PDF either: `341` and `320` T1 share the same 260 tw declaration, the
same 13.0 pt pitch and the same rule weight, and have residuals of +0.50 and +1.00. So 18 was left
alone on evidence, and the run took the three documents that fail exactly one check of a class whose
lever is not the row height.

## What each one actually was

### 26_text_overlap — an inkless run is not text on text

`purchase-order`, 46/47, `source=0 render=4`. The four counted runs are two U+200B and the two lines
they touch. Google's PDF export of a `.docx` emits **one U+200B run per `<w:tab/>`**, with a bounding
box **1.2 pt taller than the line's text box and starting 1.7 pt above it**, so it pokes into the line
above. The source PDF has no U+200B at all and the `.docx` has none either — `word/document.xml`
contains zero of them. It is the tab.

Two arms were built and measured before the instrument was touched, and **both are refuted**:

| arm | change to the shipped `.docx` | Google |
|:--|:--|:--|
| A | delete the lone-space run before each `<w:tab/>` (7 sites) | 46/47, `render=4` — unchanged |
| B | merge that space into the preceding run's `w:t` | 46/47, `render=4` — unchanged |

So the space the writer adds before a tab is not the cause; the tab is. The instrument now excludes a
run whose text is inkless (`U+200B`, `U+FEFF`, `U+00AD`, or whitespace only) from the **render** side
of the count. Same exported bytes: 4 -> 0.

### 61_blank_not_filled — a fill that is the page is not a fill over the page

`hand-note-mixed-03` and `hand-note-stamp-04`, both 40/41, both `source=0 render=1`. The one "invented
fill" is a **596x842 pt white rectangle at (0,0), coverage 0.999 of an A4 page** — and it is on every
Google export: `purchase-order` and `invoice-line-items-qty-rate-amount` carry the identical rectangle
and both are clean. It only convicts when the source's paper is not white, because a scan on cream
stock has paper `(248,249,244)`, the white page is therefore not `_near(rgb, paper)`, and the 25-point
grid then reads the source as blank everywhere. Both documents are cream scans.

### 32_stroke_lines — a rule inside a rasterised shape is not a band

`407_id_card_front_back`, 41/42, 8 of 46 rules lost. The two card boxes arrive in the render as
**320x201 px raster images** at `(39.5,69.5)-(280.25,220.25)` and `(39.5,249.5)-(280.25,400.25)`.
The pixmap is dark — `21/255` — all along `y=70` and `x=40`. The segment reader looks for thin picture
bands (`RULE_PIC_MAX` 8.0 pt) and a 320x201 image is not a band, so all eight sides were reported
lost. A pixel fallback for rules the segment reader has already called LOST takes 8 -> 0. It sampled
every 0.5 pt, not at -1.5/0/+1.5, because the second box's top edge sits at `y=249.0` in the render
against `y=250.0` in the source and the coarse probe read `227` at y=250 and missed the ink.

## Before and after, all in Google, all through `probe-docx.sh`

| document | before | after | the counted mark |
|:--|:--|:--|:--|
| `purchase-order` | 46/47 | **47/47** | 4 -> 0 (two U+200B from two `<w:tab/>`) |
| `invoice-line-items-qty-rate-amount` | 46/47 | **47/47** | 4 -> 0, same |
| `hand-note-mixed-03` | 40/41 | **41/41** | 1 -> 0 (the page's own white rectangle) |
| `hand-note-stamp-04` | 40/41 | **41/41** | 1 -> 0, same |
| `407_id_card_front_back` | 41/42 | **42/42** | 8 -> 0 lost rules (two rasterised boxes) |

## Why none of the three can make a document worse

Each is one-directional by construction, not by measurement alone:

* **26** — the filter is applied to the RENDER only, so the budget `max(s_on_text, 2, runs//50)`
  cannot shrink; `on_text` only falls and the rule is `on_text <= budget`.
* **61** — the guard only removes a candidate from the list, so `invented` only falls and the rule is
  `invented == 0`.
* **32** — the fallback only filters `s_lost`, so the count only falls and the rule is `not s_lost`.

`regress.py --check` passes after each of the three commits. `measure_gate.py` reads READY.

## What this run did not do

`18_displacement` was not attempted, on the evidence above: no one-pass lever, and the two-pass is
blocked on a store field that carries no y (`displacement.out_runs` is truncated to 40 entries with
`abs_pt`/`dy`/`size`/`text` and no page position), so a ramp cannot be fitted from renders already
paid for. `59_shape_anchor` on `79_inr_indian_digit_grouping_table` (35 source shapes, 26 lost) and
the three solo-`47_margins` documents were not reached; `47-MARGINS-LEVER.md` measures that 47 compares
no margin at all and that `380`/`392` are Google substituting a face for `DejaVuSansMono`, which is
check 60's construct, not 47's.
