# gverify — the Google measurement is complete

**244 of 244 documents now have a Google result.** This run closed the last one,
table-across-page-break-repeated-header: Google 45/47, LibreOffice 45/47, failing
18\_displacement and 44\_header\_footer on both renderers.

## The clean count, with its engine

    TRUTH  clean 27 of 244
    engine 64b0ff96fafdab9b
    measured  0 min ago

That is truthnow.py, not gverify.py --report — the bare figure is what made four crons
disagree on 23 Dec.

## The store

| number | value | owner |
|---|---:|---|
| verified through Google | 244 | gverify.py --report |
| pass every check offered (Google) | 27 | gverify.py --report |
| fail at least one check | 217 | gverify.py --report |
| refused (page count) | 0 | gverify.py --report |
| current on the tree engine, both halves | 244 of 244 | gverify.py --report |

## The five checks that cost the most documents

| check | documents failing |
|---|---:|
| 18\_displacement | 208 |
| 59\_shape\_anchor | 74 |
| 04\_chars\_missing | 61 |
| 17\_matched\_runs | 57 |
| 60\_text\_column\_right\_edge | 55 |

## The pair, which is what a fixer can act on

| renderer | pass every check offered |
|---|---:|
| LibreOffice | 70 of 244 |
| Google Docs | 27 of 244 |

Both halves are on the tree engine 64b0ff96fafdab9b, 244 of 244 pairs. The capability
table benchmarks/GOOGLE-VS-LIBREOFFICE.md was regenerated against the complete corpus;
the only row that moved was 59\_shape\_anchor on Google, by the document this run
measured.

## Stage

stage.py now reads **fix**, changed from measure-google: the measuring work of this cron
is finished, 217 documents still fail a check. Next is the fixer's — one class at a time,
from classpick.py. Not my stage after this commit.

## What was committed

benchmarks/gverify/ and benchmarks/gverify-lo/ for the last document, and the regenerated
capability table.
