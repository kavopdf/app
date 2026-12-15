# P2W Classifier - Run Report

**15 Dec 2026 · 20:53 IST**

> 37 classes cover 222 failing documents across 235 measured in Google.

This run did not classify - the round is in the fix phase. The Google table had gone stale as the
verifier kept adding measurements, so the slot was claimed only to rebuild it from the store and
commit it; the class list below is that rebuild, and nothing new was grouped, because sorting is not
this run's work while a fixer owns the round.

## Classes, biggest first

| class | documents | also failing in LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **208** | 130 |
| `59\_shape\_anchor` | **73** | 47 |
| `23\_line\_pitch` | **59** | 13 |
| `04\_chars\_missing` | **55** | 6 |
| `60\_text\_column\_right\_edge` | **49** | 24 |
| `17\_matched\_runs` | **45** | 10 |
| `13\_text\_colours` | **41** | 9 |
| `45\_char\_accuracy` | **40** | 1 |
| `47\_margins` | **35** | 28 |
| `44\_header\_footer` | **27** | 9 |
| `43\_within\_10pt\_x` | **21** | 16 |
| `05\_chars\_extra` | **15** | 14 |
| `25\_invisible\_text` | **13** | 4 |
| `35\_rotation` | **12** | 12 |
| `26\_text\_overlap` | **11** | 12 |

## Where the measurement stands

| | |
|:--|--:|
| measured in Google | **235** |
| refused on page count | **9** |
| clean in Google | **13** |
| round | 1 of 3 |
| phase | `fix` |

The top class is `18\_displacement` at 208 documents. Take one class at a time and let the gate decide.

