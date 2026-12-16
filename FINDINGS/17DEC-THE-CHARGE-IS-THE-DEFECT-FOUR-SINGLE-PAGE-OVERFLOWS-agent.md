# FINDING — why four one-sheet documents render as TWO pages in Google Docs

**Scope.** `330_cad_drawing_sheet`, `eq-matrix-05`, `itr-computation-with-slab-table`,
`script-devanagari-heavy-08`. Control: `300_prescription_rx`, the document the unpaid-cell-growth arm
cleared (`72b76d950`).

**Repository state read.** clone of `kavopdf/app`, `HEAD = 4853865728f4a06f31765c6475b139b8b91a4a57`.
Engine fingerprint of the tree: `cc26032089ec6e51` (`tools/p2w-bench/txt/ENGINE-STAMP.json`) — the
engine the 17 Dec store was measured on.

**Path correction.** There is no `tools/p2w-bench/engine/` in this repository. The engine is
`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` (11,058 lines) plus `PdfToWord.java`
(10,576); the docx writer is `DocxWriter.write(...)`.

**Nothing in the repository was modified.** The engine was built and the documents converted in a
separate copy at `/scratch/work/BLD`; the clone at `/scratch/work/CS` is untouched.

---

## 0. The answer in one paragraph

All four are **one mechanism**, not four causes. The engine decides whether a page fits by comparing
the **height it declared** — the sum of the `w:before` + `w:line` + `w:trHeight` values it wrote into
`word/document.xml` — plus a **model** of what Google lays on top of those declarations, against the
paper. That model is two constants and one scope rule, and on these four documents every one of the
three is wrong or switched off: the per-line excess is one constant (`GOOGLE_LINE_EM = 1.18 em`) for
every face, while Google lays a **per-face** box (1.15–1.56 em, measured in this repository); the
excess Google lays **inside table cells** (`cellGrowTw`) is deliberately kept **out** of the page-fit
test; and a drawing's extent is charged as the carrier paragraph's declared `w:line`, which for these
carriers is `1` twip. So each of the four pages is either judged to fit, or rewritten and landed
inside a measured dead band, or landed *past* the sheet — and in every case **the last band of the
last table, or the last line of flow, falls onto a second sheet.** The repair that cleared
`300_prescription_rx` is a *payment* mechanism (shave a gap on the rewritten page until its slack
reaches the measured boundary `GOOGLE_UNDERCOUNT_TW = 1531`); on these four the payment is short by
267 tw, or blocked by a sign guard, or cannot run because the rewrite it is attached to was abandoned
or never fired.

---

## 1. The four documents, one at a time

Every `BUDGET` / `CELLGAP` / `FOOTERGAP` / `AUTOPAGE` / `AUTOSLACK` / `SCOPEPROBE` line below was
**printed by the engine itself** in this session, on this tree's engine, with
`-Dp2w.debugBudget=1 -Dp2w.debugFlow=1`. `SCOPEPROBE` is a one-line read-only print I added to my own
copy at `/scratch/work/BLD` to show the three scope terms of the shave; it changes no byte of output.
The XML quoted is from the `.docx` that build produced (`word/document.xml`), and the engine's own
`spacingTw()` sum of the built file is identical in a debug and a non-debug build — verified by
comparing the 63 `<w:spacing>`/`<w:trHeight>` declarations in both.

### 1.1 `330_cad_drawing_sheet` — a table band: the last five rows of the title block

**Store census (engine `19282927258e6ed6`):** `chars 61, drawings 11, images 1, words 14`.

**Identified in the built OOXML:** the last five rows of the *second* table — the title block. Body
element 10 is a `<w:tbl>` of 8 rows; its rows 4–8 read, verbatim from `word/document.xml`:

    REVISION  C            SCALE  1:200      DATE  18-03-2024
    DRAWN BY  S. BOSE      CHECKED BY  R. IYER

which is exactly the content
`FINDINGS/16DEC-THE-TWO-SURPLUS-SHEETS-ARE-TABLE-BAND-OVERRUNS-NOT-EMPTY-SHEETS-fixer.md` measured on
Google's page 2 ("the right-hand column of the title block … five label/value pairs, 15.0 pt apart,
blocks at y 23.6 → 93.7").

