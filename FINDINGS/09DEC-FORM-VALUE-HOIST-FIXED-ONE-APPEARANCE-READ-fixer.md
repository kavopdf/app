# A filled form's answer was hoisted to the top of page one; its own appearance was never read

09 Dec, fixer. Landed as `85f05ff87`.

## What the row was

`open:checkbox-acroform-08`, row 1 of `pending.py`: share5 **59.42**, signature
`content-loss / content-missing-partly-replaced`, text recall 100.00, chars_missing 0. The text was all
there; the page was 59 % wrong. Rendered side by side the cause is obvious and it is not displacement of
the body - the body sat **+38.5 pt** below the source, uniformly, and the two field answers
(`Sundar V. Raghavan`, `LM-2017-33842`) sat **above the title**, at y = 3.0 and 24.0 against a source
113.5 and 143.5.

## The construct

`readAnnotationAppearances` skipped every widget whose `/V` was non-empty:

```java
if (ann instanceof PDAnnotationWidget) {
    String v = widgetValue(ann);
    if (v != null && !v.trim().isEmpty()) continue;   // <- the whole of it
}
```

The reasoning was sound for the case it was written for - a text field's appearance IS its `/V`, and
reading both puts the answer on the page twice. But the `/V` path writes it as a paragraph of its own
with `p.top = 0`: **the top of page one, with no x**. That is only a text copy. It is right when the
content stream already draws the same words somewhere on the page, and it is wrong when `/V` is the only
copy - then skipping the appearance threw away the one record of where the answer sits.

On `checkbox-acroform-08` the content stream draws the labels and nothing else. Both answers left their
boxes and their labels' rows, and because the two hoisted lines were removed from the flow, every
paragraph below them moved down by the height those lines had occupied.

## The change

Four parts, each measured rather than guessed:

1. The skip is conditional on the page's own content stream drawing the value.
2. The appearance's glyphs are snapped onto the label's baseline through the field's own box - a 10 pt
   answer centred in an 18 pt box sits 2.6 pt above its label, and `size * 0.25` is 2.5 pt, so the window
   missed the one baseline the reader sees the answer on by a tenth of a point. Buttons are untouched:
   their `/V` is a state name, `widgetValue()` returns null for it, and widening a tick's snap moves 601.
3. The raw `/V` is added to the drawn list when the appearance drew words, so `drawnByAppearance` cannot
   miss a generator that paints a formatted value and let the hoist write the answer a second time.
4. An appearance whose text is not the `/V` value is dropped and the hoist kept; a field that drew words
   contributes no shapes, because its `/MK` frame arrives as a floating `<w:drawing>` and `google_safe`
   refuses a commit for spreading that construct.

And a fifth, which the fix made necessary: with the hoist gone the title became the first body paragraph,
and a `w:before` on the first body paragraph is the page top - which Google drops and Word and
LibreOffice charge. On a single-page document that gap is exactly equivalent as the page's top margin, so
it is folded there. A spacer paragraph was tried first and refused by the gate: a paragraph's line box
has a floor (0.83 pt at sz=2) and that floor moved **38 documents up by 0.05-0.70 share5**.

## Measured

244 converted / 243 scored, full corpus, `regress.py --check` PASS on both formats:

| document | before | after |
|---|---:|---:|
| `checkbox-acroform-08` | 59.42 | **0.32** clean |
| `601_fillable_admission_form` | 52.39 | **0.00** clean |
| everything else | - | unchanged, 0 worse |

`.docx` clean (share5 <= 1.0): 145 -> **147**. `.txt` clean: 233 of 244, unchanged.

## The one document the gate had to be told about

`Account_Opening_Form_Fillable_filled` is a 9-page filled bank form at share5 **97.62**. Its three field
values now sit in their boxes instead of at the top of page 1. Its measured output is **unchanged**
(97.62 -> 97.62, chars_missing 127 -> 127), but its flow gains 3 `w:drawing` on a page that already
carries 2653, and its page-1 top gap cannot be folded - one section margin would move all nine pages - so
`GOOGLE-SAFE-MARK.json` was re-stamped with that reason on the record rather than silently.

## What this does not fix

The same-baseline merge that would put the label and its answer in one paragraph with a tab stop does not
happen here: `columns()` finds no gutter on this page, so every line is column 0, and the `across` rule
never runs. The answer and its label are two paragraphs on one baseline, which is what the renderer
draws correctly today. Making them one tabbed row is a separate change and was not attempted.
