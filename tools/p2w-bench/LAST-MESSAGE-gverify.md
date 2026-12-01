# Google verify - run report

**stage: measure-google**

This run measured sixty more documents through Google and cleared part of the LibreOffice backlog.

## Measured

| | |
|:--|--:|
| corpus | **214** |
| verified in Google | **148** |
| scored | **140** |
| refused on page count (not passes) | **8** |
| pass every check offered | **40** |
| fail at least one check | **100** |

Next, from `stage.py`: measure 20 more through Google.

## Checks Google fails most

| check | Google |
|:--|--:|
| `18\_displacement` | **67** |
| `60\_text\_column\_right\_edge` | **36** |
| `04\_chars\_missing` | **35** |
| `59\_shape\_anchor` | **33** |
| `13\_text\_colours` | **22** |

## The pair

`gverify.py --matrix` on the engine in the tree:

| | |
|:--|--:|
| documents | **206** |
| LibreOffice passes every check | **93** of 206 |
| Google passes every check | **51** of 206 |
| pairs measured on the engine in the tree - Google | **140** of 206 |
| pairs measured on the engine in the tree - LibreOffice | **150** of 206 |

The LibreOffice column was filled further this run by two `--lo-stale` passes, so more rows are a real pair and not two engines compared.

The capability table is not due yet: that is the `classify` stage, and the evidence still says `measure-google`. Results for both halves are committed.
