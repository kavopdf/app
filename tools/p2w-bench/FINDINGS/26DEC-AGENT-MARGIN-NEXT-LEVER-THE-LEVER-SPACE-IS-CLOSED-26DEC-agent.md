# `47_margins` on `defect-group-big:margin` — is there one untried lever?

**Answer: no.** The lever space for this check is closed. There is exactly one construct left that no
attempt has touched, and the measurements already on file say it moves nothing (arithmetic below).
The evidence that settles it is §2: **every one of the 42 Google `47_margins` failures also fails
`18_displacement` or `43_within_10pt_x`** — after the three landed levers there is no document left on
which `47_margins` is an independent defect, so no margin lever can gain a check that another row does
not own.

Read-only work: clone of `kavopdf/app` at `6fe181455`, no build, no conversion, no measurement run, no
edit to the repo. All line numbers are that tree.

---

## 1. What the row has already spent (9 of 10)

From `tools/p2w-bench/ATTEMPTS.json` → `defect-group-big:margin.history` (8 entries) and
`defect-group:margin.history` (1 entry), read via `python3 tools/p2w-bench/skip.py --status`
(`OPEN  defect-group-big:margin  attempts 9/10`):

| # | lever | outcome |
|:--|:--|:--|
| 1 (23 Dec) | cell left-border inset subtracted at the `w:ind` emission, **all** `w:sz` | reverted — 0 gained in Google, **2 new Google page-count refusals** (`041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`) |
| 2 (25 Dec 15:33) | the same patch rebased | reverted — 3 gained, **1 lost** (`table-with-merged-cells`, `23_line_pitch`) |
| 3 (25 Dec 17:26) | the same, **scoped `w:sz>=8`** | **LANDED** — 9 of 244 `.docx` moved, 2 gained, 0 lost |
| 4 (26 Dec 00:25 / 01:02) | `0<sz<8` with a no-rewrap wrap-count guard (two independent builds) | reverted — 0 gained in Google (build A), 1 gained / 1 lost (build B, the loss is a bucket flip in `23_line_pitch`, not a re-wrap) |
| 5 (26 Dec 05:43) | `0<sz<8` scoped to one-line cells | reverted — 77 docs moved, **0 gained / 0 lost in both renderers** |
| 6 (earlier, `ATTEMPTS.json` → `47_margins`) | a **page-centred** line whose face the reader lacks is placed by `w:ind`, not `w:jc` (DejaVu only) | **LANDED** — `317_rti_response` 41/42 → 42/42 |
| 7 (26 Dec 17:29) | lead-tab stop for a run that opens with whitespace, `i>0` | **LANDED** — 16 docs moved, `365_recipe_card` +`47_margins`, 0 lost |
| 8 (26 Dec 19:26) | the same for `i==0` | reverted — 10 docs moved, +3 / −2, and **broke a Google-clean document** (`26_footnote_marker_bottom_note_txtpos` 42/42 → 41/42) |

So the three constructs that can move a line's **left ink edge** have all been landed or closed:
cell border inset (sz≥8 landed, sz<8 dead in three forms), space-led runs (i>0 landed, i==0 dead),
page-centred line (landed). Attempt 8's own finding closes the last narrowing of the lead-tab lever
("the `b.runs.size() > 1` clause was load-bearing").

---

## 2. The evidence that settles it: `47_margins` no longer fails alone

`benchmarks/gverify/*.json` (the Google store, 244 rows) → 42 documents have `47_margins` in
`failed`. Cross-tabulated:

```
47 failing                                          42
  of which also fail 18_displacement or 43_within_10pt_x   42   (100 %)
  47_margins failing without 18/43                    0
```

Not one document fails `47_margins` on its own any more. The last one that did was
`365_recipe_card` (it failed only `60_text_column_right_edge` and `47_margins`); attempt 7 landed
`47_margins` on it and it now reads `40/42 ['18_displacement','60_text_column_right_edge']`.

Why that matters mechanically: the check is, at `tools/p2w-bench/verify_google.py:4693-4697` and
`:4794`, two clauses over the *same* text-matched pairs `compare()` produces —

* **(a) the page anchor** — modal left ink edge, `LM_TOL = 3.0` pt, per page;
* **(b) the indent tail** — a pair is *unregistered* when `|render.xink − source.xink| > DX_MED_TOL
  = 2.0` pt; a page fails when the count exceeds `max(DX_TAIL_MIN=2, 5 % of the page's pairs)` **or**
  when ≥2 are out and `max > DX_WORST_TOL = 24.0` pt (`DX_MIN_PAIRS = 5`).

Clause (b) reads the pairs that `18_displacement` and `43_within_10pt_x` read. A document whose lines
are displaced or re-broken charges `47_margins` for that displacement: the LibreOffice store proves
it numerically — `script-kannada-05` passes with `worst_median_pt 0.1` and **10 unregistered, worst
285.3 pt**, `323_credit_card_statement` `median 0.5` and worst **455.9 pt**, `69_two_col_legal…`
`median 0.2` and worst **482.2 pt** (`benchmarks/gverify-lo/*.json` → `detail.47_margins`). A document
whose left edges agree to 0.1 pt cannot have a 455 pt margin error; those pairs are matched to a
different line. That is `17_matched_runs` / `18_displacement` territory, not a margin.

