# 26 DEC — `defect-group-big:margin` attempt 8/10: the lead-tab stop on the paragraph's OWN first run moves 10 documents, gains 3 checks, loses 2 and breaks a Google-clean document — REVERTED

**Run:** fixer, 26 Dec 18:5x IST slot · **Row:** `defect-group-big:margin` (7 → 8 attempts, tally 9/10) ·
**Outcome: REVERTED**, engine back at `658d89848a3cca19`, corpus 244/244, `regress.py --check` PASS.

## What was tried (the guard attempt 7 left as its own falsifier)

Attempt 7 landed the lead-tab stop for a run that opens with whitespace and has `i > 0`
(`FINDINGS/26DEC-MARGIN-ATTEMPT-7-...-26DEC-fixer.md`). Its stated falsifier: "the lever's own guard is
the thing to attack next: it fires only on a run that opens with whitespace (`i > 0`, `lead > 0`)."

This attempt attacks exactly that:

* the outer guard loses `&& b.runs.size() > 1` (a single-run paragraph can open with spaces too);
* for `i == 0` the floor is **0.5 pt** instead of `max(before*0.5, 1.0) * max(1, maxSize)` — there is no
  earlier run to measure an advance from, and the pen IS the paragraph's `w:ind w:left` exactly, so the
  only requirement is that the stop sits ahead of the pen at all. `i > 0` keeps the expression it had.
  (A first build that kept the 1-em floor at `i == 0` moved **0 of 244** documents.)

Probe (a temporary `-Dp2w.debugLeadTab=<file>` writer, removed before the arm was built): **62**
paragraphs in the corpus have a first run that opens with whitespace — 53 single-run not in a column,
6 single-run in a column, 3 multi-run in a column; **39** qualify under the guard.

Built engine `ff8ea754e8e870c1`, corpus converted 244/244 (3.4 min);
`corpus-changed`: **10 of 244** `word/document.xml` moved.

## Measured (Google: `gcheck` release `p2w-leadtab0-26dec`, suffixes `lt0a26` / `lt0b26`, 10 of 10 scored, 0 refused)

| document | Google HEAD → arm | what moved |
|---|---|---|
| `380_runbook_terminal_output` | 37/42 → **39/42** | +`47_margins` +`59_shape_anchor` |
| `392_statistical_console_output` | 39/42 → **40/42** | +`47_margins` |
| `71_invoice_space_aligned_no_rules` | 40/42 → 40/42 | +`26_text_overlap`, **−`43_within_10pt_x`** |
| `script-mixed-indian-07` | 37/42 → 36/42 | **−`43_within_10pt_x`** |
| `26_footnote_marker_bottom_note_txtpos` | **42/42 → 41/42** | **−`18_displacement` — a Google-CLEAN document lost a check** |
| the other 5 | unchanged | |

Net: **+3 checks on 2 documents, −2 checks on 2 documents, and one document that passed every check
now fails one.** `26_footnote_marker_bottom_note_txtpos` was clean in Google (42/42) and is the first
document this row's lead-tab lever has broken. The rule "no document gets worse" refuses the arm on
its own, before the count.

## Verdict

The i==0 form is NOT inert (10 documents move, 3 checks gained) but it is a net loss and it breaks a
clean document. **The lead-tab lever stops at the i>0 form that landed**; the `b.runs.size() > 1` clause
was load-bearing, and the i==0 population (39 paragraphs, 10 documents) is a documented dead end.

## State left in the tree

DocxWriter.java reverted to HEAD; engine `658d89848a3cca19` rebuilt; corpus 244/244 reconverted;
`benchmarks/gverify/` and `benchmarks/gverify-lo/` restored to HEAD (the 10 arm records reverted);
`corpus-changed.py --record` → 0 changed; `regress.py --check` **PASS**; `gverify.py --report` 0 refused
both gates, Google clean 28, LO clean 75.
