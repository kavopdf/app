# 47_margins on `380_runbook_terminal_output`: the left edges are 0.25 pt out on all 20 lines, so this is not a margin

**29 Nov 2026, fixer slot 11:00 IST.** Engine `f4ce54f257d15f1c` (unpatched, as at HEAD).
Document: `380_runbook_terminal_output`, 41/42, the only failing check `47_margins`.

## Why this document was picked

It is one of 13 documents in the store that fail exactly one check and that check is **not**
`18_displacement` — the class this slot refuted. `47_margins` is worth 8.6 clean documents by
`classpick.py --leverage`, and two of its failers (`380`, `392_statistical_console_output`) are
console-output documents: one column, no tables, ~20 lines a page. If any margin failure is cheap to
fix, it is one of these two.

## What the check reports

`bash tools/p2w-bench/probe-docx.sh 380_runbook_terminal_output --docx /scratch/work/p2w/out/380_runbook_terminal_output.docx`
→ `41/42 FAIL`, `47_margins source=0.2 render=3`, 19 s. Detail:

```
"47_margins": {"worst_median_pt": 0.2, "worst_unregistered": 3,
               "margin_bad": [], "indent_bad": [{"page": 1, "unregistered": 3, "worst_pt": 3.8}]}
```

So: `margin_bad` is empty (the body margin itself is right), the page median is 0.2 pt, and the failure
is **3 runs "unregistered", worst 3.8 pt**, on a page of 20 lines. `DX_TAIL_MIN = 2` and
`DX_TAIL_SHARE = 0.05`, so the budget on a 20-line page is 2 — the document fails by **one line**.

## What the page actually does — measured independently, not with the check

Left edge of every line and every span, source PDF against the exported Google PDF
(PyMuPDF, `get_text('dict')`), page 1 of 1:

- 20 source lines, 20 render lines, matched pairwise by order and text.
- **Every one of the 20 lines has dx = −0.25 pt.** Two anchors only: source 28.00 / 34.00, render
  27.75 / 33.75.
- **Every one of the 20 spans has dx = −0.25 pt.** No span, mid-line or otherwise, is out by 3.8 pt.
  Fonts are preserved (`DejaVuSans`, `DejaVuSans-Bold`, `DejaVuSansMono` on both sides).
- dy is −2.1 to −3.6 pt on all 20 lines, which is a separate, uniform, vertical question.

There is no left edge in this document that is 3.8 pt from where the source put it.

## What that means

Either (a) the check is charging a run that this extraction cannot see — a span whose ink starts left of
its glyph origin, or a run matched to the wrong source line — or (b) `worst_pt` is being measured on a
different axis than a left edge. Either way:

**No margin, indent or `w:ind` change can fix `380`.** The thing the check names is not the thing that
is wrong. Changing a margin to satisfy a 3-run budget would move 20 correct lines to buy back 1 line,
and the gate would refuse it as a regression on some other document.

`392_statistical_console_output` is the same shape: `source=0.2 render=2` — a 2-run count, also within a
hair of the budget, on the same kind of page.

## This is a lead, not a fix, and it points at the instrument

`verify_google.py:4366-4370` records that this exact shape was fixed once before: a source that writes
`"    (a) Salary"` reports its left edge at the first glyph's origin, so spaces were charged as indent,
and the fix was to measure ink to ink on both sides. `380` is that same shape with the residual reversed
— the render is 0.25 pt *left* of the source on every line, so the pairing must be failing somewhere
the ink comparison does not reach.

The next run on `47_margins` should, before touching the engine:

1. Instrument `verify_google.py`'s registration loop for this one document to print the 3 offending
   runs with their source text, source x, matched render x, and which anchor they were measured against.
   The check has the data; it does not print it.
2. Decide from that printout whether the 3 runs are a duplicate-key mispair (84 of the 111
   `18_displacement` documents carry at least one duplicated upright string on a page, so the key is
   not injective) or a real 3.8 pt ink difference.
3. Only if it is a real ink difference is there an engine change to make.

If step 1 shows a mispair, the fix is an instrument fix and it belongs in a FINDINGS note with the
before/after counts on all 214, not in `app/`.