**The construct that puts it there.** Every one of those rows is a `cantSplit` row with a declared
height (table 2, rows 4–8; the same fragment five times):

```xml
<w:tr><w:trPr><w:trHeight w:val="290" w:hRule="atLeast"/><w:cantSplit/></w:trPr>
  <w:tc><w:tcPr><w:tcW w:w="1800" w:type="dxa"/></w:tcPr>
    <w:p><w:pPr><w:pStyle w:val="TableText"/><w:snapToGrid w:val="0"/>
      <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
                 w:before="101" w:after="0" w:line="130" w:lineRule="exact"/><w:ind w:left="78"/>
    </w:pPr><w:r>…<w:t xml:space="preserve">DATE</w:t></w:r></w:p></w:tc>
  …
```

and, immediately above the table, a **runless spacer paragraph** (body element 7):

```xml
<w:p><w:pPr><w:snapToGrid w:val="0"/>
  <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
             w:before="642" w:after="0" w:line="865" w:lineRule="exact"/>
  <w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>
```

**The engine's own numbers on this page (verified, this build):**

```
BUDGET written=11339 flow=11523 extra=766 pinned=654 cellGrow=1640 budget=11904
FOOTERGAP grow=1640 gave=0 auto=11746 budget=11904
AUTOPAGE exact=11339 google=12105 extra=766 budget=11904 auto=11746
SCOPEPROBE autoRewrote=true all=false extra=766 budget=11904 unpaid=true flag=true written=11746
AUTOSLACK slack=158 want=1373 gave=1373
AUTOPAGE-FINAL spacing=9978
```

Read it in order:

1. The flow test alone is already over: `11339 + 766 = 12105` against `11904` (+201 tw).
2. The rewrite fires and lands the page at **11746 of 11904 — 158 tw of slack**, inside the measured
   dead band (`GOOGLE_UNDERCOUNT_TW = 1531` tw = 76.55 pt).
3. `FOOTERGAP` finds **1640 tw (82.0 pt)** of table growth and gives back **0** — the page ends inside
   its table, so `shaveLastGap` has no subject.
4. The `72b76d950` arm therefore **does** reach this page (`unpaid=true`, the same two conditions
   `300` met), and the shave pays **1373 tw of the 1373 it asks for** — the whole request.
5. It is still refused. The declared sum of the page it emits is **9978 tw = 498.9 pt on a 595.2 pt
   sheet**, and Google still answers with a second sheet.

**Why 1373 is not enough, when 1359 was enough on `300`.** The debt is the table's, not the flow's:
`cellGrow = 1640 tw`. The shave pays 1373 of it out of a top-level gap, leaving **267 tw (13.4 pt)
unpaid**, and the five `cantSplit` rows that overrun declare `5 × 290 = 1450 tw = 72.5 pt` — against a
measured spill of **76.7 pt** (95.0 − 18.3) on Google's page 2. `300`'s debt was 1535 tw and its shave
paid 1359; `330`'s is 1640 and its shave paid 1373. The boundary `1531` is a per-document quantity, not
a constant — the repository already says so
(`FINDINGS/1531-IS-NOT-THE-BOUNDARY-THESE-PAGES-NEED-4000-14DEC-fixer.md`), and `330` is the document
that proves it: after the largest payment the arm can make, it is still short.

**The rewrite cannot touch the band.** The built file carries the auto construct
(`w:line="240" w:lineRule="auto"`) on exactly the **5** top-level paragraphs and on **none** of the 46
cell paragraphs. The rewrite re-lays flow lines only.

### 1.2 `itr-computation-with-slab-table` — a table band, and the shave blocked by a sign

**Store census:** `chars 118, drawings 7, images 0, words 24`.

**Identified in the built OOXML:** the last two rows of the third table (41 table rows in the document:
5 + 7 + 20 + 9). Rows 40 and 41 of `word/document.xml`:

