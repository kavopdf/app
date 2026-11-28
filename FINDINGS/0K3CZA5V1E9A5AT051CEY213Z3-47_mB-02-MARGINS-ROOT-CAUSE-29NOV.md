# `47_margins` at HEAD — root-cause check

**Repo** `kavopdf/app` @ `30a36d2` (shallow clone, 29 Nov 2026). **Instrument** `tools/p2w-bench/verify_google.py`
(6742 lines). **Store** `benchmarks/gverify/*.json` (214 files). No engine built, no corpus converted, nothing
committed. Line numbers are that tree; anything not read off a file is marked **inferred**.

## 1. The check: implementation, constants, pass condition

Emitted in `extra_checks(src, gd, s_runs, g_runs, pairs, docx_path=None)` (`:3159`), block **`:4305–4538`**.
Verdict **`:4514–4515`**; constants **`:4368–4372`**, **`:4469`**:

```python
4514    c["47_margins"] = (round(worst_med, 1), int(worst_tail),
4515                       not margin_bad and not indent_bad)
4368    LM_TOL = 3.0          # the body's left edge may differ by this much, per page
4369    DX_MED_TOL = 2.0      # a line is registered if a render line starts within this
4370    DX_TAIL_SHARE = 0.05  # at most this share of a page's lines may be unregistered
4371    DX_TAIL_MIN = 2       # ... but never fewer than this many
4372    DX_WORST_TOL = 24.0   # ... and no single line may be further out than this
4469    DX_MIN_PAIRS = 5      # below this many matched runs a page is not judged on a count
```

Clause (a), the page anchor (`:4426–4428`): `anchor()` (`:4374–4387`) needs `max(3, int(0.05*len(xs)))` lines to
share a rounded left edge, then takes `min(shared)`; `page_lefts()` (`:4389–4421`) drops blank lines and any line
>1° off horizontal and reads `min(ink_box(sp, ln)[0] …)` — **ink**, not the pen (`ink_box`, `:94–118`).
Clause (b), indent structure, over the caller's `pairs` (`:4496–4510`):

```python
4427        if s_ml is not None and g_ml is not None and abs(s_ml - g_ml) > LM_TOL:
4428            margin_bad.append((pi + 1, s_ml, g_ml))
4498        by_page[s_sp["page"]].append(g_sp.get("xink", g_sp["x"]) - s_sp.get("xink", s_sp["x"]))
4503        out = [v for v in dd if abs(v) > DX_MED_TOL]
4504        budget = max(DX_TAIL_MIN, int(round(DX_TAIL_SHARE * len(dd))))
4509        if len(out) > budget or (len(out) >= 2 and max(abs(v) for v in dd) > DX_WORST_TOL):
4510            indent_bad.append((pg + 1, len(out), round(max(abs(v) for v in dd), 1)))
```

**Pass condition:** no page whose source and render both have an anchor differs by more than **3.0 pt**, and no
page exceeds `max(2, 5 % of its matched runs)` unregistered runs, and no page has ≥2 runs out with one beyond
**24.0 pt**. Turned pairs are dropped (`:4497`); a page under 5 pairs is not judged on the count (`:4502`).

## 2. What it compares — and what it never reads

Two **PDFs**: `src = fitz.open(src_path)`, `gd = fitz.open(gd_path)` (`:4910–4911`). In the Google loop `gd` is
Google's own PDF export of the uploaded `.docx` (`gverify.py:29–31`: create as `application/vnd.google-apps.document`,
then `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` → `application/pdf`). **It never reads the `.docx`** — `docx_path`
exists for `54_image_dpi`; `47` reads no XML. **Left edge only, horizontally only** (vertical belongs to `18/19/20`,
`:4333–4336`). `pairs` is `compare()`'s one-to-one, page-constrained, text-matched assignment (`:5793–:5992`, passed
at `:6614`); `xink` is the first glyph that puts ink on the page, so leading whitespace is not charged (`:4468–4476`).

## 3. Which documents fail it

