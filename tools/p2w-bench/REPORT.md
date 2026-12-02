# gverify - Google measurement is complete

The last documents went through Google this run. Every document in the corpus now has a Google result, so this cron's measuring work is finished and the stage has moved on to the fixer.

| metric | count |
|---|---:|
| documents with a Google result | 214 |
| scored | 206 |
| refused (page count) | 8 |
| pass every check offered | 52 |
| fail at least one check | 154 |

## Top failing checks

| check | documents |
|---|---:|
| 18\_displacement | 107 |
| 04\_chars\_missing | 54 |
| 59\_shape\_anchor | 49 |
| 60\_text\_column\_right\_edge | 48 |
| 13\_text\_colours | 32 |

## Both renderers

| | pass every check offered |
|---|---:|
| LibreOffice | 88 of 206 |
| Google Docs | 52 of 206 |

Both halves are on the engine in the tree, so the pairs are comparable: Google on 206 of 206 pairs, LibreOffice on 206 of 206 pairs. No LibreOffice backlog was left behind - the stale check found nothing to re-measure.

## Stage

Stage is **fix**. Next action: fix one class at a time; 154 documents still fail a check. That is the fixer cron's work, not this one's.
