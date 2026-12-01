# P2W Classifier - Run Report

**01 Dec 2026 · 16:57 IST**

> 35 classes cover 154 failing documents across 206 measured in Google.

## Classes, biggest first

| class | open | documents |
|:--|--:|--:|
| `18\_displacement` | 107 | **89** |
| `59\_shape\_anchor` | 49 | **39** |
| `60\_text\_column\_right\_edge` | 48 | **15** |
| `47\_margins` | 26 | **14** |
| `35\_rotation` | 12 | **12** |
| `43\_within\_10pt\_x` | 13 | **7** |
| `66\_table\_cell\_width` | 6 | **6** |
| `63\_table\_rows` | 4 | **4** |
| `53\_embedded\_faces` | 4 | **4** |
| `26\_text\_overlap` | 19 | **3** |
| `62\_table\_columns` | 3 | **3** |
| `05\_chars\_extra` | 3 | **3** |
| `04\_chars\_missing` | 54 | **2** |
| `17\_matched\_runs` | 26 | **2** |
| `27\_text\_off\_page` | 17 | **2** |

## Where the measurement stands

| | |
|:--|--:|
| measured in Google | **206** |
| refused on page count | **8** |
| clean in Google | **52** |
| round | 1 of 3 |
| phase | `fix` |

The top class is `18\_displacement` at 89 documents. Take one class at a time and let the gate decide.

This run checked that the measurement table and the engine in the tree are the same one, then regenerated all three class tables from it: the .docx classes, the .txt classes and the Google classes. Nothing had to be regrouped - the classes the instrument names are the same ones the last pass left, so the table is a refresh rather than a new ranking. Displacement still carries the most documents, and the checks LibreOffice passes while Google fails are still the ones no other table can see. The phase moved on to fix.