```xml
<w:tr><w:trPr><w:trHeight w:val="343" w:hRule="atLeast"/><w:cantSplit/></w:trPr>
  <w:tc>… <w:t>Computation prepared on 12 August 2026  ·  AY 2027-28</w:t> …
        <w:t>Less: advance tax paid</w:t> … </w:tc>
  <w:tc>… <w:t>Page 1 of 1</w:t> … <w:t>10,000.00</w:t></w:tc></w:tr>

<w:tr><w:trPr><w:trHeight w:val="233" w:hRule="atLeast"/><w:cantSplit/></w:trPr>
  <w:tc><w:p><w:pPr><w:pStyle w:val="TableText"/>…
      <w:spacing … w:before="58" w:after="0" w:line="175" w:lineRule="exact"/>
    </w:pPr><w:r>…<w:t>Balance tax payable / (refundable)</w:t></w:r></w:p></w:tc>
  <w:tc>… <w:t>13,427.20</w:t> …</w:tc></w:tr>
```

— the same content the 16 Dec finding measured on Google's page 2 ("the last two rows of the
computation table plus the running header and footer", ink 18.1 → 53.6).

**Engine's own numbers (verified):**

```
BUDGET written=16773 flow=17288 extra=866 pinned=1657 cellGrow=6619 budget=16836
FOOTERGAP grow=6619 gave=0 auto=17081 budget=16836
AUTOPAGE exact=16773 google=17639 extra=866 budget=16836 auto=17081
SCOPEPROBE autoRewrote=true all=false extra=866 budget=16836 unpaid=true flag=true written=17081
AUTOPAGE-FINAL spacing=16049
```

**This is the sharpest of the four.** The rewrite fires, and it **lands the page 245 tw (12.2 pt) PAST
the sheet** — `17081` against `16836` — and is kept (`writtenTw = autoTw`, `DocxWriter.java:2726`).
Then the shave that would pay the debt is refused by its own entry guard:

```java
int autoSlackTw = pageBudgetTw - writtenTw;              // 16836 - 17081 = -245
int wantTw     = autoSlackBoundaryTw() - autoSlackTw;    // 1531 + 245 = 1776
if (autoSlackTw >= 0 && wantTw > 0) {                    // ← FALSE. No payment at all.
```

`DocxWriter.java:2782–2784`. **The scope is satisfied, the debt is 1776 tw, and not one twip is paid
because the rewrite overshot.** `cellGrow` is **6619 tw = 331 pt** (41 `atLeast` rows at 343–373 tw,
each laying one line box taller in Google). The two rows that fall off declare `343 + 233 = 576` tw =
**28.8 pt**; the measured spill is **35.5 pt** (53.6 − 18.1).

### 1.3 `eq-matrix-05` — 17 page-anchored drawings charged 1 twip each, and the rewrite abandoned

**Store census:** `chars 53, drawings 1, images 17, words 49` — **17 images**.

**Identified in the built OOXML:** body elements 21–37 are exactly **17 paragraphs, each carrying one
`<wp:anchor>` and nothing else** — a `behindDoc`, `wrapNone`, page-positioned text box holding one
equation fragment (`a`, `22`, `a`, `12`, …). Body element 21, verbatim (base64 elided):

```xml
<w:p><w:pPr><w:snapToGrid w:val="0"/>
    <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
               w:before="0" w:after="0" w:line="1" w:lineRule="exact"/>
    <w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr></w:pPr>
  <w:r><w:drawing><wp:anchor distT="0" distB="0" … behindDoc="1" …>
      <wp:positionH relativeFrom="page"><wp:posOffset>3524847</wp:posOffset></wp:positionH>
      <wp:positionV relativeFrom="page"><wp:posOffset>2437228</wp:posOffset></wp:positionV>
      <wp:extent cx="289842" cy="159327"/><wp:wrapNone/>
      <wp:docPr id="1" name="KavoPDF text 1"/>
      … <wps:txbx><w:txbxContent><w:p>…<w:t>a</w:t></w:p></w:txbxContent></wps:txbx> …
```

**The charge.** `w:line="1" w:lineRule="exact"` = **1 twip = 0.05 pt** per carrier, for a drawing whose
extent is `cy = 159327 EMU = 250 tw = 12.5 pt`. Seventeen of them: **4250 tw (212.5 pt) of drawing,
charged 17 tw (0.85 pt)**; the model's per-line excess on a 1 pt run adds 10 tw each, so the whole
block is charged **187 tw = 9.3 pt** where it occupies **212.5 pt**. `spacingTw()` never sees the
extent, and it skips `w:txbxContent` by design, so the equation text inside the boxes is charged
nothing at all.

