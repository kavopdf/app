# Row 1 `041122-Account_Opening_Form` — the whole document is written at 1 pt, because `Tf` is not the drawn size

**22 Dec 2026 · relay fixer slot · Stage B · class none (one document) · engine in tree `bd92cc904b0c3beb` ·
six attempts, 0 landed · patch kept as `FINDINGS/22DEC-041122-...-22DEC-relay.patch`**

## 1. What the row is

`pending.py` row 1: `regression:041122-Account_Opening_Form`, 2 of 5 attempts spent, Google on this engine
**26 of 47**, failing 20 checks — `04_chars_missing`, `05_chars_extra`, `10_font_sizes`, `14_filled_shapes`,
`17_matched_runs`, `18_displacement`, `23_line_pitch`, `32_stroke_lines`, `34a_span_size_match`,
`37_super_subscript`, `38_list_markers`, `42_justification_edges`, `43_within_10pt_x`, `44_header_footer`,
`45_char_accuracy`, `47_margins`, `59_shape_anchor`, `60_text_column_right_edge`, `62_table_columns`,
`65_table_span_down`, `66_table_cell_width`. Stored displacement: `med_dy -60.6`, `worst_dy 621.1`,
860 of 893 runs out.

Twenty failures across five families is not twenty defects. It is one defect that every check can see.

## 2. The measurement that names it

The source is A4, 9 pages, and its page-1 text is `Effra-Regular` at **6.0 pt** (2824 characters), 7.0, 8.0
and 10.0 pt. The `.docx` the pipeline builds for it renders, in LibreOffice:

| | source | render of HEAD's `.docx` |
|:--|--:|--:|
| 6.0 pt characters | 17236 | **0** |
| 6.5 pt characters | 21214 | **0** |
| **1.0 pt characters** | 0 | **3316** |
| 11.0 pt characters | — | 75 |

and the `.docx` itself says so in one number: **all 1408 `w:sz` elements in `word/document.xml` are `"2"`** —
half-points, one point. The document is not mis-placed, it is mis-SIZED, and at 1 pt every run sits on a
different baseline than the page drew it on. That is `18_displacement`; the text it cannot match is
`04_chars_missing`; the size it cannot match is `10_font_sizes`; the ink that moved is `43`, `47`, `45`, `60`.

## 3. Why: `Tf` is an operand, not a size

`PdfToWord.processTextPosition()` sets two numbers per glyph:

```java
g.sizePt = tp.getFontSizeInPt() > 0 ? tp.getFontSizeInPt() : tp.getFontSize();   // points, rounded
g.size   = tp.getFontSize() > 0 ? tp.getFontSize() : tp.getFontSizeInPt();       // the Tf operand
```

A page that means "sixteen point" writes `/F1 16 Tf` and the two agree. A PDFBox probe over all 244 corpus
PDFs, first glyphs of each:

| document | `getFontSize()` | `getFontSizeInPt()` |
|:--|--:|--:|
| `01_stamp_rotated_15deg_upright` | 16.000 | 16.000 |
| `16_right_aligned_amounts_txtpos` | 12.000 | 12.000 |
| **`041122-Account_Opening_Form`** | **1.000** | **6.000** |
| **`Account_Opening_Form_Fillable_filled`** | **1.000** | **6.000** |

Those two documents set `Tf 1` and scale the text matrix by 10, so the operand is 1 and the drawn size is 6.
`runsOf()` passes `first.size` — the operand — into the `Run`'s point size, so `runXml` writes `w:sz="2"`.
**The engine has been writing both documents at one point since the corpus was built.**

`Glyph.size` is also what `Line.size`, `Box.size`, `lineParagraph`'s line box and `runsOf`'s word-boundary
test divide by, so the defect is not only in the emitted size: the geometry was built for 1 pt text too.

## 4. Six attempts, and what each one cost

| # | change | measured | why it failed |
|:--|:--|:--|:--|
| 1 | `g.size = g.sizePt` (scale the model's own field) | via `ConvertOne` — 3.9 MB of `document.xml` became 4 KB | **invalid measurement, not a result.** `ConvertOne` alone does not run `corpus-convert.py`'s three post-passes (`_merge_carriers`, `_merge_baselines`, `_page_fit`) — `tools/p2w-bench/FINDINGS/21DEC-MEASURE1-...`. The 4 KB was the missing post-passes, not the patch |
| 2 | `runsOf` → `getFontSizeInPt()` | 212 of 244 documents' bytes moved | `getFontSizeInPt()` is **rounded to a whole point** by PDFBox; the code reads the exact `Tf` precisely to avoid that (`Glyph#sizePt`'s own javadoc). Wrong direction |
| 3 | gate on the text matrix scale, fallback 10 pt | 236 of 244 moved | the fallback changed what the document says: a glyph with `size == 0` emits **no** `w:sz` today, and 10 pt is not nothing |
| 4 | same, no fallback | 236 of 244 moved | the gate itself was wrong: `tp.getTextMatrix().getScalingFactorY()` is text×CTM, i.e. the **page** scale (7.5–44 across the corpus), not the font's. It fired on 236 documents |
| 5 | gate on `sizePt >= 2 * size`, emission only | **242 of 244 byte-identical, 2 moved** (independently re-measured by a second agent: `hash_before.json` vs `hash_after.json`, 244 keys each); 041122 → 671 runs at `w:sz="12"`, LO body text 6.0 pt | LO renders **11 pages against the page's 9** — `01_page_count` refused; and in **Google** the same bytes score **25/47** with `01_page_count` 9 vs **10**, so it takes the primary renderer's refusal count from 0 to 1 as well |
| 6 | + carry the drawn size into `g.size` | LO **29/47**, still `01_page_count` 11 vs 9 | run sizes and line boxes are now consistent and the document still does not fit in 9 pages |

