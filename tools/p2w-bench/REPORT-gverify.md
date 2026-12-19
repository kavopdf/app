**Google measurement complete - 244 of 244, the stage has moved to `fix`**

This run closed the Google side. `stage.py` now reads `fix`, which is not this cron's stage, so the measurement work is finished and the fixer takes over.

| what | count |
|---|---:|
| corpus | 244 |
| measured through Google | 244 |
| scored | 244 |
| refused on page count | 0 |
| pass every check offered | 13 |
| fail at least one check | 231 |

Both halves are on the engine in the tree, `76ea28c21e01ef34`: Google 244 of 244, LibreOffice 244 of 244 pairs. The LibreOffice backlog check re-measured 0 of 0 stale - there is no second-half debt left.

**Where the two renderers disagree - Google fails, LibreOffice honours**

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18\_displacement` | 147 | 217 |
| `59\_shape\_anchor` | 50 | 78 |
| `04\_chars\_missing` | 9 | 61 |
| `23\_line\_pitch` | 17 | 61 |
| `60\_text\_column\_right\_edge` | 36 | 57 |
| `45\_char\_accuracy` | 2 | 45 |

On every check in that table Google is the stricter renderer. `32\_stroke\_lines` stays where the findings put it: LibreOffice 2, Google 4 - the rule is emitted as a floating drawing and Google drops the shape, keeps the anchor.

**What this run added**

Three documents measured through Google and through LibreOffice in the same pass, from the staging branch route rather than the one-call-per-document upload. No refusal, no staging failure.

**Next**

`stage.py` says `fix`: 231 documents still fail a check. That is the fixer's slot. `benchmarks/GOOGLE-VS-LIBREOFFICE.md` is regenerated from the same results and matches `gverify.py --matrix` byte for byte, so the classifier and fixer read the current table.

Both result sets are committed with this message.
