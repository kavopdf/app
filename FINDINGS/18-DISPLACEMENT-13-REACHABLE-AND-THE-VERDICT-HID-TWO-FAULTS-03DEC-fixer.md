# `18_displacement`: the reachable population is 13 documents, and the verdict hid which kind of failure each one is

**03 Dec 2026 · fixer · engine `e2e92d44fae74de4` · six documents measured in Google this run**

## Why the population is 13 and not 4

`FINDINGS/18-DISPLACEMENT-IS-TWO-POPULATIONS-AND-ONLY-ONE-IS-THE-ENGINES-03DEC-fixer.md` filtered the
class to *geometry-only* documents — those failing nothing but `18`, `59`, `27`, `26`, `46`, `23` — and
found 6 on Google-carried faces, of which 2 are the page-top gap. That filter is correct for asking
"which documents could this construct close on its own", but it under-counts the prize, because a document
that fails `18` **and nothing else** does not need the other geometry checks fixed at all.

Counted directly from `benchmarks/gverify/*.json` (not from a class table):

```
documents whose failed list is exactly ["18_displacement"]      20
  of those, whose shipped .docx declares only faces Google carries   13
  of those, DejaVu-only                                              7
```

The 13:

```
70_magazine_drop_cap_photo_caption              71_invoice_space_aligned_no_rules
72_bank_statement_no_rules_right_amounts        74_balance_sheet_indented_subitems
bus-timetable-station-left-times-right          eway-bill
gst-invoice-3line-items                         landscape-page-inside-portrait-document
marksheet-university-consolidated               price-list-2col-dense-right-aligned
table-inside-two-column-page                    table-with-no-header-row
two-tables-stacked-with-no-gap
```

Every one of them is **one check away from CLEAN**. That is the single biggest addressable group in the
corpus, and it is bigger than the 4 the earlier finding carried forward.

The filter is: `w:ascii` on every run, read out of the shipped `.docx` (the engine's own declaration), and a
face counts as carried when it is in the standard set Google substitutes nothing for. `DejaVu*` is the only
family excluded. A DejaVu document *can* be clean (9 of the 35 clean stamped documents are), so the family
is a filter on which population to work, not a verdict.

## The six measured in Google, and what the verdict was hiding

All six were rendered through Google Docs this run — `cp` to `/scratch/output`, platform `upload` for an
s3key, `GOOGLEDRIVE_CREATE_FILE` as a Doc in the verify folder, `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE`
to PDF, then `verify_google.py` against the corpus source. (That route is
`FINDINGS/GOOGLE-AFTER-NUMBER-IS-REACHABLE-IN-SLOT-03DEC-fixer.md`.)

Every one printed the same line: `18_displacement  source=0  render=1`. **Read from outside, that is one
number, and it was hiding two completely different defects.** `render` is `len(bad_pages)`, not a count of
runs, and the document-level `med_dy`/`worst_dy` do not say how far a page is from *its own* budget.

| document | runs | n_out | budget | worst pt | tolerance | worst ÷ tol |
|:--|--:|--:|--:|--:|--:|--:|
| `two-tables-stacked-with-no-gap` | 72 | **5** | **4** | −2.95 | 2.59 | 1.14 |
| `table-with-no-header-row` | 215 | 28 | 11 | 3.99 | 2.24 | 1.78 |
| `gst-invoice-3line-items` | 106 | 53 | 6 | −2.91 | 2.31 | 1.26 |
| `bus-timetable-station-left-times-right` | 177 | 155 | 9 | 5.87 | 2.87 | 2.62 |
| `price-list-2col-dense-right-aligned` | 253 | 218 | 13 | 8.76 | 2.59 | 3.38 |
| `table-inside-two-column-page` | 64 | 46 | 4 | −69.23 | 2.24 | 30.91 |

Two different constructs, and the old verdict called them identical:

- **A near miss.** `two-tables-stacked-with-no-gap` is **one run over budget** (5 against 4) at 1.14 ×
  tolerance. `gst-invoice-3line-items` is 53 of 106 runs at 1.26 × tolerance — half the page, but each run
  barely past the line. `table-with-no-header-row` is 28 against 11 at 1.78 ×. These three are a
  **systematic sub-3 pt page-wide offset** against a 2.2–2.6 pt tolerance, and they are the ones a small
  change can close.
- **A page-wide displacement.** `bus-timetable` (155 of 177 at 2.6 ×) and `price-list` (218 of 253 at
  3.4 ×) are a uniform 4–9 pt offset; `table-inside-two-column-page` carries a single run 69 pt out with
  46 of 64 over budget, which is a different fault again.

The signs differ between documents (`gst` −1.9, `price-list` +5.8, `bus-timetable` +4.2, `two-tables` −1.2),
so this is **not one global shift** and a single global nudge is not the fix. Within a document the offset
is consistent, which is the signature of a per-document line-pitch or row-height decision, not of run-by-run
placement noise.

## The instrument change this run made

`18_displacement`'s detail carried `bad_pages`, `med_dy`, `worst_dy`, `med_dx`, `runs_matched` — enough to
know *that* a page failed and how far the worst run was, but not how far the page was from its budget. The
file's own comment names this as the highest-value change available to the class
(`FINDINGS/18_displacement-PARTIAL-SPEND-IS-INERT-AND-COSTS-68-JOURNAL-2315-fixer.md`); getting the numbers
above took an instrumented *copy* of `verify_google.py`, which is the proof it was missing.

`detail["18_displacement"]["pages"]` now carries, per failing page: `runs`, `n_out`, `budget`,
`every_run_out`, `worst_pt`, `worst_over_tolerance`.

**It cannot move a verdict.** `bad_pages` — the tuple's second element, the only thing scored — is built by
the same three-term expression it always was; the report is written inside the same `if`. Checked three
ways, not asserted:

1. all six documents above print the identical `render=1` verdict before and after;
2. `test_checks.py`: **44/44 cases behave as claimed**;
3. `regress.py --check`: PASS, no document worse in either format.

## What a run should do with this next

Take the three near-misses first — `two-tables-stacked-with-no-gap` needs **one run** back inside budget,
and it is a one-page document with 72 runs. A change that moves it must be measured in Google on that
document (cheap now) *and* must not move the `n_out` of the other twelve; the table above is the before
state to compare against, and `worst_over_tolerance` is the number to watch.

Do not take `table-inside-two-column-page` first: 69 pt is not the same construct as 2.9 pt and mixing them
is how the class spent 189 attempts.
