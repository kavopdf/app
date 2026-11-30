# The patch adds no page-count failure. Measured in Google on all 31 documents it changes, with a HEAD control.

**1 Dec 2026, relay slot 00:25-01:55. Engine measured: HEAD `f4ce54f257d15f1c` and HEAD +
`PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch` (DocxWriter.java only).**

## 1. The question this answers

`LAST-MESSAGE.md` (30 Nov, 23:19) asked for exactly this and said nobody had done it:

> "name the five `01_page_count` documents - nobody has, and page count is read off the exported PDF,
> so it is one Drive round trip over the 31, about two minutes."

A second agent re-read the whole repository this run and confirmed the five were never named anywhere, and
that the per-document data that could have named them was discarded: all 214 files in `benchmarks/gverify/`
carry engine `f4ce54f257d15f1c` (213) or `a4d8fca469bba636` (1), none carries the patched `072b500a4f61de28`,
and `git log --all -S"072b500a" -- benchmarks/gverify` returns nothing. See
`FINDINGS/PAGE-COUNT-FIVE-DOCS-NOT-NAMED-A-30NOV-relay.md`.

So this run rebuilt the patched engine and measured the 31 documents itself.

## 2. What was measured

| step | what | result |
|:--|:--|:--|
| build | `build-engine.sh` with the patch applied | 37 s |
| convert | `ConvertOne` over the 31 documents in `benchmarks/DOCX-CHANGED-31.json` | 31/31 ok, 0 failed |
| blast radius | content hash of zip entries, patched vs the 19 HEAD outputs on this pod | 19 of 19 differ - consistent with 31 |
| render | `.docx` -> Google Doc -> PDF, `GOOGLEDRIVE_CREATE_FILE` + `EXPORT_GOOGLE_WORKSPACE_FILE`, 5 concurrent | 31/31 ok |
| score | `verify_google.py` on each render, 8 jobs | 31/31 ok |

## 3. The result: page count does not move

| doc | source pages | HEAD in Google | patched in Google |
|:--|--:|--:|--:|
| `041122-Account_Opening_Form` | 9 | 11 | 11 |
| `Account_Opening_Form_Fillable_filled` | 9 | 11 | 11 |
| the other 29 | as source | as source | as source |

**Two documents mismatch the source, and both mismatched it before the patch.** They are the two the store
already carries as `page_count_refused` at HEAD. On the other 29 the patched render has the source's page
count exactly.

The HEAD column is not an assumption: those six documents were converted on a rebuilt HEAD engine
(`git checkout -- DocxWriter.java`, `build-engine.sh`, 34 s), rendered through the same Drive path, and
scored. HEAD and patched agree on every one of the six, including both mismatches.

## 4. The check-instance result, against the store as baseline

29 of the 31 have a stored HEAD verdict to compare against. On those 29:

| | HEAD | patched |
|:--|--:|--:|
| passing check-instances | 1261 | 1266 |
| documents with a check that stopped failing | - | **5** |
| documents with a check that started failing | - | **0** |
| documents byte-for-byte identical in their failing set | - | **24** |

| doc | check that stopped failing | verdict |
|:--|:--|:--|
| `301_lab_report_panel` | `18_displacement` | 45/47 -> **46/47** |
| `303_discharge_summary` | `18_displacement` | 46/47 -> **47/47 - CLEAN** |
| `305_vaccination_certificate` | `43_within_10pt_x` | 42/47 -> **43/47** |
| `342_packing_list` | `18_displacement` | 46/47 -> **47/47 - CLEAN** |
| `381_incident_report_timeline` | `59_shape_anchor` | 43/47 -> **44/47** |

The other two (`041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`) have `0/0` in the store
- they were refused, never scored - so they are not a comparable baseline and are excluded from the table
above. They fail `01_page_count` both before and after.

**24 of 29 documents reproduce their stored failing set exactly.** That is what says the render and scoring
path here is the same instrument the store was built with, not a lookalike.

## 5. This contradicts a finding in the repository, and the contradiction is the finding

`FINDINGS/RESTAMP-IS-15-MINUTES-AND-THE-PATCH-ADDS-FAILURES-30NOV-fixer.md` measured the same patch on the
whole corpus and reported failing check-instances **515 -> 545**, with `01_page_count` **0 -> 5** and
`55_orientation_mix` **0 -> 5**.

This run cannot reproduce any of that on the documents the patch is capable of changing:

* `01_page_count` and `55_orientation_mix` fail on **exactly the same two documents** here, and both were
  already refused at HEAD. In the 20:02 measurement the two checks also moved by exactly the same count, 5
  and 5 - which is the signature of one condition, not two. In this measurement that condition is
  "already page-count-refused".
