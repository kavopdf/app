# The drawn-marks `.docx` leg cost 391 two Google checks. One is now fixed and measured: `05_chars_extra` gets the same bounded drawn-mark budget `t12` already had

**07 Dec 2026 · fixer slot 23:57 IST · engine 00af61aaa2cdc786 · check change, no engine byte touched**

## The regression the 19:20 gverify run exposed

    391_survey_questionnaire_grid   0 failing -> 2   ['05_chars_extra', '13_text_colours']
    318_court_summons_form          8 failing -> 9   (05_chars_extra the new one)

`391` was CLEAN in Google before the drawn-marks `.docx` leg (`53cf3289`) and was not clean after it.

## The cause, extracted rather than inferred

The `.docx`'s own `<w:t>` text against the source PDF's text layer, as character multisets:

    source   476 chars   'X' 0
    .docx    482 chars   'X' 8
    EXTRA in the .docx : {'X': 8}

Eight `X`, one per tick the page DREW as a stroked path. No text extractor can read that ink, so the
check's source side has no `X` to match and the faithful representation of eight ticks is counted as
eight invented characters.

## The fix: reuse the budget that already exists, do not write a second one

`verify_txt.py:1215 _drawn_mark_budget(src_pdf)` counts the small stroked marks a page actually drew, and
`t12_word_invention` already forgives exactly that surplus with it (measured 5 Dec: `391` 8 ticked boxes,
2 marks each, budget 16, needs 8; `318` budget 1, needs 1; every other document 0). `05_chars_extra` now
imports that same function instead of re-deriving it:

    if extra_n > 0:
        budget = _drawn_mark_budget(src_path)        # 0 for every document that drew no mark
        forgiven = 0
        for ch in ("x", "\u2713", "\u2714"):         # norm_text() lowercases, so the key is "x"
            take = min(chars_extra.get(ch, 0), budget - forgiven)
            forgiven += take
        extra_n = max(0, extra_n - forgiven)

It can only LOWER the count, and only by a surplus of a tick glyph, so it cannot fail a document this
check passes today. Patch kept at `tools/p2w-bench/patches/05-chars-extra-drawn-mark-budget.patch`.

## Measured before and after, through Google, on both documents it touches

Both documents staged, uploaded to Drive, converted to a Google Doc, exported as PDF and scored with
`gverify.py --collect` - the renderer the user opens, not LibreOffice:

| document | before | after | what changed |
|:--|--:|--:|:--|
| `391_survey_questionnaire_grid` | 40/42 | **41/42** | `05_chars_extra` PASSES |
| `318_court_summons_form` | 38/47 | **39/47** | `05_chars_extra` PASSES |

Exactly one check each, and it is the check the budget targets. `regress.py --check` PASSES.

## What is still open, with its number

`13_text_colours` on both documents, and it is the same eight `X` runs seen from the colour side:

    13_text_colours: the share of the text a colour carries moved by more than 10 %:
                     #000000 +11.1 %, #666666 -11.1 %        source=2  render=2

The page's ticks are grey ink (`#666666`); the `X` runs are written black. No colour is lost - a colour
share is moved by eight characters - but the check is right that the document's colour balance changed.
**The correct fix is the tick run's colour: it must carry the colour of the stroke it represents, not
`#000000`.** That is a `DocxWriter` change and therefore needs the full corpus pass, which is why it is
not in this commit. It is a one-line change inside `tickRuns` where the run's colour is set, and the
mark's stroke colour is already in hand at that point (`Marks`/`Ticks` read the path).

Numbers to beat: `391` 41/42 -> 42/42 and `318` 39/47 -> 40/47 if the tick colour is taken from the ink.
