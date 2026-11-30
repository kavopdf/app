# The Google render leg measured, and what landing an engine patch now costs

**30 Nov 2026, fixer slot 21:15 IST.** Every number below was taken in this run, on this pod, against the
live Drive folder. Where a number is an extrapolation it says so.

## 1. The render leg is 1.66 s/document, not a per-document platform call

`refresh-google.py` renders a document with three Drive calls per document (copy-as-Google-Doc, export PDF,
download). The 30 Nov 18:56 report left the rate unknown and named it the one measurement the next run had
to take.

Measured here with the same three calls, `asyncio.gather` at `jobs=6`, on the first 10 corpus `.docx` in the
folder:

    copied + converted + exported + downloaded   10 of 10, no failures, 16.6 s wall
    per document                                 1.66 s
    extrapolated to the corpus                   214 x 1.66 = ~355 s = ~6 min   (extrapolation, not measured)

`GOOGLEDRIVE_FIND_FILE` with `pageSize=1000` returned the whole folder in 2.59 s.

So the restamp is **not** 214 unbatchable calls. Six minutes, not a slot.

## 2. The folder holds 458 `.docx` for 213 corpus names - and the copies are not stale, they are parallel

    .docx in folder 1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA   458
    distinct names                                     217
    names with more than one copy                      213   (2-3 copies each)
    corpus names present                               213 of 214   (one corpus document has no .docx in Drive)
    names that are not corpus documents                4   (probe-mobile-bill-head, probe-mobile-bill-halfA,
                                                              probe-t350, probe-t360)

`refresh-google.py` copies `files[0]` of the find result with no ordering. I checked whether that could pick a
stale copy: on 10 documents that have 2-3 copies each, **all copies of one name carry the same `createdTime`**
to the second (e.g. three copies of `very-long-single-column-table.docx`, all `2026-11-26T07:25:41`), and
`files[0]` was the newest in **10 of 10**. The duplicates are a parallel run uploading each document two or
three times in the same second, not an old engine's bytes left behind. Folder hygiene, not a correctness
defect - but it does mean `files[0]` is arbitrary, and nothing stops a future run from creating the stale
case.

## 3. The `.docx` in Drive are 25-26 Nov bytes; the tree is engine `f4ce54f257d15f1c`

The Drive `.docx` were created 2026-11-25T04:46 to 2026-11-26T07:25. `/scratch/work/p2w/.stamp` reads
`f4ce54f257d15f1c`, 214 documents, written 16:13 today. A restamp that does not first re-upload the changed
`.docx` therefore renders **old bytes** and stamps the verdict with the **new engine** - the exact failure the
verdict store exists to prevent. The upload is still required; the render is not the expensive part.

## 4. What landing an engine patch now costs, in minutes

| step | cost | source |
|:--|--:|:--|
| build the engine | 0.6 min | 38 s, recorded 30 Nov |
| convert 214 on the new engine | ~9.5 min | 3 corpus-slice calls, recorded 30 Nov |
| `score-slice.py` until DONE | **~43 min** | score-slice.py's own docstring |
| `rank.py` -> RANKING.csv + STATE.json | ~1 min | tool docstring |
| upload the changed `.docx` (129 of 214) | not measured this run | `gh-to-drive.py`, one release asset per document |
| restamp in Google | ~6 min | measured above, extrapolated |
| `regress.py --check` | seconds | measured this run: PASS on HEAD |

**~60-65 minutes of pure measurement, before a single attempt at a fix.** That is the whole slot. Any run that
starts this work after 10 minutes has to stop somewhere inside it, which is exactly what the 18:56 run did.

The dominant cost is **not** Google. It is the local 43-minute rescore, and it cannot be scoped down:
`benchmarks/p2w.py` has no `--only`, its staleness test is "the document is older than the engine", and
reconverting the corpus makes all 214 documents newer than the engine, so all 214 are stale. A patch that
changes 129 documents' bytes still costs a 214-document score.

**What a landing run must therefore do:** claim the slot, and spend the first 60 minutes on this table and
nothing else - no agents on other questions, no new class, no second idea. The patch itself is already proved
in Google (`ROW-BORDER-PAIR-GUARDED-30NOV.patch`: `303_discharge_summary` 46/47 -> 47/47, `342_packing_list`
46/47 -> 47/47, `314` unchanged).

## 5. `rank.py` exists - the gate's third leg does have a producer

Pending item 2 has said since 29 Nov that "the gate's third leg has no producer: `benchmarks/RANKING.csv` is
never written". That premise is wrong. `tools/p2w-bench/rank.py` (16,339 bytes) is committed, `benchmarks/
RANKING.csv` (30,394 bytes) is committed and dated today, and `pod-prep.sh` now prints the producer in its own
closing instructions:

    pod-prep: [11/6] corpus    python3 tools/p2w-bench/rank.py   # publishes RANKING.csv + STATE.json
    pod-prep: [12/6] corpus    python3 tools/p2w-bench/regress.py --stamp --only docx && regress.py --check

The 12-step sequence is in `pod-prep.sh`'s output, not only in a markdown file. What is missing is not the
producer, it is the 43 minutes to run it.

## 6. The narrowed row-border predicate, as specified, is nearly inert - measured, partial

The 18:56 report proposed narrowing the guarded row-border patch to engage only where the source pitch is off
Google's 0.75 pt grid **and** the row is the first after a page break, to take its footprint from 129 documents
to ~30. A sub-agent implemented that predicate (`srcPitchTw % 15 != 0` and `tableStartsPage && r == 0`, where
`tableStartsPage = ctx.newPage` captured at entry to `DocxWriter.table(...)`) and instrumented it.

From the debug log of a partial corpus conversion - **303 pitch-binding rows over 23 of 214 documents**, so a
partial measurement, not a corpus census:

| condition | rows | documents |
|:--|--:|--:|
| `offGrid` (source pitch not a multiple of 15 twips) | 216 | 18 |
| `startPage` (table starts the sheet) | 24 | 1 |
| both | 24 | **1** |

The conjunction is carried almost entirely by `offGrid`: a table that starts a page is rare in this corpus
because tables usually follow a heading or caption, which has already cleared `ctx.newPage`. If the corpus-wide
rate resembles this 23-document slice, the page-start condition would **not** reach `303_discharge_summary` or
`342_packing_list` - the two documents the guarded patch is known to fix - and the narrowed patch would be inert
on the very documents it was designed for.

That is a refutation of the narrowing as literally specified, not of narrowing. The condition that identifies
"the row Google displaces" is not "the table starts a page". A run that wants a narrower predicate should
derive it from the rows the check actually complains about (the `18_displacement` verdict rows), not from page
geometry, and should score it on the 31 documents `ROW-PITCH-GUARDED-COSTS-15-OF-31-30NOV-fixer.md` names
before building it.

## 7. Housekeeping done this run

- Ten probe Google Docs created by §1 were deleted by id immediately after measurement. Nothing else was
  deleted; the 458 `.docx` are untouched, duplicates included, because deleting another run's files is not
  this run's call.
- `install-gate.sh` installed and **`regress.py --check` PASSES** on HEAD `f4ce54f257d15f1c`; the corpus in
  `/scratch/work/p2w/out` is stamped on that engine, so the pod is warm for a landing run.
