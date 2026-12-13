# Twenty-six days: the real peaks, and the real regression

Measured 13 Dec by walking the git history of both stores, one commit per day, and counting each
day's tree. 26 days, 18 Nov to 13 Dec.

## The peaks, and what they were measured on

    Google clean, max        71     04-05 Dec   THREE engines in the store
    Google refusals, min      5     25 Nov
    LO clean, max           138     23-25 Nov
    LO clean, single engine 128     08 Dec      one engine, 244 rows
    LO refusals, min          2     19-25 Nov
    txt clean, max          233     06 Dec to 13 Dec

## The one number that is not an artifact

The Google peaks are mixed-engine sums: 05 Dec held 236 rows on `ebbffd9f` plus two other
engines, 06 Dec held 236 on `00af61aa` plus two more. So no single engine ever had 71 clean.
The Google 71 is a sum, and it has been quoted as if it were a state.

**The LO drop is real, and it is on one engine every day:**

    08 Dec   engine 8ed6314c   244 rows   128 clean
    09 Dec   engine 0ef903d2   244 rows    97 clean
    10 Dec   engine 689aeca8   244 rows    67 clean
    13 Dec   engine a8562a56   244 rows    66 clean

No mixing. No stale rows. LibreOffice lost **62 clean documents in two days**, 08 to 10 Dec, and
has not recovered since. That is the largest verified regression in the repo and nobody has named
it.

## The 07 Dec collapse was not an engine break

07 Dec reads 0 clean and 191 refused, which looks catastrophic. It is a store mid-rebuild: that
day held 108 rows on `7937e17c` and 127 on `08755fe5`, split down the middle. Each row was counted
once, so documents clean on one engine and re-measured on the other read as failing. The 191 is an
artifact of counting a store that was half old and half new.

Anyone reading "refusals went 8 to 191 overnight" as an engine failure is reading a rebuild.

## What this means

1. **The LO regression is the real one.** 128 -> 66 on a single engine, 08 to 10 Dec, is 62
   documents. It is bigger than the Google loss and it is cleaner evidence because no engine
   mixing is involved.
2. **The Google 71 was never a state.** It was a sum across two or three engines. The honest
   Google single-engine peak is lower and has never been computed.
3. **The 07 Dec 191 refusals is not a fault to chase.** It is the store mid-rebuild. Chasing it
   wastes a day.
4. **The bisect should target the LO leg first.** Find the engine commit between 08 and 10 Dec
   where LO went 128 -> 97 -> 67. Three single-engine snapshots, two boundaries, one cause. That
   is the cheapest possible bisect in this repo.

## What the fixer should take from this

- Bisect LO between 08 Dec (`8ed6314c`, 128 clean) and 09 Dec (`0ef903d2`, 97 clean) first. One
  boundary, 31 documents, one commit to read.
- Then between 09 Dec and 10 Dec (`689aeca8`, 67 clean) for the next 30.
- Do not bisect the 07 Dec 191. It is a rebuild, not a regression.
- Report LO single-engine clean as the primary LO number from now on. The mixed sums have hidden
  this for weeks.
