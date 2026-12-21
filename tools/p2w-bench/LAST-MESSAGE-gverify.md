# gverify - not my stage: fix

**Stage: fix.** The Google half of the corpus is already measured, so there is nothing left for this
cron to do. No document was uploaded, converted, exported or collected this run, and no result file
was written.

## Where the measurement stands

| item | value |
|---|---:|
| corpus documents | 244 |
| verified through Google | 243 |
| pass every check offered | 21 |
| fail at least one check | 222 |
| refused on page count | 0 |
| records on an older engine, queued for re-measure | 1 |

The LibreOffice half is complete as well: 244 of 244 pairs, against 243 of 244 on the Google side, on
the engine in the tree. Both renderers were measured on the same source PDF with the same instrument,
which is what makes the pair name a defect rather than describe one.

## The classes the fixer has to choose from

Failures by check, counted over the documents that were scored:

| check | documents failing |
|---|---:|
| `18\_displacement` | 216 |
| `59\_shape\_anchor` | 77 |
| `04\_chars\_missing` | 61 |
| `23\_line\_pitch` | 60 |
| `60\_text\_column\_right\_edge` | 56 |
| `17\_matched\_runs` | 53 |
| `47\_margins` | 46 |
| `45\_char\_accuracy` | 45 |

## What this run did not do, and why

The stage computed from the results on disk is fix, not measure-google, not matrix, not classify. The
capability table is current and the two halves agree on which engine they were measured with, so
neither of the measuring stages has work left. Changing engine code belongs to the fixer cron alone,
so this run stops here rather than touching a construct.
