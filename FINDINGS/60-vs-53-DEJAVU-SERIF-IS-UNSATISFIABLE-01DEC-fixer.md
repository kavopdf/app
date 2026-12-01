# 60_text_column_right_edge and 53_embedded_faces cannot both pass on a DejaVu-drawn document

**Measured 01 Dec 2026, fixer slot 16:59–18:29 IST. Engine `2d7332b40254490c` (unchanged; no engine
byte was kept this run).**

## What was asked

`60_text_column_right_edge` fails 48 of the 206 scored documents and is the largest class that no
finding had root-caused. Five documents fail **only** it:

    302_radiology_report, 313_power_of_attorney, 316_contract_with_schedules,
    321_auditors_report, 370_offer_letter

## The page, the engine, the renderer

All three were read on `302_radiology_report`, a one-page document.

**The page.** The widest body line is
`cerebellum and brainstem are unremarkable. The sella is partially empty. Paranasal sinuses`,
drawn from x = 34.00 to x = **543.74 pt** at 8.5 pt in **DejaVuSerif**.

**The engine.** `word/document.xml` carries `w:rFonts w:ascii="DejaVuSerif"` on that run.
`faceName()` (DocxWriter.java:7525) maps the PDF's PostScript names onto a face a reader has, and
its `BASE14` table covers Liberation, Arial, Times and Courier — **but not DejaVu**. So the name
`DejaVuSerif` goes into the .docx whole.

**The renderer.** Google Docs has no DejaVu face and substitutes **Arial**, a sans face 14–15 %
narrower. The same line rendered from 33.75 to **475.60 pt** — 68.1 pt short — and the check fired
`under` with rs = 543.74, rg = 475.60, slack = 32.68, under-threshold 503.05.

## The candidate fix, and what it costs

Renaming the family in the .docx and nothing else, then rendering in Google Docs:

| family written | widest body line | vs the page's 543.74 | `60` |
|:--|--:|--:|:--|
| `DejaVuSerif` (engine's own) | 475.60 | −68.14 | FAIL |
| `Georgia` | 472.94 | −70.80 | FAIL |
| `Noto Serif` | 510.55 | −33.19 (inside the 32.68 slack) | **PASS** |

`Noto Serif` is the only one of the three close enough, and it is in Google Docs' own font list.
Implemented as a `BASE14` entry `dejavuserif → Noto Serif`, built, corpus converted, gate PASS on
both legs (docx no document worse, txt 210/214 unchanged, google-safe clean), committed `5869af4e`.

## Then the engine's own output was measured in Google, and the fix moved the failure

    before  41/42  fail 60_text_column_right_edge
    after   41/42  fail 53_embedded_faces

`60` passes. `53_embedded_faces` now fires. It is not a package problem and a `word/fontTable.xml`
cannot fix it: `docx_faces()` (verify_google.py:4773–4834) opens **only** `word/styles.xml` and
`word/document.xml`, and the check (2105–2215) requires that for every family the **source PDF drew
with**, the .docx carries ≥ 25 % of that family's characters under the **same normalised name**.
`SAME_FACE` (4566–4643) is the only place a rename is forgiven, it holds six pairs, and 4576–4581
records that a `dejavuserif → timesnewroman` entry was deliberately removed because DejaVu Serif is
21.4 % wider than Liberation Serif.

So the two checks ask for opposite things about the same run:

* keep `DejaVuSerif` → `53` passes, Google renders 15 % narrow, `60` fails.
* name a face Google has → `60` passes, the name no longer matches the source's family, `53` fails.

**No engine byte can satisfy both.** This is the instrument, not the engine: `60` is measuring the
consequence of `53`'s requirement.

## Correction to this run's own first reading

The `Noto Serif` hand-edit first scored **42/42 PASS**. That score was taken with
`verify_google.py <src> <export> --docx ...` **omitted**, and line 2164 sets
`c["53_embedded_faces"] = (len(s_fa), 0, True)` when `--docx` is absent — a vacuous pass. The 42/42
was an unmeasured check, not a clean document. Re-scored with `--docx` it is 41/42. Any future
"a font rename made it clean" claim must be scored through `gverify.py --collect`, which always
passes `--docx`.

## What would fix it, and what would overturn this

The instrument side, in the direction the file already established for Liberation: admit
`dejavuserif → notoserif` (and the sans pair, if it is measured) to `SAME_FACE`, with the width
measurement above as the stated reason, then re-measure the five solo-60 documents plus the 43 that
carry `60` with another check. That is an instrument change and needs the same before/after on the
same renders, which this slot did not have.

What would overturn it: a face that Google Docs has **and** whose name `53` accepts as the source's
family. Since `SAME_FACE` is a closed list, that can only be `dejavuserif` itself — which Google
does not have.

## Reverted

The engine change is reverted in the tree. It does not make a document clean, and `53` newly firing
is unmeasured on the other 213 documents, so leaving it in the corpus would be an unmeasured Google
risk. The measurement is the deliverable, not the byte.
