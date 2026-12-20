# gverify — Google verification pass

**Stage: `fix`.** The Google measurement is complete and this cron's stage is over. All 244 corpus documents now have a Google result: 244 scored, 0 refused. Of those, 21 pass every check offered and 223 fail at least one.

This run measured the last outstanding document, `very-long-single-column-table`. It fails `18\_displacement` and `44\_header\_footer` in both renderers, so it adds no Google-only class. The probe Google Doc was deleted from the shared folder after collection.

## Which checks cost the most documents

| check | Google | LibreOffice | stricter |
|---|---:|---:|---|
| `18\_displacement` | 217 | 147 | Google |
| `59\_shape\_anchor` | 78 | 50 | Google |
| `04\_chars\_missing` | 61 | 9 | Google |
| `23\_line\_pitch` | 60 | 17 | Google |
| `60\_text\_column\_right\_edge` | 56 | 36 | Google |
| `17\_matched\_runs` | 53 | 18 | Google |
| `47\_margins` | 46 | 40 | Google |
| `45\_char\_accuracy` | 45 | 2 | Google |
| `13\_text\_colours` | 33 | 1 | Google |
| `43\_within\_10pt\_x` | 32 | 25 | Google |
| `44\_header\_footer` | 30 | 12 | Google |

## The two renderers, side by side

Same source PDF, same instrument, only the renderer differs: LibreOffice 70 of 244 pass every check offered, Google Docs 21 of 244. Both halves were measured on the bytes this tree builds (engine `52aee07e3fb0f26f`), 244 of 244 pairs.

The gap is not spread evenly. The first seven checks above are all stricter in Google, which is the flowing-text model failing where LibreOffice tolerates absolute placement — consistent with the 19 Nov decision that a .docx is flowing text.

## What is next

Not this cron. The fixer takes one class at a time, and `18\_displacement` is the largest at 217 documents. Results for both renderers are committed to `benchmarks/gverify/` and `benchmarks/gverify-lo/`.
