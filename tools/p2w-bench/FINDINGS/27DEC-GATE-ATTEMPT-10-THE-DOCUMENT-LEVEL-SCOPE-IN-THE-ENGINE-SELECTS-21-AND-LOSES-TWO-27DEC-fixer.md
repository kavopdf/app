# 27 DEC (fixer slot 16:46 IST) — `defect-group-big:gate` attempt 10/10: the document-level scope, built in the engine, selects 21 documents and LOSES two

Stage B, frozen row `defect-group-big:gate`, ledger **9 -> 10 of 10** (the limit). Outcome:
**reverted**. Engine at HEAD `60fe837710dee002`; Google **28 of 244** clean, LibreOffice **75**,
refusals **0 / 0** before and after.

## What attempt 9 left

The 25 Dec arm (`-Dp2w.lineRule=autoflow`) measured on the 44 documents whose first body paragraph
is hairline-exact: 8 Google-clean, 18 gained, 6 lost. The document-level floor scope (attempt 9,
27 Dec) cut the 6 losses to 1: 8 clean, 18 gained, **1 lost — `76_devanagari_table` adds
`47_margins`** (indent clause: 10 unregistered x-pairs, budget 3, worst 9.9 pt; `margin_bad` empty;
no x-bearing byte differs).

## The arm this attempt built

The scope was **implemented in the engine** for the first time (attempt 9 applied it to the arm's
bytes post-hoc): `DocxWriter.write` now probes the document with the construct withheld
(`Ctx.autoFlowOff`), and `docWithholdsAuto(plain)` decides whether the autoflow construct may be
written at all:

* **(a) HAIRLINE FLOW** — every top-level flow paragraph's `w:spacing` is `w:lineRule="exact"`
  with `w:line <= 13`. A paragraph the floor fired on is `lineRule="auto"` and is excluded by the
  same term; so is a document whose flow is already mixed (an exact-big pitch, or an auto
  paragraph the page rewrite wrote).
* **(b) NO MULTI-ROW TABLE** — the document's flow carries no top-level table with more than one
  row. (A table's rows are laid by the grid, not the flow; the engine already treats a table page
  as a different arm.)

The scope is read off the **default construct's own bytes**: the autoflow output is
`lineRule="auto"` on every paragraph and cannot be asked the question (the first build of this
patch asked it there and withheld the construct from all 244 documents — caught by the byte
comparison, not by a test).

Built 7 s; corpus converted 244/244; engine `4433fd05bb6e6b53`. **21 of 244 `word/document.xml`
differ from HEAD** — 226 documents are the product bytes, byte for byte.

## The measurement (Google, primary)

All 21 measured in Google, 0 refused, 21 of 21 scored:

| release | suffix | documents | what it measured |
|---|---|---:|---|
| `p2w-af0-27dec` | `table17-27dec` | 17 | the 17 in the hairline-flow scope with no multi-row table |
| `p2w-docscope8-27dec` | `docscope8-27dec` | 8 | the 8 the floor/table scope alone selects (attempt 9 never measured them) |
| `p2w-docscope7-27dec` | `docscope7-27dec` | 7 | the 7 more the engine's hairline term admits |

| on the 21, Google | HEAD | this arm |
|---|---:|---:|
| documents clean | 0 of 21 | **7** |
| gained a check | — | 12 |
| **LOST a check** | — | **2** |
| unchanged | 9 | 9 |

Newly clean (7): `410_form_xobject_reused`, `413_tagged_pdf_actualtext`,
`414_transparency_softmask`, `415_inline_images`, `601_fillable_admission_form`,
`checkbox-acroform-08`, `checkbox-blank-05`.
(`20_numbered_list_separate_column_txtpos` is clean in the 17 measurement but the engine's hairline
term withholds the construct from it — it has 4 exact-big paragraphs — so it is NOT clean here.)

**The two losses that stop it:**
* `script-mixed-indian-07` 37/42 -> 36/42, **loses `44_header_footer`**;
* `script-telugu-03` 36/42 -> 35/42, **loses `34a_span_size_match`**.

Both were among the 7 the engine's hairline term newly admitted (never measured before this run).
A third document, `script-bengali-02`, is unchanged (36/42) and `417_rotate180_and_mirrored` is
unchanged (41/42).

## What this proves

* The document-level scope IS expressible in the engine (`Ctx.autoFlowOff` + a probe pass; the
  withheld pass is byte-identical to the product build; 226 of 244 documents untouched) and the
  17-document set measured in attempt 9 reproduces exactly: 7 clean, 0 lost on it.
* **The scope is the problem, not the construct.** Every term that widens the scope past the
  measured 44-document population picks up a new loser: the floor+table scope alone admitted 8
  more and lost `334_patent_document` (`59_shape_anchor`) and
  `product-catalogue-code-left-right` (`43_within_10pt_x`); adding the hairline term removed those
  two and admitted 7 more, losing 2 again. The one document that survived every narrowing is the
  measured population itself — a scope fitted to a measurement, not a mechanism.
* **No document gets worse** forbids it: reverted, `DocxWriter.java` and the store restored to
  HEAD, engine rebuilt at `60fe837710dee002`, corpus reconverted 244/244, `gverify.py --report`
  28 of 244 clean, LO 75, refused 0/0.

## Row state

`defect-group-big:gate` **10 of 10 — the limit. No attempt landed in ten.** The row closes the
only way left: its attempt limit. What is left for whoever reopens it is NOT a scope: the construct
itself moves `76_devanagari_table`'s `47_margins` pairing (and two `script-*` documents' checks)
by a mechanism no term in the document's own bytes separates from the 7 winners.
