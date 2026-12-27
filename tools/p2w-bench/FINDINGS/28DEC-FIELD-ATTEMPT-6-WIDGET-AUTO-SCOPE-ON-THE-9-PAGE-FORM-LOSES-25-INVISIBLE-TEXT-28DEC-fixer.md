# 28 DEC — `defect-group-big:field` attempt 6/10: the widget auto scope on the 9-page form loses `25_invisible_text` in Google — REVERTED

**Run:** fixer, 28 Dec 03:0x IST slot · **Row:** `defect-group-big:field` (5/10 -> 6/10) ·
**Outcome: REVERTED** · Engine `0da55b4228fe33c0` (before/after HEAD `04d72245eaacb503`).

## What attempt 5 left, and what this attempt changed

Attempt 5 (28 Dec 00:54 IST, KEPT) put the **ascent box** on the one-sheet form scope:
`DocxWriter.widgetAuto()` = `LINE_MODE == 0 && docWidgets > 0 && docSourcePages == 1`. It cleared
`601_fillable_admission_form` 38/42 -> 42/42 and `checkbox-acroform-08` 39/42 -> 42/42 in Google
(clean 28 -> 30). Its scope withheld the third widget document by name of its sheet count:
`Account_Opening_Form_Fillable_filled` (352 widgets, 9 pages), the one document that still fails
the group's own check `51_field_values` (28 of 142 answers out of their rects).

This attempt removed the one-sheet term — the scope is every widget-carrying document:

    BEFORE  return LINE_MODE == 0 && docWidgets > 0 && docSourcePages == 1;
    AFTER   return LINE_MODE == 0 && docWidgets > 0;

Population: 3 of 244 carry a widget (601 11 widgets / 1 page, checkbox-acroform-08 13 / 1,
Account_Opening_Form_Fillable_filled 352 / 9). The two one-sheet documents are unchanged by the
edit; `word/document.xml` moved on **exactly 1 of 244** — `Account_Opening_Form_Fillable_filled`.

## The measurement

Built engine `0da55b4228fe33c0`; corpus 244/244 converted (2.5 min).

**LibreOffice** (`gverify.py --lo Account_Opening_Form_Fillable_filled`, 47 checks):

| | HEAD | arm |
|---|---:|---:|
| LO checks | 28 / 47 | 28 / 47 (same failing list) |
| `18_displacement` med_dy | -50.6 pt | **-8.7 pt** (n_out 922 -> 879) |
| `51_field_values` render | 112 of 142 | **116** of 142 |
| `23_line_pitch` render | 12.8 | 13.8 |
| `59_shape_anchor` render | 100 | 137 |
| `43_within_10pt_x` | 95 | 93 |
| `44_header_footer` | 12 | 9 |
| `47_margins` render | 29 | 51 |
| share@5px (`p2w.measure_doc`) | 99.02 | 99.02 |

The ascent box does what it did on the one-sheet forms — the LO baseline median comes up 42 pt and
the field-value count rises 112 -> 116 — but the document is 9 pages of hairline-exact paragraphs
whose runs are the 1-pt `w:sz w:val="2"` split (1,766 runs; 382 inside 192 text boxes), and the
construct buys nothing that closes a check while it costs three.

**Google (primary)** — `gh release p2w-widgetscope28dec`, `gcheck.py --suffix ws28`, 1 of 1
measured, 0 refused:

| | HEAD | arm |
|---|---:|---:|
| Google checks | 24 / 47 | **23 / 47** |
| lost | — | `25_invisible_text` |
| gained | — | none |

**Verdict: REVERTED.** Google — the primary renderer — goes 24/47 -> 23/47 and loses
`25_invisible_text` on the document that was the only reason to widen the scope. The document was
not one check from clean either way (23 checks failing at HEAD).

## State after the revert

Engine back at `04d72245eaacb503`; corpus reconverted 244/244; the Google and LibreOffice store
records for `Account_Opening_Form_Fillable_filled` restored to the HEAD records. `gverify.py
--report`: 244 verified, **30 pass every check offered**, 0 refused Google, 0 refused LibreOffice;
Google clean 30 of 244, LibreOffice 75 of 244. The release `p2w-widgetscope28dec` is left as the
evidence of the measured bytes.

`defect-group-big:field` is **6 of 10** attempts, still open (4 left). The group's own check
`51_field_values` still fails on exactly 1 of 244 (`Account_Opening_Form_Fillable_filled`).

## What this attempt proves about the next one

The ascent-box construct is exact for the one-sheet form (attempt 5) and **is not a lever on the
9-page form**: its own doc is the 1-pt `w:sz` split, and both halves of the size fix were already
refused at every dose (font attempts 2 and 3: emission alone takes LO refusals 0 -> 2, the field
scaling alone takes both renderers to 12 pages against the source's 9 — the page count is a
WRAPPING blocker, `0411A-01`). Do not widen the widget scope again; the remaining attempts on this
row have no untried lever in the record.
