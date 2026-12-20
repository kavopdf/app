# Google verification - the corpus is measured through Google

**21 Dec 2026 · every document in the corpus now has a Google result, and both renderers are on the engine in the tree.**

This run measured the last nine documents through Google. Eight of them are 7 to 9 MB scans of
handwritten notes and forms, past the upload tool's size ceiling, so they went up through the
staging-branch route instead; the ninth is a small table document. Eight scored clean on both
renderers and nothing was refused for page count. `very-long-single-column-table` fails
18\_displacement and 44\_header\_footer on both renderers, which is a fault the two agree on rather
than one Google alone shows.

## Where the corpus stands

| Measure | Value |
|---|---:|
| Verified through Google | **244** of 244 |
| Pass every check offered | **21** |
| Fail at least one check | **223** |
| Refused - page count did not match | **0** |
| Rows still on an older engine | **0** |

## What fails, and on how many documents

| Check | Google |
|---|---:|
| 18\_displacement | **217** |
| 59\_shape\_anchor | **78** |
| 04\_chars\_missing | **61** |
| 23\_line\_pitch | **60** |
| 60\_text\_column\_right\_edge | **56** |

## The capability table

| Renderer | Pass every check offered |
|---|---:|
| Google Docs | **21** of 244 |
| LibreOffice | **70** of 244 |

Every check Google fails and LibreOffice passes is a construct LibreOffice honours and Google does not.
The two halves are now on one engine, so the table is a comparison of renderers and not of code.

## The stage

`stage.py` reads **fix**: measured 244, failing 223, next is to fix one class at a time. The measuring
half of this cron's work is finished; the matrix stage is passed because both halves exist for every
document. Not my stage from here on.
