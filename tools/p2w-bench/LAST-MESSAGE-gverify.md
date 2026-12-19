**gverify - stage `classify`. Capability table regenerated and committed. Stopped there.**

**Where the measurement stands**

244 documents in the corpus. All 244 have a Google result: 243 scored, 1 refused on page count. 230 fail at least one check, 13 pass every check offered.

| | count |
|---|---:|
| documents in corpus | 244 |
| measured through Google | 244 |
| scored | 243 |
| refused on page count | 1 |
| pass every check offered | 13 |
| fail at least one check | 230 |

The refused document is `Prakashan_Print_Fidelity_Handbook`, which renders 11 pages against a source of 10. A refused document is not a pass.

**Both halves are on this engine, so there was no LibreOffice backlog to fill**

The matrix reads 243 of 243 pairs measured on the bytes this tree builds (engine `76ea28c21e01ef34`), Google 243 of 243 and LibreOffice 243 of 243. That is why this run did not call `--lo` or `--lo-stale`: there was nothing stale to re-measure.

**The pair, which is the point of the pass**

| renderer | pass every check offered |
|---|---:|
| LibreOffice | 62 of 243 |
| Google Docs | 13 of 243 |

Google is stricter on every check that matters, which is what makes the pair diagnostic rather than redundant.

**Checks costing the most documents in Google**

| check | Google fails |
|---|---:|
| `18_displacement` | 216 |
| `59_shape_anchor` | 77 |
| `23_line_pitch` | 61 |
| `04_chars_missing` | 60 |
| `60_text_column_right_edge` | 56 |
| `17_matched_runs` | 52 |

**What I did**

Regenerated `benchmarks/GOOGLE-VS-LIBREOFFICE.md` with `gverify.py --matrix`, then committed `benchmarks/` and pushed. Engine code untouched.

**Next**

`classify` - the classifier cron groups the 230 failing documents into classes. Not this cron's stage, so this run stops here.
