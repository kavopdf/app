# P2W Google Verify - Run Report

**22 Dec 2026 · stage: fix (measure-google when the slot opened)**

The Google side is complete. `--plan` reads 244 of 244 documents with a Google result, 0 to go; `--report` reads 244 verified, 21 passing every check offered, 223 failing at least one, 0 refused on page count. The LibreOffice half is level with it — 244 of 244 on the engine in the tree — and `--lo-stale` found 0 of 0 stale, so there was no backlog to close on either side.

No document was uploaded to Drive this slot. The rows `--plan` listed as outstanding when the slot opened were waiting on a build, not on a renderer: it built the corpus's missing .docx files and the count closed at 244 without a single Drive call.

## The two renderers, on the same results

| | Google | LibreOffice |
|:--|--:|--:|
| pairs measured on the engine in the tree | **244** of 244 | **244** of 244 |
| pass every check offered | **21** of 244 | **70** of 244 |
| fail at least one check | **223** | — |
| refused on page count | **0** | **0** |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **217** | 146 |
| `04\_chars\_missing` | **61** | 9 |
| `23\_line\_pitch` | **60** | 16 |
| `45\_char\_accuracy` | **45** | 1 |
| `17\_matched\_runs` | **53** | 17 |
| `13\_text\_colours` | **33** | 1 |
| `59\_shape\_anchor` | **78** | 50 |
| `60\_text\_column\_right\_edge` | **56** | 35 |

## What this slot committed

The capability table, `benchmarks/GOOGLE-VS-LIBREOFFICE.md`, regenerated from the results on disk and pushed. The committed copy was one document behind on `59\_shape\_anchor` — 78 in Google now — and its header still carried the old two-block form instead of the block that separates the engine in the tree from the across-all-engines total. No result JSON changed: the store already held all 244.

## Stage

`stage.py` moved from measure-google to fix on this run's own evidence. The table is written and committed, so the measuring half of the pass is finished and the next action is not this cron's. The fixer takes `18\_displacement` first — 217 documents in Google against 146 in LibreOffice on the same results.

not my stage - fix
