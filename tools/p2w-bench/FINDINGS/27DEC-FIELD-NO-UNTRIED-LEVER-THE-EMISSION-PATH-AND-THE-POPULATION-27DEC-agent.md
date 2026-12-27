# `defect-group-big:field` — is there an untried, defensible engine arm for `51_field_values`?

Read-only audit, 27 Dec 2026. No engine built, no Drive upload, nothing under the repo edited.
Sources: `kavopdf/app` HEAD `d74dfe4` (27 Dec 13:15 UTC); `regress.engine_fingerprint("docx")` on
that tree = **`dc5072e4a11656a6`**, the engine the 27 Dec store is stamped with. The three `.docx`
in `tools/engine-verify/--help/` are the measured bytes: their `word/document.xml` sha256 equals the
`docxml` in `benchmarks/gverify/*.json` for 601 (`3d345e0f6096…`) and checkbox-acroform-08
(`b73ace932288…`). Corpus fetched with `tools/p2w-bench/corpus-fetch.sh` (release `corpus-v1`) into
`/scratch/work/p2w/corpus` — 244 PDFs, matching `benchmarks/corpus-manifest.txt` (244 lines).

**Answer in one line: no.** The value is never dropped and never positioned by its rectangle; the
only absolute-y constructs OOXML has are `w:framePr`, `w:tblpPr`, `wp:anchor` and `w:position`, and
each is either measured-refused for Google or already the engine's own rejected escape hatch. The
one construct Google *does* keep at an absolute offset (`w:tblpPr`) is blocked by a measured
one-per-page limit against a population where every valued widget sits on page 1.

---

## The emission path (the hook points)

`app/src/main/java/com/kavopdf/app/engine/PdfToWord.java`