**Engine's own numbers (verified):**

```
BUDGET written=8447 flow=8425 extra=4560 pinned=3904 cellGrow=3904 budget=16836
CELLGAP grow=3904 paid=0 written=8447 extra=4560 budget=16836
AUTOPAGE exact=8447 google=13007 extra=4560 budget=16836 auto=8324
AUTOPAGE ABANDONED - the rewrite paid nothing
SCOPEPROBE autoRewrote=false all=false extra=4560 budget=16836 unpaid=true flag=true written=8447
```

The judged height is `13007` of `16836` — **3829 tw = 191.4 pt of slack** — so by the model this page
comfortably fits. 212.5 pt of anchored content charged as 9.3 pt against 191.4 pt of slack is already
**21 pt past the paper**, before the per-face error on the Computer Modern faces the equations are set
in (the 17 Dec record puts that error at **151 pt** on this document). The rewrite *did* run and was
then thrown away by the abandon test at `DocxWriter.java:2715`
(`pinnedOnlyRewrite && autoTw <= writtenTw && gaveTw <= 0`): `8324 <= 8447`, a 123-twip gain, read as
"paid nothing" — although the two numbers are differently biased sums. With `autoRewrote=false` the
shave cannot run at all.

### 1.4 `script-devanagari-heavy-08` — one line of flow on a face the constant does not know

**Store census:** `chars 61, drawings 1, images 0, words 13`.

**Identified in the built OOXML:** the **last flow paragraph**, body element 13 of 13. Its text is
exactly **13 words** — `अभ्यास: उपर्युक्त शब्दों को तीन बार लिखिए और प्रत्येक का एक वाक्य बनाइए।` —
matching the census word count exactly:

```xml
<w:p><w:pPr><w:snapToGrid w:val="0"/>
    <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
               w:before="358" w:after="0" w:line="13" w:lineRule="exact"/>
    <w:ind w:left="1136" w:right="0" w:firstLine="0"/></w:pPr>
  <w:r><w:rPr><w:rFonts w:ascii="NotoSerifDevanagari" w:hAnsi="NotoSerifDevanagari"
      w:cs="NotoSerifDevanagari"/><w:color w:val="444444"/>
      <w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr>
    <w:t xml:space="preserve">अभ्यास</w:t></w:r> …
```

**Engine's own numbers (verified):**

```
BUDGET written=12791 flow=12896 extra=2717 pinned=0 cellGrow=1729 budget=16836
SCOPEPROBE autoRewrote=false all=false extra=2717 budget=16836 unpaid=false flag=false written=12791
AUTOPAGE-FINAL spacing=11461
```

There is **no `AUTOPAGE` line at all**: judged height `12791 + 2717 = 15508` of `16836`, i.e. **1328 tw
= 66.4 pt of slack**, so the page-fit test never fires. And `flag=false` — the `unpaidCellGrowth` flag
is only ever set *inside the rewrite block* (`DocxWriter.java:2680`), so on a page the model judges to
fit it is **false by construction** and the shave cannot reach this document even in principle.

**The arithmetic that closes the sheet.** Every paragraph declares `w:line="13" w:lineRule="exact"` —
0.65 pt — and Google ignores `exact` and lays the face's own box. The engine models that box as
`1.18 × size` (`GOOGLE_LINE_EM`). This document's runs are `NotoSerifDevanagari` at `w:sz="22"` =
**11 pt**, and the repository has **measured** that face — `ATTEMPTS.json`, 16 Dec 20:07:
"NotoSerifDevanagari 1.555 … confirmed on script-devanagari-heavy-08 (47.16 pt advance on 601 tw =
1.556 em)". The constant is therefore short by

    (1.555 − 1.18) × 11 pt = 4.125 pt per line

and the document lays **17–18 lines** (10 flow paragraphs + 1 runless spacer + 7 cell lines):
**70–74 pt** of real excess against **66.4 pt** of modelled slack. The same record measured the
consequence directly: with a per-face charge the page "lands at 16411 of 16836 (21 pt of slack) and
still spills, and a measured 400 tw (20 pt) shave of `w:before` takes it to 1 page with last ink at
834.5 of 842".

