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
