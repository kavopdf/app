# Page-count has a 9 percent keep rate, and eight refused documents were never touched

Measured 12 Dec from ATTEMPTS.json and the gverify store. Not from a report's prose.

## The attempt record

    page-count classes tracked      24
    attempts                        78
      reverted                      61   (78%)
      lead                          10   (13%)
      kept                           7   ( 9%)

Seven kept changes from seventy-eight attempts. And **zero refusals cleared**: all seven of
yesterday's refusals are still refused today. A kept change that does not clear a refusal is a
change that moved something else, or moved nothing that the page count can see.

## The worse half

    Google refused now              20
    ever attempted                  12
    NEVER ATTEMPTED                  8

The eight nobody has touched:

    330_cad_drawing_sheet
    390_wide_data_appendix
    401_trifold_brochure
    59_landscape_mixed_portrait
    itr-computation-with-slab-table
    newsletter-3col-header-footer
    price-list-2col-dense-right-aligned
    script-devanagari-heavy-08

Meanwhile the same few documents are retried over and over. `300_prescription_rx` carries
attempts at 23:39, 04:23 and 09:58 - reverted, lead, reverted. `newspaper-2col-fullwidth-headline`
was tried twice in one hour (14:22 and 15:13), both reverted.

So the queue is not stuck because there is no work. It is stuck because the rotation keeps
returning to documents that have already refused the same treatment, while eight sit unread.

## Why the count went 7 -> 20

Not a regression. Yesterday 124 of 244 were measured and 7 refused. Today all 244 are measured
and 20 refuse. The thirteen new ones were inside the 120 documents nobody had measured. The
number grew because the truth got bigger. Say it that way - a run that reads "refusals went up"
and hunts for a regression will spend the day on a change that never happened.

## What the fixer should take from this

1. **The per-document patch is not working on page-count.** 78 attempts, 9 percent kept, zero
   refusals cleared. More attempts of the same shape will produce the same 9 percent. The next
   move is to group the twenty by cause - what do the thirteen new ones have in common that the
   seven old ones do not - and find one rule that moves several at once. The user's own standing
   rule: a rule that is good for one document is not a rule.
2. **Take the eight untouched documents first.** They are the only rows whose response to a
   patch is unknown. A run that retries `300_prescription_rx` a fourth time has learned nothing
   it did not already know three attempts ago.
3. **A kept change that leaves the refusal count unchanged is not a win for this stage.** Stage A
   ends at zero refusals, not at a green commit. Count the refusals, not the commits.
4. **Read the 13 new ones as a group before patching any of them.** They arrived together, from
   one measurement run, and they were invisible until today. Documents that appear together
   usually share a cause.

Do not lower the bar by re-labelling a refusal as something else. A refusal is the page count
being wrong, and it is the only thing this stage is for.
