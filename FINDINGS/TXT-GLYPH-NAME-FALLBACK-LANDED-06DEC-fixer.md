# t07 on the eq-* documents: the source side now reads a code through the font's own glyph name

06 Dec 2026, fixer slot 21:59. **LANDED** on a full-corpus re-measure: 5 better, 0 worse, 239 same
of 244. `.txt` clean 229 -> 233.

## What was wrong

`eq-integral-04` draws ∫ ∑ √. The `.txt` holds them. The source side said `Z` `X` `p`, and charged the
writer for four invented symbols. CMEX10/CMSY10/CMMI10 carry a **partial** `/ToUnicode`: the codes that
draw integral, summation and radical are simply absent, so the extractor has nothing to report.

The font says what those codes are, in its own cleartext `/Encoding` array:

    /Encoding 256 array
    dup 90 /integraldisplay put
    dup 112 /radicalbig put
    dup 88 /summationdisplay put

and the published PDFBox glyph list (`additional.txt`, 152 entries, the same list PDFBox merges into its
default) resolves `integraldisplay;222B`, `summationdisplay;2211`, `radicalbig;221A`,
`vextendsingle;2223`. That is exactly how the writer resolves them - through the glyph NAME - which is
why the `.txt` was right and the source side was wrong.

## The rule, and why it is a rule

> A code the CMap did not map is read through the glyph's name: the font's `/Encoding` names the code,
> and the published glyph list resolves the name. A name that resolves to the code it already is leaves
> the character alone.

Keyed on the **font**, never on a document. It cannot move ordinary text: a Latin face names its codes
the way they already read (`/A` -> A, `/comma` -> comma), so the substitution is empty. It fires only
where the declaration and the font disagree.

## The measurement

Full corpus, `restamp_txt.py --run --force` (244 of 244 scored in 70 s), against the published table:

    compared 244   better 5   worse 0   same 239

    eq-integral-04     t01+t07+t12 fail -> CLEAN
    eq-mixed-06        t01+t07+t12 fail -> CLEAN
    eq-inline-01       t01+t07+t12 fail -> t01 only
    scan-form-shadow-06  fail -> CLEAN   (stale row: clean already, table was measured before the OCR sidecar)
    scan-receipt-07      fail -> CLEAN   (the same)

`eq-matrix-05` is unchanged: its 44 `∣` come from a face whose encoding this pass does not reach.
Character-level check on `eq-integral-04`: source and `.txt` multisets are now identical ({} vs {}).

## Two traps, both measured

**The finding's premise was wrong for the trace.** It predicted the glyph walk returns `chr(90)='Z'`.
Measured: the trace returns **U+FFFD** for those codes; the `Z` lives in the **declaration**, not in the
trace. The first implementation therefore decoded nothing at all (`from_names=0` on all four files).

**A one-character key in a flat string lands on the wrong occurrence.** Re-keying the span to the
declared `'p'` made `declared_page.find()` jump to an unrelated letter and duplicate a line of
`eq-inline-01`. The substitution is now made at the **ordinal among non-whitespace characters**, which
is the one ordering both readers agree on, so the cursor is never consulted and the layout is untouched.

## The txt gate is stale, and it says so by failing on HEAD too

`regress-txt-gate.sh` reports **179 regressed of 244** - with this change AND with the pristine checker
reverted to HEAD, **the same 179, the identical document set** (measured both ways, this run). The gate
compares against `txt-gate/baseline.json`, recorded before the recent `TxtWriter` landings; it no longer
describes the engine, so it cannot see this change and cannot refuse it either. That is the same defect
`GOOGLE-SAFE-MARK.json` carried twice: a baseline that does not name the engine it measured.
**The next run should re-record that baseline** (`--baseline-from-txt` over a full conversion on HEAD).

## Files

    tools/p2w-bench/verify_txt.py            _font_code_names, _declared_span, _apply_named_codes
    tools/p2w-bench/glyphlist-additional.txt the published PDFBox list, Apache-2.0, unmodified