214 rows: `status` `ok` on **206**, `page_count_refused` on **8** (unscorable, not failures —
`FINDINGS/29NOV-RELAY-…-AND-ONE-FALSIFIED.md` §3). **27 of 206 fail `47_margins`; exactly 3 fail it alone.**

| document | checks passed | other failing checks | med_dx (pt) |
|:--|--:|:--|--:|
| `07_stamp_over_table` | 34/42 | 04_chars_missing, 13_text_colours, 18_displacement, 26_text_overlap, 35_rotation, 43_within_10pt_x, 59_shape_anchor | -0.6 |
| `21_form_labels_x60_values_x300_txtpos` | 40/42 | 43_within_10pt_x | -0.4 |
| `28_value_overflows_cell_txtpos` | 38/42 | 43_within_10pt_x, 59_shape_anchor, 60_text_column_right_edge | -0.1 |
| `310_court_judgment` | 39/42 | 43_within_10pt_x, 60_text_column_right_edge | -0.1 |
| `317_rti_response` | 40/42 | 60_text_column_right_edge | -0.1 |
| `318_court_summons_form` | 39/47 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 43_within_10pt_x, 45_char_accuracy, 60_text_column_right_edge | -0.1 |
| `330_cad_drawing_sheet` | 43/47 | 04_chars_missing, 18_displacement, 45_char_accuracy | 0.8 |
| `331_pid_diagram` | 33/42 | 04_chars_missing, 10_font_sizes, 13_text_colours, 17_matched_runs, 32_stroke_lines, 44_header_footer, 45_char_accuracy, 59_shape_anchor | 0.2 |
| `332_bom_on_drawing` | 42/47 | 18_displacement, 26_text_overlap, 59_shape_anchor, 60_text_column_right_edge | 0.0 |
| `360_restaurant_menu` | 38/42 | 18_displacement, 43_within_10pt_x, 60_text_column_right_edge | -0.7 |
| `365_recipe_card` | 40/42 | 60_text_column_right_edge | -0.6 |
| `375_attendance_register` | 43/47 | 18_displacement, 43_within_10pt_x, 59_shape_anchor | 4.9 |
| `380_runbook_terminal_output` | 41/42 | **none** | -0.6 |
| `383_api_docs_page` | 41/47 | 04_chars_missing, 18_displacement, 59_shape_anchor, 60_text_column_right_edge, 66_table_cell_width | -0.6 |
| `390_wide_data_appendix` | 44/47 | 59_shape_anchor, 66_table_cell_width | -2.1 |
| `392_statistical_console_output` | 41/42 | **none** | -0.6 |
| `39_small_caps_letter_spacing` | 39/42 | 26_text_overlap, 43_within_10pt_x | -3.2 |
| `404_sudoku_grid` | 43/47 | 18_displacement, 23_line_pitch, 59_shape_anchor | 1.7 |
| `40_devanagari_shaping_font` | 43/47 | 18_displacement, 34a_span_size_match, 38_list_markers | 0.1 |
| `600_reviewed_invoice_with_annotations` | 37/44 | 05_chars_extra, 18_displacement, 28_clipped_at_edge, 32_stroke_lines, 45_char_accuracy, 62_table_columns | 0.0 |
| `76_devanagari_table` | 43/47 | 17_matched_runs, 18_displacement, 34a_span_size_match | -0.5 |
| `77_arabic_rtl_document` | 40/47 | 17_matched_runs, 18_displacement, 26_text_overlap, 43_within_10pt_x, 59_shape_anchor, 60_text_column_right_edge | -0.2 |
| `78_mixed_english_devanagari_line` | 36/42 | 05_chars_extra, 17_matched_runs, 18_displacement, 26_text_overlap, 43_within_10pt_x | -0.6 |
| `academic-paper-ieee-2col-abstract` | 39/47 | 04_chars_missing, 17_matched_runs, 18_displacement, 27_text_off_page, 44_header_footer, 45_char_accuracy, 60_text_column_right_edge | -0.2 |
| `magazine-2col-pullquote-spanning` | 33/42 | 04_chars_missing, 10_font_sizes, 13_text_colours, 17_matched_runs, 43_within_10pt_x, 44_header_footer, 45_char_accuracy, 60_text_column_right_edge | -0.7 |
| `table-of-contents-dot-leaders` | 41/42 | **none** | -0.7 |
| `table-with-rotated-header` | 43/47 | 04_chars_missing, 45_char_accuracy, 59_shape_anchor | 0.6 |
Two of the three exclusive failures are **not reproducible outside Google**: `benchmarks/gverify-lo/` scores
`380_runbook_terminal_output` **42/42** and `392_statistical_console_output` **42/42** — `47_margins` passes there;
`table-of-contents-dot-leaders` fails in both (40/42). Their Google `displacement` is clean (`med_dx` −0.6, −0.6,
−0.7 pt; `bad_pages: []`), so the failure is in the tail, not a page-wide shift — **inferred**: `gverify/*.json`
stores `checks` as a hash string, so `DETAIL` (`:4528–4537`, which names page and pt) is in no document's record.

