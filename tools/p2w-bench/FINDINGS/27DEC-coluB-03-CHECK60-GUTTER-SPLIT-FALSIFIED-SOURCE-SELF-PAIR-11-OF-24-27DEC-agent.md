# check-60 source-side gutter split — audit

Read-only audit of kavopdf/app at HEAD 5943b28. The change was NOT in the sandbox
(/scratch/work/CS did not exist); the repo was cloned from GitHub and the change
described in the brief was re-applied to that clone for measurement. Nothing was
committed or pushed. gcheck / Google Drive were not called.

## The change, as re-applied (tools/p2w-bench/verify_google.py)

HEAD line numbers:

| what | line |
|---|---|
| `GUTTER = 2.0` | 2842 |
| docstring: "a line is split at any internal gap of GUTTER or more" | 2855 |
| docstring: "The source side is unaffected: a source line's internal gaps are all under 2 pt" | 2861 |
| the split test `if sp["bbox"][0] - group[-1]["bbox"][2] >= GUTTER` | 2898 |
| `columns()` | 2912 |
| `edge()` — widest line + one word of slack | 2945-2986 |
| call sites `columns(src[i])`, `page_lines_t(src[i])`, `page_lines(src[i])` | 3296, 3303, 3328 |
| `page_lines_tf(page_s)` in `_subst_explains` | 3134 |
| over / under legs | 3317-3323 |
| `far` safety net | 3328-3331 |
| `c["60_text_column_right_edge"] = (over, under, ...)` | 3334 |

Threshold variant used: `max(GUTTER, 0.5*max(size_prev_span, size_this_span))`.
Variants (only-left / only-right / min) differ by 10-19 gaps and one document
(30_mixed_font_sizes_one_baseline_txtpos) — see the sensitivity note below.

## 1. Source-side gap census (244 corpus PDFs, all pages)

Within-line gaps between consecutive non-empty spans: **1816** total.

```
gap pt            count
[0.0, 0.5)          721
[0.5, 1.0)           14
[1.0, 2.0)           19
[2.0, 3.0)           38
[3.0, 4.5)          576
[4.5, 6.0)          161
[6.0, 9.0)           42
[9.0, inf)            3
```

Merged by the change (2.0 <= gap < 0.5*size): **714 gaps in 24 documents**
(gap p50 3.62 pt; gap/size p50 0.332 em, p90 0.423 em, max 0.498 em).

Comparison against the line's OWN word spacing (MuPDF word boxes on the same
baseline, median inter-word gap): n=650 measurable, **gap/word-gap p50 = 1.00,
p90 = 1.05, p99 = 2.27, max 3.33**. 17 exceed 2x; all 17 are text-internal
(TOC leader dots, equation operators `F`|`=`, a `✓` glyph before its label, a
form label `A`|`For Individuals and HUF`). None is a column gutter.

Top documents by merged-gap count: eq-inline-01 179, eq-display-02 119,
eq-fraction-03 112, eq-mixed-06 101, eq-integral-04 96, eq-matrix-05 53,
magazine-2col-pullquote-spanning 15, table-of-contents-dot-leaders 11.

