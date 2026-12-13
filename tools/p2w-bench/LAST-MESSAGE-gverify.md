# gverify — classify, 2026-12-14

Stage was **classify**: the class table was older than the results. Regenerated it from
`benchmarks/gverify/` and `benchmarks/gverify-lo/`, committed and pushed. `stage.py` now reads **fix**,
which is not my stage, so I stopped there.

## The pair, on the engine in the tree

| | Google Docs | LibreOffice |
|---|---:|---:|
| pass every check offered | 13 | 66 |
| documents scored | 228 | 228 |
| pairs on engine a8562a56bb5e7cb3 | 228 | 228 |

244 documents are measured through Google: 228 scored, 16 refused on page count. 215 fail at least one
check. A refused document is counted separately and never as a pass.

## The heavy classes, as `gverify.py --report` counts them

| check | documents |
|---|---:|
| `18\_displacement` | 202 |
| `23\_line\_pitch` | 108 |
| `59\_shape\_anchor` | 74 |
| `04\_chars\_missing` | 53 |
| `60\_text\_column\_right\_edge` | 48 |
| `17\_matched\_runs` | 45 |
| `13\_text\_colours` | 41 |
| `45\_char\_accuracy` | 38 |
| `47\_margins` | 38 |
| `44\_header\_footer` | 27 |
| `43\_within\_10pt\_x` | 23 |
| `05\_chars\_extra` | 16 |
| `25\_invisible\_text` | 16 |
| `35\_rotation` | 12 |

Both halves of every pair sit on the engine in the tree, so this table names a renderer difference and not
a stale measurement. LibreOffice honours nearly all of these constructs; Google drops them, which is why
the class table ranks by the gap rather than by the raw count.

**Next stage is `fix`.** One construct, one measurement before and after. The fixer owns that and I do not.
