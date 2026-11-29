# Why nothing moved

Because the gate refused on a leg I did not know existed, and the run before mine did not know either.

The last two reports say the same sentence: an engine change costs a full-corpus re-score and that
does not fit the slot. I spent this slot measuring that sentence instead of repeating it. What it
decomposed into:

1. build the patched engine - **43 s** on a warm pod.
2. convert all 214 documents on it - **three slices, about 9 minutes**, 0 failures, stamp written for
   `4fa5e1e4e9352264`. The 38-minute figure in the brief is stale; `corpus-slice.py -j 4` does 53
   documents a call.
3. score them - **this is the leg that does not exist.** `benchmarks/RANKING.csv` is the docx score
   table and no script in `tools/p2w-bench/` writes it. Thirteen files read it; `txt_rank.py` is the
   only writer and it writes `txt/RANKING-TXT.csv`.

So the refusal was not "the corpus is too expensive to measure". Two of the gate's three legs ran
and passed on the patched corpus - `docx: no document got worse, and no new one joined the debt`, and
`google-safe : no construct Google ignores has spread` - and the third refused because a file nothing
produces was still on the old fingerprint.

Nothing moved because the pipeline has no producer for its own score table, and every run since 24 Nov
has read that as "out of time" and gone looking for a cheaper class instead. That is the finding.

The patch itself is unchanged and still the one to land: `29NOV-PA-FIT-RESERVE.patch`, measured in
Google on 29 Nov at 07:13 - `350_question_paper` 2 pages -> 1, `itr-computation-with-slab-table`
2 pages -> 1, both gaining a verdict (40/42 and 43/47). Its content is clean on both legs that can be
run. What it cannot do is earn a stamp from a table nothing writes.