The docstring at verify_google.py:2861-2862 ("the source draws each cell as its
own line object ... internal gaps are all under 2 pt") is **false for 24 of 244
documents**. Those 24 are produced word-per-span (the eq-* documents are
LaTeX-style: `F34`, `CMMI10`, `CMR10` spans, one word each, e.g. eq-display-02
page 0 line y=107.0: 13 spans `The`|`following`|`relations`|... with gaps
3.61-3.62 pt at size 10.91 = 0.332 em).

Gaps the NEW rule still splits (>= 0.5 em): 106, in 24 documents. Every
word|word split point (67 distinct) is a boundary between separately placed
items: list numbers (`1`|`In our sample of 2`), table cells
(`Result`|`Unit`, 0.75 em), letter-spaced caps (`APPLIED`|`TO`, 0.55 em), TOC
entry number|title, equation pieces. **No split inside a word.**

## 2. Effect on the source column edge (rs)

Mirrored the code (page_lines / columns / edge) and compared per page:

- 13 documents change; 14 columns where rs GREW, 0 where it shrank,
  69 column cells appeared or disappeared.
- Largest: eq-display-02 left=72.00 rs 128.52 -> 522.86 (+394.34), cols 8 -> 3;
  eq-fraction-03 +379.76; eq-mixed-06 +349.65; eq-integral-04 +330.51;
  script-malayalam-06 +307.01; eq-matrix-05 +265.72;
  table-of-contents-dot-leaders +206.59; eq-inline-01 +198.19;
  30_mixed_font_sizes +105.96; question-paper-marks-right-margin +91.66.

In every one of the 14 the new rs is the right edge of a genuine widest line of
that column (verified by text): eq-display-02 -> "Equations (1) to (5) are
numbered at the right margin ..."; question-paper -> "10. A batch of 500
components is to be produced ...". The old value was a word fragment because
each word was its own box.

## 3. Can it excuse a genuine overrun? — no counterexample found

- A merged box is the union of spans in ONE MuPDF line, so its right edge can
  never exceed that line's ink. rs_new = the widest source line of the column.
- Synthetic overrun (redraw body lines scaled about their left edge):
  sx = 1.00 -> OLD fires (rs 128.52+6+18.65 = 153.17), NEW passes;
  sx = 1.01/1.02/1.03 (render widest 532.6 / 537.1 / 541.7) -> OLD fires, NEW passes;
  sx = 1.05 (550.8) and 1.10 (573.6) -> BOTH fire.
  Source's own max ink on that page = 523.26. The new code's threshold is
  522.86 + 6.0 (RIGHT_OVERRUN, line 2834) + 18.65 (one word, edge() 2945-2986)
  = 547.51 — i.e. the check's pre-existing tolerance, unchanged by the patch.
- prove_checks.mut_column_narrow (prove_checks.py:168-196: redact every body
  line, redraw with the same text and font size under a horizontal morph
  sx=0.72 about the line's left edge, leaving every left edge alone; CASES row
  at prove_checks.py:1383) still fires:
  34_monospace_document OLD (0,1) fire / NEW (0,1) fire.
  eq-display-02 OLD (source=1 over) fire / NEW (render=1 under) fire — fires
  either way, leg changed. question-paper same.
- prove_checks.py end to end with the patched verify_google: control 41/42
  (35_rotation, dirty in both old and new), **60_text_column_right_edge PROVEN**.

## 4. Strictness: yes, it can turn a pass into a fail

Source-against-itself control (same PDF both sides; old vs new verify_google)
on the 24 documents with merged gaps:

- old code fails 60 on 0 of 24; **new code fails 60 on 11 of 24**.
- 10 are the under leg (render=1), 1 is the over leg
  (39_small_caps_letter_spacing, source=1).
- Two of the 11 currently PASS 60 in Google per the stored verdicts
  (benchmarks/gverify): 30_mixed_font_sizes_one_baseline_txtpos and
  39_small_caps_letter_spacing. Ten of the 24 pass 60 in LibreOffice.

Mechanism for the over-leg flip (instrumented probe, 39_small_caps): the source
runs' TEXT keys change (page_lines_tf returns the merged line's text), so
render_columns files a render line into the column at left=93.51 that it did
not file there before: rg 116.19 -> 154.19 against rs 116.19 -> OVER.
The second mechanism is the rs growth itself (under leg) and the third is the
column set: COL_MIN_SHARE (line 2837) is a share of the page's line count, and
merging lowers that count, so `need` drops and clusters that were below the
floor become judged columns (eq-mixed-06 6 -> 14 columns).
One column is lost: checkbox-ticked-06 left=223.95 ("Cheque", 3 lines,
rs 268.81) no longer exists, cols 4 -> 3.

The real render was not measured: the Google exports are not in the repo and
gcheck/Drive were off limits, so the pass->fail rate on the actual render is
**not verified**. The caller's 3-document probe showed 1 gained, 0 lost.

## 5. Sensitivity to the threshold variant

merged gaps / documents: max 714 / 24, right 704 / 23, left 705 / 24,
min 695 / 23. Only 30_mixed_font_sizes_one_baseline_txtpos is variant-dependent.

## Scripts

/scratch/work/gapcensus.py, merged_gaps.py, rsdelta.py, show_cols.py,
dump_page.py, mutation_test.py, col60_probe.py, selfpair.py.
