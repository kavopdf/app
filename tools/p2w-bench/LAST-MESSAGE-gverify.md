# gverify — the Google side is complete, and both halves now sit on one engine

The run started on stage `measure-google` with one document left. It measured that document, then closed
the LibreOffice backlog with `--lo-stale` until the tool reported `0 still stale`. Google and LibreOffice
are now both measured on the engine in the tree, `f909929be1cbc03c`.

## Where the corpus stands

| figure | value | source |
|---|---:|---|
| documents measured through Google | 244 of 244 | `gverify.py --report` |
| refused on page count | 0 | `gverify.py --report` |
| pass every check offered | 28 | `gverify.py --report` |
| fail at least one check | 216 | `gverify.py --report` |

## The clean count — and it is STALE

`truthnow.py` prints, exactly:

    TRUTH  clean 0 of 244
    engine f909929be1cbc03c
    NOT COUNTED  28 row(s) pass every check but were measured on another engine
    STALE  28 row(s) carry a different engine

**Do not read that `0` as the current clean count.** The tool says so itself. The `28` rows that pass
every check are current by their `word/document.xml` bytes, not by the engine stamp, and truthnow counts
only stamp-carried rows. `gverify.py --report` agrees from the other side: `CLEAN on google 0 measured on
THIS engine + 28 carried from older engines = 28`.

## The two renderers, now paired on the same engine

| renderer | pass every check offered | pairs on the tree engine |
|---|---:|---:|
| Google Docs | 28 of 244 | 244 of 244 |
| LibreOffice | 74 of 244 | 244 of 244 |

This is the first time the pair is complete on one engine. The gap is the deliverable: LibreOffice
honours constructs Google drops, so a document that passes one and fails the other names the construct.

## The five checks that cost the most documents

| check | documents failing |
|---|---:|
| `18\_displacement` | 208 |
| `59\_shape\_anchor` | 75 |
| `04\_chars\_missing` | 61 |
| `17\_matched\_runs` | 57 |
| `60\_text\_column\_right\_edge` | 55 |

## Stage

`stage.py` now reads `fix`: `216 documents still fail a check`, next action `fix one class at a time`.
That is the fixer's stage, not this cron's. This cron measured; it changed no engine code.

Committed and pushed: `benchmarks/gverify/` and `benchmarks/gverify-lo/` both carry this run, so the next
run reads a complete table instead of restarting.
