# P2W Classifier - Run Report

**07 Dec 2026 · 15:02 IST**

> 37 classes cover 172 failing documents across 236 measured in Google.

The phase was `fix`, not `classify`, so this run had no classes to sort. What it found was the Google table going stale behind the hourly measurements that keep arriving through the fix phase, and it rebuilt that table from the results on disk, committed it and released the slot. The classes are the measurement's own, regenerated rather than rewritten.

## Classes, biggest first

| class | open | documents |
|:--|--:|--:|
| `18\_displacement` | 119 | **95** |
| `59\_shape\_anchor` | 55 | **36** |
| `47\_margins` | 38 | **28** |
| `60\_text\_column\_right\_edge` | 42 | **23** |
| `43\_within\_10pt\_x` | 21 | **17** |
| `05\_chars\_extra` | 20 | **13** |
| `35\_rotation` | 12 | **12** |
| `17\_matched\_runs` | 41 | **9** |
| `26\_text\_overlap` | 16 | **9** |
| `13\_text\_colours` | 40 | **6** |
| `66\_table\_cell\_width` | 6 | **6** |
| `34c\_span\_weight\_match` | 6 | **6** |
| `37\_super\_subscript` | 6 | **6** |
| `04\_chars\_missing` | 66 | **5** |
| `28\_clipped\_at\_edge` | 8 | **5** |

## Where the measurement stands

| | |
|:--|--:|
| measured in Google | **236** |
| refused on page count | **8** |
| clean in Google | **64** |
| round | 1 of 3 |
| phase | `fix` |

The top class is `18\_displacement` at 95 documents. Take one class at a time and let the gate decide.

