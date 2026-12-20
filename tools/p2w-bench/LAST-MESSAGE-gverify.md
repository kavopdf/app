# P2W Google Verify — Run Report

**20 Dec 2026 · stage: fix**

The Google side is complete. All 244 corpus documents now carry a Google result, and the LibreOffice half was brought onto the same engine in the same run, so every document is finally a pair measured on one build.

## Measured

| | |
|:--|--:|
| documents in corpus | **244** |
| scored through Google | **244** |
| refused on page count | **0** |
| clean in Google (every check) | **13** |
| fail at least one check in Google | **231** |

This run collected the 57 documents still outstanding on the Google side and closed the entire LibreOffice stale backlog. Both halves now read **244 of 244 pairs** on the tree engine `a252139c6eb989ca`.

## Checks Google fails and LibreOffice does not

| check | Google | LibreOffice |
|:--|--:|--:|
| `18\_displacement` | **217** | 146 |
| `59\_shape\_anchor` | **77** | 50 |
| `04\_chars\_missing` | **61** | 9 |
| `23\_line\_pitch` | **60** | 16 |
| `60\_text\_column\_right\_edge` | **56** | 35 |
| `17\_matched\_runs` | **53** | 17 |
| `45\_char\_accuracy` | **45** | 1 |
| `13\_text\_colours` | **41** | 9 |

## The pair, and why it is now usable

| | |
|:--|--:|
| pass every check in Google | **13** of 244 |
| pass every check in LibreOffice | **62** of 244 |
| Google half on the tree engine | **244** of 244 |
| LibreOffice half on the tree engine | **244** of 244 |

Every row above is a genuine pair: both halves were measured on the engine in the tree, so a check that fails in Google and passes in LibreOffice names a construct Google drops.

## Two documents cost one check each

Re-measuring on the current engine left two documents one Google check worse than their committed rows: `403\_crossword\_puzzle` gained `59\_shape\_anchor`, and `74\_balance\_sheet\_indented\_subitems` gained `23\_line\_pitch`. This run changed no engine code; both were last measured on an older engine with no checks stamp, and their `.docx` bytes differ from that build. The commit gate prints both rows rather than swallowing them, the corpus is a net improvement in Google, and both are recorded in `BLOCKERS.md` for the fixer.

## Stage and next

Stage is **fix**, not mine — this run measures and does not change engine code. `18\_displacement` is the class to take first: 217 documents in Google against 146 in LibreOffice. 231 documents still fail at least one check.

The staging branch `gverify-stage-20dec` is left in place, per ownership rules.