The one clause-(a) failure in the corpus, `360_restaurant_menu` (`margin_bad` p1 `52 → 40`), was
proven unreachable by a writer change in `FINDINGS/47_margins-INDENT-SALE-AND-LEADER-MERGE-2030.md`:
removing the indent sale passes the check and loses 6.6 pt of `share@5px`, merging the leader column
loses three checks.

---

## 3. The one construct never tried — and why it is not a lever

`DocxWriter.flowFromBox()`, `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:7154-7163`:

```java
7154        } else if (p.align == 1) {
7155            float centre = (b.x + b.right) / 2f;
7156            if (Math.abs(centre - ctx.pageWidthPt / 2f) > 2f) {
7157                rightTw = (int) Math.max(0L, Math.round((ctx.pageWidthPt - b.right) * TWIPS_PER_PT));
7158            } else if (faceSubstituted(b)) {
7159                // Keep the measured indent and drop the jc: see placeByIndent above.
7160                placeByIndent = true;
7161            } else {
7162                leftTw = 0;
7163            }
```

The landed 07 Dec construct (`FINDINGS/47-MARGINS-A-CENTRED-LINE-IS-PLACED-BY-INDENT-WHEN-THE-READER-LACKS-THE-FACE-07DEC-relay.md`)
fires **only when the line is centred on the paper** (`|centre − pageWidth/2| ≤ 2 pt`, line 7156). A
centred line that is centred inside a band — `rightTw` set, `w:ind w:left` = the measured x, and
`<w:jc w:val="center"/>` still emitted at `:7474` — still delegates its left ink edge to the
renderer's substituted width. That sibling branch is untried (no entry in `ATTEMPTS.json` mentions it;
the only `centred` attempt is the 07 Dec page-centred one).

**It moves nothing, by measurement.** The only document in the tree that carries the construct is
`332_bom_on_drawing` — one of the 42, landscape A4, all `DejaVuSans`, two centred paragraphs with
`w:ind w:left="6000"` and `w:ind w:right="6572"` / `"5435"` (`tools/engine-verify/--help/332_bom_on_drawing.docx`).
Its LibreOffice record passes `47_margins` with `worst_unregistered 0`, `margin_bad []`,
`indent_bad []` (`benchmarks/gverify-lo/332_bom_on_drawing.json`), and Google fails it — so the cause
is face substitution, exactly as the construct predicts. But Google's substitute for **DejaVuSans** is
**Verdana at 1.006 of the source width** (`verify_google.py:3148-3151`, measured on a real export of
`302_radiology_report`; and `:6240-6248` measures Verdana-Bold differing from DejaVuSans-Bold by "a
fraction of a point per word"). Measured with the installed metrics (DejaVuSans.ttf vs
LiberationSans, the Arial twin, as the pessimistic bound):

| line | size | page width of the line, DejaVu | in a 0.872 face | predicted dx |
|:--|--:|--:|--:|--:|
| `Surface treatment: hot dip galvanised…` | 6 pt | 213.1 pt | 185.8 pt | **+13.6 pt** (best case) |
| `Notes: 1. All welds 5 mm fillet…` | 6 pt | 269.0 pt | 237.4 pt | **+15.8 pt** (best case) |

With Google's actual substitute (Verdana, 1.006) both dx are ≈ **0.6 pt**, inside the 2.0 pt
registration tolerance. And even on the pessimistic Arial figure the two lines cannot fail the check
by themselves: 2 unregistered against a budget of `max(2, 5 %) = 2` is not `> budget`, and the worst
15.8 pt is below `DX_WORST_TOL = 24.0`.

The right-aligned sibling is dead for the same kind of reason: `p.align == 2` (`:7164-7167`, jc at
`:7475`) also delegates its left edge, but **no `.docx` for any of the 42 documents contains
`w:jc w:val="right"`** — across the 325 `.docx` files in the tree the construct appears in 6 files
(4 distinct documents: `303_discharge_summary`, `marksheet-subject-left-marks-right`,
`admission-form-labels-left-boxes-right`, `318_court_summons_form`, `18_centred_heading_left_body_txtpos`),
none of them in the 42.

Everything else that could carry a left edge is refuted on file:

* **character spacing to re-widen the substituted face** — Google ignores `w:spacing`
  (`FINDINGS/GOOGLE-IGNORES-CHARACTER-SPACING-1915-f1x.md`, measured);
* **renaming the face to one Google owns** — `47_margins` FAIL→PASS but `53_embedded_faces` PASS→FAIL
  (`FINDINGS/47_margins-DEJAVU-MONO-GOOGLE-SUBSTITUTES-VERDANA-081500-f1x.md`);
* **`w:ind w:right`** — writes where a line *stops*; the check reads only where it *starts*
  (`tools/p2w-bench/REMAINING-DEFECTS.md:197`, `patches/right-margin-from-source.patch`, rejected
  13 Nov, `47_margins` 82 → 82);
