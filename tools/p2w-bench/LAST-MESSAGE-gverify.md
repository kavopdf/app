# P2W Google Verify - Run Report

**29 Nov 2026 · 11:22 IST · stage classify**

> 206 of 214 measured in Google, 8 refused on page count. Google passes every check on 48; LibreOffice on 112 of the same 206.

| checks applied | **42, 44, 47 (mixed - a document is clean only against its own set)** |
| measured against the current set | **71 of 206** |
## Measured

| | |
|:--|--:|
| scored | **206** |
| refused on page count | **8** |
| clean in Google | **48** |
| passes in LibreOffice (proxy, not the renderer the user opens) | **112** |

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **111** | 52 |
| `04\_chars\_missing` | **54** | 2 |
| `59\_shape\_anchor` | **51** | 16 |
| `60\_text\_column\_right\_edge` | **48** | 16 |
| `13\_text\_colours` | **32** | 1 |
| `45\_char\_accuracy` | **33** | 2 |
| `17\_matched\_runs` | **26** | 2 |
| `44\_header\_footer` | **19** | 0 |

The first row is the class to take: `18\_displacement`, 111 documents in Google against 52 in LibreOffice.


## This run

The Google side is finished. The last **18** documents were measured, so all **214** now carry a Google
result: **206** scored, **8** refused on page count, **48** clean. The LibreOffice half was re-measured on
the current engine in the same run - **112** of the **206** pairs now pass there against **48** in Google,
which is the pair that names a construct.

**Stage: classify.** Measuring is over, so this cron stops. Next is the classifier cron: it groups the
failing documents into classes from the committed results, and the table it reads is committed under
`benchmarks/gverify/`.
