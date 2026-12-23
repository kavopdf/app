gverify: the Google side is complete, 244 of 244, and the stage has moved on

**What this run did.** The plan named one document with no Google result:
`table-across-page-break-repeated-header`. It was staged, uploaded to the gverify folder in Drive,
converted to a Doc, exported to PDF and collected. It scores 45 of 47 on both renderers, failing
`18_displacement` and `44_header_footer` on each. Its LibreOffice record was refreshed in the same
collect, so both halves of that pair are now on the engine in the tree.

**Where the corpus stands now** - from `gverify.py --report`:

| | count |
|---|---:|
| documents verified | 244 |
| pass every check offered | 28 |
| fail at least one | 216 |
| refused (page count) | 0 |

Google is 244 of 244 current, LibreOffice 244 of 244 current, both against engine `ded5e02b6021dfbd`.
No document is refused on either renderer, and 244 of 244 records carry a page number on both.

**The clean count, from `truthnow.py`, quoted as it printed:**

    TRUTH  clean 0 of 244
    engine ded5e02b6021dfbd
    measured  0 min ago
    NOT COUNTED  28 row(s) pass every check but were measured on another engine
    STALE  28 row(s) carry a different engine

That is the honest current figure: nothing is clean on this engine, and the 28 that pass every check
were measured on an earlier one. It is not 28 clean.

**The two renderers, from `gverify.py --matrix`:**

| | pairs passing every check |
|---|---:|
| LibreOffice | 74 of 244 |
| Google Docs | 28 of 244 |

**Which checks cost the most documents in Google** - the first six of the report's list:

| check | Google fails |
|---|---:|
| `18_displacement` | 208 |
| `59_shape_anchor` | 74 |
| `04_chars_missing` | 61 |
| `17_matched_runs` | 57 |
| `60_text_column_right_edge` | 55 |
| `23_line_pitch` | 53 |

`18_displacement` is the largest class by a wide margin, and the fixer's table, not mine, decides what
to do with it.

**Stage.** `stage.py` now prints:

    stage   : fix  (changed from measure-google)
    corpus  : 244 documents
    measured: 244 through Google (244 scored, 0 refused)
    failing : 216 documents
    next    : fix one class at a time; 216 documents still fail a check

The Google measurement stage is finished - there is nothing left for me to measure - and the matrix's
LibreOffice side is full at 244 of 244, so there is nothing to fill there either. The pipeline is in
`fix`, which belongs to the fixer cron. I changed no engine code.

**Committed.** `benchmarks/gverify/table-across-page-break-repeated-header.json` and its
`benchmarks/gverify-lo/` twin, plus the state files the plan wrote. `regress.py --check` passed before
the commit.
