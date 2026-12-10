# An unsized run makes every tabbed line taller in Google, and the page footer spills

**10 Dec, fixer. MEASURED, NOT LANDED.** Google page-count refusals go **57 -> 47** with this
construct: ten documents move from "rendered onto 2 pages" to "rendered onto 1", and no document is
refused that was not refused before. Both numbers are measured, not inferred - 244 of 244 rendered
through Google Docs and compared against the source PDF's own page count.

**It does not land in this form, and that is the finding.** The same change costs four documents one
or two of Google's 42 checks, and `regress.py --check` refuses a commit that makes a document worse in
the renderer the user opens. The revert is `04fd26cbf`; the mechanism below is proved and stays here
so the next run does not have to derive it again.

## What was wrong

The tabbed-row writer emitted its separator run with **no `rPr` at all**:

    <w:r><w:t xml:space="preserve"> </w:t><w:tab/></w:r>

A run with no `rPr` inherits `docDefaults` - and this writer's `docDefaults` is `sz=22`, i.e.
**11 pt**. A line box is sized by its TALLEST run, so every tabbed row was laid at the height of an
11 pt run instead of the row's own type. The excess is one sign on every such line, so it
accumulates down the page, and the block the engine placed at the page foot - the footer - is
pushed onto a second sheet. That is the whole defect: a one-page document that opens as two.

## The measurement that proves it

One probe document, six identical paragraphs per arm, 9 pt type,
`w:line="240" w:lineRule="auto"`, `w:before=233` tw, rendered through Google Docs:

| arm | pitch |
|---|---:|
| bare `<w:tab/>` run, no `rPr` | 23.15 pt |
| no tab at all | **22.00 pt** - the pitch the page drew |
| tab run, Arial 9 pt | 23.15 pt |
| tab run, DejaVu Sans 9 pt | 23.15 pt |

The 1.15 pt excess is exactly `1.15 em x (11 pt default - 9 pt row)`, and it is **face-independent**
- which is what identifies it as the default SIZE and not a substituted face's metric.

Three other hypotheses were measured and **refuted** before this one, each with a probe:

* `w:docGrid linePitch="360"` (Google honouring an 18 pt grid): removing the `docGrid` entirely from
  351_omr_answer_sheet and 17_three_column_widths_txtpos changed nothing - row pitch stayed 17.6 pt
  and the second page stayed.
* `lineRule="exact"` not implemented: it IS implemented, as `laid = max(exact, 1.15 x size)`. An
  exact box above the natural height is honoured to 0.00 pt (20.00 pt at `w:line=400`, 10 pt type);
  a hairline below it is clamped to the natural height.
* Google's `auto` line height not being `1.15 em`: it is exactly `1.15 x size` at every size probed
  (7, 8, 9, 10, 11, 12, 14, 16, 20 pt).

## The change

`DocxWriter.flowRow()` gives the tab run the row's own size, which it already computes as the
tallest run across the row's columns:

    int tabSz = Math.max(1, Math.round(size * 2f));
    <w:r><w:rPr><w:sz w:val="tabSz"/><w:szCs w:val="tabSz"/></w:rPr><w:t> </w:t><w:tab/></w:r>

Because `size` is the tallest run in that row, the declaration can never raise a line above the text
it holds. It is a general rule, not a rule for these ten documents.

## What it costs, which is why it is not landed

Four documents lose one or two of Google's 42 checks, measured on the same 244-document pass:

| document | before | after | checks lost |
|---|---:|---:|---|
| `28_value_overflows_cell_txtpos` | 39/42 | 37/42 | `43_within_10pt_x`, `60_text_column_right_edge` |
| `305_vaccination_certificate` | 38/47 | 37/47 | `60_text_column_right_edge` |
| `373_leave_application_form` | 45/47 | 44/47 | `59_shape_anchor` |
| `71_invoice_space_aligned_no_rules` | 41/42 | 40/42 | `26_text_overlap` |

Narrowed once and measured: keep the space run at the document default and size only the tab run. That
restores all four documents and **loses all ten page-count fixes** - the line height and the x position
are coupled through that one run, so the narrow form is a no-op. The two constructs are not
independently tunable.

## The next rung, and it is a gate rather than a constant

The sized run should fire only where the accumulation would overflow the page. The engine already
predicts that: `flowRow` adds `googleLineExcessTw(size)` into `ctx.googleExtraTw` for exactly this
reason. Gating the sized run on that budget fires it on the ten documents whose pages fill to the foot
and leaves the four - which are not page-refused - byte-identical to HEAD. That is the same "only where
it repairs" idiom the pitch rung already uses at `rungRepairs()`.

## What it fixes when it fires

Fixed (page count now matches the source): `17_three_column_widths_txtpos`,
`21_form_labels_x60_values_x300_txtpos`, `301_lab_report_panel`, `343_air_waybill`,
`351_omr_answer_sheet`, `48_form_coloured_border_coloured_values`,
`bank-statement-horizontal-rules-only`, `boq-horizontal-rules-only`, `delivery-challan`,
`question-paper-marks-right-margin`.

Newly refused: **none**.

Full-corpus pixel measure on the new engine: `RANKING.csv` 243 of 243 scored, no document worse
against the frozen debt (`regress.py --check` PASS).

## What this does NOT explain, and the next rung

47 refusals remain, and the same tab mechanism is not their cause - most of the survivors have no
tabbed rows at all (`07_stamp_over_table`, `08_two_overlapping_stamps`, `362_price_list_dense`,
`newspaper-2col-fullwidth-headline`). Their spilled page carries the page footer too, so the shape
of the defect is the same and the accumulation is somewhere else. The next probe should be one of
those documents, measuring the per-line drift against the source the way
`17_three_column_widths_txtpos` was measured here.
