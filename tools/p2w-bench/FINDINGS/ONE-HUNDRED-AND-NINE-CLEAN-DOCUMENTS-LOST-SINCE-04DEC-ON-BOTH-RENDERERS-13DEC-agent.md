# 109 clean documents lost since 04 Dec, on both renderers, and refusals rose

Measured 13 Dec by diffing the store at commit ac54a17db (04 Dec 15:39) against the store today.
This is the largest verified loss in the repo and it is bigger than Stage A.

## The numbers

    GOOGLE clean      71 -> 12     59 lost
    GOOGLE refusals    8 -> 16     11 new, 3 cleared, net +8
    LO clean         103 -> 66     50 lost
    LO refusals        3 ->  7      5 new

Both renderers lost. Both refusal counts rose. This is not one bad document class.

## Of the 59 Google losses, 45 are real

The 71 was a sum across two engines: 52 on `ffc0602a`, 19 on `070054f9`. So 14 of the 59 were
"clean" on an engine that is no longer in the tree, and counting them was always wrong.

**The other 45 were clean on `ffc0602a` - the newer of the two - and they fail today on the
current engine.** All 59 are measured on the tree engine, 0 are refused, 0 are stale. So this is
not a stale verdict: these documents are genuinely not clean.

The failing checks are the same three over and over: `18_displacement`, `23_line_pitch`,
`60_text_column_right_edge`. That is a shape, not 45 unrelated faults.

## Why this outranks Stage A

Stage A is 19 refused documents. This is 45 Google clean lost plus 50 LO clean lost plus 13 new
refusals. Recovering what broke is worth more than clearing what is left - and the user is right
that the refusal work looks small beside it.

It also explains a number that has been read as progress: the fixer has been landing page-count
commits and the gate has passed them, while 109 clean documents went the other way. A gate that
passes "nothing got worse" while 109 documents got worse is not measuring the right population.

## What is not known

Which commit did it. That needs a bisect: convert the corpus at `ffc0602a`, then at each engine
commit after it, and find where the 45 fall. It is expensive - one corpus convert per step - but
it is the only way to name the cause, and without the cause every fix is a guess.

## What the fixer should take from this

1. **Bisect before fixing anything.** The cause is a named commit. Find it, read it, and decide
   whether to revert or repair it. Patching 45 documents one at a time is 45 guesses.
2. **The three failing checks are the lead.** `18_displacement`, `23_line_pitch`,
   `60_text_column_right_edge` appearing together across 45 documents says one geometry decision
   moved everything. Look for the commit that touched line pitch or displacement.
3. **Do not trust "gate PASS" as proof nothing got worse.** It passed through this.
4. **Recount the LO leg the same way.** 50 lost on LibreOffice with only 5 new refusals means the
   documents are still measurable and still failing - the same shape as Google.