---

## 2. One mechanism, or four?

**One.** The four split only in **where the under-charge is emitted** and in **which of the three
scope guards stops the payment**:

| document | under-charge site | what the page test charges | what Google lays | why the payment fails |
|---|---|---|---|---|
| `330_cad_drawing_sheet` | inside table cells (`w:trHeight atLeast` 290 tw rows) | row height only; `cellGrowTw` outside the test | row height + one line box per cell line | shave fires, pays 1373 of a **1640** debt — **267 tw short** |
| `itr-computation-with-slab-table` | inside table cells (41 `atLeast` rows) | ditto | ditto | rewrite lands **245 tw over** the sheet; `autoSlackTw >= 0` refuses the shave |
| `eq-matrix-05` | drawing carriers declared `w:line="1" exact` | 1 twip per carrier | the drawing's extent (250 tw each) | rewrite **abandoned** at the abandon test; `autoRewrote=false` |
| `script-devanagari-heavy-08` | a flow line on a non-Latin face | `1.18 em` per line | the face's measured `1.555 em` | page judged to fit — **no rewrite**, so `unpaidCellGrowth` is `false` by construction |

Three of the four sit in the state the engine's own comment names at `DocxWriter.java:2730` — "THE
REWRITE LANDS THE PAGE UNDER THE SHEET, AND GOOGLE STILL SPILLS IT" — because
`GOOGLE_UNDERCOUNT_TW = 1531` tw (**76.55 pt**) is the measured dead band inside which a page is still
refused. `330` lands **158 tw (7.9 pt)** inside that band; `itr` lands 245 tw *past* the sheet;
`eq-matrix` and `script-devanagari` never enter the test.

`1531` is not abstract here: **`330`'s measured spill is 76.7 pt and the constant is 76.55 pt.** The
band and the document agree to a fifth of a point — and yet the payment the band asks for is still 267
tw short on that document. That is the honest state of the constant.

---

## 3. The code location, and the general rule

