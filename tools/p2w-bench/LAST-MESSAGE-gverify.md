# gverify — 14 Dec 16:29 IST — stage `classify` cleared, stage now `fix`

Entered on `stage.py` reading `classify`: the class table was older than the results. Regenerated it with `classify_google.py`, committed it, released the classifier slot. `stage.py` now reads **fix** (changed from classify) — the measuring work is done and the table is the deliverable.

## Both renderers, same 229 pairs

| | Google Docs | LibreOffice |
|---|---:|---:|
| pass every check offered | 13 | 66 |
| documents in the pair | 229 | 229 |

244 documents verified, 229 scored and 15 refused on page count. Both halves carry the engine in the tree (ee5a5b45773ee07f): google 244 of 244, libreoffice 244 of 244 — no LibreOffice backlog, so no `--lo-stale` pass was needed. 216 documents fail at least one check.

## The checks that cost the most documents

| check | documents failing in Google |
|---|---:|
| `18\_displacement` | 203 |
| `23\_line\_pitch` | 108 |
| `59\_shape\_anchor` | 74 |
| `04\_chars\_missing` | 53 |
| `60\_text\_column\_right\_edge` | 48 |
| `17\_matched\_runs` | 45 |
| `13\_text\_colours` | 41 |
| `45\_char\_accuracy` | 38 |
| `47\_margins` | 38 |
| `44\_header\_footer` | 27 |

## Committed

`benchmarks/DEFECT-CLASSES-GOOGLE.md` regenerated — 13 clean, 216 failing, 15 refused — with `benchmarks/DOCS-RANKING-GOOGLE.md`. `benchmarks/gverify/` and `benchmarks/gverify-lo/` were already on this engine and unchanged. Gate passed: nothing got worse in either format.

**Next:** fix one class at a time; 216 documents still fail a check. That is the fixer's slot, not this one.
