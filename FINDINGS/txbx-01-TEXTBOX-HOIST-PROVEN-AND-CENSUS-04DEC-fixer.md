# The text-box hoist is proven, and the population it can buy is 38 documents

04 Dec 2026, fixer run. Two agents, one mechanism, one census. This file is the durable record:
the patch that produced the proof was lost with the agent's sandbox, so the SPEC below is what the
next run implements from. Do not rediscover it.

---

## 1. What was proven

`04_chars_missing` fails on nearly every open document. The cause is not that the engine drops
characters: it is that the characters are inside a `<wps:txbx>` shape, and **Google Docs discards the
text inside a text box on import.** The document is complete; the renderer is not.

A hoist that moves the box's text out of the shape and into the document flow was measured in Google
Docs on `65_two_col_full_width_figure_caption`:

| | baseline (anchored boxes) | hoist4 | source PDF |
|:--|--:|--:|--:|
| Google checks | **35/42** | **42/42** | — |
| rendered non-space chars | 1059 | **1605** | **1593** |
| rendered raw chars | 1329 | 1980 | 1932 |

Baseline failures, all cleared: `04_chars_missing`, `13_text_colours`, `17_matched_runs`,
`44_header_footer`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge`.

**Verified independently of the agent's claim**, by reading the two verdict JSONs and the two PDFs
directly on 04 Dec: `65-base.json` → `passed 35, total 42`; `65-hoist4.json` → `passed 42, failed []`;
`65-hoist4.pdf` → 1605 non-space / 1980 raw; source → 1593 / 1932. The +0.75 % on non-space is
accounted for: a multiset diff shows no source character missing, and the render adds 36 spaces and
12 U+200B from the tab-joined rows.

A re-conversion (`hoist4b`) produced a byte-identical `word/document.xml` (sha1 match), so the hoist
is deterministic.

### The four routes that do NOT work — do not spend a run on them again

| variant | result |
|:--|:--|
| carrier merge | identical render, identical checks |
| `behindDoc="1"` → `"0"` on all 74 anchors | identical 1305 chars |
| `<wp:anchor>` → `<wp:inline>` | still 1305 chars, and **added a page** |
| `mc:AlternateContent` + VML `<v:textbox>` fallback | 35/42, 1305 chars — Google takes the DrawingML choice and throws the text away |

Every way of keeping the shape is refuted. Only moving the text out of the shape recovers it.

---

## 2. THE SPEC — what made the placement land

The naive hoist recovers the characters but scores **worse** (33/42 vs 35/42): the text is dumped into
the flow at the carrier's position and the lines land on top of each other (`26_text_overlap` 7,
`28_clipped_at_edge` 6, `47_margins`, `32_stroke_lines`). That is a placement failure, not a mechanism
failure. These four things are what turned 33/42 into 42/42. All four are needed.

Engine: `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`.

1. **Hook in the 14-argument `anchorShape()`** (~`:5643`), immediately after the offset solve and
   before `int id = ctx.shapeSeq++`. If `rotDeg == 0 && vert == null`, hand the box's `w:txbxContent`
   to `hoistTxbx()` and never write the shape.
2. **The placement is already in the box.** Each inner `w:p` of `w:txbxContent` carries the line's own
   `w:before`, `w:line` and `w:ind` *relative to the box*. The line's page y is `boxY + before`, its x
   is `boxX + ind`. Hoisting is a change of container, not a re-measurement. Do not re-measure.
3. **The line box must be a hairline, with the baseline preserved.** Use `hairlinePt()` (`:4143`), move
   `topPt` so the line keeps the baseline it would have had: `top = base - LINE_BASE*hairline`. Measure
   the gap from `flowTopPt(ctx)`, spend it through `fitPage()`, then `recordBaseline()` + `resync()`.
   Reuse `flowFromBox()`'s existing bookkeeping (`:4444-4711`), do not write a new placer.
   The route the previous run proposed — widening `inFootBand()` (`:426`) — is the right instinct and
   the wrong arithmetic: `inFootBand()` only *permits* the gap to be spent as space; it places nothing.
4. **Reorder into y order, and join same-baseline boxes with ABSOLUTE tab stops.** A chart is drawn in
   whatever order the PDF wrote it: on doc 65 the bar `120` (y=452.0) comes *before* the category
   labels (y=445.1) that stand above it. In document order the second line is above the flow, its gap
   is negative, is written as 0, and it lands a whole line low. Hold lines for `HOIST_REORDER_PT` = 24 pt
   and flush in y order, plus a flush at page end.
   Joining: a box on the same baseline joins the open row as a `w:tab` at its **own absolute x**
   (`xPt*TWIPS_PER_PT`), **not relative to the indent**. Google measures tab stops from the text-area
   edge; Word from the indent. Relative stops put five year labels one stop behind
   (201.8/302.2/403.5/430.4 instead of 100.8/201.7/302.5/403.3) — that was `43_within_10pt_x` and
   `47_margins`.

### Guards (as implemented)

Skip the hoist when: inside a layout-table cell (`ctx.inColumn`); the box contains `<w:tbl>`; the frame
is rotated or `bodyPr/@vert`; `p2w.lineRule=auto*` (that mode's box is 1.15 em and the hairline
arithmetic does not apply).

### Bookkeeping

`Ctx` gains `hoistTabAt/hoistRunAt/hoistRowY/hoistRowX` (24 rows) and `hoistP*` pending arrays (64),
**reset at the top of `pageBody()`** — the budget guard writes a page twice, and a stale `sb` index is
an index into a string that no longer exists. Switches: `-Dp2w.hoistTxbx` (0 = old anchored box,
1 = hoist with row sharing, 2 = hoist with no row sharing), `-Dp2w.hoistreorder`.

### Still hand-tuned, not swept

`hoistreorder` = 24 pt and the 0.6 pt row-match tolerance. Both honest to the page on doc 65, neither
swept. Sweep them before landing corpus-wide.

---

## 3. THE CENSUS — what the hoist can buy

Measured on the committed store (engine `e2e92d44fae74de4`, 244 PDFs → 243 `.docx`), joining each
document's `word/document.xml` to its Google verdict, and classifying every `wps:txbx` shape by the
guards above (R1 rotated/vertical, R2 `w:tbl` in box, R3 in a `w:tc`).

- **51** `.docx` carry `<wps:txbx>`; **1410** shapes in total.
- **1128 of 1410 shapes (80 %) are upright-body boxes**; 282 are refused, and the refusal is
  **entirely rotation / vertical text**. **Zero** boxes in the corpus contain a `w:tbl`. Only **5**
  boxes sit in a table cell, all in `401_trifold_brochure`, which is not scored. Two of the three guards
  are therefore vacuous in this population.
- **45 of the 51 are scored, and all 45 fail `04_chars_missing`.** (The other 6 are
  `page_count_refused`.) This confirms the census premise exactly.
- **38 of the 45 have at least one hoistable box, and all 38 fail `04`.**
- **31 of the 45 have every box hoistable** (refused characters = 0). That is the subset where `04` can
  be **cleared**, not merely reduced. `04` is a zero-tolerance character-multiset test
  (`sum(s_chars - g_char_count) == 0`), so it clears iff no box is refused.

A clean invariant fell out: **for every one of the 45, source characters == `.docx` characters exactly**
(whitespace/C0/case-normalised — the unit `04` uses; doc 65 is 1593 = 1593). So the missing multiset is
precisely the box text, and Google's render is the document minus every `wps:txbx`.

Characters in hoistable boxes across the 45: **13 846**; in refused boxes: **459**.

### The honest ceiling

**No document fails `04` alone, so the hoist buys 0 fully-clean documents by itself.** It removes one
check from 31 documents. What it does is put four documents **one check** from clean:

| document | now | residual after the hoist |
|:--|:--|:--|
| `legal-pleading-us-02` | 38/42 | `27_text_off_page` |
| `newspaper-2col-fullwidth-headline` | 38/42 | `26_text_overlap` |
| `311_fir_police_form` | 43/47 | `60_text_column_right_edge` |
| `330_cad_drawing_sheet` | 43/47 | `47_margins` |

Next tier (two residuals): `01_stamp_rotated_15deg_upright` and `09_stamp_font_not_embedded`
(`13_text_colours` + `35_rotation` — the engine drew these stamps unrotated, so the hoist will not fix
their rotation), `20_numbered_list_separate_column_txtpos`, `353_admit_card`.

### Two traps the next run must not walk into

1. **31 hoistable boxes in 16 documents duplicate text that already exists outside the box.** Hoisting
   those adds characters Google already renders: cannot help `04`, and risks `05_chars_extra`. **Skip a
   box whose text is already in the flow.**
2. **`table-with-rotated-header` and `property-tax-receipt` are refused by an 8°/352°
   `a:xfrm/@rot` on the shape** — not by an anchor `rot`, not by a table. A hoist that ignores rotation
   would reach 7 more documents but would have to reproduce the rotation, which the engine does not do
   at all (`35_rotation` fails on 12 of the 45). That is a scope decision, not a bug.

Full data: `txbx_hoist_classification.csv` (51 rows: per-document shape counts, refusal breakdown,
box vs hoistable characters, source vs docx characters, current verdict, `04` status, predicted `04`
after the hoist, residual check list).

---

## 4. Why this run did not land the patch

The patch existed and was measured. It was written in a subagent's sandbox and that sandbox is gone;
`files_returned` carried the probe `.docx`/`.pdf`/`.json` but not `DocxWriter.java`. There is no branch
and no stash carrying it (`git branch -r` checked).

Re-writing ~310 lines of Java from a prose spec, then compiling, then re-verifying 42/42, then a full
244-document reconversion for the gate, did not fit the slot with any margin for verification — and an
unverified engine change violates non-negotiables 2 and 3. So it is recorded as a **lead**, with the
measurement that says it is worth doing: **38 documents touched, 31 where `04` can clear, 4 put one
check from clean.**

**Next run, in this order:** implement §2 exactly; verify on doc 65 that it reproduces 42/42 (that is
the regression test for the port); then run the 4 one-check-away documents above; only then sweep the
two hand-tuned constants and consider a corpus-wide landing.

---

## 5. Probe artefacts left in place (not deleted)

Rule 5 forbids deleting a release asset, so these are recorded for the owner rather than removed:

- GitHub release `probe-txbx-04dec` on `kavopdf/app`, 12 assets: the variant `.docx` and render
  `.pdf`/`.json` for `65-base`, `65-hoist1..4b`, and `364_event_ticket` / `property-tax-receipt` /
  `344_customs_declaration` at `h0`/`h1`.
- A Drive folder `P2WPROBE-04DEC` holding 11 Google Docs converted from those variants. Created by this
  run's agent, not in the user's Drive root. Safe for a human to delete; no tool here deletes Drive.

---

## 6. ADDENDUM — the dead gate leg was hiding a real spread, and it is the spread that caused this bug

Measured after the fix above, by diffing `benchmarks/GOOGLE-PREDICT.json` (recorded 25 Nov, 213
documents, per-document construct counts) against a fresh `google_safe.scan()` of today's 243 `.docx`:

- **212 of 243 documents are in both populations** (31 are new).
- **6 pre-existing documents gained `w:drawing` / `wp:anchor` instances, +205 in total.**

| document | w:drawing then → now |
|:--|--:|
| `policy-2col-spanning-section-heading` | **3 → 65** |
| `69_two_col_legal_numbered_clauses` | 10 → 39 |
| `041122-Account_Opening_Form` | 2599 → 2653 |
| `Account_Opening_Form_Fillable_filled` | 2599 → 2653 |

`w:before-any` gained in 13 documents (+176); `w:spacing-letter` in 2 (+24).

**Why this matters more than a bookkeeping slip.** Both documents at the top of that table are exactly
the documents the §3 census found full of hoistable text boxes:
`policy-2col-spanning-section-heading` carries **62** boxes and `69_two_col_legal_numbered_clauses`
carries **36**. The engine gained the ability to emit a `<wps:txbx>` shape, that emitted +205 floating
drawings, and Google drops the text inside every one of them — which is precisely the mechanism behind
`04_chars_missing` on 31 documents. **The gate that exists to stop a construct Google ignores from
spreading was blind to the one spread that created the defect class this run was working on**, for two
independent reasons: the leg never executed (defect 1), and it counted documents rather than instances
(defect 2). `policy-2col` went from 3 drawings to 65 and **no document-carrier count moved**, because
that document already carried drawings.

Honest limit on the claim: `GOOGLE-PREDICT.json` was produced by an older engine, so a gain is not
automatically a defect — it may be a change that was measured and accepted at the time. The point is
that **nothing required that measurement**, and the leg that would have asked for it had been skipping.

This is the strongest argument for the two fixes above, and for treating the `google-safe` leg's output
as load-bearing from now on: it is not a formality that prints PASS.