## 4. Engine side: how margins are written

`grep -rn pgMar app/src/main/java/` returns **one** line — `DocxWriter.sectPrXml` (`:2445–2461`), called at `:1134`
and `:1360`:

```java
2454                + "<w:pgMar w:top=\"0\" w:right=\"0\" w:bottom=\"0\" w:left=\"0\""
2455                + " w:header=\"0\" w:footer=\"0\" w:gutter=\"0\"/>"
```

**The engine writes no left or right margin at all — zero on all four sides, a hard constant, every section.** A
`.docx` from this engine has no margin that can be wrong; every horizontal position must come from `w:ind` (`:6607`,
`:6897`), `w:jc`, a tab stop or an anchor — and anything carried by *spaces* is carried by the substitute face's
space advance.

## 5. Prior work — what is already refuted (do not re-propose)

`grep -ril "47_margins" FINDINGS/ tools/p2w-bench/FINDINGS/` → 70 files. Load-bearing:

* `tools/p2w-bench/FINDINGS/47_margins-MECHANISM-133500-f2.md` — definition; `w:pgMar` zero is **not** the mechanism; both sub-mechanisms are Google-only.
* `…/47_margins-CELL-BORDER-PAID-TWICE-034500-f1x.md` — a cell's `w:left`/`w:insideV` rule is paid twice; 2 docs better on 9, **24 worse on 210** → reverted (`ATTEMPTS.json` 21 Nov 19:44).
* `…/47_margins-INDENT-SALE-AND-LEADER-MERGE-2030.md` — `360_restaurant_menu`'s 12 pt is the writer **selling a cell's indent to buy a line** (`DocxWriter:6362–6366`); removing the sale passes `47` and loses on `share@5`.
* `…/47_margins-SPACE-ADVANCE-TAB-STOP-073000-f1x.md` — a 2.01 pt error is **a space's advance** (4.85 vs 2.69 pt under substitution); a tab stop at 1080 twips closes it to 0.10 pt.
* `…/47_margins-DEJAVU-MONO-GOOGLE-SUBSTITUTES-VERDANA-081500-f1x.md` — `392` fails the **indent** half: Google substitutes **Verdana** for DejaVuSansMono, a 29-char mono run lands **34.1 pt short**; Courier New flips it to PASS but breaks `53_embedded_faces`.
* `…/47_margins-GOOGLE-HONOURS-TABSTOPS-1815-f1x.md` — Google resolves `w:tab w:pos` exactly (216.0 asked, 216.00 delivered), origin = left margin, which is 0 here.
* `…/47_margins-STALE-TABLES-152500.md` + `SIZE-LEAD-STALE-141500.md` — the run-size lead is **retired** (its "ungated build" was a no-op; the tables, not the engine, were wrong).
* `…/47_margins-TXT-HALF-IS-T02-1055-f1x.md` — **no `.txt` half**; the analogue is `t02_position`. `…/47_margins-CELLPATH-A-150000.md` — real-table cells trim and already emit the ink offset as `w:ind`; the space-led residue is in `anchorBox`/`lineParagraph` (`DocxWriter:3569` writes `w:ind 0`) and `flowFromBox`.
* `FINDINGS/47-margins-TAB-FIELD-PINS-REFUTED-ON-CORPUS-28NOV-fixer.md` — field-pin tab stops emitted (21 `w:tab`), target **did not move** (`share5` 4.97→4.97), 4 of 200 worse. Closing instruction: **"do not re-try space-to-tab substitution in any form."**
* `…/47_margins-DIAGNOSE40-B-150000.md` — on `40`/`76` x is right to 0.1–0.8 pt; the visible error is rule rasterisation and a 4–5 % narrower Devanagari line. `benchmarks/FALSIFY-47-RESULT.md` + `STALE-47-FALSIFY.md` — all 47 can fail (41/41 mutations fired), the "66 %" figure is retired; falsifiable ≠ correct.
* `ATTEMPTS.json` → `47_margins`: **20 attempts**, 17 rows, one kept (25 Nov foot-band patch, moved 2 of 3).