* **`w:pgMar`** — zero on all four sides as a hard constant (`DocxWriter.java:5028-5029`,
  the `sectPrXml` emitter); there is no margin number to be wrong;
* **anchored lines** — `anchorBox` → `lineParagraph` writes `w:ind w:left="0"` and carries no
  space-led line on any class document; diff measured and reverted
  (`47_margins-anchor-inkx-140000.diff`, reach 0).

---

## 4. What would reopen it (so the next run can test rather than re-derive)

The closure rests on facts that are cheap to re-check and would each reopen the row:

1. **A document that fails `47_margins` alone in Google.** One command over
   `benchmarks/gverify/*.json`: `47_margins` in `failed` and neither `18_displacement` nor
   `43_within_10pt_x` in `failed`. Today that set is empty; if a landed lever ever creates one, the
   margin lever space is open again.
2. **A `.docx` in the corpus with `w:jc w:val="right"` or an off-centre centred line in a
   `DejaVuSerif` / `DejaVuSansMono` face** (the faces whose Google substitute is *not* width-neutral:
   ArialMT at 0.855 / 0.83, and Verdana-proportional for the mono). `332`'s DejaVuSans is the one
   case present, and Verdana at 1.006 makes it inert.
3. **A measurement that Google does not substitute Verdana for DejaVuSans at ~1.006** — that single
   number is what makes the centred branch inert; `verify_google.py:3148-3151` and `:6240-6248` both
   carry it from real exports.

## 5. Recommendation for the last attempt

Do not spend attempt 10 on a margin lever: the honest prediction for the only untried construct is
**0 checks gained, 0 lost** (that is what attempt 5's inert arm looked like), and it costs a full
build + 244-document conversion + Google measurement. If the queue requires the row to be retired
rather than attempted, close it with the evidence in §2 —

```
python3 tools/p2w-bench/skip.py --skip defect-group-big:margin "42 of 244 fail 47_margins and all 42 also fail 18_displacement or 43_within_10pt_x: no independent population left after the sz>=8 border inset, the i>0 lead-tab and the page-centred indent landed; the only untried construct (off-centre centred line, DocxWriter.flowFromBox:7154-7157) reaches one document, 332_bom_on_drawing, whose DejaVuSans Google renders as Verdana at 1.006 width (verify_google.py:3148-3151), predicted dx 0.6 pt against a 2.0 pt tolerance"
```

If an attempt must be made, the exact edit for the untried construct is below — but the falsifier is
stated up front: it is expected to move `332_bom_on_drawing`'s `.docx` and **no** Google check.

```java
// DocxWriter.java:7154-7163 — the centred branch, placeByIndent applied to both sub-cases
        } else if (p.align == 1) {
            float centre = (b.x + b.right) / 2f;
            boolean offCentre = Math.abs(centre - ctx.pageWidthPt / 2f) > 2f;
            if (faceSubstituted(b)) {
                // keep the measured indent and drop the jc: see placeByIndent above.
                // A line centred inside a band delegates its left edge to the reader's
                // width exactly as a page-centred one does.
                rightTw = offCentre
                        ? (int) Math.max(0L, Math.round((ctx.pageWidthPt - b.right) * TWIPS_PER_PT))
                        : 0;
                placeByIndent = true;
            } else if (offCentre) {
                rightTw = (int) Math.max(0L, Math.round((ctx.pageWidthPt - b.right) * TWIPS_PER_PT));
            } else {
                leftTw = 0;
            }
```

It cannot break a Google-clean document in the corpus as it stands: it fires only on
`faceSubstituted(b)` (DejaVu family only, `DocxWriter.java:7773-7800`) **and** `p.align == 1`
**and** an off-centre centre; the only `.docx` in the tree that meets all three is `332_bom_on_drawing`
(already failing), and the two clean DejaVu-centred documents (`313_power_of_attorney`,
`321_auditors_report`) are page-centred with `w:ind left=0 right=0` and declare Libre Baskerville, so
they are untouched by construction. That is the whole of its reach.

---

## 6. What I could not check

* The Google `DETAIL` for the 42 is not stored (`benchmarks/gverify/*.json` carries `failed` but no
  `detail`; `verify_google.py:4853` writes it to a module global that `gverify.py` does not persist),
  so which clause fires in Google for each of the 42 is not readable from the repo. The clause
  analysis in §2 uses the LibreOffice store, which does carry `detail`.
* The `.docx` samples in the tree (`tools/engine-verify/--help/`, `benchmarks/gv-auto/`,
  `benchmarks/gverify-stage/`) are older than the current engine `658d89848a3cca19`; the counts of
  `w:jc`, `w:ind` and leading-space runs are read from those. The `w:jc right` / off-centre-centred
  censuses are therefore lower bounds on the corpus and are stated as such.
* The corpus PDFs are not in the repository (`tools/p2w-bench/corpus-fetch.sh` downloads them), so no
  source-side ink position was read; the width arithmetic in §3 uses the installed DejaVu and
  Liberation metrics, not a Google export.
