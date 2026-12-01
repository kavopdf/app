# 166 reports in /scratch/input, 21 read, 145 to go. This is the plan for the rest.

The user asked for every unread report to be read, judged by date and time, with each claim verified
against the repository before anything is changed. This is what a run needs to do that without
re-deriving the file set.

## What is actually there

`REPORT-INDEX.txt` lists **166 distinct report bodies**, collapsed from ~400 PDFs.

**The collapse matters.** Every `P2W_*.pdf` in `/scratch/input` contains the cron prompt **and** the run
report. Matching a date header against the whole file returns the prompt's header for every file, which
is how a first pass "found" 75 reports that were all the same text. The body must be cut at
`P2W ... - Run Report` and hashed from there.

| kind | count |
|---|---:|
| fixer | 122 |
| gverify | 22 |
| watchdog | 19 |
| baseline | 2 |
| other | 1 |

**121 carry a readable timestamp**, spanning **18 Nov 15:58 → 01 Dec 14:52**. The other 45 have no date
in the body and are listed last; they are mostly prompt-only files and should be read as such, not as
reports.

## How to read them

```python
import pymupdf, glob, re, hashlib
for p in sorted(glob.glob('/scratch/input/P2W_*.pdf')):
    t = "\n".join(pg.get_text() for pg in pymupdf.open(p))
    m = re.search(r'(P2W[^\n]*- ?Run Report)', t)
    body = t[m.start():] if m else t                 # strip the prompt wrapper
    h = hashlib.sha256(body.encode()).hexdigest()[:10]   # dedupe key
```

**Oldest first, one at a time, and verify before changing.** That order is the instruction and it is
also the only one that makes sense: a later report supersedes an earlier one, so reading backwards
means acting on a claim that has already been replaced.

## What the first pass already found

593 distinct problem statements across the 166. The four that repeat most:

| count | statement |
|---:|---|
| 28 | "a document that drew the wrong number of pages cannot be compared" |
| 12 | "does not exist and reports success while nothing happens" |
| 10 | "REFUSED — N number(s) in this health report are not in the tool output" |
| 9 | "stage.py reads the committed copy. A run that does not commit restarts" |

**None of the four is new.** The first is `page_count_refused`, already the fixer's. The second is the
same shape as `ad50326`, `a187440` and `31a876f` — a mechanism that existed and was not connected. The
third is `cronreport.py`/`report.py`'s own self-check. The fourth is already in HANDOFF.

**So the remaining 145 are unlikely to hold an undiscovered class.** They are worth reading because a
report can be wrong in a way that has already been acted on, and because the user asked. They are not
worth reading *instead of* the work in HANDOFF.

## What a run should do with a finding

**Verify it against the repository first.** Two of this agent's own claims died that way on 01 Dec: the
spacer as the cause of the 84-document regression (measured 47.48 -> 47.48), and share@5px being
inverted (refuted by `p2w.py:1053`, which returns "none" when share5 <= 1.0). **Both looked airtight
from a distance and neither survived contact with the code.**
