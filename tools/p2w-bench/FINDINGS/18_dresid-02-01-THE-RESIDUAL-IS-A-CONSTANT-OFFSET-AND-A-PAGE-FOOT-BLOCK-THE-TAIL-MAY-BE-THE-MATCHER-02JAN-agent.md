# 02 Jan — the residual on the 44 solo-`18_displacement` documents: a constant page offset, a page-foot block, and a tail that may be the matcher

Sub-agent `18_displacement/resid-02`, 02 Jan 2027, on the 44 `.docx` whose only failing Google check is
`18_displacement` (the same set the ceiling finding used). Read-only: no repository file was changed.

## 1. The shape of `dy` across the stored out_runs

Two readings, and they disagree — the second one is the one that is right.

* **From the stored numbers alone**: 7 uniform page shifts, 9 ramps, **28 "scatter"** (a few runs far
  above a tight plateau).
* **Position-verified** (each out_run matched to its source span in the PDF, restricted to texts that
  occur once in the docx, n=42 docs with ≥4 anchors): **30 ramps** (|ρ(dy, y)| ≥ 0.7, per-row step
  ≥ 0.15 pt), 6 uniform, 6 scatter, 2 unclassifiable.

The 28 "scatter" documents are not scatter. **Every member of the apparent "head" is a run whose text
is repeated in the document** (a table-cell value: `₹`, `X`, `INNSA`, `Diesel`, `Pass`, `Nos`,
`Chakan`). For all 30 such runs in the 10 worst documents, `dy_reported − dy_true` is an **integer
multiple of the table row pitch**, to within 0.48 of a pitch. Example: `341_shipping_manifest`,
`INNSA`, reported 328.3 = 29.3 + 23 × 13.00 pt exactly.

**Mechanism (from the code, `verify_google.py::_match`, ~line 2502).** `_match` pairs a source run with
the **nearest unused** render run of the same normalised text, greedily, in the order the source runs
are visited (`for i, a in enumerate(sa)`). Where a text occurs in many rows, "nearest" is the nearest
*occurrence*, not the same row, so the reported `dy` is the true displacement wrapped modulo the row
pitch — and, once the near occurrences are used up, a later source run is paired with a far one and
the reported `dy` is inflated by whole pitches (the 328.3 above). **This is a measurement defect in
the matcher, not a displacement of the page.**

## 2. The dominant residual term after the staircase

A **constant vertical offset of the whole page's content**: fitted `dy(y_top)` median **+5.5 pt**
(IQR 0.2–13.0, range −32.1 to +23.6). It does not grow down the page — the growth is the staircase
(median measured 0.51 pt/row against the predicted `w:trHeight` staircase 0.67 pt/row, mean |error|
0.24 pt/row, 31 docs with ρ ≥ 0.7).

Two exceptions: `73_marksheet_subject_marks_grade` has a negative ramp (−0.64 pt/row); and
`402_calendar_month_grid`, `insurance-policy-schedule`, `table-inside-two-column-page` have no
monotone trend.

## 3. Where the genuinely worst runs sit (top 5 of the 10 largest worst_dy)

| location | runs | of which |
|---|---:|---|
| **foot of the page** — trailing body paragraph block at 89–97 % of page height, in the docx the body paragraph(s) after the last table | **15** | all genuinely displaced, dy −82.7 to −191.5 pt |
| table interior, duplicated cell text | 30 | reported dy inflated by whole row pitches; true dy there +4 to +37 pt |
| table interior, unique text | 5 | dy +6.5 to +14.6 pt, matches the in-flow fit |
| foot of a table as such | 0 | — |

Not one of the 50 runs is in a Word header or footer, and none follows a page break or a drawing.
Full 50-row list: `tools/p2w-bench/18disp-top5-locations-02JAN.csv`.

So the tail is three things: (i) a real **page-foot trailing block** (negative, −83 to −192 pt — the
docx closes the 100–190 pt page-foot gap); (ii) a real **page-level constant offset** (+5 to +30 pt);
(iii) **the matcher artifact** on repeated cell text.

## 4. What this says for the next run — and what is NOT new

* The staircase is **not** the lever: its ceiling is **0 of 44** per-row (see
  `18_drowstair-01-ROW-STAIRCASE-CEILING-IS-0-OF-44-PER-ROW-02JAN-agent.md`; 1 by the crude
  whole-document subtraction, 3 sign-aware — all upper bounds). This closes the "Google table-row
  pitch law nobody has measured" that the 02 Jan ceiling finding left open.
* **The matcher artifact is real but it is NOT the cause of failure.** `_match` pairs a source run to
  the nearest unused render run of the same normalised text, greedily — no distance gate and no
  same-line test — so a repeated cell value reports `dy` wrapped by whole row pitches (341's `INNSA`
  328.3 = 29.3 + 23 x 13.00). This was already found on 31 Dec
  (`18_dA-93-RUN-PAIRING-IS-NOT-THE-CAUSE-47-OF-47-REAL-31DEC-agent.md`), which proved **47 of 47
  solo documents fail regardless of pairing**: in every one the failure is carried by runs whose text
  occurs exactly once on the page (45 by the tail clause on unique text, 2 by the count clause on
  unique text alone). So an optimal assignment would clean up the reported tail and change no
  verdict. **Do not spend a run on it.**
* The page-foot block is real and already named: the trailing body paragraph block at 89-97 % of page
  height, −83 to −192 pt (the 31 Dec finding's `Page 1 of 1` / signature-block rows at −142 to −191).
* What is left, measured: a **constant page offset of +5.5 pt median** (IQR 0.2-13.0) on top of the
  staircase — a whole-page shift, not a ramp, and smaller than any single declared line.
