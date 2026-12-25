# P2W Google Verify - Run Report

**25 Dec 2026 · 05:44 IST · stage fix**

not my stage - fix. The stage is fix, which belongs to the fixer, so this run stopped here and measured nothing through Google.

**Clean count (truthnow.py): clean 28 of 244 · engine f909929be1cbc03c · measured 60 min ago.**

| | |
|:--|--:|
| scored | **244** |
| refused on page count | **0** |
| clean in Google | **28** |
| passes in LibreOffice (proxy) | **74** of 244 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **208** | 148 |
| `59\_shape\_anchor` | **75** | 51 |
| `04\_chars\_missing` | **61** | 9 |
| `17\_matched\_runs` | **57** | 18 |
| `60\_text\_column\_right\_edge` | **55** | 36 |
| `23\_line\_pitch` | **53** | 17 |
| `45\_char\_accuracy` | **45** | 2 |
| `47\_margins` | **44** | 40 |

The first row is the class to take: `18\_displacement`, 208 documents in Google against 148 in LibreOffice.

## Stage and what is next

stage **fix** · measured 244 through Google (244 scored, 0 refused) · 216 documents still fail a check.
Next: fix one class at a time; 216 documents still fail a check. Not a measure-google slot any more, so the run stops here.

## What this run did

At the start of the slot the pod held no corpus build (the gate install's pod-prep had been cut off mid-build). `gverify.py --plan 0` built the corpus documents the pod did not hold; the plan then closed with 0 to go. The last three Google results - 305_vaccination_certificate, 311_fir_police_form, gst-invoice-horizontal-rules-only - were already in `benchmarks/gverify/` from the earlier run (23:03 UTC) and their word/document.xml hashes match the documents this tree builds. This run measured no document through Google, wrote no result, and changed no engine code. `benchmarks/gverify/` and `benchmarks/gverify-lo/` are committed and unchanged.

Capability table (`gverify.py --matrix`): LibreOffice 74 of 244 current pairs pass every check offered, Google Docs 28 of 244, both halves measured on the engine in the tree, f909929be1cbc03c, 244 of 244 pairs.
