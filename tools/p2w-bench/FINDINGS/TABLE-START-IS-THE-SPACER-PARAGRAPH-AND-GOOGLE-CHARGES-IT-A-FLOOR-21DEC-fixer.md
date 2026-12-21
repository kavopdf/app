# A TABLE'S START IS PAID BY AN EMPTY PARAGRAPH, AND GOOGLE LAYS THAT PARAGRAPH WITH A FLOOR — CARRY THE GAP IN ROW 0 INSTEAD

**Run:** fixer slot, 21 Dec 2026, 09:54 IST. **Engine in the tree:** `52aee07e3fb0f26f`.
**Rows this touches:** the 47 documents that fail `18_displacement` and nothing else
(`tools/p2w-bench/18DEC-18dis-one-check-47.csv`), and every table under a spacer.
**Status: MECHANISM PROVEN END TO END ON ONE DOCUMENT, NOT LANDED IN THE ENGINE.** The exact
reason it is not landed is in section 7 and it is a measurement cost, not a doubt.

---

## 1. What was measured, and with what

Everything below is a real Google Docs render, exported through Drive by the documented route and
scored by the repo's own instrument:

    python3 tools/p2w-bench/gmeasure.py --drive <name>.docx <s3key>      # upload -> Doc -> export PDF
    python3 tools/p2w-bench/verify_google.py <source.pdf> <export.pdf>   # the 42/47 checks
    python3 tools/p2w-bench/dy.py <source.pdf> <export.pdf>              # per-run dy

The document is `362_price_list_dense`: one page, a ruleless 9-column price grid, and it fails
exactly one check in Google (`18_displacement`) and passes all 42 in LibreOffice. It is a clean
single-defect specimen of the family: **the whole table body sits 6.55 pt too low in Google and
0.61 pt too high in LibreOffice**, from the same .docx bytes.

The only construct between the last line of prose and the table is the empty spacer paragraph the
emitter writes at `DocxWriter.java:9185-9200`:

    <w:p><w:pPr><w:snapToGrid w:val="0"/>
      <w:spacing ... w:before="212" w:after="0" w:line="92" w:lineRule="exact"/>
      <w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>

`before + line = 304 tw = 15.2 pt`, which is the gap the page drew between the subtitle's baseline
and the table's first row. `212` is `SPACER_SPEND_FRAC = 0.70` of the 303 tw that are spendable.

## 2. The transfer function, measured with three points

Only the spacer's two numbers were changed, by rewriting `word/document.xml` in a copy of the same
.docx. Nothing else in the document differs.

| spacer `before` / `line` (tw) | Google body `dy` | what it says |
|---|---:|---|
| `212 / 92` (the tree) | **+6.55** | 257 of 258 runs out, tolerance 2.03 |
| `0 / 304` (whole gap in `w:line`) | **+20.22** | `w:line` exact is under-delivered badly |
| `304 / 1` (whole gap in `w:before`) | **+3.37** | `w:before` is delivered almost 1:1 |

Solving the three points exactly:

    dy = 15.66 − 0.99 * before_pt + 0.30 * line_pt

So **`w:before` on this paragraph arrives at 99 % and `w:line` exact at 30 %** — the same shape the
emitter's own note records ("Google delivers `w:before` 1:1 and `w:line` at roughly a fifth",
measured 22 Nov), re-measured here with a third point and a solved constant.

**The number that matters is the intercept, not the split.** With *no* spacer at all
(`before = line = 0`) this table would sit **15.66 pt** too low, and even spending the *whole* gap in
the property Google honours 1:1 still leaves **+3.37 pt**. A spacer paragraph can only ever add
space, and Google charges that paragraph a floor of its own — so no value of `before` and no value of
`SPACER_SPEND_FRAC` can place this table. The fraction is not the defect. **The paragraph is.**

## 3. The same gap carried inside row 0 instead

Variant: delete the spacer paragraph, and add the same 304 tw to the `w:before` of every paragraph
in the table's **first row**, leaving `before + line` of every other construct untouched.

| | Google | LibreOffice |
|---|---|---|
| tree (spacer paragraph) | 41/42 FAIL `18_displacement`, body `dy` **+6.55** | 42/42 PASS, body `dy` +0.61 |
| gap on **one** cell of row 0 | 41/42 FAIL, header row split (`+5.2` on one cell, `−10.0` on the others) | 41/42 FAIL |
| gap on **every** cell of row 0, `+304` | 41/42 FAIL — body `dy` **+0.63**, header row `dy` +5.2, tail clause 2.12 | — |
| gap on **every** cell of row 0, `+294` | **42/42 PASS** | **42/42 PASS** |

