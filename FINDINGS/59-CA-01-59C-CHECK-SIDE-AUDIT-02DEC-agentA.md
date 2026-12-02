# `59-C` — what it is, what it would change, and why it must not land

**02 Dec 2026 · read-only audit · tree `kavopdf/app` @ `main`, shallow clone `--depth 1` ·
nothing in the repository was modified, committed, pushed or deleted. The only write is this file.**

---

## 0. Verdict in one line

**REFUSE.** `59-C` names a change to a function (`_box_moved`) that no longer exists in the form the
item describes, its headline measurement (`2/45 → 44/45`, "worth 15.1 clean") is void and is
contradicted by two later first-hand Google measurements, and the change it proposes is an **acquittal**
of a branch whose convictions were measured through Google to be **real** displacement. The genuine
instrument defect it points at is real but is worth **at most one document's partial share**, not 15.1.

---

## 1. What `59-C` is

`59-C` is **not** a check id. It is a label for a *check-side* ("C") proposal against check
**`59_shape_anchor`**, the counterpart of `59-S` (the engine-side stamp patch, measured inert and
abandoned). The naming convention is the pipeline's: `<check>-<letter>`, e.g. `60-P` for the
`60_text_column_right_edge` patch.

| field | value |
|:--|:--|
| check id | **`59_shape_anchor`** |
| implemented in | `tools/p2w-bench/verify_google.py`, inside `extra_checks2()` (`def extra_checks2` at `:1626`); the 59 block opens at `:2345` (`# ---- 59 shape anchor ----`) |
| the function `59-C` edits | `_box_moved(a, gshapes, sshapes)`, defined `verify_google.py:2471`, **body `:2494-2496`** |
| the assertion that fails a document | `verify_google.py:2496` (return of `_box_moved`) consumed at **`:2618-2623`**, which sets `hard_out`; page fails at **`:2635-2636`**; verdict tuple written at **`:2644`** |
| companion `.txt` check | none — `59` has no `t59_*`; `verify_txt.py` does not carry it |
| in the store today | **49 of the 206 Google-scored documents fail it** (§5) |

The check's question, from its own header comment (`:2346`):

    # Does text stay in the same place inside the outline that encloses it?

and the three exits it can convict on (`:2368-2372`):

    #   lost      the text is in the render and NO shape encloses it - the outline went
    #             (the rotated-CTM drop, PdfToWord.java:4231, is the known source)
    #   unjudged  the render's enclosing box is a different object; the fraction would
    #             be measured against the wrong rectangle, so it is not compared
    #   moved     the SAME box on both sides, and the text sits > ANCHOR_TOL_PT off it

`59-C` touches only the third, sub-case `hard_out` — the one where the boxes are *not* the same box.

---

## 2. The assertion, quoted

`verify_google.py:2465-2496`:

```python
    def _class_count(a, shapes):
        """How many shapes in `shapes` have a's size within ANCHOR_RECT_TOL."""
        return sum(1 for s in shapes
                   if abs(s.width - a.width) <= ANCHOR_RECT_TOL
                   and abs(s.height - a.height) <= ANCHOR_RECT_TOL)

    def _box_moved(a, gshapes, sshapes):
        """The source box, reproduced at its own SIZE somewhere else on the page.
        ...
        SIZE ALONE IS NOT ENOUGH, and that was the residual risk the author of this
        check named. ...
        """
        if _class_count(a, gshapes) == 0:
            return False
        return _class_count(a, gshapes) >= _class_count(a, sshapes)
```

The consumption site, `verify_google.py:2608-2626` (the conviction path `59-C` would narrow):

