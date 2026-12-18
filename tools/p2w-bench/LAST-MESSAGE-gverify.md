gverify run — 18 Dec 2026

**Stage: classify.** 244 verified, 240 scored, 4 refused on page count, 227 fail at least one check.
Both halves are on the engine in the tree (4c4ab5349244b4f2): Google 240 of 240, LibreOffice 240 of 240.

LibreOffice passes every check on 68 of 240; Google on 13 of 240.

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18\_displacement` | 213 | 136 |
| `59\_shape\_anchor` | 76 | 47 |
| `23\_line\_pitch` | 60 | 14 |
| `04\_chars\_missing` | 57 | 6 |
| `60\_text\_column\_right\_edge` | 50 | 25 |
| `17\_matched\_runs` | 48 | 11 |
| `13\_text\_colours` | 41 | 9 |
| `45\_char\_accuracy` | 41 | 1 |
| `47\_margins` | 38 | 30 |
| `44\_header\_footer` | 28 | 9 |
| `43\_within\_10pt\_x` | 22 | 17 |
| `05\_chars\_extra` | 16 | 14 |
| `25\_invisible\_text` | 14 | 4 |
| `35\_rotation` | 12 | 12 |
| `26\_text\_overlap` | 12 | 12 |
| `10\_font\_sizes` | 8 | 2 |
| `28\_clipped\_at\_edge` | 8 | 8 |
| `66\_table\_cell\_width` | 6 | 6 |
| `37\_super\_subscript` | 6 | 6 |
| `34c\_span\_weight\_match` | 6 | 5 |

Four documents are refused rather than scored, and a refusal is not a pass: 041122-Account_Opening_Form and Account_Opening_Form_Fillable_filled render 12 pages for 9, Prakashan_Print_Fidelity_Handbook 11 for 10, eq-matrix-05 2 for 1.

**Done this run:** the capability table `benchmarks/GOOGLE-VS-LIBREOFFICE.md` regenerated from `gverify.py --matrix` and committed. The LibreOffice half needed no refill - all 244 carry a result on the tree engine.

**Next:** classify. `DEFECT-CLASSES-GOOGLE.md` is older than the results, so the classifier cron groups the 227 failing documents; this cron does not classify and does not touch engine code.
