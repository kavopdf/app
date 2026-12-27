# 27 DEC (fixer slot 22:59 IST) — `defect-group-big:field` attempt 4/10: the form-widget scope for the auto line box clears BOTH form documents in Google and the share@5px ratchet refuses it

Stage B, frozen row `defect-group-big:field`, ledger **3 -> 4 of 10**. Outcome: **reverted**.
Tree at HEAD engine `60fe837710dee002`. Before: Google clean 28 of 244, LO 75, refusals 0/0.

## The arm (a scope never measured before)

Every earlier autoflow scope was a byte-shape term (the 44 hairline-exact docs, the tight guard, the
pitch cap, the document-level floor scope, the engine-side hairline+no-multirow-table scope). None
was a FORM-WIDGET term. Change:

* `PdfToWord.Report.widgets` counts `PDAnnotationWidget` annotations in `readAnnotationAppearances`;
* `DocxWriter.docWidgets` is set in `write()` beside `docSourcePages`;
* `autoFlowLines()` returns true when `LINE_MODE == 0 && docWidgets > 0 && docSourcePages == 1`
  (the auto construct, DEFAULT ON, on a one-sheet document that carries form widgets).

Population measured over the 244 corpus PDFs: exactly 3 documents carry a widget —
`601_fillable_admission_form` 11 widgets / 1 page, `checkbox-acroform-08` 13 / 1,
`Account_Opening_Form_Fillable_filled` 352 / 9 (withheld by the one-sheet term).
`word/document.xml` moved on **exactly 2 of 244** against the store's docxml
(601 `3d345e0f` -> `62385b2d`, checkbox `b73ace93` -> `8fde38c6`); the other 242 byte-identical.

## The measurement

Built engine `b35e87e2997a956a`; corpus 244/244 converted; score-slice 243/243; txt restamp 244
scored (0 newly clean, 0 newly failing, 244 unchanged).

Google (`gcheck --tag p2w-widgetscope-27dec --suffix widgetscope27d`, 2 of 2 measured, 0 refused):

| document | HEAD | arm |
|---|---:|---:|
| 601_fillable_admission_form | 38/42 | **42/42 newly clean** |
| checkbox-acroform-08 | 39/42 | **42/42 newly clean** |

Google clean **28 -> 30 of 244**. LO: 601 42/42 unchanged, checkbox 41/42 (14_filled_shapes)
unchanged, LO clean 75.

## Why it does not land

`regress.py --check` reads **2 REGRESSION(S)**: `601_fillable_admission_form` share@5 **0.00 ->
1.86** and `checkbox-acroform-08` **0.32 -> 0.84**. The auto box moves the flow lines the
hairline-exact box had placed at the page's own y. A check gained is not worth a document getting
visually worse: **reverted** — engine back to `60fe837710dee002`, corpus reconverted 244/244, the
two Google and LO store records and the tables restored from HEAD, `regress.py --check` PASS,
gverify 28 / 75 / 0 / 0.

## Two pipeline facts this run found

1. **A kept engine change landed today without re-scoring RANKING.csv.** The 5 `eq-*` share@5px
   deepenings this run's full 243/243 re-score surfaced (eq-display-02 59.82->59.87, eq-fraction-03
   57.10->57.24, eq-inline-01 33.01->33.09, eq-integral-04 58.59->58.73, eq-mixed-06 70.67->70.74)
   are the Computer Modern style-name change kept 19:19 (font attempt 6, engine 60fe...), not this
   arm. A kept change must re-score the table in the same run or the next run's gate refuses it.
2. **`gcheck.py` does not create or upload the release assets.** Three calls failed with
   `GOOGLEDRIVE_UPLOAD_FROM_URL ... Failed to download f...` before the run did
   `gh release create <tag>` and `gh release upload <tag> <docx>` by hand. The tool should do both.
