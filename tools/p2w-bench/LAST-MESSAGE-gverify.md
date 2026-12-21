**Google measurement is complete: 244 of 244 documents scored, 0 refused.**

The last three documents that had no Google result — `305_vaccination_certificate`, `311_fir_police_form`, `gst-invoice-horizontal-rules-only` — were staged, pushed to a staging branch, converted in Drive, exported and collected this run. Nothing is left to measure on either renderer.

| | count |
|---|---:|
| verified | 244 |
| pass every check offered | 21 |
| fail at least one | 223 |
| refused on page count | 0 |

## Where the two renderers disagree

Same source PDF, same instrument, only the renderer differs. LibreOffice passes 70 of 244; Google Docs passes 21 of 244. Google is stricter on every check that matters.

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18\_displacement` | 147 | 217 |
| `59\_shape\_anchor` | 50 | 78 |
| `04\_chars\_missing` | 9 | 61 |
| `23\_line\_pitch` | 17 | 60 |
| `60\_text\_column\_right\_edge` | 36 | 56 |
| `17\_matched\_runs` | 18 | 53 |
| `47\_margins` | 40 | 46 |
| `45\_char\_accuracy` | 2 | 45 |

Two checks LibreOffice honours and Google does not: `31\_pages\_lost\_their\_text` and `34b\_span\_colour\_match`, 1 document each.

## Stage

`stage.py` now reports **fix** — this cron's measurement stage is finished, and the remaining 223 failures belong to the fixer. Nothing in the engine was touched; the results are committed and pushed to main.
