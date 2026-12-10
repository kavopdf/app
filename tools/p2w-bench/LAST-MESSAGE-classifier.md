# P2W Classifier - Run Report

**10 Dec 2026 · 18:51 IST**

> 37 classes cover 182 failing documents across 192 measured in Google.

The classify phase was not mine this run, so the work was the standing refresh the brief asks for outside that phase: the Google capability table was stale against a store that had just been re-measured on the engine now in the tree, and regenerating it exposed why four tools had stopped seeing the store at all. The writer had changed the shape of a result, and every reader still asked for the old one, so the tables said the corpus was a quarter of its size and that nothing passes in Google. One shared definition of a scored result now backs them, both build products were rebuilt from the store and self-verify, and the classes above are the first ones in this round read off measurements that were actually there.

## Classes, biggest first

| class | documents | also failing in LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **167** | 106 |
| `23\_line\_pitch` | **75** | 10 |
| `59\_shape\_anchor` | **56** | 37 |
| `00\_page\_count` | **52** | 0 |
| `04\_chars\_missing` | **44** | 3 |
| `17\_matched\_runs` | **38** | 8 |
| `13\_text\_colours` | **36** | 9 |
| `60\_text\_column\_right\_edge` | **36** | 17 |
| `45\_char\_accuracy` | **32** | 1 |
| `47\_margins` | **28** | 21 |
| `44\_header\_footer` | **25** | 8 |
| `43\_within\_10pt\_x` | **18** | 14 |
| `25\_invisible\_text` | **16** | 2 |
| `05\_chars\_extra` | **15** | 14 |
| `35\_rotation` | **10** | 10 |

## Where the measurement stands

| | |
|:--|--:|
| measured in Google | **192** |
| refused on page count | **52** |
| clean in Google | **10** |
| round | 1 of 3 |
| phase | `fix` |

The top class is `18\_displacement` at 167 documents. Take one class at a time and let the gate decide.