The gate in attempts 5 and 6 is the measurement: `sizePt / size` is **10** on the two account forms and
**≤1.15** on every other document (that is PDFBox's whole-point rounding of `sizePt`, which is why `size` is
the better number there).

## 5. Why nothing landed

**The refusal, on both renderers.** Google refused 0 of 244 and LibreOffice refused 0 of 244 at the start of
this slot. Attempts 5 and 6 make `041122` render at **11 pages against its 9** in LibreOffice, and a second
agent measuring the gated bytes through `probe-docx.sh` in **Google** scored the document **25 of 47** with
`01_page_count` **source 9, render 10** — so the change does not merely fail to help the primary renderer, it
creates the refusal there too, where HEAD passes it at 26 of 47. Landing it takes both refusal counts from 0 to
1, and the final order says Stage A — refusals zero on both renderers — is the only work until it is met. A fix
that trades a refusal for a pixel number is the trade `regress.py` exists to refuse.

The document is a 9-page A4 form whose page holds 47,477 glyphs of 6 pt text in dense tables. At 1 pt it fits
in 9 pages because it is six times too small; at its true 6 pt it needs 11. So the size is right and the
**layout** is what does not fit — row heights, line pitch and cell padding were all tuned on a corpus whose
text was 6× smaller in this document. That is a second, larger change and it is not this one.

## 6. What a later run should do

1. **The measurement is done and it is cheap to re-check**: `all 1408 w:sz == "2"` in
   `/scratch/work/p2w/out/041122-Account_Opening_Form.docx` is the whole of this finding in one line.
2. Attempt 6's patch is in this repo, 99 lines, and it makes the text right. The next attempt should start
   from it and add the fit: `ROW_RUNG_UNDER_TW` / the table row-height path for a document whose cells now
   hold 6 pt text, measured on `01_page_count` **first** and the pixel checks second.
3. **The five Indic-script documents do not move, and that is now measured, not assumed.** A second
   agent converted the corpus at HEAD and again with this gate and hashed `word/document.xml` for all 244
   (`hash_before.json` / `hash_after.json`): exactly **2** documents differ. `40_devanagari_shaping_font`,
   `script-bengali-02`, `script-devanagari-heavy-08`, `script-malayalam-06` and `script-tamil-01` are
   byte-identical, and on both renderers each scored the same before and after — 43/47, 36/42, 40/47, 37/42,
   40/47 in Google and 42/47, 40/42, 44/47, 39/42, 39/47 in LibreOffice, zero checks gained or lost. An
   earlier count of "7 moved" in this run came from comparing against a baseline hash file that still carried
   five documents from an intermediate build; it is withdrawn.
4. **`Account_Opening_Form_Fillable_filled` is the same document defect** — 24 of 47 in Google, `Tf 1`,
   matrix 10, all 47,477 glyphs. One change fixes both, and both are refused by the same page overflow.

## 7. State left behind

The engine is reverted to `bd92cc904b0c3beb`; `benchmarks/DOCX-HASHES.json`,
`benchmarks/DOCX-CHANGED.json` and `benchmarks/gverify-lo/041122-Account_Opening_Form.json` are restored to
HEAD, because each of them was written by a run of an engine that is no longer in the tree. The patch is a
file, not a change.

**Control that made these numbers trustworthy:** the HEAD engine, rebuilt in this sandbox and converting the
whole corpus, reproduces the committed `DOCX-HASHES.json` for **243 of 244** documents
(`very-long-single-column-table` drifts on every build). Every "N of 244 moved" above is measured against that
control, not against a manifest taken on trust.

## 8. This is not a fresh discovery of a random bug — it is the mechanism the 9-page fit rests on

`tools/p2w-bench/FINDINGS/19DEC-041122-REACHES-NINE-PAGES-THE-FIVE-ARMS-19DEC-fixer.md` records the
document reaching **9 pages in Google for the first time in 199 attempts**, and names the mechanism: "the
break paragraph is laid at Google's default 11 pt line box (~14 pt) because its RUN carries no `rPr` while
its paragraph mark declares `sz=2` and `line=1 exact`". `18DEC-THE-DRAWING-RUN-CARRIES-ITS-OWN-SIZE-041122-12-TO-11`
and `18DEC-041122-DECLARES-9-PAGES-AND-EVERY-ONE-HAS-SLACK` are the same fight.

So the `w:sz="2"` this finding is about is load-bearing: at 1 pt the document's 47,477 glyphs fit in 9
pages, and at the page's true 6 pt they do not. That is why attempts 5 and 6 land the text and lose the
refusal — and it is why the next attempt must treat the two as one problem, not two. A run that fixes the
size without the fit will keep reproducing this refusal.
