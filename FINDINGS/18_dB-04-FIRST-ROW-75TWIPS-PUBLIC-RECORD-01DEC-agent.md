# What can make only a table's FIRST row render 75 twips (3.75 pt) short in Google Docs

Scope: reasoning from ECMA-376 / ISO 29500 (WordprocessingML) and from the public record on
Google Docs' table model, its OOXML import path and its documented quirks. No file was modified
and no document was uploaded; the measurements in the brief are taken as given.

---

## 0. Bottom line first

**There is no public document — spec, Google issue tracker, forum, or importer source — that names
a 75-twip (3.75 pt) first-row term.** The number is not a documented Google constant, and nothing
in ECMA-376 gives a first row a fixed height reduction. That is itself the answer to the
"is it documented?" half of the question.

What the public record *does* give is a set of **table-level, first-row-only properties** — exactly
the class of thing the duplicate-row experiment cannot exclude — plus a documented Google Docs row
model that makes a row's height `max(imported minimum, content)`. Those two facts together bound
the answer tightly. Three mechanisms fit; they are ranked in §4–§6, with discriminating tests in §8.

One structural point deserves to lead, because it reframes the search:

> **The duplicate-row experiment only excludes row-level and cell-level properties.**
> Copying a `<w:tr>` block verbatim copies everything inside that `<w:tr>` — `w:trPr`
> (`trHeight`, `cantSplit`, `tblHeader`, `tblCellSpacing` at row level), `w:tcPr`
> (`tcMar`, `tcBorders`, `vAlign`, `gridSpan`), and the paragraph/run properties of the cells.
> It does **not** copy anything in `<w:tblPr>` or in the table style. So the experiment proves the
> deficit lives in `w:tblPr` (or in the table style's `tblPr`/`tblStylePr`), not in the row. That is
> a much smaller search space than "something about first rows".

The first-row-only levers that live at table level, and therefore survive the experiment, are:

| Element | First-row-only by nature? | Can change a row's height? |
|---|---|---|
| `w:tblPr/w:tblBorders/w:top` | yes — draws only on row 1's top edge | yes, if the renderer books the border inside the row box |
| `w:tblPr/w:tblCellSpacing` | the top gap appears only above row 1 | yes (documented outside/inside asymmetry) |
| `w:tblPr/w:tblCellMar/w:top` | applies to every cell, but the *table's* top edge only occurs at row 1 | yes |
| `w:tblPr/w:tblLook` + style `w:tblStylePr w:type="firstRow"` | yes — conditional format for row 1 only | yes (`tblStylePr` may carry `w:trPr`, `w:tcPr`, `w:pPr`) |
| `w:tblPr/w:tblpPr` (floating table) | positions the table's top edge, i.e. row 1 | yes, as a *position*, not a height |
| `w:trPr/w:tblHeader` on row 1 | yes — repeat-header flag is legal only on leading rows | yes, indirectly, via Google's header-row path |
| `w:docGrid w:linePitch` in `w:sectPr` | no — applies to the whole section | documented snapping, but see §7 |

---

## 1. The arithmetic of "75 twips", honestly

Facts, verified arithmetically:

- 75 twips = 3.75 pt = **exactly 30 eighths of a point**. `w:sz` on a border is specified in
  eighths of a point, so 3.75 pt is `w:sz="30"` — a legal, expressible border width and a plausible
  one for a rule lifted from a PDF's line width.
- 360 − 75 = 285 twips = 14.25 pt = **exactly 19 × 0.75 pt**, i.e. exactly on the 15-twip grid the
  brief already established for Google's row snapping. So 14.25 pt is a value Google could produce
  by rounding, not an off-grid artefact.
- 3.75 pt is also **exactly 5 CSS pixels at 96 dpi** (5 × 0.75 pt). If the Java engine's pipeline
  ever passed through an HTML/CSS intermediate with a `padding: 5px`, 75 twips is the twip image of
  that value. Speculative, but it is the one "round number in another unit" that lands exactly on
  3.75 pt.
- 3.75 pt is **not** Google Docs' default cell padding. That is reported as 0.069 in ≈ 4.968 pt
  (99.4 twips) in the Google Docs Editors Community, and Docs' padding is settable only in points
  or inches, not on a 0.75 pt lattice.

So 3.75 pt matches two expressible quantities exactly (a `w:sz="30"` border; a 5 px CSS length) and
one lattice (19 grid steps). It matches no documented Google default.

---

## 2. Google's row model, as documented

This is the constraint that makes the puzzle tractable.

- A Google Docs table row carries **one** height control, `TableRowStyle.minRowHeight`, documented as:
  "The minimum height of the row. The row will be rendered in the Docs editor at a height equal to
  or greater than this value in order to show all the content in the row's cells."
  (Google Docs API `TableRowStyle`, v1.) There is no separate "exact height" and no "border
  accounting" field. The row is `max(minRowHeight, content)`.
- Google Docs also has an **undocumented intrinsic floor** on row height that follows font size and
  line spacing: users cannot drag a row shorter than its text allows, and the workaround that
  actually works is reducing the font size (Docs Editors Community, thread 303630098, Oct 2024).
  So Docs rows are content-driven with a font-metric floor, and `minRowHeight` is a *floor*, not a
  height.
- Google's model has a **first-row concept that is first-class and separate**: `tableRowStyle.tableHeader`
  ("Whether the row is a table header") and `PinTableHeaderRowsRequest.pinnedHeaderRowsCount`.
  Docs' own help describes pinning the top row(s) as a distinct operation, and the Docs UI exposes
  "Pin header row(s)" under Table options → Row, alongside "Minimum row height" — two different
  controls in the same panel.

**Consequence.** If a row renders *shorter* than its declared `w:trHeight w:hRule="atLeast"`, then
Google did not apply that declaration as `minRowHeight` to that row. A row cannot be shorter than
its own content, and cannot be shorter than its minimum — unless the minimum never arrived. So the
deficit is not a subtraction at all; it is **an unapplied floor plus a content height of 14.25 pt**,
*or* a genuine 18.00 pt row whose top edge has been shifted up (see §6, and the measurement caveat
in §8).

That reframing matters for how the ±1-twip result should be read, and the brief over-reads it:

> "±1 twip on its trHeight changes nothing" is **not** evidence of a fixed 75-twip term.
> Google snaps row heights to 15 twips. A ±1-twip change is sub-granular by a factor of 15 and
> could not move the rendered height under *any* hypothesis. The observation is uninformative.
> Only a change of ≥ ±8 twips, or better a large change such as 360 → 720, can discriminate.

---

## 3. What the OOXML spec actually says about first rows

Documented, spec-level facts that are relevant:

1. **`w:trHeight` (`hRule="atLeast"`)** — "the table row's height should be at least the value of
   the `h` attribute"; with `auto` the value "is ignored"; with `exact` the row is exactly that
   height. Default when `hRule` is omitted is `auto` per the standard, **`atLeast` per Word**
   (MS-OI29500 §17.4.80). Note the documented Word deviation: with `hRule="exact"`, Word sets the
   row to the exact height **plus the largest bottom cell padding of any cell in the row**. That is
   proof that Word and any third-party renderer already disagree about whether cell padding is
   inside or outside a declared row height — the same class of ambiguity that would let a renderer
   book a top border or top margin differently.
2. **`w:tblBorders`** — the `top` border draws only on the top edge of the table, i.e. on the first
   row. `w:sz` is in eighths of a point, so a 3.75 pt rule is `w:sz="30"`. Nothing in the spec says
   whether that border occupies space inside the first row's box or outside it.
3. **`w:tblCellSpacing`** — spacing is inserted "between adjacent cells **and the edges of the
   table**", i.e. a gap opens above the first row and below the last, and nowhere else. And there is
   a documented **outside/inside asymmetry**: *table-level* cell spacing "shall be added **outside**
   of the text margins"; *row-level* cell spacing "shall be added **inside** of the text margins".
   This is the only place in the spec where the same visual gap is accounted on opposite sides of a
   boundary depending on where it is declared — a mechanism that could put a fixed amount of space
   on one side of the first row's top edge and not the other.
4. **`w:tblLook` / `w:tblStylePr w:type="firstRow"`** — conditional formatting is a real,
   first-row-scoped hook that can carry `w:trPr`, `w:tcPr`, `w:pPr` and `w:rPr` into row 1 only,
   and it is applied only when `w:tblLook w:firstRow` is on (default: first-row formatting is *off*
   per §17.4.56). This is the only spec-sanctioned way to give the first row *different properties*
   from the rest without writing them into the `<w:tr>`.
5. **`w:trPr/w:tblHeader`** — marks a row as a repeating header. By definition it applies only to
   leading rows of the table, which is why it is the one row-level property that is *not* neutralised
   by the duplicate-row test: a copy inserted as row 2 is no longer a leading header row.
6. **`w:docGrid`** — `linePitch` sets the section's line grid; it is a section property, and Word
   only uses it when `w:docGrid w:type="lines"` and the paragraph does not opt out. Nothing about it
   is first-row-specific.
7. **`w:cantSplit`** — documented as preventing a row from splitting across a page boundary. It has
   no vertical-space semantics; it cannot change a row's height.
8. **`w:tblpPr`** — floating-table positioning (`w:tblpY`, `w:topFromText`, `w:tblOverlap`). This
   moves the table's **top edge**, which is row 1's top edge. It cannot change the pitch between
   rows 1 and 2.

---

## 4. Candidate 1 (best numeric fit): the table's top border is booked inside row 1

**Lives in:** `w:tblPr/w:tblBorders/w:top` (and, in the same family, `w:tblPr/w:tblCellMar/w:top`
and `w:tblPr/w:tblLook` → style `w:tblStylePr w:type="firstRow"` carrying `w:tcMar`/`w:trPr`).

**Documented:** that `w:sz` is in eighths of a point, so 3.75 pt is `w:sz="30"`; that the table's top
border is drawn on row 1 and nowhere else; that Word's own `trHeight` handling already deviates from
the spec by adding bottom cell padding to an exact height (MS-OI29500 §17.4.80) — i.e. border/margin
booking against a declared row height is demonstrably implementation-defined.

**Inferred:** that Google's importer/laid-out renderer books the top border (or the top margin)
*inside* the first row's declared height, so the row yields `18.00 − 3.75 = 14.25 pt`.

**Why this fits every measurement, including the decisive one:**

- It is first-row-only: the table's top edge exists once.
- It is exactly 75 twips if the border is 3.75 pt, and it is a *flat* amount independent of content
  — which is what "flat" in the brief asserts.
- It lives in `<w:tblPr>`, so **duplicating the `<w:tr>` cannot reproduce it**. The copy is an
  interior row; it gets an `insideH` border, not the table's top border, and costs the full 18.00 pt.
  This is the cleanest available explanation of the otherwise puzzling duplicate result.
- It is insensitive to ±1 twip on `trHeight` only in the sense that ±1 twip is sub-granular; the
  prediction below uses a large delta instead.

**Weakness:** it requires the document to actually contain a 3.75 pt top rule. That is checkable in
one line of XML and I have not seen the document, so this is a hypothesis, not a finding.

---

## 5. Candidate 2: Google's header-row path drops the `atLeast` floor

**Lives in:** `w:trPr/w:tblHeader` (repeat-header), and/or `w:tblPr/w:tblLook w:firstRow="1"` with a
style `w:tblStylePr w:type="firstRow"`.

**Documented:** Google Docs has a first-class header-row concept (`tableRowStyle.tableHeader`,
`PinTableHeaderRowsRequest`, "Pin header row(s)" in the Table options panel) *separate from*
`minRowHeight`, and its row height is `max(minRowHeight, content)` with an additional font-metric
floor. There is a public Docs Editors Community report of exactly this symptom class in a
Word→Docs converted table: one row of a table refuses every height control — padding, minimum row
height, paragraph settings, "remove all formatting" — while every other row in the same table
behaves, and the accepted fix is to **insert a new row above it and delete the original first row**.
The Google Product Expert in another thread attributes unexplained table spacing to "pinned headers"
combined with "minimum row height checked".

**Inferred:** that the importer maps `w:trHeight w:hRule="atLeast"` onto `minRowHeight` for ordinary
rows but not for the row it has decided is the header row, so row 1 falls back to pure content
height. With the 348-twip `w:before` and the 12-twip exact line discarded by Docs' own paragraph
model (Docs replaces Word's line rule with its own metric-derived line height), one line of 11 pt
text at Docs' default 1.15 spacing is ≈14.13 pt, which snaps to **14.25 pt** on the 15-twip grid —
i.e. exactly `18.00 − 3.75`.

**Why it fits:** first-row-only; in `w:tblPr`/`w:trPr`-but-not-copied-effective (the copy is not a
leading row, so it is not a header row); `trHeight` inert for row 1; and it explains why the deficit
is 3.75 pt rather than a round 4 pt — 3.75 pt is the residue of `18.00` minus a *computed* line
height, not a subtracted constant.

**Weakness:** the 14.13 → 14.25 pt chain depends on the cell font being ~11 pt, which the brief does
not state. If the font is 10 pt or 12 pt the predicted content height moves and 3.75 pt would have to
be coincidence.

---

## 6. Candidate 3: the top edge moved, not the row height

**Lives in:** `w:tblPr/w:tblpPr` (floating table: `w:tblpY`, `w:topFromText`, `w:tblOverlap`), or the
preceding paragraph's `w:pPr/w:spacing w:after`, or `w:tblPr/w:tblCellSpacing` combined with the
documented outside/inside asymmetry.

**Documented:** `w:tblCellSpacing` opens a gap only at the table's edges and between cells, and
table-level spacing is accounted *outside* the text margins while row-level spacing is accounted
*inside* — the only documented case where the same gap flips sides. Docs has no cell-spacing model
(only cell padding, set in points/inches per side), so a `tblCellSpacing` in the source has to be
folded into something or dropped, and either choice moves the table's top edge relative to the
preceding paragraph.

**Inferred:** that Docs drops or re-books the top-edge gap, so the table's top edge sits 3.75 pt
higher than a naive anchor→row-2 delta implies, while every row is genuinely 18.00 pt.

**Why it is ranked third:** it predicts a *constant* offset for any `trHeight`, which is
indistinguishable from a fixed subtraction on a single-row test — but it is also the only hypothesis
that is defeated outright if the measurement in the brief is an **intra-table pitch** (baseline of
row 1's text → baseline of row 2's text = 14.25 pt). A shift of the table's top edge cannot change
the pitch between rows 1 and 2. **The brief does not say which distance was measured.** If it was
measured from the preceding paragraph's baseline, this candidate stays alive; if it was measured
between the first two rows' baselines, it is dead and Candidates 1–2 are the whole field.

---

## 7. Considered and rejected, with reasons

- **`w:docGrid w:linePitch` snapping.** Documented, and it is the only *other* grid in the picture,
  but it is a section property, so it cannot single out row 1; and snapping to a line grid cannot
  lose 75 twips (5 full 15-twip steps) — snapping moves by at most half a step. Rejected as the
  primary mechanism; it could only modulate Candidate 2's content-height computation.
- **`w:cantSplit`.** Documented as page-break behaviour only, no vertical-space semantics.
  Rejected.
- **`w:tblHeader` as a *repeat* rule.** The repeat behaviour itself only matters when the table
  crosses a page break. What matters here is not repetition but the header *role* it confers — that
  is Candidate 2, not a separate mechanism.
- **Removing `<w:b/>`.** Already excluded by measurement, and correctly: bold changes run widths,
  not line heights, and never in a fixed twip amount.
- **A fixed 75-twip subtraction in the importer.** Not documented anywhere, and it would have to be
  a magic constant with no unit meaning. The only ways 75 twips is a "meaningful" number are
  `w:sz="30"` (a 3.75 pt border) and 5 px at 96 dpi — both point at *inputs*, not at a Google
  constant.

---

## 8. Tests, with numeric predictions

**T0 — establish what was measured (free, no document change).** Report the deficit as
`baseline(last line before table) → baseline(first line in row 1)` and separately as
`baseline(row 1) → baseline(row 2)`. If the second distance is 14.25 pt, Candidate 3 is excluded.
If both are 14.25 pt, Candidates 1 and 2 are the field.

**T1 — best single-variable test (Candidate 1).** In `<w:tblPr>`, set the table's top border to nil:
`<w:tblBorders><w:top w:val="nil" .../></w:tblBorders>` (or `w:sz="0"`), changing nothing else.

- If Candidate 1 is right: **row 1 becomes 18.00 pt** and the following row moves down by **exactly
  +3.75 pt**; every other row's position moves by +3.75 pt with unchanged pitch; total table height
  grows by 3.75 pt. Rendering row 1's measured pitch becomes 18.00 pt.
- If it is wrong: row 1 stays at **14.25 pt**, the deficit is unchanged, and the border is excluded
  in one shot.
- If instead the deficit shrinks by only half (to 16.50 pt, i.e. +1.875 pt), the border is being
  drawn *centred* on the gridline and only the inner half is booked — that is itself informative
  and points to `w:tblCellMar/w:top` rather than the border.

**T2 — the header-role test (Candidate 2), single variable.** Set `w:trPr/w:tblHeader` to `0`
(or remove it) on row 1, and set `w:tblLook w:firstRow="0"`, leaving `trHeight`, borders, margins and
all content untouched.

- If Candidate 2 is right: row 1 becomes **18.00 pt** (the `atLeast` floor now arrives as
  `minRowHeight`), the following row moves down by **exactly +3.75 pt**, and the pitch row1→row2
  becomes 18.00 pt.
- If it is wrong: still **14.25 pt**.

**T3 — the discriminator between a floor that never arrived and a fixed subtraction.**
Change only row 1's `w:trHeight w:val` from `360` to `720` (36.00 pt), keeping `hRule="atLeast"`.

- Floor never arrived (Candidate 2): row 1 stays at **14.25 pt**, unchanged, and the next row does
  not move at all (delta 0.00 pt).
- Fixed subtraction (Candidate 1, or a top-edge shift): row 1 measures **32.25 pt**
  (= 36.00 − 3.75), and the next row moves down by exactly +18.00 pt relative to the 360 case.
- Floor honoured and deficit positional: row 1 measures **36.00 pt**, next row moves +21.75 pt.

**T4 — content-vs-constant discriminator (cheap, decisive against Candidate 2's arithmetic).**
In row 1 only, set the cell runs' font size from its current value to 6 pt, leaving `trHeight` at 360.

- If row 1's height is content-driven (Candidate 2): it drops (to roughly 8–9 pt, snapped to the
  15-twip grid), i.e. **less than 14.25 pt**.
- If it is a declared height minus a constant (Candidate 1): it stays at **14.25 pt**.

**T5 — candidate 3.** Add a paragraph of known height immediately before the table (e.g. a 12 pt
line, 240 tw). If the table's top edge and row 1's text both move down by exactly 12.00 pt with the
deficit unchanged at 3.75 pt, the deficit is intra-table (Candidates 1–2). If the deficit changes
with the preceding paragraph's `w:spacing w:after`, it is Candidate 3.

---

## 9. Documented vs inferred, in one table

| Claim | Status |
|---|---|
| `w:trHeight hRule="atLeast"` is a minimum; `auto` ignores `val`; default rule is `auto` per spec, `atLeast` per Word | Documented (ECMA-376 §17.4.80; MS-OI29500) |
| Word sets an `exact` row height to the value **plus the largest bottom cell padding** | Documented (MS-OI29500 §17.4.80(d)) |
| `w:sz` is in eighths of a point, so 3.75 pt = `w:sz="30"` | Documented (ECMA-376, `ST_EighthPointMeasure`) |
| `w:tblBorders/w:top` draws only on the table's top edge = row 1 | Documented (ECMA-376 §17.4.6x) |
| `w:tblCellSpacing` opens gaps between cells **and at the table edges**; table-level spacing is accounted *outside* the text margins, row-level *inside* | Documented (ECMA-376 §17.4.43–45) |
| First-row conditional formatting via `w:tblStylePr w:type="firstRow"`, gated by `w:tblLook w:firstRow`, may carry `w:trPr`/`w:tcPr`/`w:pPr`; first-row formatting is **off** by default | Documented (§17.4.56, §17.7.6.1) |
| `w:cantSplit` is page-break-only; `w:docGrid` is section-wide | Documented |
| Google Docs rows are `max(minRowHeight, content)`; `minRowHeight` is documented as a *minimum* | Documented (Google Docs API `TableRowStyle`) |
| Google Docs has a separate first-row/header concept (`tableHeader`, `pinnedHeaderRowsCount`) | Documented (Google Docs API; Docs help "Pin header row(s)") |
| Google Docs has an undocumented font-metric floor on row height; rows can't be dragged shorter than their text | Documented as observed behaviour (Docs Editors Community) |
| Google Docs' default cell padding is 0.069 in (~4.97 pt) | Reported by a Product Expert in the Docs Editors Community — secondary source, treat as approximate |
| A converted Word table can have exactly one row that ignores every height control, fixed by replacing the first row | Reported in the Docs Editors Community (single case, unverified) |
| Google's importer drops `minRowHeight` for the header row | **Inferred** — no source |
| Google books the table's top border inside row 1's declared height | **Inferred** — no source |
| Any term producing exactly 75 twips | **Not documented anywhere.** No spec clause, no tracker entry, no forum post gives a 75-twip first-row term. |

---

## 10. Honest verdict

- **3.75 pt is not a documented Google quantity.** Nothing in the public record explains that
  specific number. The honest statement is: *the number is not documented; the mechanism class is.*
- **The mechanism class is tightly constrained** by two facts: Docs rows are
  `max(minRowHeight, content)`, so a short row means an unapplied floor or a re-booked edge; and the
  duplicate-row experiment excludes only row- and cell-level properties, so the term must be in
  `w:tblPr` or the table style.
- **The most likely single answer** is the table's first-row-only geometry in `<w:tblPr>` — a 3.75 pt
  top border (or equivalent top-edge margin/spacing) booked inside row 1 — because it is the only
  hypothesis that is simultaneously first-row-only, exactly 75 twips, flat against content, and
  *uncopied* by the duplicate-row experiment.
- **The most likely runner-up** is Google's header-row import path failing to carry the `atLeast`
  floor, with 14.25 pt being a computed one-line content height rather than a subtraction. If the
  cell font is not ~11 pt, this one weakens sharply.
- **A caution about "flat".** With one row of content, "flat" and "content-driven" are
  indistinguishable. The brief's evidence (one content, ±1 twip) does not establish that the 75
  twips is a constant. T3 and T4 are the tests that would settle it, and both are one-variable.

---

## 11. Open questions

1. **What distance was actually measured** — preceding-paragraph baseline → row 1 baseline, or row 1
   baseline → row 2 baseline? Candidate 3 lives or dies on this.
2. **Does the table's `w:tblPr` contain `w:tblBorders/w:top` with `w:sz="30"`** (or any top rule
   summing to 3.75 pt)? Also `w:tblCellMar/w:top` and `w:tblCellSpacing` values. This is the single
   most informative fact and I have not seen the document.
3. **Is `w:trPr/w:tblHeader` present on row 1, and is `w:tblLook w:firstRow` set?**
4. **What is the cell font and size** (needed to test the 14.25 pt = one-line hypothesis), and does
   the section carry `w:docGrid` with what `linePitch`?
5. **Does the table carry `w:tblpPr`** (floating) and what is the preceding paragraph's
   `w:spacing w:after`?
6. **Does the deficit persist when the same table is rendered by Word or LibreOffice at 18.00 pt?**
   If Word also renders row 1 short, the term is in the OOXML semantics; if only Google does, it is
   an import-path term, which favours Candidates 1 and 2 over Candidate 3.
