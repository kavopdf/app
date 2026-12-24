# P2W Google Verify - Run Report

**25 Dec 2026 · 04:34 IST · stage fix**

> 244 of 244 measured in Google (244 scored, 0 refused on page count). Google passes every check on 28 of the 244 scored; LibreOffice on 74 of the 244 pairs measured on the same engine.

**Clean count (truthnow.py): clean 28 of 244 · engine f909929be1cbc03c · measured 1 min ago.**

| check set | |
|:--|--:|
| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **79 of 244** |
## Measured

| | |
|:--|--:|
| scored | **244** |
| refused on page count | **0** |
| clean in Google | **28** |
| of those, clean against the full current set | **28** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **74** of 244 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **208** | 148 |
| `04\_chars\_missing` | **61** | 9 |
| `45\_char\_accuracy` | **45** | 2 |
| `17\_matched\_runs` | **57** | 18 |
| `23\_line\_pitch` | **53** | 17 |
| `13\_text\_colours` | **34** | 1 |
| `59\_shape\_anchor` | **75** | 51 |
| `60\_text\_column\_right\_edge` | **55** | 36 |

The first row is the class to take: `18\_displacement`, 208 documents in Google against 148 in LibreOffice.

## Stage and what is next

stage **fix** · measured 244 through Google (244 scored, 0 refused) · 216 documents still fail a check.
Next: fix one class at a time; 216 documents still fail a check. Not a measure-google slot any more, so the run stops here.

## What this run did

The Google side was 3 documents short of complete at the start of the slot. This run measured the last 3 documents through Google - 305_vaccination_certificate, 311_fir_police_form, gst-invoice-horizontal-rules-only - by upload, convert to a Google Doc, export as PDF and `--collect`. Each also got its LibreOffice pair from the same collect. `benchmarks/gverify/` and `benchmarks/gverify-lo/` are committed and pushed.

Capability table (`gverify.py --matrix`): LibreOffice 74 of 244 current pairs pass every check offered, Google Docs 28 of 244; both halves measured on the engine in the tree, f909929be1cbc03c, 244 of 244 pairs.
