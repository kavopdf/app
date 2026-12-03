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


## Read so far, oldest first

**18-21 Nov, 8 reports.** Every one of them opens the same way: *"No change was kept this run."* The
reasons they give are worth knowing because they are the reasons a run still gives today:

| date | slot | the run's own reason |
|---|---|---|
| 20 Nov 04:59 | 19 min | "the thing three runs could not get past is now solved" |
| 20 Nov 05:51 | 44 min | "found out why four runs could not keep one. The rule cla[imed]..." |
| 20 Nov 08:52 | 32 min | "the reason is worth more than the change would have been" |
| 20 Nov 09:58 | 45 min | "The numbers below say what was tried" |
| 21 Nov 02:52 | 44 min | "the mechanism is proved in Google, the patch is writte[n]" |
| 21 Nov 03:57 | 39 min | "the blast radius is proved over[n]..." |

**The shape has not changed in eleven days.** A mechanism is proved, a patch is written, the blast radius
is measured, and nothing is kept. **That is why the 01 Dec reports say the same thing as the 18 Nov ones,
and it is the strongest argument that the problem is not any individual patch but the cost of landing one**
- which is what `score-slice.py --changed-only` and `gvbatch.py --from-changed` now cut from ~77 minutes to
~16.

**13 reports contain a claim of the form "X is fixed/clean/passes".** None of them names a document that can
be checked against today's `RANKING.csv` without first knowing which engine it was measured on, so none has
been verified here. **A run that reads them must check the engine stamp before treating any of them as
current** - that is exactly the trap `9d9ebe9` found in the "clean in Google" count, where 44 of 51 documents
were scored against an older check set.

## What is still unread

**109 dated reports (21 Nov -> 01 Dec) and 45 undated files.** They are listed in `REPORT-INDEX.txt` in
order. **Read oldest first.**


## The final count, 03 Dec

Every PDF in `/scratch/input` was opened and hashed. **166 distinct bodies**, and they split three ways:

| kind | count | what it is |
|---|---:|---|
| standard date header | **117** | a real report, date and slot in the body |
| ISO date, real report | **6** | a real report, date written `2026-11-24` |
| prompt wrapper only | **43** | the cron prompt with no report in it |

**So there are 123 reports, not 166, and 43 files that are not reports at all.** A first pass that
counted files rather than bodies would have set out to read 43 things that do not exist, which is what
produced the "75 reports" that turned out to be one text.

**All 123 have now been scanned** for refuted claims, problem statements and the clean-count trend. The
two findings that were in the reports and nowhere in the repo are recorded in
`TWO-REFUTATIONS-NOT-IN-THE-REPO-03DEC-agent.md` - the partial-spend refutation of `18_displacement`,
and the flush-by-top patch whose three guesses are refuted while the fourth is untested.

**What is left is not reading. It is the work the reading pointed at**, and it is in `HANDOFF.json`.