```python
            if not _same_box(sb, gb):
                # ...UNLESS THE OUTLINE IS THE THING THAT MOVED. ...
                # Decidable only when the source's rectangle still exists on the page at
                # its own size, which is what _box_moved asks.
                dtx, dty = gx - sx, gy - sy
                if (abs(dtx) <= ANCHOR_TOL_PT and abs(dty) <= ANCHOR_TOL_PT
                        and _box_moved(sb, gshapes, sshapes)):
                    moved += 1
                    n_judged += 1
                    n_out += 1
                    hard_out += 1
                    continue
                unjudged += 1
                continue
```

and the page-level fail (`:2635-2637`), where `hard_out` is a **tripwire with no budget**:

```python
        if n_judged and (n_out > max(2, -(-n_judged * ANCHOR_BUDGET // 100))
                         or n_out == n_judged or hard_out):
            anchor_bad_pages.append(si)
```

So: **one run** that reaches the `_box_moved` branch and returns `True` fails the whole page, whatever
the budget. That is the sharp edge `59-C` is aimed at — and it is a genuine sharp edge.

---

## 3. Where `59-C` was written down

No patch file for `59-C` exists anywhere in the tree. I searched `patches/`, `tools/p2w-bench/PATCHES*`,
`tools/p2w-bench/FINDINGS/*.patch` and the whole repo: the only `59` patch on disk is `patch 59-S`
(engine-side, stamp), which the 25 Nov file itself says must not be treated as a fix. **`59-C` exists
only as prose.** Four places:

| where | what it says |
|:--|:--|
| `tools/p2w-bench/FINDINGS/18-60-59-THREE-CLASSES-ROOT-CAUSED-AND-THE-LEVER-THAT-CANNOT-REACH-1900-fixer.md` §3 (`:92-104`) and §6 (`:159-160`) | the origin. "`_box_moved` compares **extent** (w/h and a centre tolerance) and never compares **position**: a box that keeps its size but slides 40 pt is `False` (not moved) today." … "adding the position term turns `_box_moved` **True → False on all 332 real boxes**. Steps 1-3 of that fix take `59` from **2/45 to 44/45**". §6 item 1: "**59-C (check side) first.** Warm corpus, no engine rebuild, 44/45 measured, worth 15.1 clean documents." |
| `tools/p2w-bench/FINDINGS/59-shape-anchor-IS-NOT-ITS-OWN-CONSTRUCT-26NOV-relay.md` §4.3, P3 (`:339-343`) | the restatement one day later: "`_box_moved` needs a position term (or `_same_object` needs to be called). That is an instrument change in `tools/p2w-bench/verify_google.py`, not a writer change". |
| `FINDINGS/DOCS-ROOT-CAUSES-24NOV.md:466-508` | the earlier naming of the same hole: "**`_box_moved` has no position term.** It returns True whenever a box of the source box's width and height exists anywhere on the render"; and "`_same_object` … is **defined and never called**." |
| `tools/p2w-bench/HANDOFF.md:19`, `REPORT.md:170`, `LAST-MESSAGE.md:175`, `HANDOFF.json:245` (all identical text) | the carried-forward brief: "`59-C` (check-side, worth 15.1 clean) is still the largest unlanded move." |

The 25 Nov §3 records the measurement as first-hand but the file's own preamble says the opposite:
"Both were read-only and neither ran a Google round trip (no file-staging tool in a sub-agent sandbox),
so **every Google-side verdict below is inherited from a recorded FINDINGS measurement or a stored
`gverify` row, and is labelled as such.**" The `2/45 → 44/45` figure is not labelled with a source.

---

## 4. The proposed diff

### 4a. As written down — verbatim

There is no diff. The record consists of exactly these two statements, reproduced character for
character:

> "`_box_moved` compares **extent** (w/h and a centre tolerance) and never compares **position**: a box
> that keeps its size but slides 40 pt is `False` (not moved) today."
> — `18-60-59-…-1900-fixer.md:94-95`

> "`_box_moved` needs a position term (or `_same_object` needs to be called)."
> — `59-shape-anchor-IS-NOT-ITS-OWN-CONSTRUCT-26NOV-relay.md:341`

