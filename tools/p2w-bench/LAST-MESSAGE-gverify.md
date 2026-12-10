# P2W Google Verify - Run Report

**10 Dec 2026 · 07:42 IST · stage classify**

> 244 of 244 measured in Google (149 scored, 95 refused on page count). Google passes every check on 10 of the 149 scored; LibreOffice on 0 of the 0 pairs measured on the same engine.

| checks applied | **41, 42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **39 of 149** |
## Measured

| | |
|:--|--:|
| scored | **149** |
| refused on page count | **95** |
| clean in Google | **10** |
| of those, clean against the full current set | **0** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **0** of 0 |

## Where the two renderers disagree

| check | LibreOffice fails | Google fails | who is stricter |
|---|---:|---:|---|
| `18\_displacement` | 43 | 128 | **Google** |
| `23\_line\_pitch` | 7 | 53 | **Google** |
| `04\_chars\_missing` | 4 | 38 | **Google** |
| `45\_char\_accuracy` | 1 | 30 | **Google** |
| `59\_shape\_anchor` | 13 | 38 | **Google** |
| `17\_matched\_runs` | 10 | 35 | **Google** |
| `13\_text\_colours` | 8 | 29 | **Google** |
| `60\_text\_column\_right\_edge` | 15 | 32 | **Google** |
| `44\_header\_footer` | 3 | 19 | **Google** |
| `47\_margins` | 19 | 27 | **Google** |

LibreOffice is still the proxy here: its half of every pair was measured on an older engine, so its
column describes the .docx an earlier engine wrote. Google is the renderer the users open, and it is
stricter on every row above.

The Google side of the corpus is complete, so the stage has moved to classify, which belongs to the
classifier cron. This run measures and stops: it does not write the class table and it changes no
engine code.
