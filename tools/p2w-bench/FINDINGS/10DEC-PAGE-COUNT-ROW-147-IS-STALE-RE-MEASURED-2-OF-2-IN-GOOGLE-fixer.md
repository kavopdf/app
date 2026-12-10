
## Correction: the corpus pass landed while this run was measuring it

Origin's `46e55df6a` (gverify, 244-document pass) measured **all 244** on the tree engine. The
report now reads:

    244 verified | 10 pass every check offered | 174 fail at least one | 60 refused (page count)

So the true refusal count on the engine in the tree is **60**, not the 16 that the 62-document
slice showed at the start of this run, and Google clean is **10**. Origin's record for
`mutual-fund-statement` is `ok` on the same engine, measured 14 minutes before this run's own
render of the same document - two independent Google renders, same verdict. The row was stale;
that is the only claim this run makes about it.
