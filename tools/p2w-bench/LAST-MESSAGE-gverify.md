# P2W Google Verify - Run Report

**05 Dec 2026 · 08:12 IST · stage measure-google**

> 225 of 244 measured in Google (217 scored, 8 refused on page count). Google passes every check on 67 of the 217 scored; LibreOffice on 70 of the 148 pairs measured on the same engine.

This run finished the corpus conversion on the pod, measured the next sixty documents through Google using the git-branch route, and committed them. It also moved the LibreOffice half of the pairs forward, so more documents now have both halves measured on the engine in the tree. Nothing was changed in the engine.

| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **64 of 217** |
## Measured

| | |
|:--|--:|
| scored | **217** |
| refused on page count | **8** |
| clean in Google | **67** |
| of those, clean against the full current set | **12** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **70** of 148 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `04\_chars\_missing` | **57** | 3 |
| `18\_displacement` | **111** | 63 |
| `45\_char\_accuracy` | **38** | 1 |
| `13\_text\_colours` | **31** | 0 |
| `17\_matched\_runs` | **33** | 3 |
| `60\_text\_column\_right\_edge` | **36** | 11 |
| `59\_shape\_anchor` | **51** | 27 |
| `47\_margins` | **32** | 9 |

The first row is the class to take: `04\_chars\_missing`, 57 documents in Google against 3 in LibreOffice.

