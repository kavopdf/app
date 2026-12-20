# A complete scoring pass revealed one document worse than the 15 Nov baseline — and the table cannot be published

**Measured 20 Dec, engine `76ea28c21e01ef34`. No change made by this run caused it, and it was not
published because the gate correctly refuses the table that contains it.**

## What happened

`score-slice.py` ran to completion for the first time on this engine — **243 of 243 scored, 1 exempt**,
with `PRE/.soffice-fail` **empty**: no document was retired, which is the test the scheduler fix in
`fffc0fd77` set for itself, and it passed. Then `rank.py` published the table and reported:

```
rank.py: 243 rows, 243 scored
rank.py: STATE.json engine f8e22bf28, verdict 'REGRESSION: 1 document(s) worse than baseline'
         table-across-page-break-repeated-header 2.01 -> 32.40
rank.py: do not commit - the table got worse and the gate will refuse it.
```

`regress.py --check` then printed:

```
debt ratchet: 1 document(s) move the debt and are NOT justified in this commit
```

## The document

| | 15 Nov baseline (`RANKING-BASELINE.csv`) | this pass (`RANKING.csv`) |
|---|---:|---:|
| `table-across-page-break-repeated-header` share5 | **9.41** | **32.40** |
| share1 | — | 58.24 |
| share2 | — | 49.87 |
| share3 | — | 43.56 |
| share10 | — | 15.48 |
| tone_share | — | 65.02 |

It is **not** in `DEBT-SNAPSHOT.json` — it is not one of the 169 frozen documents, so this is a new
crossing, not a deepening of known debt. `renderer = lo-7.4.7.2-c2cb43f9c758a342`, i.e. this is a
LibreOffice-proxy number, not a Google number. **No Google claim is made here.**

## Why this run did not cause it

`fffc0fd77` touched exactly one file:

```
 benchmarks/p2w.py | 30 ++++++++++++++++++++++++++----
 1 file changed, 26 insertions(+), 4 deletions(-)
```

No `app/`, no engine source, and the engine fingerprint was `f592aad2b9dadb2c` before and after. The
corpus was not re-converted. Both hunks are in `prerender()` / `_never_ran()` — the scheduler. A
document's `share5` is a property of the `.docx` the engine emits and the renderer that reads it;
neither moved. **The rise is between the current engine and the 15 Nov baseline**, i.e. it accumulated
across the five weeks of commits in between, and this is simply the first complete pass that reached
the document to see it.

That the starvation was hiding exactly this document is not a coincidence: it is a multi-page table
across a page break, which is the multi-page tail the starved chunk always contained.

## Why it was not published, and the structural problem that causes

`RANKING.csv`, `STATE.json` and `CENSUS.csv` were generated, then **reverted**, and `regress.py
--check` is back to PASS. Publishing a table with a worse row is refused by the gate, and OWNERSHIP
4d forbids accepting it, so the measurement was withheld.

The consequence is worth naming, because it is a defect and not a decision:

1. **The score store is outside the repository.** `p2w.py` writes `DIST = /scratch/work/p2w/dist2`,
   and `git ls-files | grep -c dist2` is **0**. The only durable form of a scoring pass is
   `benchmarks/RANKING.csv`.
2. **The gate refuses that table whenever any document is worse than the 15 Nov baseline.**
3. Therefore **a complete, honest scoring pass cannot be persisted while any single document sits
   above a five-week-old baseline** — so every pass is thrown away when the pod dies, and the next
   run pays the full ~45 minutes again. That is a mechanical reason the measurement is permanently
   behind, in the same family as the `grestamp.py` finding in OWNERSHIP 4b.

The gate is **not** wrong to refuse a change that worsens a document, and this finding does not ask
for it to be loosened. What is missing is a distinction it does not currently draw: a *measurement*
that reveals a pre-existing regression is not the same event as a *change* that creates one. Fixing
that properly means making the score store durable so the measurement survives without the table —
not weakening the ratchet. That is the next run's job, and it is stated here rather than attempted
in a hurry at the end of a slot.

## What would prove this wrong

Render `table-across-page-break-repeated-header.docx` with the current engine in LibreOffice and
compare it to the same document rendered by the engine that produced 9.41. If the two renders are
identical and the score still differs, the rise is a scorer change, not an engine one, and the
finding is misattributed.

## The corpus is HEAD's output, and that contradicts an earlier finding

Before calling this a measurement I checked the bytes, because the previous run's own report in
`REPORT.md` records the identical signature:

> full corpus, 243 of 243, engine e453f33a vs HEAD 76ea28c2
> table-across-page-break-repeated-header 2.01 -> 32.40

i.e. that run attributed `32.40` to a clamp-dropping patch in `DocxWriter.java` and reverted it.

`corpus-convert.py --status` on this pod:

    engine : 76ea28c21e01ef34
    stamp  : ... "table-across-page-break-repeated-header": "20c504340336277b7ffa262cea9a2a7a0d6a3bd79890e5e139499275c87fe27c"

and the `.docx` actually scored here:

    word/document.xml sha256 = 20c504340336277b...

**They match.** The corpus that measured `32.40` is the output of engine `76ea28c21e01ef34` — the
engine in the tree — and the `.docx` mtimes are `01:02` on 20 Dec, inside this run's own
`pod-prep.sh` conversion. So `32.40` is a property of **HEAD**, not of the reverted patch.

That means the earlier finding's attribution is wrong: the rise it read as evidence against the
clamp-dropping patch is present on HEAD **without** that patch. Either the two numbers in that
report are the other way round, or the document was never re-measured on HEAD after the revert.
Both are the same class of error the OWNERSHIP file keeps naming — a number printed against
something it does not describe.

This does **not** make the reverted patch correct, and this run does not propose reinstating it. It
means the regression on this document is **unexplained and unowned**, and the next run must not
assume the revert already fixed it.

## What would prove this wrong

Render `table-across-page-break-repeated-header.docx` from engine `76ea28c2` in LibreOffice a second
time, independently of `p2w.py`, and compare the page geometry to the source PDF. If that render
agrees with the source, then `p2w.py`'s own render cache is being read for this document and the
`32.40` is an instrument artifact, not a document defect.