| what | where |
|---|---|
| `/V` read for a widget — walks `/Parent`, `Btn` returns null, `COSString`/`COSArray` → text | `widgetValue()` **:3247-3289** (FT/V at :3251-3254) |
| every answer a page holds, for the hoist | `formValuesOf()` **:3231-3246** |
| **the widget's `/AP /N` is drawn into a scratch page and its glyphs read** | `readAnnotationAppearances()` **:2414-2724**; widget branch starts :2470 (`fieldValue = widgetValue(ann)`) |
| **glyph mapped into the widget's `/Rect`** — the only place the rect's y is ever used | **:2547-2560** (`g.x = rllx + xUp*sx; g.y = pageHeight - (rlly + yUp*sy)`) |
| a text field's answer is snapped onto the nearest existing baseline inside its box (so it joins the label's line) | **:2594-2606** (`boolean textField = widgetValue(ann) != null`, `inBox = d <= rh*0.5f`) |
| appearance ≠ `/V` → drop the appearance's glyphs and let the `/V` path write it | **:2665-2671** |
| appearance drew the value → `drawn.add(fieldValue)` so `/V` is not hoisted beside it | **:2675-2683** |
| the field's `/MK` frame is dropped, the words kept | **:2686-2725** (`textFieldDrawn`, :2698) |
| `/V` hoist for a value no appearance drew: **`p.top = 0`** (top of body) | **:1055-1068** |
| line grouping / `Para.top` | `buildPara()` **:4967** (`p.top = top == MAX ? 0 : top`) |

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`

| what | where |
|---|---|
| the paragraph's y is **recomputed from the flow**, not from `Para.top` | `beforeTw` from the gap since the previous baseline minus the line box: **:6208-6250** (tab-row path), **:7175-7290** (single-line path); `resync()` :6870 |
| `w:spacing` writer — `w:before = beforeTw`, `w:line = hairline`, `w:lineRule="exact"` | `spacing()` **:347-370** (the `pitchinline` variant :361-365) |
| the hairline is `1.38 × size` (Google's `0.069 em` floor) | **:257-288** (`HAIRLINE_EM` :288) |
| Google's own line box, the constant that predicts the overrun | **:251-254** (`GOOGLE_LINE_EM = 1.18f`) |
| the engine's **only absolute-y text path**: a gap wider than `gapCapTw` becomes an anchored text box | `anchorBox()` **:5433-5470** → `anchor()` → `wps:txbx`; call sites :6219, :6245, :7270; cap :677 |
| floating table (reverted 21 Dec, not in tree) | no `w:tblpPr` in the tree today; `DocxWriter.anchorTable()` was removed |

`tools/p2w-bench/verify_google.py` — `51_field_values` **:1879-2123**:
`declared = field_value(src, w.xref)` :2065; `drawn = s_dark >= FIELD_MIN_DARK` :2068;
`if drawn:` **:2076-2081** (ink keep ≥ 30 % of the source's dark px **inside the source ink bbox**,
and every source word a substring of a render word **inside the rect**);
`else:` **:2082-2096** (declared-not-drawn: the `.docx` fallback `want in f_docx` lives here, :2091-2092,
**and only here**).

---

## (1) 601 `category` — why `General` is in the docx and lands 96.7 pt low

`General` is not placed at its rectangle by anything. The rect is used once, to put the appearance's
glyphs on the page in page coordinates (`PdfToWord.java:2547-2560`); the baseline snap (:2594-2606)
then pulls the 15 pt `General` onto the 8 pt `Category` line, so the glyph joins that line and
`buildPara` gives the line a `Para.top` that only **orders** it. `DocxWriter` throws the coordinate
away and re-derives y from the flow: the paragraph is written as

    <w:spacing w:before="507" w:line="13" w:lineRule="exact"/>   (paragraph 9 of 19)

with the label `Category` and the value `General` (`w:sz w:val="30"`) in the **same** paragraph
(`tools/engine-verify/--help/601_fillable_admission_form.docx`, `word/document.xml`).
**The construct that decides its y is that `w:spacing` plus the running sum of the eight paragraphs
above it** — `w:before` is charged 1:1 by both renderers, `w:line="13"` is charged 0.65 pt by
LibreOffice (`lineRule="exact"` honoured) and a full line box by Google, which does not implement
`exact` (`DocxWriter.java:247-263`).

Arithmetic on the docx, with `pgMar top = 1230` tw and the engine's own `GOOGLE_LINE_EM = 1.18`
(`DocxWriter.java:254`):

| | LibreOffice | Google |
|---|---:|---:|
| paragraph 9 top | 259.5 pt | **341.0 pt** |
| `General` glyph top | ≈242.6 pt (the 15 pt ascent overflows above a 0.65 pt exact line) | **341.2 pt** |
| source (`pymupdf` span) | 244.9 pt, rect 249.0–264.0 | — |

The model reproduces the measured 341.6 pt to 0.4 pt. So of the 96.7 pt (341.6 − 244.9):
**81.5 pt is accumulated line-box overrun of the eight paragraphs above** (a paragraph declared as a
0.55 pt hairline is charged ≈9.4 pt by Google) and **≈15 pt is the 15 pt glyph's ascent**, which
LibreOffice lets overflow above the hairline and Google's own box does not.
(Your "77 pt" is 341.6 − 264.0, the rect's *bottom*; against the rect top 249.0 it is 92.6 pt.)

The other 601 answer, `enclosed_1` (`ink=False text=True`), is **not** a position defect: the tick is
ZapfDingbats `0x33` written as a run `w:rFonts w:ascii="ZapfDingbats"` with the text `3` (paragraph
12). Google substitutes the face, so the digit `3` draws where a tick was — the word is found
(`text=True`), the ink inside the source tick's bbox is not (30 % keep). Measured:
`tools/p2w-bench/FINDINGS/53_embedded_faces-VERDICT-01DEC-agent.md:138-145` (`601 … zapfdingbats 0.000` present);
`tools/p2w-bench/FINDINGS/601-tick-is-a-widget-appearance-2342.md`.

## (2) checkbox-acroform-08 `member_name` / `membership_no` — dropped nowhere

**The premise needs correcting: both values are in the docx text.** `docx_flat()` on the measured
`word/document.xml` returns `'Sundar V. Raghavan'` and `'LM-2017-33842'` verbatim, each as a `<w:t>`
in its label's paragraph (`Full name: <tab> Sundar V. Raghavan`, `w:before="587" w:line="13"
w:lineRule="exact"`). They arrive by the appearance path (`PdfToWord.java:2470-2683`) and the
baseline snap (:2594-2606), exactly as 601's does. There is no `/V` hoist paragraph here: the
appearance draws the value, so `drawn.add(fieldValue)` (:2681) suppresses it.

Why the check then says `text=False` for both: they are **drawn in the source** — the widget `/AP /N`
paints them, 1114 and 847 dark px inside the rects (measured with PyMuPDF, same 2 pt inset / 150 dpi
as `field_ink`). So `drawn=True` (`verify_google.py:2068`) and the text test is the render branch
:2080-2081. The `.docx` fallback at :2091-2092 is inside the `else` and is **never asked for these
two answers**. `text=False` therefore means "not inside the source rectangle in the render", not
"not in the docx". (The same holds for 601: the check's `declared` is `""` for all 11 of its widgets,
because `/V` sits on `/Parent` there — 5 of 11 — and `field_value(src, w.xref)` at :2065 reads only
the widget's own `/V`; the engine's `widgetValue()` :3247-3250 does follow `/Parent`.)

Displacement of the value's paragraph on this engine, same arithmetic as (1): paragraph 4 top
178.1 pt in Google against 127.0 pt declared — **+51 pt**, i.e. two field rows down (the two rows are
30 pt apart). `benchmarks/gverify/checkbox-acroform-08.json` carries `med_dy 98.7` over the whole
page. (The 26 Dec note's "one box lower" was measured on `108b18688a15b3fc`, not this engine.)

## (3) Candidate narrow arms

| candidate | measured already? | verdict |
|---|---|---|
| **A.** own paragraph for the value, `w:before` computed from the source rect (a "rect pin") | **No** as a field arm. Nearest: `tools/p2w-bench/FINDINGS/16DEC-PITCH-AS-THE-BOX-IS-REFUTED-ON-GOOGLE-IN-BOTH-WRITABLE-FORMS-relay.md` (pitch in `w:line`, both `exact` and `auto`, on the two Account forms: 9 → 21 and 9 → 14 pages) and `FINDINGS/16DEC-PITCHFROMSOURCE-BEHIND-A-PROPERTY-NOT-LANDED-agent.patch`. The class arms it would ride on are refused in `tools/p2w-bench/FINDINGS/27DEC-fielB-01-…`: autoflow, first-line ink ascent, `autoEm=1.20`, `autoEmFace`, 1.18-em line box, pitch-scoped autoflow | **Not defensible.** `w:before` is charged 1:1 by *both* renderers (`google_safe.py` "w:before-any": "Google honours it 1:1 except at a page top"), so the only number that pins the value in Google is ~81 pt smaller than the one that pins it in LibreOffice. It would trade one Google answer for two LibreOffice ones: 601 and checkbox both **pass** `51_field_values` in `benchmarks/gverify-lo/` today (601 42/42, checkbox 41/42). Also the value is not its own paragraph on either document — splitting it rewrites the line set on documents already failing `17_matched_runs` and `18_displacement` |
| **B.** `w:position` on the value's run | **Refused by the gate and measured.** `tools/p2w-bench/google_safe.py:81-83` — "Google ignores w:position; a raised or lowered run renders on the baseline"; measured `FINDINGS/08DEC-EQ-INLINE-01-IS-THE-SUPERSCRIPT-FOLD-…-fixer.md:49-63`; restated `tools/p2w-bench/FINDINGS/21DEC-THE-LINE-BOX-FLOOR-IS-1-15X-THE-FONT-SIZE-…-21DEC-fixer.md:201`. Not measured on a field value, but the construct's Google behaviour is measured, and the ratchet refuses a document that gains it | **No** |
| **C.** anchored text box at the field rect | **Refused, twice, in Google.** `FINDINGS/ANCHORED-TEXT-BOX-TEXT-IS-INVISIBLE-TO-GOOGLE-04DEC-fixer.md` (45 of 45 documents carrying `<wps:txbx>` fail `04_chars_missing`; four variants — merged carriers, `behindDoc=0`, `wp:inline`, VML `mc:Fallback` — all lose the text); `FINDINGS/21DEC-GOOGLE-DROPS-THE-THREE-FLOATING-TEXT-BOXES-AND-THE-SAME-TEXT-AS-A-PARAGRAPH-SURVIVES-21DEC-fixer.md` (four controlled renders); `tools/p2w-bench/FINDINGS/04_chars_missing-25_invisible_text-TXBX-IS-RASTERISED-1750-agent.md`. Note this is already the engine's own absolute-y escape hatch (`DocxWriter.anchorBox` :5433, fired when a gap exceeds `gapCapTw` :677) | **No** |
| **D.** `w:framePr` | **Refused.** `google_safe.py` `IGNORED[0]` — shipped as 3.53.5 and broke every stamp; Google renders the paragraph as body text at the left margin | **No** |
| **E.** one-cell **floating table** (`w:tblpPr`) at the rect | **Untried for a field value.** The construct itself is measured: `FINDINGS/21DEC-THE-FLOATING-TABLE-KEEPS-THE-TEXT-AND-MOVES-SEVEN-DOCUMENTS-21DEC-fixer.md` — five Google probes, text kept, Δy **+0.3 pt** at `tblpY=150 pt`, Δx −0.2; reverted as a wholesale swap (7 worse, 1 better of 26 moved). Three measured limits: **one per page** (V5: the second stacks at x=99.8, Δx −350.2), upright only, never the last block. Also `FINDINGS/18-displacement-RELAY-CENSUS-27NOV-relay.md` R16: a floating table re-wraps the page's text around it (file 01's BILL TO moved x 64 → 528) | **The only genuinely untried construct, and the population closes it.** Every valued widget in the corpus is on page 1 of its document, and 601 needs 3 placements, checkbox-acroform-08 6, Account_Opening 14 — against a measured limit of one per page. It would also need `anchorTable()` rebuilt (removed in the 21 Dec revert) and the page text re-wrapped around a float that occupies a form's own answer box |

Nothing else in the OOXML schema places a paragraph at an absolute y: `w:before`/`w:after`,
`w:line`, `w:ind`, `w:tab`, `w:sz`, `w:snapToGrid`, `w:docGrid` are all flow-relative, and the four
absolute constructs are A–E above.

**Conclusion:** there is no untried, defensible narrow arm. What is left on the row is the class
construct (`w:before` + hairline `exact`) or the attempt limit — as `tools/p2w-bench/FINDINGS/27DEC-fielB-01-…` concluded,
and this read adds one thing the audit did not have: 601's two failing answers are **two different
defects** (displacement, and a ZapfDingbats face substitution for `enclosed_1`) and checkbox's two
are **not lost values** (the check never asks the docx for a drawn field).

## (4) Population the arm would touch

Method: `pymupdf` `page.widgets()` over all 244 corpus PDFs; the declared value read the engine's
way (walk `/V` on the widget and its `/Parent` chain, `Off`/empty = none); "drawn" = ≥3 dark px
(gray < 200, 150 dpi, 2 pt inset) inside the rect — the same threshold as `FIELD_MIN_DARK`
(`verify_google.py:1951`).

| | documents | widgets |
|---|---:|---:|
| corpus | 244 | — |
| carry **any** AcroForm widget | **3** (1.2 %) | 376 |
| carry a widget with a **non-empty value** | **3** (1.2 %) | **23** |
| … of which text / combobox answers | 3 | 12 (601: 1, checkbox: 2, Account: 9) |
| … of which checkbox states `Yes` | 3 | 11 (601: 2, checkbox: 4, Account: 5) |
| valued **but not drawn** in the source | **0** | **0** |

Per document: `601_fillable_admission_form` 11 widgets / 3 valued; `checkbox-acroform-08` 13 / 6;
`Account_Opening_Form_Fillable_filled` 352 / 14. Every valued widget is on **page 1**.
The check's "asked" set (drawn, or declared, or page words inside the rect) is 3 + 6 + 142 = 151
answers, which is why Account_Opening reads 142 asked from 14 valued widgets.

Two consequences:
* the "declared-but-undrawn field value" arm (the `/V` hoist, `PdfToWord.java:1055-1068`) has an
  **empty population** in this corpus — every valued widget is painted by its own `/AP /N`;
* any arm of this shape reaches at most **3 documents of 244** and 23 answers.

*(Census script and per-document JSON left in `/scratch/work/census2.py` and
`/scratch/work/census_widgets.json`; not delivered.)*

## Open questions

* Whether Google's `w:tblpPr` one-per-page limit is really a limit on *tables with text* or on
  *anchored tables* generally — the 21 Dec probe V5 is the only measurement, and it put the second
  table on the same page at x=99.8. A field-value arm would need that re-measured before it could
  be called untried rather than refused; nothing in the repo measures it.
* No Google export PDF for these three documents is in the repo, so the render coordinates quoted
  here are the 26 Dec finding's (601: `General` at 341.6-358.4) and the engine's 1.18-em model for
  checkbox-acroform-08 (modelled +51 pt; only `med_dy 98.7` is recorded in the store).
