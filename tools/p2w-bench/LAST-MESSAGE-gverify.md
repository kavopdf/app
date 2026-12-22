# gverify — the Google side is complete

**244 of 244 documents now carry a Google result. 0 refused. The stage has moved on to `fix`, which is not this cron's stage.**

| | documents |
|---|---:|
| verified through Google | 244 |
| pass every check offered | 21 |
| fail at least one check | 223 |
| refused on page count | 0 |

## The pair, both halves on the engine in the tree

| renderer | pass every check | pairs on the tree engine |
|---|---:|---:|
| Google Docs | 21 of 244 | 244 of 244 |
| LibreOffice | 70 of 244 | 244 of 244 |

Both halves are current against `bd92cc904b0c3beb`, so there is no LibreOffice backlog left to clear and `--lo-stale` had nothing to do.

## Where it hurts — top five checks

| check | documents failing |
|---|---:|
| 18\_displacement | 217 |
| 59\_shape\_anchor | 78 |
| 04\_chars\_missing | 61 |
| 23\_line\_pitch | 60 |
| 60\_text\_column\_right\_edge | 56 |

## What is next

`stage.py` reads `fix`: 223 documents still fail a check. The fixer owns that stage, and the capability table it works from is `benchmarks/GOOGLE-VS-LIBREOFFICE.md`. This cron measured; it did not change engine code.

The Google Docs this run created are in `KavoPDF-Test-Outputs` and nowhere else, and the staged `.docx` sit on a `gverify-stage` branch, kept as the public copy of the corpus for the engine that built it.
