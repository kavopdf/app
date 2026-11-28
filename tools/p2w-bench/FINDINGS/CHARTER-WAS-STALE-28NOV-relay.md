# The charter was eight days stale, and it understated the goal by 43 documents

**28 Nov 2026 · relay fixer run, slot 23:18 IST · instrument fix, 0 documents moved (by design)**

## What was wrong

`tools/p2w-bench/FIXER-BRIEF.md` opens with the CHARTER - the three lines every fixer run reads
first, and the only statement in the repo of how far the corpus is from done:

```
corpus      213 PDFs
today       6 clean of 192 scored in Google;  186 clean of 213 in txt
the gap     186 documents, and they are the reason this exists
```

Nothing in the repository writes those numbers and nothing checks them. `grep -rn "clean of"
--include=*.py tools/p2w-bench/` returns one unrelated comment in `verify-change.py`; no tool
touches the block. They were true on about 20 Nov and they were still being printed on 28 Nov,
after two engine changes, a new corpus document and 43 more documents reaching clean.

## What the stores actually said, measured in this run

| line | the charter said | the stores say | how it was checked, twice |
|:--|:--|:--|:--|
| corpus | 213 PDFs | **214** | `ls /scratch/work/p2w/corpus/*.pdf \| wc -l` = 214, independently `RANKING-TXT.csv` has 214 rows |
| Google | 6 clean of 192 scored | **49 clean of 206 scored** (8 refused on page count) | `benchmarks/gverify/*.json`: 206 `status: ok`, 49 with an empty `failed`; corroborated by `report.py`'s own row, "Fixed - Google, every applicable check · **49 of the 206** re-measured" |
| .txt | 186 clean of 213 | **209 clean of 214** | `step_txt.py` prints `.txt: 214 scored, 5 failing, 209 clean`; corroborated row-for-row by `txt/RANKING-TXT.csv` and the newest `txt/STATE-TXT.json` (`at 2026-11-28 13:48`) |
| the gap | 186 documents | **165** | 214 − 49 |

The error is not random in its direction. It said **6** clean in Google where the truth was **49** -
an eightfold understatement - and **186** clean in .txt where the truth was **209**. Both errors make
the work look further from done than it is, in the one document that tells a run what it is for.

It also contradicts itself: 186 clean + 186 gap = 372 against a corpus of 213, so the two numbers
in the same three-line block cannot both be right. A block whose own arithmetic does not close is a
block nobody recomputed.

## Why this is a defect and not housekeeping

The charter is the instruction set. This run read it and believed it: "186 clean of 213 in txt"
reads as 27 .txt documents failing, and the real number is 5. The class decision a fixer makes
depends on that number - `classpick.py` was still refusing on `PENDING FIRST` while the brief
said the .txt half had 27 open documents in it.

The bench already has a rule for exactly this shape of failure, written for the .txt half:
*a number that cannot move cannot show progress.* The charter's numbers could not move at all, and
nothing noticed for eight days.

## The fix

`tools/p2w-bench/charter.py` - reads the two committed stores and rewrites the three lines.

* `--check` exits 1 when the charter disagrees with the stores, so drift is a refused step, not a
  paragraph. This is the half that stops it going stale again.
* `--write` rewrites the block in place.
* No arguments: prints before/after and changes nothing.
* Both stores are committed, so it runs on a cold pod with no corpus, no renderer and no Drive.

The definitions are the bench's own, not new ones: Google *scored* means `status: "ok"` (a
`page_count_refused` record has not been compared line by line and is not a pass - `report.py`'s
"Not scored" row); *clean* means `failed` is empty; .txt clean means `failed == 0` in
`RANKING-TXT.csv`, which is what `step_txt.py` prints.

## Falsification, run before the commit

| test | expected | measured |
|:--|:--|:--|
| `--check` on the stale charter | exit 1, prints both blocks | exit **1** |
| `--write`, then `--write` again | second run is a no-op | "charter already current - nothing to write" |
| `--check` after the write | exit 0 | exit **0** |
| one digit drifted (`209 clean of 213`) | exit 1, file untouched | exit **1**, file still said 213 |
| the block removed from the file | refuse, exit 2, write nothing | exit **2**, "Nothing written - this tool rewrites a block it can find, never one it guesses", file byte-identical |
| the numbers against a second source | agree | Google 49/206 matches `report.py`; txt 209/214 matches `step_txt.py` |

## What it does not do

It moves no document. This is an instrument fix and the report says so: **0 attempts, 0 documents
moved, 0 kept**. It changes what the next run is told, not what the corpus renders.

It also does not touch the other stale numbers in the brief - the leverage table, the class
history, the rotation. Those are computed on demand by `classpick.py` and `pending.py`, which is
the right design; the charter was the one block that was frozen instead.
