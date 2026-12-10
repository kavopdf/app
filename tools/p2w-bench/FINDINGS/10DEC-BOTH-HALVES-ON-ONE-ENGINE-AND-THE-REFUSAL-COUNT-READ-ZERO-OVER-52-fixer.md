# 10 Dec 2026 (fixer, 18:00-19:10 IST) — both halves measured on the shipping engine for the first time, and the refusal count was reading 0 while 52 documents were refused

Two things were wrong at the start of this run, and the second one would have moved the pipeline to
STAGE B on a lie.

## 1. 232 of 244 Google verdicts, and all 244 LibreOffice verdicts, described an engine the tree does not contain

`gverify.py --report` at the claim:

```
12 verified | 0 pass every check offered | 12 fail at least one | 0 refused (page count)
on the engine in the tree (807d2127417fe090): google 12 of 244, libreoffice 0 of 244
232 record(s) in the store are on an older engine and are queued for re-measure:
   ok 179, page_count_refused 52, unknown 1
```

The engine in the tree is `807d2127417fe090` (`4ec78d7c6`, the body-gap arm). The last full-corpus
Google measurement was on `6e8d25367905235e`; `05c7ce0fe` re-collected only the 12 documents the
body-gap arm changed. So the corpus-wide effect of `4ec78d7c6` had never been measured, and no
LibreOffice pair had ever been measured on this engine.

Re-measured, in this run, end to end:

* the 232 stale documents were converted to Google Docs and exported — `grefresh.py` (new, this run),
  244 assets published as one temporary release, 3 Drive calls per document, each Google Doc trashed
  as soon as its render was on disk. 232 renders, no failures.
* scored by `gvbatch.py` against the source PDFs with `--docx`;
* the 244 LibreOffice renders by `gverify.py --lo-stale 0` (159 + 85, no failures).

```
244 verified | 10 pass every check offered | 182 fail at least one | 52 refused (page count)
on the engine in the tree (807d2127417fe090): google 244 of 244, libreoffice 244 of 244
```

The matrix, both halves on one engine for the first time since the pair table was introduced:

```
LibreOffice : 50 of 192 pass every check offered
Google Docs : 10 of 192 pass every check offered
measured on 807d2127417fe090   tree now 807d2127417fe090   google 192 of 192 pairs, LO 192 of 192 pairs
```

The 52 refused are exactly the 52 the store already held at `HEAD` (zero cleared, zero newly
refused). That is the useful half of the result: the 232 stale verdicts were substantively right
about the refusal set, so `4ec78d7c6` moved refusals 57 -> 52 (the 57 is the number
`10DEC-THE-57-REFUSED-...-fixer.md` measured on `6e8d25367905235e`) and nothing has been hiding in
the unmeasured 232.

## 2. `--report` read "0 refused" over 52 refused documents, because the batch path never wrote a refusal

`gverify.py --collect` records a page-count mismatch as `status: page_count_refused` and does not
score the document. `gvbatch.py` — the path every batch run uses — scored it, wrote no `status` at
all, and left the mismatch only inside `checks.01_page_count`. `--report` counts refusals from
`status`, so once the batch path had rewritten the store it printed:

```
244 verified | 10 pass every check offered | 234 fail at least one | 0 refused (page count)
```

Zero Google refusals is the STAGE A gate. A run that reads that line declares STAGE A finished and
starts new document work while 52 documents render the wrong number of pages. Verified by hand
before the fix:

| document | `01_page_count` source | render |
|:--|--:|--:|
| `07_stamp_over_table` | 1 | 2 |
| `041122-Account_Opening_Form` | 9 | 13 |
| `36_embedded_subset_font` | 1 | 2 |
| `newspaper-2col-fullwidth-headline` | 1 | 2 |
| `390_wide_data_appendix` | 1 | 2 |

The fix is one rule in one place: `gvbatch.py:refusal()` builds the record `--collect` would have
built (`status`, `pages`, `want`, `at`, `engine`, and the score kept under `superseded` so nothing is
erased), applied in `score()` and by `--restamp` over the store without re-scoring anything.
`gverify.py:collect_lo()` now annotates the LibreOffice record with the same three fields, so the LO
half can answer "how many did you refuse" at all — it could not before, and 9 documents had no
status there either.

After:

```
google:  244 verified | 10 pass every check offered | 182 fail at least one | 52 refused
libreoffice: 244 measured on the tree engine | 9 refused | 58 pass every check
pending: 276 rows
```

## What this run did not do

No engine change. The 52 Google refusals and 9 LibreOffice refusals are STAGE A and are untouched:
this run measured the corpus on one engine and made the refusal count true. The next `[page-count]`
run starts from 52 / 9 with every verdict on the shipping engine, which is the first time that has
been true.
