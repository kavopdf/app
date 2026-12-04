# `pending.py` counted 14 closed rows as work — the 42-set verdict is a verdict

**04 Dec 2026, fixer slot 16:05. Instrument change, no engine change. Engine `ffc0602ac3221d26`.**

## The measurement

The 66 share5 regressions in `pending.py` all carry a Google verdict **on this engine** (checked, 0
stale). Splitting them by that verdict:

| | count |
|:--|--:|
| clean in Google on this engine (every check offered passed) | **12** |
| failing at least one check | 39 |
| `page_count_refused` (a defect of its own) | 15 |

Of the 39 that fail, **12 fail exactly one check** and 27 fail two or more.

So 12 of the 66 rows are closed by a measurement already in the store: the document is clean in the
renderer the user opens and only the LibreOffice `share5` rose. `pending.py` labelled 7 of them
`regression-proxy` and left 5 in the work list, because its test was `total >= 47`.

## The defect in the test

`total` is the number of checks the document was **offered**, and the store's sets are 41 / 42 / 44 /
47. The table checks 62-66 are not offered where no page grid sits under a table, and the eight
hand-note scans are offered 41. **A check that is not offered cannot fail**, so `failed == []` means
every check the document was given passed, at any total. The charter says exactly this: judge a
document by the checks it was actually given.

The five the old test sent back into the work list: `73_marksheet_subject_marks_grade` (+7.95),
`33_sans_nondefault_body` (+6.24), `36_embedded_subset_font` (+4.91),
`41_coloured_headings_white_bg` (+2.16), `302_radiology_report` (+1.36).

## The change, and what it moved

`tools/p2w-bench/pending.py`: the proxy test is `not failed and total >= 42`, and the row now prints
the engine it was measured on. The header counts `regression-proxy` rows separately, because a row
closed by a measurement is not work and counting it as work is how a run goes looking for a document
that has nothing wrong with it.

| | before | after |
|:--|--:|--:|
| `PENDING (n)` - actionable | **69** | **55** |
| labelled `regression-proxy` | 7 | **14** |
| still labelled `regression` | 59 | 52 |

No document's verdict changed; the corpus is untouched. What changed is that 14 rows stop being
proposed as restoration work, and the 5 with a 42-set clean now say so with the engine hash beside
them.

## The falsifier

If any of the 14 is not in fact clean — i.e. it fails a check it was *not* offered (62-66) — the row
must go back. That is measurable: re-offer the table checks on those five by rebuilding them with a
page grid, or run `verify_google.py` on a fresh export and read `total`. None of the 14 is a
`page_count_refused` row, so the export exists and the check set is the one the instrument chose.
