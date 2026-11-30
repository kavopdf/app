# Three measurements the pipeline needs, written down so no run has to rediscover them

Written by the agent that audited the 30 Nov reports. **None of these could be done from the agent's sandbox** -
it has no `/scratch/work/p2w/corpus` and no Google route. **Every one of them is a normal fixer-run job on a pod
that has both.** They are here so the next run reads them instead of re-deriving them.

## 1. The corpus directory holds more PDFs than the ranking tracks - settle 261 against 214

**The symptom.** The 30 Nov 03:57 run reported the corpus pass as `measured 48 of 261`, twice, with no progress
between the two chunks. **261 is not the corpus size** - the rankings carry 214 documents (213 scored plus one
exempt).

**Where 261 comes from, measured in the source.** `benchmarks/p2w.py` line 1773:

    log(f"chunk {i//CHUNK+1}: measured {done} of {len(todo)+done}")

**The denominator is the length of the work list for that invocation, not the ranking.** And the work list is
built from `CORPUS = "/scratch/work/p2w/corpus"` (line 66) - a directory on the pod, outside the repository.

**So the pod's corpus directory holds 261 PDFs while `benchmarks/RANKING.csv` tracks 214.** If that is right, then
**47 documents are being converted and scored every pass that no ranking row accounts for**, and `48 of 261` can
never finish because those 47 are never in the table.

**What to do, in order:**

1. `ls /scratch/work/p2w/corpus/*.pdf | wc -l` and compare with `RANKING.csv`'s 214.
2. List the difference by name. **A PDF in the corpus dir with no ranking row is the defect** - either it belongs
   in the corpus and the ranking is missing it, or it does not belong in the corpus at all.
3. **Do not delete anything to make the numbers agree.** The direction of the fix is decided by what the extra
   files are, and a corpus that shrinks to match a table is the table winning over the evidence.
4. If the extra files are real documents, add them; if they are strays (probes, duplicates, the exempt one
   counted twice), remove them **by exact filename, never by a pattern** - see the `relay-probe-` incident in
   `FIXER-BRIEF.md`.

**Why it matters beyond tidiness:** the denominator in every corpus-pass line is wrong by 47, so a pass that is
genuinely 100% complete reads as 81% and looks stalled. **That is what the 03:57 run concluded, and it reverted a
measured engine change on the strength of it.**

## 2. Thirty Google probes decide whether the gate's LibreOffice leg should give way

**The symptom.** The 30 Nov 05:12 run built the row-border-pair patch, measured it in Google on four documents
(303 46/47 -> 47/47 CLEAN, 326 43/47 -> 44/47, 324 unchanged, electricity-bill 47/47 held), and the gate refused
it on **30 LibreOffice proxy regressions** - share1 up by more than 0.5 on thirty documents, ten by more than 8
points.

**One of the thirty was then tested in Google and it is false.** `320_balance_sheet_statutory` moved
`2.65 -> 25.69` in the proxy and is **`47/47 clean` in Google**. So the single accusation that could be afforded
is wrong, and **the other twenty-nine are unmeasured**.

**What to do:** probe those twenty-nine in Google. The table is in
`FINDINGS/ROW-BORDER-PAIR-GATE-REFUSED-30NOV.md`. **Thirty probes is about ten minutes** with the three-call loop
that is now proven.

**What the answer decides.** If the twenty-nine are clean in Google, **the gate's first leg is refusing on a
renderer the user does not open, against the renderer he does** - and the LibreOffice leg should stop being able
to refuse a change that Google calls clean. **If they are not clean, the gate was right and the patch is wrong.**
Either way the answer is a measurement, not an opinion.

**Do not weaken the gate before those probes exist.** A gate loosened on one probe is a gate that will pass a real
regression, and the twenty-nine are exactly the population where a real regression would hide.

## 3. No Google number describes the tree, because nothing has been measured on this engine

**Measured 30 Nov:** the engine in the tree is `94a1bbbf417eb7d0`. Of the 206 scored Google rows, **not one carries
that fingerprint** - every one was measured on an older engine.

**So the headline "49 of 206 clean" is 49 documents that were clean on some earlier build.** It is not a lie and it
is not the current truth either. The fixer report put it exactly right: *"Until the rest are re-measured, no Google
number describes the tree."*

**What to do:** a full Google re-measure of all 214 on the current engine. The conversion leg is no longer the wall
- the 05:51 run took `corpus-slice.py` from five slices to **one** (888 s -> 265 s) by sharding through
`cc.convert_shard()`, output-neutral, proven byte-identical on five documents.

**Until that pass completes, every docx claim in every report is a claim about an engine that is not in the tree.**
That is the single largest source of false confidence in this pipeline right now, and it is the reason a run can
land a real fix and still see no movement in the headline number.

## Order

**3 first** - it is the number everyone steers by, and the conversion wall is gone. **Then 2**, because it decides
whether a measured, Google-clean patch can land at all. **1 alongside**, because it is a directory listing and it
explains why passes look stalled.

**None of the three is a document fix.** They are measurements about whether the pipeline's own numbers are true,
which is why they belong to a run and not to a class.
