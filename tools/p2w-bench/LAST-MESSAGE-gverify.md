**gverify - classify stage.** The Google measurement is complete, so this run wrote the capability table and the class table and stopped. No engine code touched.

| | count |
|---|---:|
| documents with a Google result | 244 |
| scored (both renders, checks applied) | 238 |
| refused by Google on page count | 6 |
| Google passes every check offered | 13 of 238 |
| LibreOffice passes every check offered | 68 of 238 |
| documents failing at least one check | 225 |

Refused is not a pass: the six page-count refusals (041122-Account_Opening_Form, Account_Opening_Form_Fillable_filled, Prakashan_Print_Fidelity_Handbook, eq-matrix-05, itr-computation-with-slab-table, script-devanagari-heavy-08) carry no checks and are counted apart from the 13 clean.

**The checks that cost the most documents** (Google fails / LibreOffice fails):

| check | Google | LibreOffice |
|---|---:|---:|
| `18\_displacement` | 212 | 134 |
| `59\_shape\_anchor` | 75 | 47 |
| `23\_line\_pitch` | 60 | 14 |
| `04\_chars\_missing` | 56 | 6 |
| `60\_text\_column\_right\_edge` | 50 | 25 |
| `17\_matched\_runs` | 47 | 11 |
| `13\_text\_colours` | 41 | 9 |
| `45\_char\_accuracy` | 41 | 1 |
| `47\_margins` | 37 | 29 |
| `44\_header\_footer` | 27 | 9 |

Three constructs LibreOffice honours and Google does not: `51\_field\_values` (2), `31\_pages\_lost\_their\_text` (1), `34b\_span\_colour\_match` (1). Two Google honours and LibreOffice does not: `14\_filled\_shapes` (4), `34a\_span\_size\_match` (2).

All 37 class rows in `benchmarks/DEFECT-CLASSES-GOOGLE.md` are OPEN, so no round can close. Next stage is fix: one class at a time, starting where the gap is widest.
