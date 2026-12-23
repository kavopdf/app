# 24 Dec — `truthnow.py` and `gverify.py` disagree on the Google clean count, and `charter.py` copies the wrong one

**Found by running `charter.py --write`, which the report's own self-check told me to run.**

`charter.py --write` rewrote `FIXER-BRIEF.md`'s charter line to:

    today       0 clean of 0 scored in Google;  240 clean of 244 in txt

That is not an improvement on the stale line it replaced (`0 clean of 14 scored`), it is a different
wrong answer: **0 of 0 scored** claims nothing was scored, while `gverify.py --report` says
**244 verified, 28 pass every check offered, 0 refused**, and `truthnow.py` says
*"measured 24 min ago … NOT COUNTED 28 row(s) pass every check but were measured on another engine."*

So the two tools read the same store and disagree about the denominator: `gverify` counts 244 scored
and 28 clean (carrying 28 on identical `word/document.xml` bytes); `truthnow` counts only what was
measured on the engine in the tree and therefore reports 0 scored.

**This is the exact failure shape OWNERSHIP.md names**: "a number that does not describe the thing it
is printed against". A charter that tells every run "0 clean of 0 scored" is a charter that tells
every run the product has no measurements at all.

I reverted `FIXER-BRIEF.md` rather than commit the worse line. The next run's Stage D item is to make
`truthnow.py` and `gverify.py` agree on the denominator — most likely by having `truthnow` count a row
as scored when its `word/document.xml` hash is the one this build emits (which is what `gverify`
already does, and what its own report line explains: "the rest are current because their
word/document.xml is the hash this build emits - the same document, not the same code").

Do not paper over it in `charter.py`; fix the disagreement at the source or the charter will keep
printing whichever number the last edit happened to read.
