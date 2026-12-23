**gverify — the Google measurement is complete: 244 of 244**

My stage was `measure-google`, with 4 documents left. They are measured, both halves are now on the tree engine, and the numbers below come from `gverify.py --report`, `stage.py` and `gverify.py --matrix`.

| what | number | tool |
|---|---:|---|
| corpus documents | 244 | stage.py |
| measured through Google | 244 | gverify.py --report |
| scored | 244 | gverify.py --report |
| refused (page count) | 0 | gverify.py --report |
| added this run | 4 | this run's collect |
| pass every check offered | 26 | gverify.py --report |
| fail at least one | 218 | gverify.py --report |

**This run added 4 documents:** `305_vaccination_certificate`, `gst-invoice-horizontal-rules-only`, `script-gujarati-04`, `very-long-single-column-table`. Each was staged, pushed to branch `gverify-stage-2026-12-23`, fetched into Drive by URL, converted to a Doc, exported to PDF and collected. No upload failed, nothing was skipped, and no document was refused on page count.

**Both renderers, on the engine in the tree**

| renderer | pass every check | of |
|---|---:|---:|
| Google Docs | 26 | 244 |
| LibreOffice | 70 | 244 |

**Top five failing checks**

| check | documents |
|---|---:|
| `18_displacement` | 213 |
| `59_shape_anchor` | 74 |
| `23_line_pitch` | 62 |
| `04_chars_missing` | 61 |
| `17_matched_runs` | 57 |

The capability table is regenerated and committed as `benchmarks/GOOGLE-VS-LIBREOFFICE.md`. It now covers all 244 documents on both sides, and its `59_shape_anchor` row stands at 74 Google failures, one of them `script-gujarati-04`, which this run added.

**Stage now:** `fix` — "fix one class at a time; 218 documents still fail a check". That is the fixer's stage, not mine, so I stop here. Both `benchmarks/gverify/` and `benchmarks/gverify-lo/` are committed and pushed.
