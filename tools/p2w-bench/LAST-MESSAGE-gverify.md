# gverify - Google measurement complete

**Stage: `fix`** (changed from `measure-google`). My measuring stage is over; the fixer takes it from here.

## This run

Plan was `--plan 0` and it asked for one document: `table-across-page-break-repeated-header`, whose stored verdict carried a `word/document.xml` hash this build no longer emits. It is now measured through Google and through LibreOffice in the same pass, and it still fails `18_displacement` and `44_header_footer` on both renderers.

| | Google | LibreOffice |
|---|---:|---:|
| documents with a current result | 244 of 244 | 244 of 244 |
| pass every check offered | 26 | 70 |
| fail at least one | 218 | - |
| refused (page count) | 0 of 244 | 0 of 244 |

## Top five failing checks

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18_displacement` | 148 | 213 |
| `59_shape_anchor` | 50 | 73 |
| `23_line_pitch` | 17 | 62 |
| `04_chars_missing` | 9 | 61 |
| `17_matched_runs` | 18 | 57 |

Every one of those is a construct LibreOffice honours and Google does not - the table in `benchmarks/GOOGLE-VS-LIBREOFFICE.md` is regenerated from the store and committed with this run.

## What is next

Not mine. Stage is `fix`: one class at a time, by the fixer, against a store that is now complete on both renderers and carries no stale row on the engine in the tree.
