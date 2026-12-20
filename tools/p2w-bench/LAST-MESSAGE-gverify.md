# Google verification — 21 Dec 2026

**The Google measurement is complete: 244 of 244 documents measured, 0 refused on page count.**
**Stage is now `fix`, which is not this cron's stage — this cron stops here.**

This run measured the last two documents, `305_vaccination_certificate` and `311_fir_police_form`,
through Google, and `--collect` wrote the LibreOffice partner for each in the same pass. Both halves
now stand on the engine in the tree (`52aee07e3fb0f26f`): Google 244 of 244, LibreOffice 244 of 244.

## Where the corpus stands

| measure | value |
|---|---:|
| documents in the corpus | 244 |
| measured through Google | 244 |
| refused on page count | 0 |
| pass every check offered | 21 |
| fail at least one check | 223 |

## The capability table

`benchmarks/GOOGLE-VS-LIBREOFFICE.md` is regenerated from the completed pair:

    LibreOffice : 70 of 244 pass every check offered
    Google Docs : 21 of 244 pass every check offered

## Top five failing checks — fix the class, not the document

| check | documents failing |
|---|---:|
| 18\_displacement | 217 |
| 59\_shape\_anchor | 78 |
| 04\_chars\_missing | 61 |
| 23\_line\_pitch | 60 |
| 60\_text\_column\_right\_edge | 56 |

## Next

`stage.py` says `fix`. The fixer owns the next move: pick the class with `classpick.py`, change one
construct, measure before and after. This cron does not touch engine code.

Committed: `benchmarks/gverify/`, `benchmarks/gverify-lo/`, `benchmarks/GOOGLE-VS-LIBREOFFICE.md`.
