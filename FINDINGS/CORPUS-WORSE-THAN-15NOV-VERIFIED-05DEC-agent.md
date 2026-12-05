# The corpus is worse than the 15 Nov reference - verified, not reported

The fixer's run report said "Corpus improvement vs 15 Nov: -14.01% - mean 6.71 -> 7.65". I checked
it against the two files rather than trusting the sentence, because a mean is easy to print and hard
to read.

## Verified

From benchmarks/RANKING.csv (current) and benchmarks/RANKING-BASELINE.csv (the 15 Nov reference):

    share5 mean, current   7.65   n=243
    share5 mean, baseline  6.71   n=243
    delta                 +0.94  -> WORSE

`share5` is the column the -14.01% refers to: it is the only one whose mean is 7.65. The other
columns are share1 19.74, share2 13.71, share3 11.02, share10 4.37 - so the report's number is
share5 and it is real.

The sign convention: a HIGHER share is worse (share is the share of the page that is wrong). The
mean moved up, so the corpus got worse. "-14.01%" is the improvement figure, and it is negative.

## What makes this confusing, and why it is worth writing down

The same report lists these under "Best results this round":

    415_inline_images                89.04 -> 0.00   (-89.04)
    411_nested_xobject_transforms    31.05 -> 0.00   (-31.05)
    itr-computation-with-slab-table  68.82 -> 38.48  (-30.34)

Those ARE large improvements - a few documents went from 89% wrong to 0% wrong. And yet the corpus
mean got worse. Both are true: a handful of documents improved enormously while more documents moved
the other way, and the mean follows the many, not the few.

So a per-document diff is the only way to see this. The mean hides it, and the "best results" table
actively misleads - it shows the three biggest wins and says nothing about the losses.

## One more inconsistency in the same file

`415_inline_images` carries `signature = clean` in RANKING.csv while `share1 = 0.0` and its rank is
242 of 244. A document ranked 242 with a 0.0 share is either perfectly clean or completely wrong,
and the two readings are opposite. That contradiction is worth resolving before anyone quotes the
ranking again.

## What the fixer must do first

Per-document share5 diff, current against baseline. Name every document that moved worse and why.
A corpus worse than its own reference is not a corpus that may keep taking new classes.
