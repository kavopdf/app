# Google Verify - Run Report

**Stage: `fix`.** My stage was `measure-google`, and it is now complete: **244 of 244** documents measured through Google, **0 refused** on page count.

## What this run added

The last document on the plan, `very-long-single-column-table`. Staged, uploaded, converted to a Doc in the KavoPDF folder, exported as PDF, and collected in one pass:

- Google Docs **45/47**, LibreOffice **45/47**
- fails `18_displacement` and `44_header_footer` on both renderers

That closed the Google side. Both halves now sit on the engine in the tree, so the LibreOffice backlog is clear too: `--lo-stale` found **0 of 0** stale and re-measured nothing.

## The clean count

Quoted from `truthnow.py`, which derives it on every read:

    TRUTH  clean 27 of 244
    engine 64b0ff96fafdab9b
    measured  1 min ago

Not STALE. This is the number to use.

## Coverage, on the engine in the tree

| renderer | pairs on this engine | pass every check offered |
|---|---:|---:|
| Google Docs | 244 of 244 | 27 |
| LibreOffice | 244 of 244 | 70 |

The pair is the point: LibreOffice honours constructs Google drops, so a check Google fails and LibreOffice passes names the construct.

## Top five failing checks

| check | documents failing |
|---|---:|
| `18_displacement` | 208 |
| `59_shape_anchor` | 75 |
| `04_chars_missing` | 61 |
| `17_matched_runs` | 57 |
| `60_text_column_right_edge` | 55 |

**217** documents still fail at least one check.

## What is next

Stage reads `fix`, which is not mine. The fixer takes one class at a time from this table. I changed no engine code, and nothing got worse: the commit gate passed on both formats and the debt ratchet held.

Results committed to `benchmarks/gverify/` and `benchmarks/gverify-lo/`.
