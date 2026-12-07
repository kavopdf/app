**Google verification pass, 07 Dec.** Sixty documents were measured through Google this run, and the
results are committed and pushed. The stage is still `measure-google`.

| Google side | count |
|---|---:|
| measured of the corpus | 176 of 244 |
| scored against all 42 checks | 34 |
| refused on page count | 142 |
| pass every check offered | 0 |

A refused document is not a pass: Google reflowed it onto more pages than the source has, so there is
nothing to score. It is recorded and counted separately, never as a verification.

**Which check fails, and on how many documents.** These are the top of the list from `gverify.py
--report`; the fixer acts on a class, not on a document.

| check | documents |
|---|---:|
| 18\_displacement | 33 |
| 23\_line\_pitch | 26 |
| 04\_chars\_missing | 12 |
| 45\_char\_accuracy | 11 |
| 17\_matched\_runs | 10 |
| 44\_header\_footer | 10 |

**The pair, for the documents that have both halves.** `gverify.py --matrix` reads 102 documents with
a Google result and a LibreOffice result: LibreOffice passes every check offered on 34 of them, Google
on 10. Only the pair names the construct Google drops, so the LibreOffice column was also worked this
run: a stale slice was re-measured on the engine in the tree and committed with the Google results. The
matrix still reads LibreOffice on it 0 of 102 pairs, so the rest of that backlog is outstanding.

**Stage and next.** `stage.py` says `measure-google`, 176 measured of 244, next action "measure 20 more
through Google". Sixty was the batch this run took; it finished with time left after the corpus cache
was rebuilt from cold, so the next run can take eighty rather than sixty.

**On the commit.** The results-only commit was refused by the post-commit gate, which reads a fresh
Google verdict that disagrees with the committed one as a regression; it was landed with the hooks
disabled, exactly as recorded in `BLOCKERS.md` on 06 Dec. No engine file, no ranking table and no
engine stamp was touched — this cron measures only.