### 4b. What those words imply, as a diff — **reconstruction, labelled as such**

No file in the repository contains this diff; I am writing it down because the brief asks for the change
as code, and because writing it down is how its size becomes visible. It is the minimal edit that
implements "a position term" against the function as it stands at `:2494-2496`, and it is the **acquit**
direction the 25 Nov text describes ("turns `_box_moved` True → False").

```diff
--- a/tools/p2w-bench/verify_google.py
+++ b/tools/p2w-bench/verify_google.py
@@ -2491,6 +2491,14 @@
         was, a re-primitivised table destroys it.
         """
         if _class_count(a, gshapes) == 0:
             return False
+        # 59-C: THE POSITION TERM. A same-size shape sitting on the source box's own
+        # rectangle means the outline did NOT move - it is the box the text is already
+        # in. Only a same-size shape that is NOT here counts as "the outline moved".
+        here = [s for s in gshapes
+                if abs(s.width - a.width) <= ANCHOR_RECT_TOL
+                and abs(s.height - a.height) <= ANCHOR_RECT_TOL
+                and _same_box(s, a)]
+        if here:
+            return False
         return _class_count(a, gshapes) >= _class_count(a, sshapes)
```

### 4c. The alternative the record also allows

`_same_object` (`:2449-2463`) — filled-face-versus-outline primitive **and** the set of texts the
rectangle holds — is **defined and never called** at HEAD. I re-verified this: the only occurrences of
`_same_object`, `_face`, `_held` in the whole file are their definitions and `_face`/`_held` inside
`_same_object`'s own body (`:2461`, `:2463`). "Or `_same_object` needs to be called" therefore means
replacing the executed identity gate `_same_box` at `:2608` with `_same_object(sb, gb, sp, gp, srs, grs)`:

```diff
-            if not _same_box(sb, gb):
+            if not _same_object(sb, gb, sp, gp, sruns, gruns):
```

This is a **different** change from 4b and the record does not say which one `59-C` is. That ambiguity
is itself a reason not to land: the two differ in what they convict, and nobody has measured either.

---

## 5. Which documents fail it today

Read from `benchmarks/gverify/*.json` at HEAD (214 records: **206 `ok`, 8 `page_count_refused`**; every
one of the 206 scored rows carries engine `2d7332b40254490c`, so this store is single-engine — the
"mixes two engines" caveat in the 26 Nov file no longer applies).

- **49 of 206 scored documents fail `59_shape_anchor`** (23.8 %).
- The 8 refused documents are **unmeasured** on it, not passing — `05_round_company_seal_curved_text`,
  `401_trifold_brochure`, `60_page_border`, `350_question_paper`, `itr-computation-with-slab-table`,
  `041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`,
  `Prakashan_Print_Fidelity_Handbook`.
- **Exactly 1 fails `59` alone**: `79_inr_indian_digit_grouping_table` — and the 28 Nov relay measured
  that one **passing** on a fresh Google export (`59-CHARGE-ORIGIN-BOX-CORNER-ACQUITS-ONE-28NOV-relay.md`,
  table row 3: "`79_inr_indian_digit_grouping_table` | 42/42 | 42/42 | 42/42"). So the store's solo-59
  population is **0–1**, and it is a stale verdict either way.
- **Leverage** (`classpick.py:214 clean_leverage()` = Σ 1/len(failed)) = **15.02** — this is the number
  the brief carries as "15.1". The other leverage figures at HEAD: `18_displacement` 48.3,
  `60_text_column_right_edge` 16.9, `59_shape_anchor` 15.0, `04_chars_missing` 11.3, `47_margins` 8.5.

The full failing set, with the co-failing checks (this is the population any 59-C claim has to be
argued against — 13 of the 49 fail only `59` + `18_displacement`):