## 6. Most likely construct, code site, scope, falsifier

**The evidence does not support a single construct.** Two remain live, different in kind.

**(A) The gap is carried as a *space* instead of a *position*** — the model site. `PdfToWord.runsOf` (`:5509`)
collapses every inter-glyph gap into one U+0020 at `:5532–5535`:

```java
5534                if ((gap > gs * 0.18f || gap < -gs * 0.6f) && lastOut != ' ') {
5535                    cur.append(' ');
```

A 115 pt column gap and a 3 pt word gap both become one space, so where the second field lands is the substitute
face's business — measured on `392` (34.1 pt short, Verdana). This site is **upstream of the refuted patch**: the 28
Nov work emitted tabs in `DocxWriter` after the gap had already been destroyed here, which would explain why it
could not move the target — **inferred**, but consistent with that refutation. **Scope:** `PdfToWord.java` defines
`class Para`/`class Box` (`:96`, `:212`) and `METHOD_FORMAT` (`scope.py:37–82`) has **no** entry for `runsOf` or any
`DocxWriter` emitter, so `decide()` falls through "change outside a known method, model file → both"
(`scope.py:183–188`) — **scope `both`**, needing a full corpus `.docx` byte-compare.

**(B) The face, not the geometry.** `380`/`392` pass in LibreOffice, fail only in Google; the mono remap measured
FAIL→PASS in Google and is refuted on the gate (`53_embedded_faces`, a `share5` regression). Its site would be face
resolution in `DocxWriter` (`BASE14`, `:7604–7618`) — unnamed in `METHOD_FORMAT`, so `scope.py` would also call it
**both**.

**Falsifiers.** (A): build it, then score **the check in Google** (`gverify.py --collect`, not `verify_google.py`
against a soffice render) on the three; if the Google verdict does not move on any, (A) is dead — the 28 Nov
refutation is that same test run on the wrong metric. (B): a Google export of a `380`/`392` `.docx` whose spans
already name a face Google owns (Courier New) still failing `47_margins`.

**The sceptical reading, supported for 2 of 3.** A verdict decided by which fonts the *renderer* owns is not fully
the engine's to control; the engine can only name a face Google happens to have, and `53_embedded_faces` prices
that. Evidence that would prove the check is the wrong instrument here: the same `.docx` scored 42/42 against a
soffice render and FAIL through the Google export, on a document whose left edges agree to <1 pt and whose only
disagreement is a face's advance — exactly the `gverify-lo` vs `gverify` split already on disk.

## 7. Caveats

* `gverify/*.json` stores `checks` as a hash string, not a dict: no `DETAIL`, so which clause fired is unreadable for all 27 without a re-run.
* No corpus and no built `.docx` in this checkout; no XML read. Engine/check statements from source, failure facts from the store.
* `FINDINGS/47_margins-CELLPATH-A-150000.md` cites `DocxWriter.java` at 7385 lines; HEAD is **7849** (its `flowFromBox` 4154 = HEAD's 4444, its `pgMar` 2268–2269 = HEAD's 2454) — stale numbers, live constructs.