### 3.1 Where the page is judged

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`:

| line | code | role |
|---|---|---|
| `2414` | `int writtenTw = spacingTw(pg);` | the page's height **as declared** |
| `2438` | `int googleExtraTwSeen = ctx.googleExtraTw;` | the **model** of Google's extra |
| `2517–2519` | `if (!autoFlowLines() && !ctx.autoPage && googleExtraTwSeen > 0 && writtenTw + googleExtraTwSeen + cellUnpaidTw > pageBudgetTw)` | the page-fit test |
| `2715` | `if (pinnedOnlyRewrite && autoTw <= writtenTw && gaveTw <= 0)` | the abandon test |
| `2726` | `writtenTw = autoTw;` | a rewrite that lands **over** the sheet is kept |
| `2780` | `if (autoRewrote && (autoSlackAll() \|\| googleExtraTwSeen > pageBudgetTw \|\| unpaidCellGrowth) …` | the shave's scope — where `72b76d950` landed |
| `2784` | `if (autoSlackTw >= 0 && wantTw > 0) {` | the sign guard that blocks `itr` |
| `2680` | `autoUnpaidCellGrowth = cellGrowTw >= FOOTER_SHAVE_MIN_TW && gaveTw == 0;` | set **only inside the rewrite block** — `false` on every page the model judges to fit |

### 3.2 Where the model is wrong — the primary change site

| line | code | defect |
|---|---|---|
| **`6318`** | `private static int googleLineExcessTw(float size)` → `max(0, round((size*GOOGLE_LINE_EM − hairlinePt(size)) * 20))` | **one constant for every face.** Called with the run's **size only**; the face is not an argument. |
| **`192`** | `private static final float GOOGLE_LINE_EM = 1.18f;` | the constant, calibrated on one 13 pt Latin run (`41_coloured_headings_white_bg`). The repository's own per-face probe measures 1.150 (Times) to 1.561 (NotoSerifTamil). |
| `6010` (`flowRow`, from `5775`) | `if (!ctx.autoPage) ctx.googleExtraTw += googleLineExcessTw(size);` | one of the two call sites feeding `ctx.googleExtraTw` |
| `6974` (`flowFromBox`, from `6672`) | `if (!ctx.autoPage) ctx.googleExtraTw += googleLineExcessTw(b.size);` | the other |
| `694` | `spacingTw(...)` — `if (depth == 0) sum += digits(...)` for `w:before`/`w:line` | charges a `w:line="1" exact` carrier as 1 twip; never sees a drawing's extent; skips `w:txbxContent` |
| `1917–1935` | the `cellGrowTw` field comment: *"A charge that entered the page-break test would rewrite pages that fit today"* | the cell-line excess is **deliberately outside** the page test; `2513` (`cellUnpaidTw`) is the only route in, and only through `cellGrowPinnedTw` |
| `2784` | `autoSlackTw >= 0` | a page the rewrite landed over the sheet gets **no** payment — the guard is a sign test, not a debt test |

### 3.3 The general rule (no document is named, and none may be)

> **A page fits when the height Google will lay clears the paper — and the height Google will lay is a
> property of the constructs emitted, not of one constant.**
>
> 1. **Per face, not per size.** Every line's Google box is `lineHeight(face, size)` from the measured
>    per-face table, for the face of the run that dominates the line — `NotoSerifDevanagari 1.555`,
>    `NotoSerifTamil 1.561`, `NotoSans 1.362`, `DejaVuSans 1.215`, `Liberation 1.200`, `Times 1.150` —
>    with `1.18` only as the fallback for an unmeasured face. `googleLineExcessTw` must take the face
>    as a second argument, from its two call sites at `6010` and `6974`.
> 2. **Cell lines are lines.** The excess Google lays inside a cell (its box minus the declared
>    `w:line`) belongs in the same page test as the flow lines, net of the row's own `w:trHeight`
>    slack — which the code already computes as `cellGrowPinnedTw` and already charges at `2462`/`2513`.
>    The exclusion at `1917–1935` is what leaves `330` and `itr` unfixed.
> 3. **A drawing's extent is content at the place its anchor flows.** A carrier paragraph must not be
>    the only thing charged for the `wp:anchor` it carries; 17 boxes of 250 tw charged as 187 tw is a
>    212.5 pt error on one page.
> 4. **A debt is a signed quantity.** A page the rewrite landed *over* the sheet owes more, not
>    nothing: `autoSlackTw >= 0` at `2784` must become a debt test on `wantTw` alone. `itr` pays
>    nothing today for exactly this reason.
> 5. **The flag must be computed where it is needed, not where the rewrite happens.**
>    `autoUnpaidCellGrowth` is set inside the rewrite block (`2680`), so it is `false` on every page the
>    model judges to fit — which is the population `eq-matrix` and `script-devanagari` are in. The
>    condition (`cellGrowTw >= FOOTER_SHAVE_MIN_TW && gaveTw == 0`) is computable before the rewrite
>    and must be.
> 6. **And the correction must be paid out of the declaration that created it.** Every twip charged
>    into `ctx.googleExtraTw` is spent out of the `w:before` pool the shave rewriters draw on, so a
>    charge added without a matching payment re-lays the page and moves its ink. This is measured, not
>    argued: the per-face arm built on 17 Dec cleared `script-devanagari-heavy-08` in Google (2 → 1)
>    and cost the same document `share5 1.69 → 93.31` on the LibreOffice leg. The rule is therefore
>    "**re-price the page, do not add to it**": the per-face box *replaces* the `1.18` box, and the
>    difference comes out of the same `w:before` values the wrong box inflated.

### 3.4 What `72b76d950` did, and exactly where it stops on these four

The commit added **one term to a scope** — no new constant, no new construct:

```java
autoUnpaidCellGrowth = cellGrowTw >= FOOTER_SHAVE_MIN_TW && gaveTw == 0;   // :2680
…
if (autoRewrote && (autoSlackAll() || googleExtraTwSeen > pageBudgetTw || unpaidCellGrowth) …
```

Verified against the control in this session, same engine, same flags:

```
300_prescription_rx  FOOTERGAP grow=1535 gave=0 auto=16664   AUTOSLACK slack=172 want=1359 gave=1359   → 1 page
330_cad_drawing_sheet FOOTERGAP grow=1640 gave=0 auto=11746  AUTOSLACK slack=158 want=1373 gave=1373   → still 2 pages
```

The two documents are the same shape and the arm fires on both, paying the whole request on both. `300`
is cleared and `330` is not, and the only difference the numbers show is that **`330`'s debt is larger
than the gap can pay** (1640 owed, 1373 paid, 267 left) while `300`'s is not (1535 owed, 1359 paid,
176 left). A payment mechanism that is capped by the largest gap on the page cannot close a debt
larger than that gap — which is why the general repair is §3.3(1)–(3): **shrink the debt instead of
paying it.**

---

## 4. Verified by running vs. read only

### 4.1 Verified by running a command in this session

* `git clone --depth 1` then `git fetch --unshallow`; `HEAD = 4853865`; engine stamp `cc26032089ec6e51`.
* `bash tools/p2w-bench/build-engine.sh` — fetched a JDK from Adoptium and PDFBox-Android from Maven,
  compiled stubs + engine + `ConvertAll` ("engine built - ConvertAll ready (7s)").
* `bash tools/p2w-bench/corpus-fetch.sh` — "corpus: 244 PDFs, 244 scored in RANKING.csv, 0 missing".
* `java ConvertOne <pdf> <dir>` on the four documents **plus `300_prescription_rx`**; each source
  reports `pages=1`.
* Every `BUDGET`, `CELLGAP`, `FOOTERGAP`, `AUTOPAGE`, `AUTOPAGE ABANDONED`, `AUTOSLACK` and
  `AUTOPAGE-FINAL` line quoted — printed by the engine with `-Dp2w.debugBudget=1 -Dp2w.debugFlow=1`.
* The `SCOPEPROBE` line — a read-only print of the shave's three scope terms plus the `unpaidCellGrowth`
  flag, added to **my own copy** at `/scratch/work/BLD` (not the repository) and rebuilt there. It
  prints only; it changes no byte of output. With it I established `autoRewrote=false` on `eq-matrix`
  and `script-devanagari`, and `flag=false` on `script-devanagari` — the two facts §2 and §3.3(5) rest
  on.
* The probe that isolates the sign guard: `-Dp2w.autoSlackAll=1` on `itr` still pays nothing, while on
  `330` it pays 1373 — so the blocker on `itr` is the guard, not the scope.
* The element-by-element census of each built `word/document.xml`: body-element order, per-paragraph
  `w:before`/`w:after`/`w:line`/`w:lineRule`, per-row `w:trHeight`/`hRule`/`cantSplit`, inline vs
  anchored drawing counts and `wp:extent` heights, top-level gaps at `<w:tbl>` depth 0.
* Every XML fragment quoted is copied from the built file, not from memory.
* The arithmetic (`(1.555 − 1.18) × 11`, `17 × 250 tw`, `5 × 290 tw`, `1640 − 1373`) — computed in
  code, not in the head.
* Debug and non-debug builds of `330` differ in their `docPr` ids but carry **identical**
  `<w:spacing>`/`<w:trHeight>` declarations (63 of them, compared as lists) — so the XML evidence and
  the debug numbers describe the same layout.
* `git show 72b76d950` — the full commit message and the 36-line `DocxWriter.java` diff.

### 4.2 Read only, not re-measured here

* **What is actually on Google's page 2.** I did not upload anything to Drive: that writes to the
  user's Drive and this task is read-only. The page-2 *contents* are quoted from
  `FINDINGS/16DEC-THE-TWO-SURPLUS-SHEETS-ARE-TABLE-BAND-OVERRUNS-NOT-EMPTY-SHEETS-fixer.md` (330, itr),
  `FINDINGS/SURPLUS-SHEET-CENSUS-OF-THE-15-15DEC-agent.md` and
  `FINDINGS/401-SURPLUS-SHEET-IS-EMPTY-AND-NOT-THE-TAIL-PARAGRAPH-13DEC-fixer.md` (eq-matrix,
  script-devanagari), plus the `extra_pages` block of `PAGE-COUNT-REFUSALS.json`. **My identification of
  the page-2 elements is my inference from the built OOXML, corroborated by those censuses** — it is
  not a fresh Google measurement. The corroboration is strong (the devanagari tail is 13 words against
  a census of 13; `eq-matrix`'s surplus is 17 images against exactly 17 anchors; `330`'s five rows sum
  to 72.5 pt against a measured 76.7 pt) but it is corroboration, not measurement.
* **That the four still render at 2 pages on this engine.** I did not render them in Google; the
  refusal list is read from `PAGE-COUNT-REFUSALS.json` and the 17 Dec `ATTEMPTS.json` records. What I
  verified is that the engine's own numbers on this engine still put each page at or over the sheet.
* **The per-face line boxes** (1.150–1.561) — quoted from `ATTEMPTS.json` (16 Dec 20:07) and
  `FINDINGS/THE-GOOGLE-LINE-BOX-IS-PER-FACE-AND-EVERY-ARM-IS-CALIBRATED-TO-ONE-CONSTANT-17DEC-relay.md`.
  I did not re-run the probe.
* **`eq-matrix`'s "151 pt model error on the CM faces"** — quoted from that same attempt record. I could
  not re-derive it: the equation text sits inside `w:txbxContent`, which `spacingTw()` skips, so the
  engine's model charges nothing for it at all.
* **`GOOGLE_UNDERCOUNT_TW = 1531`** — a constant measured on 10 Dec (`76_devanagari_table`); I read its
  derivation, I did not re-measure it.
* `gverify.py --report` was **not** run: it needs the store and a full 244-document corpus build, and
  the store's verdicts here are already on this engine.

### 4.3 One discrepancy worth recording

`PAGE-COUNT-REFUSALS.json` stamps every row `"engine": "19282927258e6ed6"`, while its own `_census`
key says the refusal count was read on `b7c0aa5cdc44e916` and the tree is `cc26032089ec6e51`. The
`extra_pages` census (chars/drawings/images/words) in that file therefore describes an **older build**
than the tree. The engine numbers in §1 are from the tree's engine; the page-2 census is not. They
agree on every document in this finding, but they are not the same measurement.

---

## 5. What a next run should not re-derive

* Do not look for an "empty surplus sheet" on any of these four. `330` and `itr` carry real table rows
  (measured 16 Dec; confirmed here in the built XML), `eq-matrix` carries 17 anchored equation boxes,
  `script-devanagari` carries one real line of text. Nothing can be deleted to recover a page.
* Do not rebuild the row-height (`hRule`) family, the `w:lineRule` family, the advance-box arm, or the
  autoslack **widening** (`autoSlackTw=4000`): all are closed by measurement in `FIXER-BRIEF.md` and
  `ATTEMPTS.json`. The four documents in this finding are the reason the widening looked attractive and
  the reason it failed: it pays more of a debt the wrong model created.
* The arm with a **measured per-face table** behind it and a **reverted patch on disk**
  (`PATCHES/17DEC-per-face-google-line-box-REVERTED.patch`) is §3.3(1). It cleared Google and destroyed
  LibreOffice ink, which is exactly why §3.3(6) must be paired with it before it can land.

---

## Open questions

1. **What Google actually does with `wp:anchor` + `wrapNone` + `relativeFrom="page"`.** The rest of
   `eq-matrix`'s diagnosis depends on it: either Google re-bases the 17 boxes onto whichever sheet their
   anchor paragraph lands on (flow spilled first), or Google lays them as in-flow blocks of their own
   extent (212.5 pt, which alone exceeds the 191.4 pt of modelled slack). Both readings put them on
   sheet 2; only the second is *caused* by the construct. One Drive render of the built
   `eq-matrix-05.docx`, reading page 2's block list with PyMuPDF, settles it. Not doable read-only.
2. **Whether `330` would clear if the shave could take a second gap.** Its debt is 1640 tw and the
   largest single gap pays 1373. Whether `shaveGapThatCanPay` may walk on to a second gap (paying
   partially) without costing the LibreOffice leg is unmeasured — it needs `measure1.py` on `330`
   before and after.
3. **Whether a rewrite that lands over the sheet should be kept at all** (`itr`: `auto=17081` against
   `16836`, kept at `2726`). No record in the repository explains why an over-sheet rewrite is accepted;
   the sign guard at `2784` then makes it unpayable, so the two rules compound.
