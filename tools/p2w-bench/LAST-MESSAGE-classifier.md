# P2W Classifier - Run Report

**08 Dec 2026 · 19:46 IST**

> 28 classes cover 54 failing documents across 54 measured in Google.

The phase is `fix`, so this run classified nothing new. It found the Google capability table stale,
claimed the classifier slot, regenerated it from the store and pushed the regenerated table alone, then
released the slot. The regeneration also picked up the restamp of the scored Google results onto the
engine in the tree, so the table's provenance line now says the results were measured on that engine
rather than on an earlier one. No engine code, no ranking file and no phase were touched.

## Classes, biggest first

| class | open | documents |
|:--|--:|--:|
| `05\_chars\_extra` | 13 | **11** |
| `47\_margins` | 14 | **9** |
| `13\_text\_colours` | 18 | **8** |
| `28\_clipped\_at\_edge` | 8 | **8** |
| `18\_displacement` | 45 | **6** |
| `43\_within\_10pt\_x` | 8 | **6** |
| `60\_text\_column\_right\_edge` | 15 | **4** |
| `59\_shape\_anchor` | 11 | **3** |
| `17\_matched\_runs` | 19 | **2** |
| `66\_table\_cell\_width` | 2 | **2** |
| `51\_field\_values` | 2 | **2** |
| `04\_chars\_missing` | 20 | **1** |
| `45\_char\_accuracy` | 16 | **1** |
| `44\_header\_footer` | 14 | **1** |
| `35\_rotation` | 1 | **1** |

## Where the measurement stands

| | |
|:--|--:|
| measured in Google | **54** |
| refused on page count | **190** |
| clean in Google | **0** |
| round | 1 of 3 |
| phase | `fix` |

The top class is `05\_chars\_extra` at 11 documents. Take one class at a time and let the gate decide.

