# 600 is clean in the .txt. The .docx leg has no instrument, so the gate refuses.

**01 Dec 2026, fixer run 08:18.** Measured, not asserted.

## The change

`PATCHES/ANNOT-SUBTYPE-AND-AP-DEDUPE-01DEC.patch` - one function, `annotationRuns`, in
`PdfToWord.java`:

1. Only `FreeText` and `Stamp` hoist their `/Contents`. Every other subtype (`/Text` sticky
   note, `/Popup`, the markup types) keeps it as a panel comment a reader never paints.
   The allow-list is the one `verify_txt.py` already uses for its source truth.
2. A `FreeText` whose own `/AP /N` already draws its `/Contents` is not hoisted again -
   `drawnByAppearance`, the guard the form-value loop has had since 21 Nov. The page's line
   model is built from the content stream AND every annotation appearance, so the box was
   already on the page, in place, and the hoist put it on the page twice.
3. A `Stamp` is deliberately NOT tested by `drawnByAppearance`: it is case-insensitive and
   the stamp draws `APPROVED` for a caption `Approved`, so the guard would delete a word
   `50_annotation_text` asks for.

## Measured, before and after, on the engine in this tree

| | before | after |
|:--|--:|--:|
| `600` `.txt` checks | 7/8, `t12_word_invention` 83 invented chars | **8/8, 0** |
| `600` `.docx` paragraphs | 14 | 12 |
| corpus `.txt` clean of 214 | **209** | **210** |
| corpus `.txt` worse than baseline | - | **0** |

The four documents still failing the `.txt` are unchanged and are not this class:
`041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled` (t06/t09 are the
CHECK - the reference carries the same 127 U+FFFD it condemns), `601_fillable_admission_form`
(t01, the tick is in the widget `/AP` and ZaDb is absent from `get_page_fonts`),
`Prakashan_Print_Fidelity_Handbook` (t01/t03/t07/t12, two changes needed). Evidence for those
three judgements is in `TXT-REMAINING-4-01DEC.md` (this run's second agent).

## Why it did not land

`regress.py --check` refuses on both halves, and it is right to:

```
ENGINE CHANGED (docx): table measured on a05b20eb05fe0fc8, the tree is ad594630d66a853b
ENGINE CHANGED (txt) : table measured on b030e6edde531cbf, the tree is f0a51628db093e40
google-leg : BLIND - no Google result is newer than the engine source
docx: no document got worse, and no new one joined the debt
txt : no document worse than baseline
google-safe : no construct Google ignores has spread
REFUSED.
```

Every content leg passes. What is missing is an instrument that can score a NEW engine's
`.docx` in Google - blocker 9, unchanged since 28 Nov: the upload call needs an `s3key` the
sandbox cannot mint. `--stamp` would write "measured" over a Google leg that is BLIND, which
is the silent pass the gate exists to refuse. It was not used.

So the patch is in `PATCHES/`, proven on the half that has an instrument, and the `.docx`
half is one upload path away from landing.