The body offset goes **+6.55 → +0.63** — it lands on LibreOffice's own +0.61. The whole Google-only
part of the error is the spacer paragraph's floor, and removing the paragraph removes it.

The last row of that table is the whole mechanism in one line: `+304` leaves the **header row** 5.2 pt
low (`worst_over_tolerance` 2.12 against the tail clause's 2.0), and `+294` — 10 twips less — passes
both renderers. So the transform is right and it still needs a small, separately-measured correction
for the first row's own content box. That correction is the next number to measure; it is 0.45 pt on
this document and must not be assumed to be 0.45 pt on another.

## 4. Why "one cell" is not good enough

Adding the gap to only the first cell of row 0 split the header row: one cell's text at `+5.2`, the
other two at `−10.0`, because the row's height is set by its tallest cell and the other cells' text
then floats at the top of the taller row. **The gap has to be applied to every paragraph of row 0 or
to none of them.** Any engine arm must therefore iterate the row's cells, not the first one.

## 5. The second document, and a negative result worth keeping

`341_shipping_manifest` (46/47 in Google, 46/47 in LibreOffice, both failing `18_displacement`):

* its table starts **+16.44 pt** low in Google on the first row, and then accumulates a further
  **+0.5 pt per row** (render pitch 13.5 pt against the page's 13.0), which is why its worst run is
  323.9 pt out;
* LibreOffice's pitch is **exactly** 13.0 — the same split as `362`, one order of magnitude worse;
* **`trHeight` is not the lever for that row.** `w:trHeight` `260 → 250` (all 25 rows) moved Google's
  `dy` by **0.00 pt** (16.44 before, 16.44 after), and left it at 41/42. The row is content-driven,
  not `trHeight`-driven. Recorded so the next run does not spend a build on it: the per-row `+0.5 pt`
  has to come out of the cell's own box, not out of the row declaration.

## 6. What this does NOT claim

* It does not claim `SPACER_SPEND_FRAC` is wrong. At 70 % it is what makes `mobile-bill` and
  `electricity-bill` clean (27 Nov, five documents). The finding here is that the fraction cannot
  reach the residual, so tuning it further is a dead end for this family.
* It does not claim the 47 one-check documents all have this shape. `362` is a constant whole-table
  offset; `341` is a start offset plus a per-row ramp. Both are "the table starts where Google
  charges an extra box", but only `362` has been driven to 42/42.
* It does not claim the transform is safe for a **ruled** table. `362`'s table declares every border
  `nil`, so its top edge is not ink. On a ruled table the top rule would stay at the flow cursor
  while the text moved down — the rule would be drawn one gap too high. `32_stroke_lines` and
  `46_text_crossing_rule` are the checks that would see that, and neither has been measured on this
  arm. **An engine arm must be scoped to `!t.ruled` until a ruled case is measured.**

## 7. Why it is not in the engine this run

The change is small and local (`DocxWriter.java:9131-9207`: do not emit the spacer paragraph, keep
`ctx.flowTw += spacerTw`, leave `ctx.flowY` at `flowTopPt(ctx)`, and carry `spacerTw` into the
`w:before` of every paragraph in row 0 — or the same thing as a third post-pass in
`corpus-convert.py` beside `_merge_carriers` / `_merge_baselines`, which is the cheaper route and
needs no Java build).

It is not landed because an engine change must be followed by a **full-corpus** measurement on both
renderers before the commit gate will accept it, and that is not a small job: `pod-prep` prints
`score-slice.py` as "repeat until it says DONE (~43 min total)" for the LibreOffice leg alone, and the
Google leg is 244 Drive round trips. Landing it half-measured is exactly the failure this pipeline's
gate exists to prevent, so it is handed over proved-and-measured-on-two-documents rather than
committed unmeasured.

**The next run's first move is the `!t.ruled` arm behind `-Dp2w.rowgap=1`, then 362 + 341 + a
20-document panel of the 47, then the full corpus.**

## 8. Reproduction, exactly

    # 1. build the docx the pipeline ships
    python3 tools/p2w-bench/corpus-slice.py            # or ConvertOne for one document
    # 2. the transform, as a zip edit (no engine build)
    python3 - <<'EOF'
    import zipfile
    src='362_price_list_dense.docx'; dst='362C3.docx'
    zin=zipfile.ZipFile(src); x=zin.read('word/document.xml').decode()
    spacer=('<w:p><w:pPr><w:snapToGrid w:val="0"/><w:spacing w:beforeAutospacing="0" '
            'w:afterAutospacing="0" w:before="212" w:after="0" w:line="92" '
            'w:lineRule="exact"/><w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>')
    assert spacer in x
    y=x.replace(spacer,'')
    i=y.index('<w:tbl>'); j=y.index('<w:tr>',i); k=y.index('</w:tr>',j)+7
    row=y[j:k]
    import re
    row=re.sub(r'w:before="(\d+)"', lambda m: 'w:before="%d"' % (int(m.group(1))+294), row)
    y=y[:j]+row+y[k:]
    zout=zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED)
    for it in zin.infolist():
        data=zin.read(it.filename)
        if it.filename=='word/document.xml': data=y.encode()
        zout.writestr(it,data)
    zout.close()
    EOF
    # 3. Google, then LibreOffice
    python3 tools/p2w-bench/gmeasure.py --drive 362C3.docx <s3key>
    python3 tools/p2w-bench/verify_google.py <source.pdf> /scratch/work/exp/362C3.pdf   # 42/42 PASS
    soffice --headless --convert-to pdf 362C3.docx
    python3 tools/p2w-bench/verify_google.py <source.pdf> 362C3.pdf                    # 42/42 PASS

## 9. Instrument defect found on the way (not fixed, recorded)

`verify_google.py:5119` does a bare `import tablechecks`. Any tool that loads `verify_google.py` by
spec from a working directory that is not `tools/p2w-bench` silently loses checks **62-66** and prints
`tablechecks.py not found - 62-66 will abstain on every document` on stderr. The scoring path
(`gverify.py`) is safe — it shells out to the file by path — but a diagnostic tool run from elsewhere
is not, and it will report a 42-check verdict on a document whose tables were never checked. Measured
this run: `python3 /scratch/work/dump.py` (out of tree) abstained; `python3 tools/p2w-bench/dy.py`
did not. One `sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))` before the import fixes
it, and it must be done with a full re-measure because on a ruleless-table document it turns a
42-check verdict into a 47-check one.

---

## 10. THE UNSCOPED TRANSFORM IS REFUTED — measured on all 131 documents it touches

Section 3 proves the construct on `362`. This section answers the question that comes next — *does
it hold for every table?* — and the answer is **no**, measured.

`tools/p2w-bench/tablegap.py` was written to reproduce the transform mechanically, and it reproduces
the proven result: `--apply 362_price_list_dense.docx out.docx --delta 294` gives **42/42 PASS in
Google** (`n_out` 0, `med_dy` 1.2, worst 4.7, `worst_over_tolerance` 1.92 against the tail clause's
2.0) — the tool, not a hand edit, so the recipe is now executable.

Then it was applied to **every corpus document that has a spacer directly above a table — 131 of the
244, 276 spacers** — with the honest default delta (each spacer's own `before + line`), rendered in
LibreOffice and scored against the source with `--docx` so the denominators are the stored ones.
Raw data: `tools/p2w-bench/21DEC-TABLEGAP-LO-SAFETY-131.csv`.

| | |
|---|---:|
| documents the transform touches | **131** |
| LibreOffice clean (every applicable check) **before** | **25** |
| LibreOffice clean **after** | **10** |
| better | 6 |
| unchanged | 86 |
| **worse** | **39** |
| **clean before, not clean after** | **16** |

Named, because a count is not evidence: `23_timetable_grid_txtpos` 47 → 45, `306_clinical_protocol_
synopsis` 47 → 45, `311_fir_police_form` 47 → 45, `318_court_summons_form` 47 → 45,
`324_loan_amortisation_schedule` 47 → 46, `330_cad_drawing_sheet` 46 → 43, `314_tender_rfp_boq`
44 → 41, `07_stamp_over_table` 37 → 36. The one document it cleans is
`35_four_typefaces_one_page` 40 → 42.

**What that means, and it is the point of this section.** The mechanism in section 3 is real — it
explains `362` completely and it is the only construct that has ever moved that document's `dy` from
+6.55 to under tolerance. It is **not** a general replacement for the spacer paragraph: applied
everywhere it costs 15 LibreOffice-clean documents to gain 1, which `regress.py --check` would and
should refuse.

So the next run must NOT open with the broad arm. The question to measure first is **what
distinguishes `362` from `23_timetable_grid_txtpos`** — both ruleless grids, both with a spacer, one
gains 42/42 and the other loses 2 checks. The obvious discriminator to test is the page budget: the
transform moves the gap out of a paragraph and into a row, and a row that grows is a row that can
push the last line off the sheet. `mobile-bill` and `electricity-bill` gain a check each under the
transform and `316_contract_with_schedules` loses one, and those three are exactly the documents the
27 Nov `SPACER_SPEND_FRAC = 0.70` measurement was fitted to — so the two arms are not independent and
must be measured together, not one after the other.

## 11. The discriminator, measured by a second angle: the tree's own displacement

A second agent took the 6 documents the transform cleans and the 16 it breaks, swept every
`.docx`/PDF property, and found that **none of them separates the groups**. The property that does is
the untransformed render's own displacement:

| group | median per-run `dy` of the tree render (LibreOffice, `dy.py`) |
|---|---|
| 6 better | **2.08 – 7.20 pt** |
| 16 broken | **0.03 – 1.22 pt** |

**6 of 6 better are ≥ 2.08 pt out; 0 of 16 broken are more than 1.22 pt out.** In the instrument's
own words, `59_shape_anchor` fails in the tree render for all 6 better and passes for all 16 broken.

**The rule: the transform is safe only where the tree already displaces the page — only where the
untransformed .docx scores `59_shape_anchor` FAIL (equivalently |median dy| ≥ 2 pt). On a document the
tree already places within 1.2 pt, moving the gap into row 0 always breaks `18_displacement`.**

Two refutations came with it, both worth a build each:

* **`--only-unruled` is not enough**: it prevents 14 of the 16 breakages and keeps only 2 of the 6
  gains.
* **"measure the right delta per document" is dead**: at the height-neutral delta (`gap + headroom`,
  net 0) the four named breakages are *unchanged* (23/318/335/372 all 45/47), so the loss is not the
  flow shift — and the gains vanish.

It is necessary, not sufficient: 6 of the 39 worse documents satisfy the predicate and get worse
anyway, and 45 of the 86 unchanged satisfy it and are untouched. Full numbers:
`FINDINGS/TABLEGAP-SAFETY-DISCRIMINATOR-21DEC-agent.md`, `21DEC-TABLEGAP-SAFETY-22-MEASURED.csv`.
The Google leg of the 6 gains is still unmeasured — a sub-agent has no upload tool.

## 12. SECTION 11 IS WRONG, AND THIS IS THE MEASUREMENT THAT SAYS SO

A third angle built `tools/p2w-bench/tablegap-screen.py` — it renders the untransformed `.docx`,
reads `med_dy` out of `18_displacement`'s own detail through `dy.py`'s matcher, and prints whether the
section-11 predicate holds plus the exact `tablegap.py --apply` command — and then ran it over the 47
documents that fail `18_displacement` and nothing else. Two of its results refute section 11:

1. **The predicate refuses the one document the transform is proven on.** `362_price_list_dense`'s
   **LibreOffice** `med_dy` is **+0.60**, so |dy| < 2 pt and the rule says "unsafe" — while the
   finding's own Google measurement puts it at 42/42 under the transform. The LibreOffice leg cannot
   see the defect the transform pays for, so a LibreOffice-only predicate cannot be the rule.
2. **`59_shape_anchor` is not equivalent to it.** The equivalence holds on **31 of 47** measured
   (corpus-wide 161 of 235), so section 11's "equivalently" was wrong.

What the screen did establish, on the LibreOffice leg only: **20 of the 47 pass the predicate, 13 of
those have a spacer to move, and the transform makes 0 of them LibreOffice-clean** — 2 better
(`mobile-bill`, `electricity-bill`, each recovering `59_shape_anchor`), 1 worse
(`gst-invoice-3line-items` 46/47 → 45/47), 10 unchanged, and every one of the 13 still fails
`18_displacement` afterwards, usually further from zero (`marksheet-university-consolidated`
−3.78 → −13.4, `purchase-order` −2.71 → −10.4).

**And a warning about the 18 Dec census this all started from:** its `med_dy` column is the **Google**
displacement, not the LibreOffice one (`313_power_of_attorney` carries 5.6 there and measures 0.48 in
LibreOffice). Reading it as a LibreOffice number would make 44 of the 47 look displaced where the
secondary renderer says 20. Any predicate built on that column must say which renderer it is.

The screen's own honesty paths are worth keeping: `15_stamp_on_scanned_page` has no upright matched
run, and `verify_google` writes `med_dy` 0.0 for an empty population — which reads as "safe". The
screen reports it **UNMEASURED** and exits 1 instead. That is the shape every arm in this family
should have.

**So the state of the mechanism after this run, honestly:** the construct is real and measured on
`362` in Google and LibreOffice; the broad arm is refuted (LO clean 25 → 10 over 131 documents); the
section-11 discriminator is refuted; and the Google-leg cost/benefit over the 47 is still unmeasured.
The next run's first job is that Google panel — 13 documents, one `gmeasure.py --drive` each — and
nothing else, because every scoping rule invented so far has been refuted by a measurement.
