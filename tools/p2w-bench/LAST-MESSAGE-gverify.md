# gverify — Google measurement

Stage **measure-google**. Corpus **244**. Measured through Google: **120** — **28** scored, **92** refused on page count. Next: measure the remaining **124**.

Of the **28** scored documents, **0** pass every check offered. Failures by check, in documents:

| check | docs |
|---|---:|
| 18\_displacement | 27 |
| 23\_line\_pitch | 20 |
| 04\_chars\_missing | 9 |
| 45\_char\_accuracy | 8 |
| 59\_shape\_anchor | 8 |
| 25\_invisible\_text | 8 |
| 17\_matched\_runs | 7 |
| 44\_header\_footer | 7 |
| 60\_text\_column\_right\_edge | 6 |
| 47\_margins | 6 |
| 13\_text\_colours | 5 |
| 10\_font\_sizes | 3 |
| 43\_within\_10pt\_x | 3 |
| 66\_table\_cell\_width | 2 |
| 31\_pages\_lost\_their\_text | 1 |
| 35\_rotation | 1 |

Capability table from `gverify.py --matrix`, on the **54** documents that have both halves:

| construct | LibreOffice fails | Google fails |
|---|---:|---:|
| 18\_displacement | 5 | 45 |
| 23\_line\_pitch | 0 | 33 |
| 04\_chars\_missing | 1 | 20 |
| 17\_matched\_runs | 2 | 19 |
| 45\_char\_accuracy | 1 | 16 |
| 60\_text\_column\_right\_edge | 4 | 15 |
| 13\_text\_colours | 8 | 18 |
| 44\_header\_footer | 1 | 14 |
| 47\_margins | 9 | 14 |

LibreOffice: **26** of **54** pass every check offered. Google: **0** of **54**. Google on the tree engine: **28** of **54** pairs; LibreOffice: **0** of **54** — so the LibreOffice column describes a .docx an older engine wrote, and no row's two halves share an engine yet.

A refused document is not a pass: the **92** page-count refusals are counted separately and never scored. Most of them are Google reflowing a single-page document onto a second page — on `310_court_judgment` the spilled page holds only the signature block.

Results for this batch are committed to `benchmarks/gverify/`. The batch finished with time to spare, so a later run can take a larger batch.
