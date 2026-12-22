# P2W gverify - Run Report

**22 Dec 2026 · 08:27 IST**

> A Google number with no LibreOffice partner says a document fails but not which construct.

This run finished the Google side. Both documents the planner still listed were staged, converted in
Docs, exported, collected, and their LibreOffice halves came with them, so nothing is left in the
backlog on either renderer. The commit was refused once by the pre-commit gate on a stale row and
landed under the named single-document acceptance; the two numbers and the document-bytes evidence
are written into `BLOCKERS.md` rather than argued with here. Nothing in the engine was touched.

## Where the pass stands

| | |
|---|---:|
| Corpus documents | 244 |
| Measured through Google | 244 of 244 |
| Scored | 244 |
| Refused on page count | 0 |
| Pass every check offered | 21 |
| Fail at least one | 223 |
| Documents still to measure | 0 |

## Both renderers, same tree engine (bd92cc904b0c3beb)

| Renderer | Pairs on this engine | Pass every check offered |
|---|---:|---:|
| LibreOffice | 244 of 244 | 70 of 244 |
| Google Docs | 244 of 244 | 21 of 244 |

## Top five failing checks

| Check | Documents failing |
|---|---:|
| 18\_displacement | 217 |
| 59\_shape\_anchor | 78 |
| 04\_chars\_missing | 61 |
| 23\_line\_pitch | 60 |
| 60\_text\_column\_right\_edge | 56 |

## Stage and next

`stage.py` reads **fix** (changed from measure-google this run): the measurement half is complete and
223 documents still fail a check. `--lo-stale` found nothing stale, so the LibreOffice half needed no
work. The capability table in `benchmarks/GOOGLE-VS-LIBREOFFICE.md` regenerates byte-identical from
the committed results, so the matrix deliverable is current and this cron's measuring work is done.

Next belongs to the fixer: one class at a time, `18_displacement` first at 217 documents.
