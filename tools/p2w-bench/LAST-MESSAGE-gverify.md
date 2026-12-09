# Google verification — 62 of 244 measured

**Stage: measure-google.** 62 of 244 documents now carry a Google result on the engine in the tree: 34 scored against the checks, 28 refused on page count. This run measured 60 of them; 2 existed before it.

| | count |
|:--|--:|
| measured through Google | 62 |
| scored | 34 |
| refused on page count | 28 |
| clean in Google, every applicable check | 4 |

**Checks Google fails, most documents first** — of the 34 scored:

| check | documents |
|:--|--:|
| `18\_displacement` | 27 |
| `04\_chars\_missing` | 12 |
| `23\_line\_pitch` | 12 |
| `13\_text\_colours` | 10 |
| `17\_matched\_runs` | 10 |
| `45\_char\_accuracy` | 10 |
| `59\_shape\_anchor` | 8 |
| `60\_text\_column\_right\_edge` | 8 |

The first row is the class to take: `18\_displacement`, 27 documents in Google.

**The refusals are one construct, not 28 defects.** 27 of the 28 overflow by exactly one page — a 1-page source comes back as 2, the trailing page carrying a drawing and no body text. The one exception goes 9 pages to 17. A refusal is recorded as `page_count_refused` and is never counted as a pass.

**Capability table**, from the whole store and both renderers:

| check | LibreOffice fails | Google fails |
|:--|--:|--:|
| `18\_displacement` | 5 | 63 |
| `23\_line\_pitch` | 0 | 36 |
| `04\_chars\_missing` | 1 | 26 |
| `17\_matched\_runs` | 2 | 24 |
| `13\_text\_colours` | 5 | 24 |
| `45\_char\_accuracy` | 1 | 20 |
| `60\_text\_column\_right\_edge` | 6 | 19 |
| `59\_shape\_anchor` | 3 | 16 |
| `47\_margins` | 9 | 15 |
| `44\_header\_footer` | 1 | 14 |

Read the two columns as different code, not as a comparison: the LibreOffice half is 0 of 244 on the engine in the tree, so those rows were produced by an older engine and the table cannot say which code produced which.

**Next:** measure 20 more through Google — 182 to go. Nothing was changed in the engine; the table is the deliverable and the fixer acts on it.

One route finding, recorded in `BLOCKERS.md`: creates now batch inside one program — 60 documents went through in two programs at concurrency 5, with 60 of 60 created and exported. The pace limit is the single platform upload call per document, not the create.
