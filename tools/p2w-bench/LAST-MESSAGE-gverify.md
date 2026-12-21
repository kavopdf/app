# Google pass complete — 244 of 244 measured

The measurement this pass exists for is finished. Every document in the corpus now has a Google result on the engine in the tree, and the LibreOffice half was already current, so the pair exists for all of them.

| | Google Docs | LibreOffice |
|---|---:|---:|
| pass every check | 21 | 70 |
| fail at least one | 223 | — |

Corpus 244, measured 244, scored 244, refused 0. Both halves sit on the tree engine, 244 of 244 pairs.

## What this run added

One document was left: `table-across-page-break-repeated-header`. It scored 45 of 47 on both renderers, failing `18\_displacement` and `44\_header\_footer` in each — a document where the two renderers agree, so it carries no construct evidence either way.

## Which checks fail, and on how many documents

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18\_displacement` | 217 | 147 |
| `59\_shape\_anchor` | 77 | 50 |
| `04\_chars\_missing` | 61 | 9 |
| `23\_line\_pitch` | 60 | 17 |
| `60\_text\_column\_right\_edge` | 56 | 36 |

`18\_displacement` alone costs 217 of the 223 failing documents, and it is the widest gap between the renderers in the whole table — Google is stricter by 70 documents on that one check.

## The stage

`fix`. Nothing is left to measure; 223 documents still fail a check and the fixer takes one class at a time, smallest first. `benchmarks/GOOGLE-VS-LIBREOFFICE.md` was regenerated and committed, so the fixer now reads a table measured on the whole corpus rather than the first slice of it.

The two constructs already recorded are unchanged and were not re-derived: `32\_stroke\_lines` (a rule is a floating drawing Google drops, 4 documents) and `05\_chars\_extra` (the same anchor counted as a character, 12 documents).
