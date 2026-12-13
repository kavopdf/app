# The Google 52: seven are named, thirty-four hide in the rebuild

Bisected 13 Dec on the 52 documents that were clean on engine `ffc0602a` at 04 Dec.

## Day by day, how many of the 52 stayed clean

    04 Dec  4982c8f06    48
    05 Dec  b28b15f24    48
    06 Dec  9fa4f7322    41     <- 7 lost
    07 Dec  21e5516f2     0     <- rebuild, not a measurement
    08 Dec  1de9f2019     0     <- rebuild
    09 Dec  70d0808b8     6
    10 Dec  a18121d32     7
    11 Dec  d88aae027     7
    12 Dec  1bb3c040a     7
    13 Dec  81d6a88ea     7

## The seven, named

The 05 Dec snapshot is 07:41; the 06 Dec snapshot is 19:51. In that window exactly **one** commit
touches the engine:

    53cf32897   06 Dec 17:28
    engine: a ticked checkbox the page DREW is a run at its own column (391 +8, 318 +1, 0 regressions)

It landed at 17:28, two and a half hours before the snapshot that shows 41. It claims 0
regressions; the store shows 7 of the 52 gone. That is the boundary.

## The thirty-four, and why the store cannot name them

07 and 08 Dec both read 0 of 52. That is not 41 documents failing - it is the store mid-rebuild:
07 Dec held 108 rows on `7937e17c` and 127 on `08755fe5`, split down the middle, each counted once.
A document clean on one engine and re-measured on the other reads as failing.

By 09 Dec the rebuild has settled and the honest number appears: **6 of 52**, then 7. So the real
loss between 06 Dec (41) and 09 Dec (7) is 34, and it happened inside a window where the store was
half old and half new. Daily snapshots cannot pin a boundary inside that window.

## What the fixer should do

1. **Take 53cf32897 first.** It is a named boundary with 7 documents and one commit. Cheap.
2. **Then bisect 08 Dec to 09 Dec by engine, not by day.** The 34 sit between engine `7937e17c` /
   `08755fe5` and `0ef903d2`. Measure the 52 on each engine in that stretch; the store's own rows
   for that window are mixed and cannot be trusted as a before/after.
3. **Do not read the 07-08 Dec zeros as a catastrophe.** They are a rebuild. Two days of reports
   read them as a collapse.
4. **The rebuild is itself a defect worth naming.** A rebuild that overwrites half a store makes
   every before/after comparison in that window meaningless. That is how 34 documents went
   unaccounted for a week.

## Where the whole loss now stands

    LO    first boundary    e3d0ac784     33 documents    named
    LO    second boundary   two commits   39 documents    narrowed, one measurement away
    G     first boundary    53cf32897      7 documents    named
    G     rebuild window    unknown       34 documents    needs an engine-by-engine bisect

Seventy-three of the losses now have a commit or a two-commit window. Thirty-four sit inside a
rebuild that destroyed the evidence.