* No document among the 29 comparable ones gains a failing check.
* The patch changes the content hash of 31 documents and of nothing else, so no document outside those 31
  can render differently, and 29 of the 31 are measured here.

Three explanations remain open and this run does not decide between them:

1. The 20:02 run's `before` column was not HEAD. Its `after` is the patched engine; if its `before` rows came
   from an engine or instrument older than `f4ce54f257d15f1c`, the delta is partly instrument.
2. The 20:02 run uploaded 214 `.docx` concurrently from release assets via `UPLOAD_FROM_URL`. A truncated or
   mistyped upload renders a shorter document, and a shorter document fails page count and orientation mix
   together. This run used `CREATE_FILE` from a sandbox upload, 5 concurrent, and got 31/31 renders that
   reproduce the store on 24 of 29 documents.
3. Both are right about different engines: `072b500a4f61de28` as rebuilt here may not be the tree the 20:02
   run measured.

**What settles it** is the same measurement over all 214 on one engine in one slot, which is ~27 minutes of
wall clock by the 20:02 run's own timings. Until then the honest state of the patch is: **+2 clean documents,
+5 check-instances, 0 regressions across its complete blast radius, against a corpus-scale measurement that
says otherwise and has not been reproduced.**

## 6. What was tried and refuted before it cost a run

The 30 Nov relay proposed gating the correction on magnitude - "fire only where `ctx.flowTw` plus the table
height change still fits `ctx.budgetTw`". A second agent read the engine and refuted it at the code site
(`FINDINGS/ROW-PITCH-MAGNITUDE-GATE-IS-A-TAUTOLOGY-B-30NOV-relay.md`):

* `budgetTw` is the paper's height (`Ctx` 826-829, set at 1178), not remaining space. `flowTw` is charged for
  a table only at line 7206, *after* the row loop closes, so `budgetTw - flowTw` at the correction site means
  "room above this table", not "room at the foot of the page".
* The correction is a shortening, so the literal inequality `writtenTw - deltaTw <= pageBudgetTw` is implied
  by the page fitting at all. It would fire on nearly every ruled table - the wide patch again.
* `flowTw` does not move when the correction fires at all: line 6606 sums `rowLineTw`/`rowTwHere`, never
  `rowHeightTw`. The ledger cannot see the change it is being asked to gate.
* The number that would decide it, `pageBudgetTw - writtenTw`, exists only after the measuring pass at 1244.

Measured this run, that also explains why no page-count effect appears: **the correction only ever removes
height.** Instrumented over all 31 documents, every corrected row is 15 or 0 twips shorter than before the
correction and **not one row is taller** - 31 of 31 documents net shorter, the largest `324_loan_amortisation_schedule`
at -4920 twips (246 pt) over 246 rows. A change that only removes height can only ever remove a page, and it
removes none on this corpus.

## 7. Two gate defects found and fixed

`regress.py --check` refused **every** commit, for a reason unrelated to any engine change:

| defect | evidence | fix |
|:--|:--|:--|
| a committed conflict marker in `tools/p2w-bench/TIMELINE.jsonl` (lines 15460-15644) | `regress.py --check` printed `REFUSED. A committed conflict marker is a regression.` | both sides kept, markers removed, the 15682 records re-sorted by `t` (they had exactly one inversion, at the junction). `regress.py --check` now gets past this line. |
| `benchmarks/p2w.py` could never write the corpus stamp | `corpus stamp: could not read the engine fingerprint (ModuleNotFoundError)` | the `sys.path` insert built `<root>/p2w-bench`; the directory is `<root>/tools/p2w-bench`. After the one-line fix the same run printed `corpus stamp written: 206 documents on engine f4ce54f257d15f1c`. |

The second is the "gate's third leg has no producer" blocker of 29 Nov, and it was a path that was missing
`tools`. `measure_gate.py` still says NOT READY, because `RANKING.csv` is only republished when all 213 are
measured and this slot reached **206 of 213** (`RANKING.partial.csv` written, the published table untouched).
7 documents did not measure in three successive `--budget` slices. That is the next run's first job: finish
those 7, `rank.py`, `regress.py --stamp --only docx`, and the patch can be committed.

## 8. Probe documents created by this run, in the p2w verify subfolder

31 patched renders (`p2wprobe-<doc>-relay01dec`), 6 HEAD controls (`p2wctl2-head-<doc>-relay01dec`), and 6
unnamed duplicates from a failed first attempt (`p2wctl-head-<doc>-relay01dec`) whose ids were lost to a parse
error. None was deleted; nothing outside that subfolder was written.