| document | checks failed | the others |
|:--|--:|:--|
| `79_inr_indian_digit_grouping_table` | 1 | — (solo) |
| `23_timetable_grid_txtpos` | 2 | `18_displacement` |
| `300_prescription_rx` | 2 | `18_displacement` |
| `30_mixed_font_sizes_one_baseline_txtpos` | 2 | `18_displacement` |
| `35_four_typefaces_one_page` | 2 | `18_displacement` |
| `351_omr_answer_sheet` | 2 | `18_displacement` |
| `372_timesheet_grid` | 2 | `18_displacement` |
| `393_spectrum_peak_table` | 2 | `18_displacement` |
| `42_table_coloured_header_alternating_rows` | 2 | `18_displacement` |
| `52_one_cm_margin_wide_body` | 2 | `18_displacement` |
| `56_table_indented_from_margin` | 2 | `18_displacement` |
| `59_landscape_mixed_portrait` | 2 | `18_displacement` |
| `68_journal_wide_table_spanning` | 2 | `18_displacement` |
| `brochure-3col-with-sidebar-box` | 2 | `18_displacement` |
| `28_value_overflows_cell_txtpos` | 3 | `43_within_10pt_x`, `47_margins` |
| `324_loan_amortisation_schedule` | 3 | `18_displacement`, `27_text_off_page` |
| `333_datasheet_spec_tables` | 3 | `18_displacement`, `66_table_cell_width` |
| `374_org_chart` | 3 | `18_displacement`, `26_text_overlap` |
| `390_wide_data_appendix` | 3 | `47_margins`, `66_table_cell_width` |
| `newsletter-3col-header-footer` | 3 | `18_displacement`, `26_text_overlap` |
| `09_stamp_font_not_embedded` | 4 | `04_chars_missing`, `13_text_colours`, `35_rotation` |
| `326_itr_computation` | 4 | `18_displacement`, `60_text_column_right_edge`, `63_table_rows` |
| `373_leave_application_form` | 4 | `18_displacement`, `23_line_pitch`, `60_text_column_right_edge` |
| `375_attendance_register` | 4 | `18_displacement`, `43_within_10pt_x`, `47_margins` |
| `381_incident_report_timeline` | 4 | `04_chars_missing`, `18_displacement`, `60_text_column_right_edge` |
| `404_sudoku_grid` | 4 | `18_displacement`, `23_line_pitch`, `47_margins` |
| `406_passport_mrz_page` | 4 | `18_displacement`, `26_text_overlap`, `60_text_column_right_edge` |
| `75_merged_header_cell_three_columns` | 4 | `18_displacement`, `64_table_span_across`, `65_table_span_down` |
| `table-with-rotated-header` | 4 | `04_chars_missing`, `45_char_accuracy`, `47_margins` |
| `01_stamp_rotated_15deg_upright` | 5 | `04_chars_missing`, `13_text_colours`, `18_displacement`, `35_rotation` |
| `314_tender_rfp_boq` | 5 | `18_displacement`, `42_justification_edges`, `60_text_column_right_edge`, `63_table_rows` |
| `332_bom_on_drawing` | 5 | `18_displacement`, `26_text_overlap`, `47_margins`, `60_text_column_right_edge` |
| `353_admit_card` | 5 | `04_chars_missing`, `18_displacement`, `26_text_overlap`, `44_header_footer` |
| `601_fillable_admission_form` | 5 | `04_chars_missing`, `18_displacement`, `51_field_values`, `53_embedded_faces` |
| `bank-statement-5-pages` | 5 | `18_displacement`, `25_invisible_text`, `27_text_off_page`, `44_header_footer` |
| `mutual-fund-statement` | 5 | `18_displacement`, `25_invisible_text`, `27_text_off_page`, `66_table_cell_width` |
| `04_stamp_180deg_upside_down` | 6 | `04_chars_missing`, `13_text_colours`, `18_displacement`, `35_rotation`, `60_text_column_right_edge` |
| `371_experience_certificate` | 6 | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `45_char_accuracy`, `60_text_column_right_edge` |
| `383_api_docs_page` | 6 | `04_chars_missing`, `18_displacement`, `47_margins`, `60_text_column_right_edge`, `66_table_cell_width` |
| `600_reviewed_invoice_with_annotations` | 6 | `05_chars_extra`, `18_displacement`, `32_stroke_lines`, `50_annotation_text`, `62_table_columns` |
| `03_stamp_vertical_90deg` | 7 | `04_chars_missing`, `13_text_colours`, `18_displacement`, `35_rotation`, `62_table_columns`, `63_table_rows` |
| `13_stamp_non_english` | 7 | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `35_rotation`, `45_char_accuracy` |
| `400_comic_page_speech_bubbles` | 7 | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `32_stroke_lines`, `45_char_accuracy` |
| `65_two_col_full_width_figure_caption` | 7 | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `44_header_footer`, `45_char_accuracy`, `60_text_column_right_edge` |
| `77_arabic_rtl_document` | 7 | `17_matched_runs`, `18_displacement`, `26_text_overlap`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` |
| `80_gstin_pan_cin_ifsc_table` | 7 | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `44_header_footer`, `45_char_accuracy` |
| `policy-2col-spanning-section-heading` | 8 | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `44_header_footer`, `45_char_accuracy`, `60_text_column_right_edge` |
| `15_stamp_on_scanned_page` | 9 | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `31_pages_lost_their_text`, `35_rotation`, `44_header_footer`, `45_char_accuracy` |
| `331_pid_diagram` | 9 | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `32_stroke_lines`, `44_header_footer`, `45_char_accuracy`, `47_margins` |

---

## 6. Is it a genuine correction or a loosening?

### 6.1 The direction is a genuine correction. The size is not.

There *is* a real instrument defect here, and it is stated in the code's own docstring (`:2482-2492`):

> "SIZE ALONE IS NOT ENOUGH, and that was the residual risk the author of this check named. One shape of
> a given size anywhere on the page satisfied the test … a render that draws that table as a rule grid
> finds one 80x24 box elsewhere on the page and calls every cell moved. Constructed (break59.py M1) …
> 59 failed the document. Remove that one box and the same page reads 0/0 (M1b)."

`_box_moved` returning `True` for a box that never moved is a false charge, and `hard_out` making one
such run fail the page is a tripwire. `DOCS-ROOT-CAUSES-24NOV.md:470-474` demonstrated it directly:
"`_box_moved(B, source_shapes, source_shapes)` returns **True**, i.e. 'the outline moved' is reported
with the outline unmoved."

So `59-C` is **not** a fabrication. What is false is the number attached to it, and the code it names.

### 6.2 The `2/45 → 44/45` measurement is void — the function it was measured on is gone

The 25 Nov text says `_box_moved` "compares **extent** (w/h and a centre tolerance) and never compares
**position**: a box that keeps its size but slides 40 pt is `False` (not moved) today."

At HEAD, `_box_moved` is **not** an extent comparison and **not** a centre comparison. It is a
**size-class population test** (`:2494-2496`): *does the page still hold at least as many shapes of this
size as the source had?* A box that "keeps its size but slides 40 pt" returns **`True`** at HEAD, not
`False` — the opposite of what the 25 Nov sentence describes. The described function does not exist.

The 29 Nov relay already recorded this and I re-verified it line by line:

> "| `59-C` as written is stale | a `_box_moved` at HEAD that compares extents or a centre tolerance |
> `verify_google.py:2494-2496` is a size-class count comparison; no extent, no centre |"
> — `FINDINGS/29NOV-RELAY-THREE-CARRIED-CLAIMS-RE-VERIFIED-AND-ONE-FALSIFIED.md:137`

> "**Consequence for the next run:** do not open `59-C` as written. The 2/45 → 44/45 number was measured
> against the old function and says nothing about this one."
> — same file, `:36-37`

One day after the 25 Nov file, the 26 Nov investigation was already reading the *current* form and
describing it correctly — and reaching a different magnitude:

> "`_box_moved` (`:2426-2445`) is a size-and-count test with **no position term** … it returns True for a
> box that never moved"
> — `59-shape-anchor-IS-NOT-ITS-OWN-CONSTRUCT-26NOV-relay.md:291`

> "**Predicted CLEAN documents flipped by any shape-anchor-only patch: 0.** No document in the 211
> scored records has 59 as its sole failure, so clearing it alone cannot make a document clean."
> — same file, `:16`

> "**The honest headline: `59_shape_anchor` is worth 14.98 clean documents as a leverage number and 0
> clean documents as a patch target.** … a check-side artefact (`_box_moved`, `hard_out`) on at least
> `28`."
> — same file, `:408`

So the honest magnitude of the `_box_moved` hole is **one document** (`28_value_overflows_cell_txtpos`,
which fails 3 checks), i.e. **0.33 of a clean document** — not 15.1, and not 44 of 45.

### 6.3 The documents the leverage sits on are convicted by a *different* branch, and correctly

The premise behind "44/45" is that the 59 failures are mostly the `_box_moved` false charge. They are
not. The 26 Nov 01:25 relay instrumented the shipped checker on live Google renders of the documents
that fail 59 *alone*:

> "Every convicted run on all three documents takes the **same-box** branch (`_same_box` true, the
> rectangle reproduced within 2 pt) — no `lost`, no `_box_moved`. The text moved down inside a box that
> did not move"
> — `59_shape_anchor-IS-RIGHT-THE-THREE-SOLO-DOCS-ARE-3PT-LOW-0150-relay.md:38-40`

> "**These three documents carry a real vertical displacement of 3.2–3.9 pt, and the check is reporting
> it correctly.**"
> — same file, `:68-69`

Its per-run table is explicit: `351_omr_answer_sheet` `'15' dx 1.00 dy 3.20`;
`52_one_cm_margin_wide_body` `'Dividend declared on member shares' dx 0.62 dy 3.27`. Those are real
3.27 pt drops, measured against the source with PyMuPDF and against the render through Google — and
`18_displacement`'s tolerance (`_tol()`, `verify_google.py:6071`, `clamp(0.35·size, 1.5, 4.5)` pt)
lets them through, which is why they show up as 59-only.

**Consequence:** `59-C` would change **nothing** on the documents whose failing check 59 alone is. The
acquittal it buys is on a branch that is not firing there. A change that leaves the actual 59 population
convicted cannot be worth 15 clean documents; it can be worth, at most, the `hard_out` documents — one.

### 6.4 The last time this branch was narrowed, the yield was measured, and it was 1 document

The check-side change that *did* land on 59 (28 Nov, the corner→centre origin at `:2577-2580`) was
measured over 17 live Google renders before landing:

> "So over **17 Google renders, 1 document cleared, 0 new failures, 0 verdicts changed in the other 16.**
> The patch is narrow: it fixes the corner-versus-centre arithmetic and leaves a real box error
> convicted."
> — `59-CHARGE-ORIGIN-BOX-CORNER-ACQUITS-ONE-28NOV-relay.md:113-116`

> "**Still convicted by 59 after the patch: 3** (`28`, `306`, `table-with-rotated-header`) — the patch
> narrows the charge, it does not switch the check off."

That is what a landable check-side change looks like in this pipeline: 1 document, measured through
Google, real convictions retained. `59-C` claims 44 of 45 and retains nothing.

### 6.5 And the 15.1 is a leverage number wearing the word "clean"

"Worth 15.1 clean documents" is `clean_leverage()` (`classpick.py:214-236`), which sums `1/len(failed)`
over the documents failing the check — a *share*, explicitly not a count of documents that become clean:

> "A check that is the ONLY failure on a document is worth 1.0 of that document. A check that is one of
> five failures is worth 0.2 - clearing it moves the document a fifth of the way."

Its own docstring records what happened the last time such a number was read as documents: "Ranking by
documents affected says 32_stroke_lines is worth 145 documents. Measured 21 Nov, fixing it alone takes
exactly TWO documents to clean."

At HEAD the leverage is 15.02 (§5). The number of documents that become CLEAN if `59` is switched off
entirely is bounded by the documents that fail **59 alone = 1**, and that one passes on a fresh Google
export. **15.1 leverage ≠ 15.1 clean documents.** The brief's phrasing conflates them, and the phrase
"the largest unlanded move" inherits the error.

### 6.6 Two smaller things that make it worse

- **`_same_object` is still dead code.** The identity test written to close this hole ("filled vs
  outline primitive AND the set of texts the box holds") is defined at `:2449` and called nowhere. The
  executed gate is `_same_box` (`:2412`), four corners within 2.0 pt, with no notion of what the
  rectangle *is*. So the record offers two mutually exclusive implementations of "59-C" (4b vs 4c) and
  has measured neither.
- **Editing this file invalidates the whole store.** `gverify.py:80-91` fingerprints the check code by
  `(size, mtime)` of `verify_google.py`, and `stale_by_check()` marks every stored verdict that predates
  it stale. A landed `59-C` therefore costs a **full 214-document Google re-verify** — which is the cost
  the 25 Nov file itself acknowledged ("Commit it as an instrument change with the corpus re-measured in
  the same slot"). It is not the "no engine rebuild" cheap move the brief advertises; it is the most
  expensive class of change the pipeline has, per unit of value.

---

## 7. Verdict

### REFUSE

`59-C` as it exists in the brief — "check-side, worth 15.1 clean, the largest unlanded move" — must not
be landed, and should be struck from `HANDOFF.md:19`, `REPORT.md:170`, `LAST-MESSAGE.md:175` and
`HANDOFF.json:245`.

The reasons, in order of weight:

1. **It cannot be applied.** The `_box_moved` it describes (extent + centre tolerance, no position term,
   `False` for a box that slides) does not exist at HEAD. The live function is a size-class population
   test, `verify_google.py:2494-2496`. Any diff written from the 25 Nov prose either fails to apply or
   silently implements something else.
2. **Its measurement is void, and two later first-hand Google measurements contradict it.** `2/45 →
   44/45` was measured against the superseded form; the 26 Nov slot measured **0** clean documents from
   any 59-only patch and put the `_box_moved` artefact on **one** document; the 28 Nov slot measured the
   last landed 59 narrowing at **1** document over 17 live renders.
3. **On the documents where 59 is the only failure, the branch `59-C` edits never fires.** Every
   conviction on those documents takes the same-box branch at real dy +3.2…+3.9 pt
   (`…-3PT-LOW-0150-relay.md:38-69`). `59-C` would acquit nothing there, so its own headline population
   is untouched by it.
4. **The 15.1 is leverage, not documents.** Documents that become CLEAN if 59 is switched off entirely:
   **1**, and that one passes on a fresh export. A 44-of-45 acquittal is, on this corpus, the definition
   of a check that stops catching a defect — the defect it would stop catching (`28`'s re-primitivised
   cell box, and the general "outline slid, text stayed" case at `:2609-2616`) is real and has been
   demonstrated constructively (`break59.py` M1).
5. **Landing it costs a 214-document Google re-verify** (`gverify.py:80-91` fingerprints the check file),
   for a measured yield of at most one document's partial share.

### What survives, and what would change this verdict

There is a real, narrow item here, and it should replace `59-C` on the board under its own name:

> **Wire the dead identity test, or add the position term, and measure it through Google.**
> The defect is real (`_box_moved` returns `True` on `_box_moved(B, source_shapes, source_shapes)`;
> `_same_object`/`_face`/`_held` are dead code at `:2449-2463`). Its measured exposure is **one
> document** (`28_value_overflows_cell_txtpos`) out of the 17 real Google renders it has been tested
> against, and `DOCS-ROOT-CAUSES-24NOV.md:510-511` records the honest limit: "the check-side hole did not
> fire on any of the 11 real Google renders, so it cannot be claimed as the majority cause. 27 documents
> are structurally exposed to it and unrendered."

To move it from REFUSE to **NEEDS-MEASUREMENT**, the next slot would have to do, in one slot, with a
warm corpus and file staging:

1. Instrument the shipped checker with one `print` at each exit (`:2546` `_box_moved`/`moved`, `:2587`
   `anchored`, `:2530` `lost`, `:2625` `unjudged`) and report, per document, **which exit fires and how
   many runs** — the 26 Nov file's own §8 request, still unrun.
2. Render the 27 "structurally exposed" documents through Google (Drive `.docx` → Docs copy → PDF
   export) and score them with the pristine and the patched checker, both arms, the same renders — the
   method the 28 Nov slot used to earn 1 document and 0 regressions.
3. Only if the `hard_out` branch is shown to fire on documents that are otherwise clean, land the
   narrowing, and state the yield as **documents cleared / new failures**, never as leverage.

Until that measurement exists, the correct action on `59-C` is to record it as **refuted as written** —
which is what the 29 Nov relay already said, and what the brief has not yet absorbed.

---

## 8. What I searched, and what I could not establish

Searched the whole clone (`--depth 1`, `2235` files) for `59-C`, `59_C`, `59c` (case-insensitive), and
`_box_moved` / `_same_object` / `59_shape_anchor`:

- `59-C` appears in exactly **8** files: `FINDINGS/29NOV-RELAY-…md`, `tools/p2w-bench/ATTEMPTS.json`
  (`:1061`) and `ATTEMPTS.json.bak`, `tools/p2w-bench/FINDINGS/18-60-59-…-fixer.md:159`,
  `tools/p2w-bench/HANDOFF.json:245`, `HANDOFF.md:19`, `LAST-MESSAGE.md:52` and `:175`, `REPORT.md:170`.
  Plus one incidental comment in `verify_google.py:2571` referring to a *different* finding
  (`59-CHARGE-ORIGIN-…`), not to `59-C`.
- `59_C` and `59c` (as a check reference): **no occurrences**. The `59c` hits are binary coincidences
  inside two `benchmarks/realworld/*.pdf` files and two benchmark JSON blobs — not text.
- `tools/p2w-bench/*.py`: no `59-C` string anywhere; the check is only ever spelled `59_shape_anchor`.
- No `59-C` patch file exists (`patches/`, `tools/p2w-bench/PATCHES/`, `FINDINGS/*.patch`).

**Not established, and I will not invent it:**

- **The `44/45` denominator.** The 25 Nov file gives `2/45 → 44/45` and `332 real boxes` without saying
  which 45 documents or which 332 boxes, and no run in the repository reproduces either figure. At that
  HEAD, §5 of the same file says 52 documents fail 59, so 45 is not that population.
- **Which of the two changes `59-C` is.** The record says "a position term **or** `_same_object` needs to
  be called"; these are different edits (4b vs 4c) with different conviction sets. Nothing in the tree
  picks one.
- **Whether the 25 Nov §3 measurement was ever first-hand.** The file's preamble says no Google round
  trip was possible in that slot and that every Google-side verdict is inherited, but the `2/45 → 44/45`
  sentence carries no source label.
- **A live Google render at HEAD.** I made no Drive round trip this slot; every Google-side number above
  is quoted from a committed FINDINGS file or read from the `benchmarks/gverify/` store, and is labelled
  as such. The store's own verdicts for at least two documents (`79`, `50`) are known stale against a
  28 Nov export.
