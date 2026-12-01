# P2W Google Verify - Run Report

**01 Dec 2026 · 13:55 IST · stage measure-google**

> 148 of 214 measured in Google (140 scored, 8 refused on page count). Google passes every check on 41 of the 140 scored; LibreOffice on 73 of the 140 pairs measured on the same engine.

This run measured another slice of the corpus through Google and closed the LibreOffice backlog, so both halves of every pair now carry the engine in the tree. The whole batch went through the git-branch upload route, which worked on every document; the staging-key route is still dead on this pod.

| checks applied | **42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **35 of 140** |
## Measured

| | |
|:--|--:|
| scored | **140** |
| refused on page count | **8** |
| clean in Google | **41** |
| of those, clean against the full current set | **1** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **73** of 140 |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `04\_chars\_missing` | **39** | 2 |
| `60\_text\_column\_right\_edge` | **34** | 7 |
| `13\_text\_colours` | **25** | 0 |
| `45\_char\_accuracy` | **21** | 1 |
| `17\_matched\_runs` | **19** | 2 |
| `18\_displacement` | **62** | 47 |
| `47\_margins` | **19** | 8 |
| `46\_text\_crossing\_rule` | **9** | 0 |

The first row is the class to take: `04\_chars\_missing`, 39 documents in Google against 2 in LibreOffice.

