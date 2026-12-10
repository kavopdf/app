# P2W Google Verify - Run Report

**10 Dec 2026 · 18:36 IST · stage classify**

> 244 of 244 measured in Google (192 scored, 52 refused on page count). Google passes every check on 10 of the 192 scored; LibreOffice on 50 of the 192 pairs measured on the same engine.

This run measured its batch of documents through Google and committed the results, then found the corpus already complete on the tree engine and wrote the capability table from it - so the table now covers the whole corpus, both renderers, one engine. Nothing was changed in the engine.

| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **61 of 192** |
## Measured

| | |
|:--|--:|
| scored | **192** |
| refused on page count | **52** |
| clean in Google | **10** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **50** of 192 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `23\_line\_pitch` | **77** | 13 |
| `18\_displacement` | **171** | 110 |
| `04\_chars\_missing` | **45** | 4 |
| `45\_char\_accuracy` | **32** | 1 |
| `17\_matched\_runs` | **40** | 11 |
| `13\_text\_colours` | **36** | 9 |
| `60\_text\_column\_right\_edge` | **39** | 20 |
| `59\_shape\_anchor` | **56** | 38 |

The first row is the class to take: `23\_line\_pitch`, 77 documents in Google against 13 in LibreOffice.

