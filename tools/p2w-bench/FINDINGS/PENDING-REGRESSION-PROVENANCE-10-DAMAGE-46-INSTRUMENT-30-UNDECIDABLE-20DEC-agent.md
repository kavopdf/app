# PENDING-REGRESSION-PROVENANCE — 20 Dec 2026

**Question.** The `regression` rows in `tools/p2w-bench/pending.py` each say *"this document was better
on 15 Nov — a commit since then made it worse"*. A row is damage to a **document** only if that
document's own output changed. If the `.docx` bytes did not change and the score moved, the row is a
row about a **table**, not about a document.

**Verdict, in one line.** Of the regression rows, **10 are damage to a document** (the document's
`word/document.xml` changed in the same interval that wrote the score) and **46 are the instrument**
(44 first appeared on a commit that touched only `RANKING.csv`, 1 moved with `document.xml` frozen,
1 is attributed by the repo's own `RENDERER-REBASELINE.json` to the LibreOffice build). **30 cannot be
decided from committed data**, because the committed byte manifest has a 17-day hole
(29 Nov → 16 Dec) and nothing at all before 24 Nov, and the 15 Nov baseline itself was never
accompanied by a committed byte record.

**The row count is 86, not 89.** Measured, not assumed — see §0. Every number below comes from a
script run against a full clone of `kavopdf/app` at `06486f7ce`; the verbatim output is pasted under
each section. Nothing was converted, no engine was run, nothing was pushed.

---

## 0. What the queue actually contains

`python3 tools/p2w-bench/pending.py --json`, full clone, clean tree at `06486f7ce`:

```
pending rows 192 | proxy 56 | skipped 14 | all 248
[('regression', 86), ('open', 83), ('defect-group-big', 11), ('defect-group', 9), ('defect-group-closed', 2), ('agent', 1)]
```

`RANKING.csv` against `RANKING-BASELINE.csv` gives **154** documents whose `share5` rose. Of those,
56 are moved to the `regression-proxy` table by `pending.py` (Google is clean, or Google lost no
check), 12 are not listed at all (attempt limit / already closed), and **86** are emitted as
`regression`. The brief's "89" is the count from an earlier run — `tools/p2w-bench/HANDOFF.md` at
HEAD still says *"195 pending rows … 59 of the 89 regression rows"*, and the same run's own
`LAST-MESSAGE.md` says *"192 item(s)"*. The tree at HEAD yields 86. **89 − 86 = 3 rows have left the
list since that text was written; this analysis is of the 86 that exist now.**

---

## 1. The rise, measured from the two tables

```
RANKING.csv rows        : 244
RANKING-BASELINE.csv    : 244
documents in both       : 244
rows where current share5 is STRICTLY GREATER than baseline: 154
rows where it is equal: 49   where it is lower: 41

ten largest rises:
| # | document | baseline share5 | current share5 | rise |
|---|---|---|---|---|
| 1 | legal-indian-court-03 | 0.01 | 71.50 | +71.49 |
| 2 | product-catalogue-code-left-price-right | 1.71 | 70.44 | +68.73 |
| 3 | script-tamil-01 | 4.04 | 71.03 | +66.99 |
| 4 | 66_two_col_footnotes_bottom | 13.03 | 78.06 | +65.03 |
| 5 | legal-pleading-us-02 | 0.04 | 64.03 | +63.99 |
| 6 | 312_affidavit_stamp_paper | 1.07 | 64.13 | +63.06 |
| 7 | 12_stamp_across_page_break | 0.05 | 62.76 | +62.71 |
| 8 | 77_arabic_rtl_document | 11.89 | 73.12 | +61.23 |
| 9 | eq-mixed-06 | 11.38 | 70.67 | +59.29 |
| 10 | 350_question_paper | 0.11 | 58.96 | +58.85 |
```

154 rises out of 244 documents; 49 unchanged, 41 lower. The ten largest are printed above. Note the
shape of the top of the list: `0.01 -> 71.50`, `0.04 -> 64.03`, `0.00 -> 50.91`. A document that
scored 0.01 on 15 Nov and 71.50 now is a document whose *measurement* changed category, not one whose
layout was perturbed by a few points.

---

## 2. The scorer, `benchmarks/p2w.py`

`git log --oneline --since=2026-11-14 -- benchmarks/p2w.py` — **56 commits**. For each: the functions
whose bodies changed (mapped from the diff hunks onto the post-image function list), and whether the
change can move `share5` with the document unchanged.

| # | commit | date (UTC) | lines | functions whose body changed | what it changed | could it move share5 with the document unchanged? |
|---|---|---|---|---|---|---|
| 1 | `68d578dc2` | 2026-12-13T21:46 | +16/-3 | soffice_pdf | page-count: the atLeast reader-face arm costs 81 documents and buys 24, measured against a clean-HEA | indirect - changes which .docx/score is measured or reused |
| 2 | `d0ef2fa26` | 2026-12-10T17:58 | +59/-9 | _pdf_key, _soffice_stamp, rank | instrument: the renderer is now a digest of the build, and the ratchet can see it | indirect - changes which .docx/score is measured or reused |
| 3 | `559552528` | 2026-12-09T02:55 | +19/-0 | position | scorer: normalise page orientation - a page the engine turns upright is not 81 percent displaced | YES - changes the pixels the score is computed from |
| 4 | `d5e28b72f` | 2026-12-05T12:43 | +9/-0 | soffice_pdf | soffice: a deadline that has already expired is not a window | indirect - changes which .docx/score is measured or reused |
| 5 | `44e3bda81` | 2026-12-05T12:11 | +30/-6 | rank | stamp: `documents` is the converted count, not the scored one | no - writes the table/stamp, not the score |
| 6 | `4685fb772` | 2026-12-03T02:17 | +31/-3 | _manifest_count, corpus, status | corpus: 30 naye documents + manifest se count, hard-coded 211 hatao | no - writes the table/stamp, not the score |
| 7 | `a2f63532a` | 2026-12-02T10:23 | +52/-7 | _soffice_profile, _sweep_pod_profile, text_of | bench: one soffice profile per pod, not per process - the cold start was the slice | YES - changes the pixels the score is computed from |
| 8 | `64a47c427` | 2026-12-01T10:22 | +81/-7 | _failed, _reusable, _reuse_key, run, status | instrument: a recorded measurement failure is an outcome, not a document owed another pass | indirect - changes which .docx/score is measured or reused |
| 9 | `434239d7f` | 2026-12-01T08:02 | +145/-31 | _docx_key, _instrument_key, _invalidate_if_engine_changed, _pdf_key, _reusable, _reuse_key, _sha16, _soffice_stamp, _stamp_render, run, status | p2w: key the docx store on the document's bytes, not the engine commit | indirect - changes which .docx/score is measured or reused |
| 10 | `82b81abf6` | 2026-11-30T19:59 | +3/-2 | rank | relay 01 Dec: the row-pitch patch adds no page-count failure - 31 documents measured in Google with  | no - writes the table/stamp, not the score |
| 11 | `a1874404f` | 2026-11-30T16:25 | +49/-0 | rank | p2w: rank() never wrote the corpus stamp, so the documented loop could never publish | no - writes the table/stamp, not the score |
| 12 | `d105537c5` | 2026-11-29T17:06 | +54/-0 | _conv_evidence, _never_ran, _settled, prerender, soffice_pdf | fixer 22:50: launch-vs-document attribution fixed and measured; the ten documents are 13-65 s each,  | indirect - changes which .docx/score is measured or reused |
| 13 | `484676879` | 2026-11-29T07:54 | +12/-2 | rank | gate: the third leg gets its producer (rank.py) - RANKING.csv + STATE.json from the converted corpus | no - writes the table/stamp, not the score |
| 14 | `b7de87c3f` | 2026-11-29T02:00 | +23/-0 | conv, prerender | p2w: a soffice launch with no budget was counted as a broken document | indirect - changes which .docx/score is measured or reused |
| 15 | `4cb6a77c3` | 2026-11-26T10:06 | +23/-0 | beat, run | name the beats the phase table could not place, and make p2w.py beacon while it scores | indirect - changes which .docx/score is measured or reused |
| 16 | `dd9b9419f` | 2026-11-26T08:51 | +8/-1 | main | p2w.py: start the budget when the work starts, not when the process does | no - writes the table/stamp, not the score |
| 17 | `c273664a0` | 2026-11-25T11:52 | +13/-1 | docx | an absent compiled engine makes every document stale, not none of them | indirect - changes which .docx/score is measured or reused |
| 18 | `e95af1eef` | 2026-11-25T11:39 | +10/-5 | _ensure_scipy | verify the scipy install out of process, so the guard stops reporting a working install as failed | no - writes the table/stamp, not the score |
| 19 | `bbefbdda4` | 2026-11-25T09:35 | +12/-1 | _ensure_scipy | scipy: make the transform a called prerequisite, and make a failed install say why | no - writes the table/stamp, not the score |
| 20 | `7c7ab1249` | 2026-11-25T09:20 | +171/-14 | _fails_load, _fails_save, _kill_profile_holders, _profile_holders, _profile_path, _soffice_profile, _soffice_warm, conv, prerender, soffice_pdf | soffice: sweep orphan holders, retry on a fresh profile, skip a no-render document by name | indirect - changes which .docx/score is measured or reused |
| 21 | `ba85f81cc` | 2026-11-25T07:51 | +147/-17 | _ensure_scipy, _soffice_profile, _soffice_warm, edt, prerender, soffice_pdf, text_of | p2w: scipy guard at the point that needs it; soffice profile per process | YES - changes the pixels the score is computed from |
| 22 | `b8431cfd1` | 2026-11-24T16:44 | +32/-0 | run | scoped measurement: re-measure the documents the engine moved, not all 213 | indirect - changes which .docx/score is measured or reused |
| 23 | `324ab8a84` | 2026-11-24T16:30 | +6/-0 | run | round + p2w: the claim can land on a dirty tree, a dead claim stops reading alive, and the budget is | indirect - changes which .docx/score is measured or reused |
| 24 | `7b8777523` | 2026-11-24T10:05 | +19/-1 | docx | fix: adaptive conversion headroom - +30 documents measured per chunk, was +1 | indirect - changes which .docx/score is measured or reused |
| 25 | `6fc2bf9b7` | 2026-11-24T09:53 | +16/-0 | main | p2w: build the corpus once per engine before the pass, and correct the parallel claim I made | no - writes the table/stamp, not the score |
| 26 | `1b515f0b6` | 2026-11-24T08:28 | +28/-1 | diagnose, main | p2w: conversion and measurement stop sharing one deadline | no - writes the table/stamp, not the score |
| 27 | `dd7a8a384` | 2026-11-24T07:33 | +10/-1 | text_of | instrument: prefer the /usr/bin/soffice wrapper - the .bin converts nothing on a fresh pod | YES - changes the pixels the score is computed from |
| 28 | `b76991969` | 2026-11-23T11:06 | +7/-1 | docx | 00_page_count: land the column-page shape merge - 21 documents, 0 regressions | indirect - changes which .docx/score is measured or reused |
| 29 | `eb2fdae0e` | 2026-11-23T07:00 | +10/-1 | main | census: it failed on every run because it guessed a path relative to the repo root | no - writes the table/stamp, not the score |
| 30 | `d5b6edc76` | 2026-11-22T23:59 | +2/-1 | _soffice_warm | fixer: soffice warm-up actually builds the profile; 18_displacement census and the stamp fault | indirect - changes which .docx/score is measured or reused |
| 31 | `be22dc68d` | 2026-11-21T20:19 | +10/-1 | _invalidate_if_engine_changed | p2w: an 'unknown' ENGINE-STAMP is not a changed engine - it was deleting a complete 212-document pas | indirect - changes which .docx/score is measured or reused |
| 32 | `8ef686eba` | 2026-11-21T14:15 | +56/-18 | _exempt_docx_set, _exempt_paths, rank, results, run, status | p2w: the corpus pass could never complete - rank() crashed on its own progress file, and EXEMPT.json | indirect - changes which .docx/score is measured or reused |
| 33 | `9c72eae3d` | 2026-11-21T08:14 | +61/-1 | _soffice_warm, soffice_pdf, text_of | corpus pass: soffice warm-up and gate expected-docs exempt | YES - changes the pixels the score is computed from |
| 34 | `e374697fe` | 2026-11-21T05:46 | +20/-3 | docx | p2w --force was not resumable (75,75,75); glyph_truth counted a widget value twice | indirect - changes which .docx/score is measured or reused |
| 35 | `c6eb97094` | 2026-11-21T05:11 | +84/-15 | _engine_stamp, _exempt_docx_set, docx, engine, measure_doc_chunked, run | measure: the corpus can be measured on an unpushed tree, and 416 can resume | YES - changes the pixels the score is computed from |
| 36 | `99b1605e7` | 2026-11-20T04:48 | +20/-2 | docx, main | p2w: a TxtWriter change rebuilt nothing, because only a missing .docx counted | indirect - changes which .docx/score is measured or reused |
| 37 | `2756ccbcf` | 2026-11-19T11:34 | +3/-0 | rank | measure: the four new axes, measured across all 213 for the first time | no - writes the table/stamp, not the score |
| 38 | `199d61198` | 2026-11-19T10:37 | +338/-19 | _norm_font, _pix_rgb, colour_share, font_share, measure_doc, measure_doc_chunked, order_share, pad3, problem_name, rank, text_of, tone_share | measure: four axes the table never had, and a gate that refuses to land a regression | YES - changes the pixels the score is computed from |
| 39 | `ef9eca663` | 2026-11-18T18:40 | +19/-3 | measure_doc, problem_name | three documents were called clean while missing characters | YES - changes the pixels the score is computed from |
| 40 | `542068988` | 2026-11-18T10:53 | +14/-0 | main | closing a round left every score in place, so rounds 2 and 3 measured nothing | no - writes the table/stamp, not the score |
| 41 | `c70994709` | 2026-11-18T09:11 | +17/-2 | run | run() measures long documents in page windows, and never caches a half-measured one | indirect - changes which .docx/score is measured or reused |
| 42 | `44d986758` | 2026-11-18T09:08 | +54/-2 | corpus, measure_doc, measure_doc_chunked | the three documents that were scored but did not exist, and a chunked measurement for long ones | YES - changes the pixels the score is computed from |
| 43 | `019de6f51` | 2026-11-18T08:29 | +37/-7 | _pix, measure_doc | measure one page at a time: a 300-page document exhausted memory and was never measured | YES - changes the pixels the score is computed from |
| 44 | `a656ce399` | 2026-11-18T07:08 | +23/-5 | engine | the engine clone was never updated, so the corpus was measured on an engine nobody chose | indirect - changes which .docx/score is measured or reused |
| 45 | `5e08ce4ca` | 2026-11-17T22:38 | +21/-1 | docx | one document per JVM: ConvertAll carries state between documents, so no score was reproducible | indirect - changes which .docx/score is measured or reused |
| 46 | `2bbfda442` | 2026-11-17T21:26 | +46/-0 | _engine_stamp, _invalidate_if_engine_changed, main | the measurement cache never knew which engine it belonged to, so the ranking could not move | indirect - changes which .docx/score is measured or reused |
| 47 | `a557e7701` | 2026-11-17T20:03 | +94/-19 | edt, run | the measurement had never run since 11:20, and three bugs were why | YES - changes the pixels the score is computed from |
| 48 | `506d5624c` | 2026-11-16T16:18 | +71/-5 | _cached_render, _stamp, _stamp_render, conv, prerender, soffice_pdf | fixer: the ratchet is on disk - 212 documents, 31 improvements, 0 regressions; soffice no longer blo | indirect - changes which .docx/score is measured or reused |
| 49 | `5e0af50da` | 2026-11-16T16:01 | +77/-5 | _settled, _soffice_exe, conv, prerender, soffice_pdf, text_of | fixer: a welded cell is lines, not one paragraph - 041122 page spill fixed (p7 share5 73.99 -> 0.00, | YES - changes the pixels the score is computed from |
| 50 | `9ef160678` | 2026-11-16T13:57 | +32/-1 | conv, prerender, run | p2w.py: one soffice launch per 12 documents - 11 of the 16 s a document costs is the launch, not the | indirect - changes which .docx/score is measured or reused |
| 51 | `0e7decf84` | 2026-11-16T09:20 | +38/-2 | diagnose, main | p2w: verify the scipy install instead of hoping, and record which EDT ran | no - writes the table/stamp, not the score |
| 52 | `9b5cfbdb5` | 2026-11-16T00:24 | +50/-5 | _realworld_count, _realworld_dirs, corpus, rank, status | real testing start to end of round 3: 8 bugs found and fixed | no - writes the table/stamp, not the score |
| 53 | `95c28a126` | 2026-11-15T23:02 | +21/-2 | corpus, validate | corpus: the nine-page form class is now measurable | no - writes the table/stamp, not the score |
| 54 | `326c53103` | 2026-11-15T19:19 | +57/-6 | invention, measure_doc, problem_name, rank, signature, validate | benchmarks: ranking now names the defect, not just its size | YES - changes the pixels the score is computed from |
| 55 | `af0f0de1d` | 2026-11-15T18:19 | +191/-89 | content, conv, corpus, diagnose, docx, edt, engine, log, main, measure_doc, norm, position, rank, render, run, signature, status, text_of, validate | benchmarks: instrument corrected, text axis added, pipeline documented | YES - changes the pixels the score is computed from |
| 56 | `aa7594474` | 2026-11-15T16:17 | +226/-0 | _dil, conv, corpus, diagnose, docx, edt, engine, log, main, measure_doc, pad, page_side, rank, render, run, sh, side, status, validate | benchmarks: p2w.py -- validated displacement instrument + per-page diagnosis | YES - changes the pixels the score is computed from |

### Could any of these move `share5` on a document whose bytes did not change?

Read as a whole, the 56 commits split three ways, and only the first group touches the pixels:

**Yes — the arithmetic of the score.**
* `559552528` (9 Dec) — `position()` now repeats the comparison with `our` rotated 180° and keeps the
  better orientation, for pages whose *content* is drawn rotated while `/Rotate` is 0. Its own
  message measures the effect: `one-page-rotated-180-degrees 81.64 -> 20.07`, and two controls
  unchanged. This moves `share5` with no document change — but only **downward**: it can delete a
  regression, never create one.
* `af0f0de1d` (15 Nov 18:19) — the commit that *defined* `share5` (`position()`, `SWEEP`,
  `edt`). It is dated the same day as the baseline and **after** the 15 Nov state the baseline
  claims to hold; which side of it the baseline numbers were measured on is not recorded anywhere.
* `019de6f51` (18 Nov) — added `_pix()`, the per-page rasteriser, with `pg.set_rotation(0)`.
* `199d61198` (19 Nov) — moved `problem_name()`'s clean threshold from `share5 < 1.0` to
  `share5 <= 1.0` (a label change, not a value change) and added the colour/tone/order/font axes.

**Indirectly — which score, or which `.docx`, is measured at all.**
* `434239d7f` (1 Dec) — *"key the docx store on the document's bytes, not the engine commit"*:
  `_docx_key`, `_reuse_key`, `_reusable`, `_invalidate_if_engine_changed`. Changes whether a stored
  number is re-measured or reused.
* `64a47c427` (1 Dec) — *"a recorded measurement failure is an outcome, not a document owed another
  pass"*: `_failed`, `_reusable`, `run`, `status`.
* `c273664a0`, `be22dc68d`, `2bbfda442`, `b8431cfd1` — the engine-stamp / stale-cache family. Each of
  these decides which documents a pass re-measures; the whole point of `_invalidate_if_engine_changed`
  (its own docstring) is that a stale cache made the table report an old engine's numbers for ever.
* `d0ef2fa26` (10 Dec) — *"the renderer is now a digest of the build"*: adds the `renderer` column.
  It does not change the arithmetic; it records that a **different LibreOffice build** produced the
  pixels. `RANKING.csv` now carries `renderer = lo-7.4.7.2-c2cb43f9c758a342` on 243 of 244 rows;
  `RANKING-BASELINE.csv` has no renderer column at all.

**No — the table, the stamps, the harness.** The remaining commits touch only `rank`, `status`,
`main`, `log`, `validate`, `corpus`, `_manifest_count`, `soffice_pdf`, `_soffice_profile`,
`text_of`, `conv`, `prerender`, `beat`. They write `RANKING.csv`, stamp it, or make the pass
survive; none of them computes a pixel distance.

**Answer to the question as asked:** of the 56, exactly **one** (`559552528`) changes the `share5`
arithmetic, and it can only lower a score. So no scorer commit since 14 Nov can *explain a rise*.
The instrument that can raise a score without touching a document is not `p2w.py` — it is the
**renderer** and the **table**, and both of those are documented as having moved (§3).

---

## 3. The baseline table's provenance

`git log --format='%H %cI %s' -- benchmarks/RANKING-BASELINE.csv`:

```
== commits touching RANKING-BASELINE.csv ==
586327f1ef688f7deba36a4752f64733b165dcf8 2026-12-03T03:32:37+00:00 corpus: koi document exempt nahi, 244 documents sab measured, Prakashan included
3a2292157d0789473bf21ccebd3f6a388f06cead 2026-12-03T02:55:01+00:00 ranking: 22 naye documents ke score, baseline ke saath
ed9fa2b52ed45e0f97750046bb36033a45755e17 2026-11-18T09:55:38+05:30 the round baseline was the 16 Nov engine, so the report claimed 42 regressions that did not exist
0f55d922066531beb5c6f4c04d07fa34b3a279d9 2026-11-17T22:11:01+05:30 baseline is the 15 Nov state: 212 documents, all 212 exact, zero off
a3fe72b4a9556518a6d35a9e620a2bac22353ba6 2026-11-16T14:43:31+05:30 report.py: the eight numbers, and the measurement that was never committed

== commits touching RANKING.csv (last 12) ==
f8e22bf28ed78b079f7b0e5e9e343364240e59e2 2026-12-19T02:38:17+00:00 engine: the last-sheet spacer floor - 12 -> 11 Google pages on both Account Opening Forms, LO 9 -> 9, radius 2 of 244
7b38fcc0f4db1f3f8a3b2d23a245c30eea178950 2026-12-18T08:10:58+00:00 engine: the drawing run carries sz=2 like its carrier paragraph - 041122 and its twin 12 -> 11 Google pages, text identical on all 244, LO 9 -> 9, gate PASS
edb810976d14f7b01cc77c195d203af030574562 2026-12-17T22:13:43+00:00 docx: the hairline reserve tier - Google refusals 5 -> 4, itr 2 pages -> 1
bdb3ed1452689d1861a36a697fa00061e7163748 2026-12-17T13:37:05+00:00 docx: the paid residue, scoped by the page's own ink room - Google refusals 7 -> 6
9f68aa18942c05bf4175f473925bfaebda581c7d 2026-12-16T21:24:37+00:00 instrument: the even-shave census, and the page-count arm it refutes
4f26208a6e3692eb37009eca29f4806a056dbec8 2026-12-16T09:01:02+00:00 fixer 16dec relay: three arms on the crossing-gap clamp, each narrowed and each refused on a measured cost; the class now needs one more scope
ac625193c75516f63cc343d2aa6863727c2bfaf7 2026-12-16T05:10:03+00:00 gverify/regress/corpus-changed: a verdict is current when the bytes it measured are
88337c44cdb8d34c9c033427b4fc3e2a4e2d1bba 2026-12-15T15:44:27+00:00 engine: a cell's depth is its wrapped line count, not its paragraph count
aa50d6120a3649e6fd920198303dd8a169e542fd 2026-12-15T15:30:01+00:00 engine: charge the LO floored-pair residual where it decides the page
ac47574e256fb5ca7a9d94a4cf4ded7bd91dfa08 2026-12-15T13:15:29+00:00 page-count: the LO-faithful page test - LibreOffice refusals 5 -> 3, on 2 documents of 244
21aa6c2e28b01d5294f66b60f7e26bee01e5aeda 2026-12-15T09:19:11+00:00 page-count: a cell's box is the line box Google lays, so a table row is its own w:trHeight
f09111520853d909a7f420dfbc21adbce013b41a 2026-12-15T02:07:35+00:00 Stop charging a placed picture's band twice inside a column cell: clears newspaper-2col-fullwidth-headline on BOTH renderers

HEAD baseline rows: 244 header: rank,document,signature,problem,share1,share2,share3,share5,share10,median_pt,p90_pt,max_pt,text_recall,chars_missing,worst_page,pages
17 Nov 'baseline is the 15 Nov state'  rows=213  header=rank,document,signature,problem,share1,share2,share3,share5,share10,median_pt,p90_pt,max_pt,text_recall,chars_missing,worst_page,pages
18 Nov 'the round baseline was the 16 Nov engine'  rows=213  header=rank,document,signature,problem,share1,share2,share3,share5,share10,median_pt,p90_pt,max_pt,text_recall,chars_missing,worst_page,pages
3 Dec '22 naye documents ke score'  rows=235  header=rank,document,signature,problem,share1,share2,share3,share5,share10,median_pt,p90_pt,max_pt,text_recall,chars_missing,worst_page,pages
3 Dec '244 documents sab measured'  rows=244  header=rank,document,signature,problem,share1,share2,share3,share5,share10,median_pt,p90_pt,max_pt,text_recall,chars_missing,worst_page,pages

documents added to the baseline after 17 Nov: 31
  of those, baseline share5 EQUALS today's share5 (copied, not measured on 15 Nov): 7 of 31
baseline share5 values changed between the 17 Nov commit and HEAD: 115
   041122-Account_Opening_Form                   86.18 -> 98.65
   Account_Opening_Form_Fillable_filled          86.18 -> 97.62
   itr-computation-with-slab-table               68.84 -> 68.82
   600_reviewed_invoice_with_annotations         62.46 -> 63.08
   360_restaurant_menu                           41.13 -> 34.43
   table-inside-two-column-page                  36.03 -> 42.0
   text-held-twice-shadow-text                   28.92 -> 34.33
   392_statistical_console_output                28.39 -> 1.61
   78_mixed_english_devanagari_line              21.04 -> 13.51
   76_devanagari_table                           19.54 -> 7.91

renderer column in RANKING.csv: True
renderer values: [('lo-7.4.7.2-c2cb43f9c758a342', 243), ('', 1)]
renderer column in RANKING-BASELINE.csv: False
baseline first data row: {"rank": "244", "document": "041122-Account_Opening_Form", "signature": "content-loss", "problem": "content-missing-partly-replaced", "share1": "98.72", "share2": "98.65", "share3": "98.65", "share5": "98.65", "share10": "98.65", "median_pt": "477.6", "p90_pt": "687.84", "max_pt": "937.92", "text_recall": "99.68", "chars_missing": "127", "worst_page": "9", "pages": "9"}
```

Read out of that:

* **Last written 2026-12-03T03:32:37 UTC by `586327f1e`** — *"corpus: koi document exempt nahi, 244
  documents sab measured, Prakashan included"*. The 15 Nov reference table was last touched **18 days
  after** the date it is named for, and on the same day as two other rewrites (`3a2292157`,
  *"ranking: 22 naye documents ke score, baseline ke saath"*, took it 213 → 235 rows).
* The commit that claims to be the reference is `0f55d922` (17 Nov), *"baseline is the 15 Nov state:
  212 documents, all 212 exact, zero off"* — and the file it wrote holds **213** rows. The next day
  `ed9fa2b` rewrote it because *"the round baseline was the 16 Nov engine, so the report claimed 42
  regressions that did not exist"*. **115 of the 213 `share5` values were rewritten between that
  commit and HEAD**, e.g. `041122-Account_Opening_Form 86.18 -> 98.65`,
  `392_statistical_console_output 28.39 -> 1.61`.
* **31 documents were added to the baseline after 17 Nov**; 7 of them carry a baseline `share5`
  *exactly equal* to today's `share5` — i.e. copied from the current table, not measured on 15 Nov.
* **The file says nothing about what produced it.** Its header is
  `rank,document,signature,problem,share1,share2,share3,share5,share10,median_pt,p90_pt,max_pt,text_recall,chars_missing,worst_page,pages`
  — no engine, no scorer commit, no renderer, no date, no comment line. `RANKING.csv` has a
  `renderer` column; the baseline does not.
* The repo states the consequence itself, in `benchmarks/RENDERER-REBASELINE.json`:
  *"The committed table carried no renderer column: it was measured by a LibreOffice build nobody
  recorded."* That file records the boundary — renderer `unrecorded` → `lo-7.4.7.2-c2cb43f9c758a342`
  at 2026-12-10T18:59:39Z — and lists **six documents whose `share5` rose across it**, four with the
  attribution *"not touched by the engine change — identical .docx bytes, so the movement is the
  renderer alone"*: `374_org_chart 5.82 → 15.51`, `76_devanagari_table 8.10 → 12.47`,
  `script-mixed-indian-07 2.80 → 6.39`, `script-kannada-05 5.23 → 8.47`.

**So: the baseline's engine and scorer are *not stated* anywhere in the committed record, and the
current table is a measurement on a different, unrecorded LibreOffice build than the one the baseline
came from.** That is an instrument change sitting between the two columns of every row.

---

## 4. Cross-reference: the Google verdicts

Current tree engine: `benchmarks/STATE.json` names `5b83db014+b1bd24aac4` (ran_at
2026-12-19T02:34:03); **all 244** records in `benchmarks/gverify/` carry
`engine = 76ea28c21e01ef34`, which is the majority value and the one every current verdict was
measured on. Both are reported; the comparison below uses `76ea28c21e01ef34`.

Method: `git log --format=@@%H|%cI --name-only -- benchmarks/gverify`, then
`git show <sha>:benchmarks/gverify/<doc>.json` for the newest pre-`2026-11-27T02:13:46` commit that
touched each document, requiring a usable `failed` list and `pre_total <= now_total` (the same rule
`pending.py` applies).

```
regression rows: 86
with a usable pre-27-Nov verdict: 75
comparable (same rule as pending.py: pre total <= now total, engine == tree): 75
  LOST at least one Google check: 75
  lost NONE: 0

-- the ones that lost a check --
  product-catalogue-code-left-price-right    lost 4   38/42 (pre 42/42)
  gst-invoice-horizontal-rules-only          lost 4   33/42 (pre 36/42)
  69_two_col_legal_numbered_clauses          lost 4   31/42 (pre 35/42)
  322_mutual_fund_factsheet                  lost 4   35/47 (pre 38/47)
  323_credit_card_statement                  lost 4   36/47 (pre 40/47)
  67_two_col_with_sidebar                    lost 3   39/42 (pre 42/42)
  admission-form-labels-left-boxes-right     lost 3   39/42 (pre 42/42)
  391_survey_questionnaire_grid              lost 3   39/42 (pre 41/42)
  04_stamp_180deg_upside_down                lost 3   36/42 (pre 39/42)
  21_form_labels_x60_values_x300_txtpos      lost 3   37/42 (pre 40/42)
  mutual-fund-statement                      lost 2   42/47 (pre 43/47)
  06_rect_paid_stamp_red_transparent         lost 2   37/42 (pre 39/42)

-- not comparable / no pre-rung record (11) --
  legal-indian-court-03                      pre=False pre_total=None now_total=42
  script-tamil-01                            pre=False pre_total=None now_total=47
  legal-pleading-us-02                       pre=False pre_total=None now_total=42
  eq-mixed-06                                pre=False pre_total=None now_total=42
  checkbox-mixed-07                          pre=False pre_total=None now_total=42
  eq-integral-04                             pre=False pre_total=None now_total=42
  legal-pleading-us-01                       pre=False pre_total=None now_total=42
  checkbox-ticked-06                         pre=False pre_total=None now_total=42
  script-mixed-indian-07                     pre=False pre_total=None now_total=42
  script-kannada-05                          pre=False pre_total=None now_total=42
  legal-lineno-table-04                      pre=False pre_total=None now_total=47
```

**75 of the 86 have lost at least one Google check since the rung; 0 have lost none; 11 have no
pre-rung verdict to compare with** — and those 11 are exactly the documents that entered the corpus
after 27 Nov (`legal-indian-court-03`, `script-tamil-01`, `legal-pleading-us-02`, `eq-mixed-06`,
`checkbox-mixed-07`, `eq-integral-04`, `legal-pleading-us-01`, `checkbox-ticked-06`,
`script-mixed-indian-07`, `script-kannada-05`, `legal-lineno-table-04`).

That "0 lost none" is **structural, not an independent finding**: `pending.py` moves every row that
lost no check into `regression-proxy` before it prints, so the 86 that survive are, by construction,
the ones that lost something. The 56 rows in the proxy table are the ones that lost none or are clean.

---

## 5. The byte test — did the document's own output change?

`corpus-changed.py` hashes `word/document.xml` (not the `.docx`: zip local-header timestamps make the
file non-deterministic). That hash is committed, with its history, in `benchmarks/DOCX-HASHES.json`:

```
| # | commit | committed at (UTC) | documents in the manifest |
|---|---|---|---|
| 1 | `b8431cfd1` | 2026-11-24T16:44:26 | 213 |
| 2 | `85b8735ff` | 2026-11-25T02:06:41 | 213 |
| 3 | `55767c56e` | 2026-11-25T03:37:12 | 213 |
| 4 | `0ecc1d092` | 2026-11-29T04:32:26 | 214 |  <- 4-day gap
| 5 | `ac625193c` | 2026-12-16T05:10:03 | 244 |  <- 17-day gap
| 6 | `25fe506b0` | 2026-12-18T06:24:30 | 244 |
| 7 | `a22c9afe3` | 2026-12-18T18:45:53 | 244 |
| 8 | `f8e22bf28` | 2026-12-19T02:38:17 | 244 |
| 9 | `25277d340` | 2026-12-19T07:10:03 | 244 |
| 10 | `1c09c4ea8` | 2026-12-19T08:03:28 | 244 |
| 11 | `581b0cb30` | 2026-12-19T18:21:33 | 244 |
```

Eleven snapshots. **A 17-day hole between 29 Nov 04:32 and 16 Dec 05:10, and nothing before
24 Nov** — the 15 Nov baseline predates every committed hash by at least nine days. So "did this
document's bytes change since 15 Nov" is **not answerable for any row**; what *is* answerable is
whether the bytes changed inside the specific interval that wrote the row's score.

Method: rebuild `RANKING.csv` at all 103 committed revisions; for each of the 86 rows find the last
revision that changed its `share5`; compare the document's `document.xml` hash at the newest
snapshot at or before that revision's start against the newest at or before its end. A row is only
"decidable" when two *different* snapshots bracket the interval.

```
rows: 86
the commit that last wrote the current score:
  49  engine      p2w fixer 10dec 06:1x: the page-count lever LANDS - 7 of 8 documents s
  11  engine      engine: the last-sheet spacer floor - 12 -> 11 Google pages on both Ac
   5  engine      page-count: a cell's box is the line box Google lays, so a table row i
   4  engine      page-count: a page that carries right-to-left text pays its Google exc
   3  engine      engine: a cell's depth is its wrapped line count, not its paragraph co
   3  engine      p2w fixer 15dec: REVERT f4fba2ddf - the keepAuto narrowing re-refuses 
   3  engine      stage A: the foot band as a section footer closes 19 Google page-count
   2  engine      p2w fixer 10dec: the footer's gap pays the table's growth - 01 and 02 
   1  engine      revert the tab-run size change: it fixes ten page counts and costs fou
   1  engine      engine: the page test charges the pinned cell growth the shave could n
   1  engine      page-count: the LO-faithful page test - LibreOffice refusals 5 -> 3, o
   1  engine      engine: charge the LO floored-pair residual where it decides the page
   1  engine      scoped auto line box: pay the mixed-size deficit from the LAST gap onl
   1  engine      docx: the paid residue, scoped by the page's own ink room - Google ref

document.xml across the interval of the last change: moved=10 identical=1 not recorded=75

--- rows whose LAST change was written with identical document.xml ---
  legal-indian-court-03                       71.38-> 71.50  2026-12-18->2026-12-19  engine: the last-sheet spacer floor - 12 -> 11 Goo

--- rows whose LAST change was written with document.xml moved ---
  66_two_col_footnotes_bottom                  2.92-> 78.06  2026-12-18->2026-12-19  engine: the last-sheet spacer floor - 12 -> 11 Goo
  gst-invoice-horizontal-rules-only            0.38-> 46.21  2026-12-18->2026-12-19  engine: the last-sheet spacer floor - 12 -> 11 Goo
  69_two_col_legal_numbered_clauses            2.53-> 17.71  2026-12-18->2026-12-19  engine: the last-sheet spacer floor - 12 -> 11 Goo
  script-mixed-indian-07                       6.39-> 13.37  2026-12-18->2026-12-19  engine: the last-sheet spacer floor - 12 -> 11 Goo
  magazine-2col-pullquote-spanning             2.58-> 12.72  2026-12-18->2026-12-19  engine: the last-sheet spacer floor - 12 -> 11 Goo
  322_mutual_fund_factsheet                    0.00->  7.04  2026-12-18->2026-12-19  engine: the last-sheet spacer floor - 12 -> 11 Goo
  323_credit_card_statement                    0.00->  4.55  2026-12-18->2026-12-19  engine: the last-sheet spacer floor - 12 -> 11 Goo
  script-kannada-05                            8.47->  8.97  2026-12-18->2026-12-19  engine: the last-sheet spacer floor - 12 -> 11 Goo
  legal-lineno-table-04                        0.00->  1.58  2026-12-18->2026-12-19  engine: the last-sheet spacer floor - 12 -> 11 Goo
  policy-2col-spanning-section-heading         2.36->  6.38  2026-12-18->2026-12-19  engine: the last-sheet spacer floor - 12 -> 11 Goo
```

The picture is blunt: **10 rows had their score changed in an interval where the document's
`word/document.xml` also changed** (all of them across 18 Dec 18:45 → 19 Dec 02:38), **1 row moved
with `document.xml` identical** (`legal-indian-court-03`, 71.38 → 71.50), and **75 rows have no
committed snapshot covering the interval** — 49 of them were last written by a single commit,
`e46dc8b21` (*"p2w fixer 10dec 06:1x: the page-count lever LANDS"*), which sits inside the hole.

A second, independent measurement: for each row, **which commit first pushed it above its baseline**
(not the last write — the crossing). That commit's file list says whether the number was produced by
a document-producing commit or by a re-write of the table.

```
  27  INSTRUMENT (table re-measured) table: RANKING.csv measured on c2fefda5 - the table-only commit
  21  UNDECIDED (no committed byte s A page's own folio is not table content       engine commit
  19  INSTRUMENT (table re-measured) corpus: re-measure all 213 documents on engin table-only commit
   6  DAMAGE (bytes moved in the ris engine: the last-sheet spacer floor - 12 -> 1 engine commit
   6  UNDECIDED (no committed byte s p2w fixer 10dec 06:1x: the page-count lever L engine commit
   2  INSTRUMENT (renderer, identica stage A: the foot band as a section footer cl engine commit
   2  UNDECIDED (no committed byte s fixer: table-cell paragraph path - pieces tri engine commit
   1  INSTRUMENT (renderer, identica A page's own folio is not table content       engine commit
   1  UNDECIDED (no committed byte s size: g.size is the text rendering matrix sca engine commit
   1  UNDECIDED (no committed byte s engine: a cell's depth is its wrapped line co engine commit
```

**46 of the 86 first crossed their baseline on a commit that touched no engine code at all**:
27 on `0d7d7a223` (8 Dec, *"table: RANKING.csv measured on c2fefda5"*, **one file changed, 244 rows
replaced**) and 19 on `560986db8` (27 Nov, *"re-measure all 213 documents on engine 33863086
(a05b20eb) — the first complete table on the engine HEAD actually has"*, three files, `RANKING.csv`
+ `CENSUS.*`). Neither commit changed a document. Both replaced the whole table with a measurement on
a different engine than the one the previous numbers came from. For those 46 rows the row is about
the table. (A detail worth recording: in `0d7d7a223` the committed `benchmarks/STATE.json` still
names engine `9bd8886f`, ran_at 2026-12-07T19:25:11, while the message says the table was measured on
`c2fefda5` — the table and its own state stamp disagree inside one commit.)

### The disjoint partition of the 86

Priority: a proven byte change outranks everything; a proven frozen-byte interval next; the repo's
own renderer attribution next; a table-only crossing next; what is left is undecided.

```
disjoint partition of the 86 rows (priority: 1 > 2 > 3 > 4 > 5):
  10  1 DAMAGE - document.xml changed in the interval that wrote the score
  1   2 INSTRUMENT - document.xml identical in the interval that wrote the score
  1   3 INSTRUMENT - renderer attributed on identical bytes (RENDERER-REBASELINE.json)
  44  4 INSTRUMENT - the row first crossed on a table-only commit
  30  5 UNDECIDED - engine commit wrote it, no committed byte snapshot covers the interval
  ---- total: 86

instrument total: 46
damage total: 10


1 DAMAGE - document.xml changed in the interval that wrote the score
   66_two_col_footnotes_bottom                + 65.03   last write: engine: the last-sheet spacer floor - 12 -> 11 Googl
   gst-invoice-horizontal-rules-only          + 39.49   last write: engine: the last-sheet spacer floor - 12 -> 11 Googl
   69_two_col_legal_numbered_clauses          + 15.18   last write: engine: the last-sheet spacer floor - 12 -> 11 Googl
   script-mixed-indian-07                     + 10.57   last write: engine: the last-sheet spacer floor - 12 -> 11 Googl
   magazine-2col-pullquote-spanning           +  9.23   last write: engine: the last-sheet spacer floor - 12 -> 11 Googl
   322_mutual_fund_factsheet                  +  7.04   last write: engine: the last-sheet spacer floor - 12 -> 11 Googl
   323_credit_card_statement                  +  4.55   last write: engine: the last-sheet spacer floor - 12 -> 11 Googl
   script-kannada-05                          +  3.74   last write: engine: the last-sheet spacer floor - 12 -> 11 Googl
   legal-lineno-table-04                      +  1.58   last write: engine: the last-sheet spacer floor - 12 -> 11 Googl
   policy-2col-spanning-section-heading       +  1.01   last write: engine: the last-sheet spacer floor - 12 -> 11 Googl

2 INSTRUMENT - document.xml identical in the interval that wrote the score
   legal-indian-court-03                      + 71.49   last write: engine: the last-sheet spacer floor - 12 -> 11 Googl

3 INSTRUMENT - renderer attributed on identical bytes (RENDERER-REBASELINE.json)
   76_devanagari_table                        +  4.34   last write: engine: a cell's depth is its wrapped line count, no

4 INSTRUMENT - the row first crossed on a table-only commit
   product-catalogue-code-left-price-right    + 68.73   last write: p2w fixer 15dec: REVERT f4fba2ddf - the keepAuto nar
   script-tamil-01                            + 66.99   last write: page-count: the LO-faithful page test - LibreOffice 
   legal-pleading-us-02                       + 63.99   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   12_stamp_across_page_break                 + 62.71   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   eq-mixed-06                                + 59.29   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   table-of-contents-dot-leaders              + 53.21   last write: stage A: the foot band as a section footer closes 19
   checkbox-mixed-07                          + 50.91   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   boq-horizontal-rules-only                  + 49.56   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   eq-integral-04                             + 48.20   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   legal-pleading-us-01                       + 44.10   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   bank-statement-horizontal-rules-only       + 40.85   last write: p2w fixer 15dec: REVERT f4fba2ddf - the keepAuto nar
   journal-2col-with-footnotes                + 38.19   last write: p2w fixer 15dec: REVERT f4fba2ddf - the keepAuto nar
   academic-paper-ieee-2col-abstract          + 37.24   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   checkbox-ticked-06                         + 33.86   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   annual-review-2col-uneven-columns          + 33.21   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   55_sidebar_box_beside_body                 + 27.54   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   38_faux_bold_italic_synthesised            + 25.17   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   67_two_col_with_sidebar                    + 23.95   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   admission-form-labels-left-boxes-right     + 20.75   last write: scoped auto line box: pay the mixed-size deficit fro
   61_two_col_abstract_spanning               + 20.17   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   brochure-3col-with-sidebar-box             + 14.89   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   53_single_space_body_15_headings           + 13.10   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   27_two_column_left_short_txtpos            + 10.93   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   gst-invoice-with-qr-code                   +  8.75   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   57_centred_title_page_left_body_pages      +  8.46   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   mutual-fund-statement                      +  7.45   last write: p2w fixer 10dec: the footer's gap pays the table's g
   46_chart_coloured_labels_body_text         +  7.29   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   03_stamp_vertical_90deg                    +  5.66   last write: page-count: a cell's box is the line box Google lays
   payslip-label-left-amount-right            +  3.68   last write: page-count: a cell's box is the line box Google lays
   06_rect_paid_stamp_red_transparent         +  3.66   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   80_gstin_pan_cin_ifsc_table                +  3.40   last write: page-count: a page that carries right-to-left text p
   04_stamp_180deg_upside_down                +  3.28   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   14_stamp_chars_positioned_td               +  2.95   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   07_stamp_over_table                        +  2.23   last write: revert the tab-run size change: it fixes ten page co
   21_form_labels_x60_values_x300_txtpos      +  1.49   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   08_two_overlapping_stamps                  +  0.79   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   73_marksheet_subject_marks_grade           +  0.42   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   22_invoice_four_columns_txtpos             +  0.32   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   72_bank_statement_no_rules_right_amounts   +  0.23   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   02_stamp_rotated_15deg_upleft              +  0.17   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   50_invoice_coloured_total_row              +  0.10   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   52_one_cm_margin_wide_body                 +  0.01   last write: engine: the page test charges the pinned cell growth
   36_embedded_subset_font                    +  0.01   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   333_datasheet_spec_tables                  +  0.01   last write: page-count: a page that carries right-to-left text p

5 UNDECIDED - engine commit wrote it, no committed byte snapshot covers the interval
   312_affidavit_stamp_paper                  + 63.06   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   39_small_caps_letter_spacing               + 56.65   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   78_mixed_english_devanagari_line           + 53.73   last write: engine: charge the LO floored-pair residual where it
   34_monospace_document                      + 50.61   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   40_devanagari_shaping_font                 + 45.16   last write: page-count: a cell's box is the line box Google lays
   334_patent_document                        + 43.13   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   28_value_overflows_cell_txtpos             + 36.83   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   394_map_with_legend                        + 25.06   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   text-held-twice-shadow-text                + 21.79   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   391_survey_questionnaire_grid              + 17.87   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   360_restaurant_menu                        + 17.81   last write: page-count: a page that carries right-to-left text p
   question-paper-marks-right-margin          + 12.60   last write: stage A: the foot band as a section footer closes 19
   382_architecture_diagram                   +  9.88   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   330_cad_drawing_sheet                      +  8.27   last write: docx: the paid residue, scoped by the page's own ink
   343_air_waybill                            +  5.72   last write: stage A: the foot band as a section footer closes 19
   406_passport_mrz_page                      +  4.85   last write: page-count: a page that carries right-to-left text p
   salary-slip-corporate                      +  3.74   last write: page-count: a cell's box is the line box Google lays
   68_journal_wide_table_spanning             +  3.54   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   352_certificate_ornate_border              +  3.32   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   315_gazette_notification                   +  2.27   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   405_sheet_music_lyrics                     +  1.93   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   balance-sheet-two-columns-of-figures       +  1.53   last write: page-count: a cell's box is the line box Google lays
   Account_Opening_Form_Fillable_filled       +  1.40   last write: engine: a cell's depth is its wrapped line count, no
   316_contract_with_schedules                +  1.34   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   351_omr_answer_sheet                       +  0.98   last write: p2w fixer 10dec: the footer's gap pays the table's g
   05_round_company_seal_curved_text          +  0.59   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   041122-Account_Opening_Form                +  0.37   last write: engine: a cell's depth is its wrapped line count, no
   342_packing_list                           +  0.27   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   58_header_rule_footer_rule                 +  0.04   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
   44_coloured_underlined_hyperlinks          +  0.01   last write: p2w fixer 10dec 06:1x: the page-count lever LANDS - 
```

| class | rows |
|---|---|
| DAMAGE — `document.xml` changed in the interval that wrote the score | **10** |
| INSTRUMENT — `document.xml` identical in that interval | **1** |
| INSTRUMENT — renderer, attributed on identical bytes by `RENDERER-REBASELINE.json` | **1** |
| INSTRUMENT — the row first crossed on a table-only commit | **44** |
| UNDECIDED — an engine commit wrote it, no committed snapshot covers the interval | **30** |
| **total** | **86** |

The two tests do not sum to each other because they answer different questions. The byte test alone
leaves 75 rows "not recorded"; the crossing test then resolves 45 of those (44 table-only crossings
+ 1 renderer attribution), and two rows whose *crossing* was table-only are re-classed by stronger
evidence: `legal-indian-court-03` to INSTRUMENT (bytes) — its current value was written with
`document.xml` frozen — and `323_credit_card_statement` to DAMAGE, its current value written by an
engine run whose bytes moved. Hence 46 table-crossings = 44 in the table above + those 2.

---

## 6. The 86 rows

| # | document | baseline | current | rise | document.xml across the interval that wrote the score | row is about |
|---|---|---|---|---|---|---|
| 1 | legal-indian-court-03 | 0.01 | 71.50 | +71.49 | identical (2026-12-18 -> 2026-12-19) | **INSTRUMENT (bytes)** |
| 2 | product-catalogue-code-left-price-right | 1.71 | 70.44 | +68.73 | not recorded | **INSTRUMENT (table)** |
| 3 | script-tamil-01 | 4.04 | 71.03 | +66.99 | not recorded | **INSTRUMENT (table)** |
| 4 | 66_two_col_footnotes_bottom | 13.03 | 78.06 | +65.03 | moved (2026-12-18 -> 2026-12-19) | **DAMAGE** |
| 5 | legal-pleading-us-02 | 0.04 | 64.03 | +63.99 | not recorded | **INSTRUMENT (table)** |
| 6 | 312_affidavit_stamp_paper | 1.07 | 64.13 | +63.06 | not recorded | **UNDECIDED** |
| 7 | 12_stamp_across_page_break | 0.05 | 62.76 | +62.71 | not recorded | **INSTRUMENT (table)** |
| 8 | eq-mixed-06 | 11.38 | 70.67 | +59.29 | not recorded | **INSTRUMENT (table)** |
| 9 | 39_small_caps_letter_spacing | 0.72 | 57.37 | +56.65 | not recorded | **UNDECIDED** |
| 10 | 78_mixed_english_devanagari_line | 13.51 | 67.24 | +53.73 | not recorded | **UNDECIDED** |
| 11 | table-of-contents-dot-leaders | 10.72 | 63.93 | +53.21 | not recorded | **INSTRUMENT (table)** |
| 12 | checkbox-mixed-07 | 0.00 | 50.91 | +50.91 | not recorded | **INSTRUMENT (table)** |
| 13 | 34_monospace_document | 0.93 | 51.54 | +50.61 | not recorded | **UNDECIDED** |
| 14 | boq-horizontal-rules-only | 0.13 | 49.69 | +49.56 | not recorded | **INSTRUMENT (table)** |
| 15 | eq-integral-04 | 10.57 | 58.77 | +48.20 | not recorded | **INSTRUMENT (table)** |
| 16 | 40_devanagari_shaping_font | 10.48 | 55.64 | +45.16 | not recorded | **UNDECIDED** |
| 17 | legal-pleading-us-01 | 0.00 | 44.10 | +44.10 | not recorded | **INSTRUMENT (table)** |
| 18 | 334_patent_document | 0.00 | 43.13 | +43.13 | not recorded | **UNDECIDED** |
| 19 | bank-statement-horizontal-rules-only | 6.89 | 47.74 | +40.85 | not recorded | **INSTRUMENT (table)** |
| 20 | gst-invoice-horizontal-rules-only | 6.72 | 46.21 | +39.49 | moved (2026-12-18 -> 2026-12-19) | **DAMAGE** |
| 21 | journal-2col-with-footnotes | 7.75 | 45.94 | +38.19 | not recorded | **INSTRUMENT (table)** |
| 22 | academic-paper-ieee-2col-abstract | 10.39 | 47.63 | +37.24 | not recorded | **INSTRUMENT (table)** |
| 23 | 28_value_overflows_cell_txtpos | 0.74 | 37.57 | +36.83 | not recorded | **UNDECIDED** |
| 24 | checkbox-ticked-06 | 1.02 | 34.88 | +33.86 | not recorded | **INSTRUMENT (table)** |
| 25 | annual-review-2col-uneven-columns | 5.77 | 38.98 | +33.21 | not recorded | **INSTRUMENT (table)** |
| 26 | 55_sidebar_box_beside_body | 0.00 | 27.54 | +27.54 | not recorded | **INSTRUMENT (table)** |
| 27 | 38_faux_bold_italic_synthesised | 0.01 | 25.18 | +25.17 | not recorded | **INSTRUMENT (table)** |
| 28 | 394_map_with_legend | 0.00 | 25.06 | +25.06 | not recorded | **UNDECIDED** |
| 29 | 67_two_col_with_sidebar | 0.80 | 24.75 | +23.95 | not recorded | **INSTRUMENT (table)** |
| 30 | text-held-twice-shadow-text | 34.33 | 56.12 | +21.79 | not recorded | **UNDECIDED** |
| 31 | admission-form-labels-left-boxes-right | 0.21 | 20.96 | +20.75 | not recorded | **INSTRUMENT (table)** |
| 32 | 61_two_col_abstract_spanning | 2.01 | 22.18 | +20.17 | not recorded | **INSTRUMENT (table)** |
| 33 | 391_survey_questionnaire_grid | 0.11 | 17.98 | +17.87 | not recorded | **UNDECIDED** |
| 34 | 360_restaurant_menu | 34.43 | 52.24 | +17.81 | not recorded | **UNDECIDED** |
| 35 | 69_two_col_legal_numbered_clauses | 2.53 | 17.71 | +15.18 | moved (2026-12-18 -> 2026-12-19) | **DAMAGE** |
| 36 | brochure-3col-with-sidebar-box | 6.84 | 21.73 | +14.89 | not recorded | **INSTRUMENT (table)** |
| 37 | 53_single_space_body_15_headings | 0.00 | 13.10 | +13.10 | not recorded | **INSTRUMENT (table)** |
| 38 | question-paper-marks-right-margin | 0.44 | 13.04 | +12.60 | not recorded | **UNDECIDED** |
| 39 | 27_two_column_left_short_txtpos | 1.62 | 12.55 | +10.93 | not recorded | **INSTRUMENT (table)** |
| 40 | script-mixed-indian-07 | 2.80 | 13.37 | +10.57 | moved (2026-12-18 -> 2026-12-19) | **DAMAGE** |
| 41 | 382_architecture_diagram | 0.00 | 9.88 | +9.88 | not recorded | **UNDECIDED** |
| 42 | magazine-2col-pullquote-spanning | 3.49 | 12.72 | +9.23 | moved (2026-12-18 -> 2026-12-19) | **DAMAGE** |
| 43 | gst-invoice-with-qr-code | 1.24 | 9.99 | +8.75 | not recorded | **INSTRUMENT (table)** |
| 44 | 57_centred_title_page_left_body_pages | 0.00 | 8.46 | +8.46 | not recorded | **INSTRUMENT (table)** |
| 45 | 330_cad_drawing_sheet | 4.91 | 13.18 | +8.27 | not recorded | **UNDECIDED** |
| 46 | mutual-fund-statement | 12.05 | 19.50 | +7.45 | not recorded | **INSTRUMENT (table)** |
| 47 | 46_chart_coloured_labels_body_text | 0.01 | 7.30 | +7.29 | not recorded | **INSTRUMENT (table)** |
| 48 | 322_mutual_fund_factsheet | 0.00 | 7.04 | +7.04 | moved (2026-12-18 -> 2026-12-19) | **DAMAGE** |
| 49 | 343_air_waybill | 0.23 | 5.95 | +5.72 | not recorded | **UNDECIDED** |
| 50 | 03_stamp_vertical_90deg | 16.98 | 22.64 | +5.66 | not recorded | **INSTRUMENT (table)** |
| 51 | 406_passport_mrz_page | 3.45 | 8.30 | +4.85 | not recorded | **UNDECIDED** |
| 52 | 323_credit_card_statement | 0.00 | 4.55 | +4.55 | moved (2026-12-18 -> 2026-12-19) | **DAMAGE** |
| 53 | 76_devanagari_table | 7.91 | 12.25 | +4.34 | not recorded | **INSTRUMENT (renderer)** |
| 54 | script-kannada-05 | 5.23 | 8.97 | +3.74 | moved (2026-12-18 -> 2026-12-19) | **DAMAGE** |
| 55 | salary-slip-corporate | 5.09 | 8.83 | +3.74 | not recorded | **UNDECIDED** |
| 56 | payslip-label-left-amount-right | 5.59 | 9.27 | +3.68 | not recorded | **INSTRUMENT (table)** |
| 57 | 06_rect_paid_stamp_red_transparent | 0.00 | 3.66 | +3.66 | not recorded | **INSTRUMENT (table)** |
| 58 | 68_journal_wide_table_spanning | 12.83 | 16.37 | +3.54 | not recorded | **UNDECIDED** |
| 59 | 80_gstin_pan_cin_ifsc_table | 2.01 | 5.41 | +3.40 | not recorded | **INSTRUMENT (table)** |
| 60 | 352_certificate_ornate_border | 3.00 | 6.32 | +3.32 | not recorded | **UNDECIDED** |
| 61 | 04_stamp_180deg_upside_down | 0.00 | 3.28 | +3.28 | not recorded | **INSTRUMENT (table)** |
| 62 | 14_stamp_chars_positioned_td | 3.89 | 6.84 | +2.95 | not recorded | **INSTRUMENT (table)** |
| 63 | 315_gazette_notification | 1.96 | 4.23 | +2.27 | not recorded | **UNDECIDED** |
| 64 | 07_stamp_over_table | 1.82 | 4.05 | +2.23 | not recorded | **INSTRUMENT (table)** |
| 65 | 405_sheet_music_lyrics | 0.00 | 1.93 | +1.93 | not recorded | **UNDECIDED** |
| 66 | legal-lineno-table-04 | 0.00 | 1.58 | +1.58 | moved (2026-12-18 -> 2026-12-19) | **DAMAGE** |
| 67 | balance-sheet-two-columns-of-figures | 0.57 | 2.10 | +1.53 | not recorded | **UNDECIDED** |
| 68 | 21_form_labels_x60_values_x300_txtpos | 0.00 | 1.49 | +1.49 | not recorded | **INSTRUMENT (table)** |
| 69 | Account_Opening_Form_Fillable_filled | 97.62 | 99.02 | +1.40 | not recorded | **UNDECIDED** |
| 70 | 316_contract_with_schedules | 1.26 | 2.60 | +1.34 | not recorded | **UNDECIDED** |
| 71 | policy-2col-spanning-section-heading | 5.37 | 6.38 | +1.01 | moved (2026-12-18 -> 2026-12-19) | **DAMAGE** |
| 72 | 351_omr_answer_sheet | 0.00 | 0.98 | +0.98 | not recorded | **UNDECIDED** |
| 73 | 08_two_overlapping_stamps | 0.11 | 0.90 | +0.79 | not recorded | **INSTRUMENT (table)** |
| 74 | 05_round_company_seal_curved_text | 0.19 | 0.78 | +0.59 | not recorded | **UNDECIDED** |
| 75 | 73_marksheet_subject_marks_grade | 0.00 | 0.42 | +0.42 | not recorded | **INSTRUMENT (table)** |
| 76 | 041122-Account_Opening_Form | 98.65 | 99.02 | +0.37 | not recorded | **UNDECIDED** |
| 77 | 22_invoice_four_columns_txtpos | 0.00 | 0.32 | +0.32 | not recorded | **INSTRUMENT (table)** |
| 78 | 342_packing_list | 0.00 | 0.27 | +0.27 | not recorded | **UNDECIDED** |
| 79 | 72_bank_statement_no_rules_right_amounts | 0.00 | 0.23 | +0.23 | not recorded | **INSTRUMENT (table)** |
| 80 | 02_stamp_rotated_15deg_upleft | 0.00 | 0.17 | +0.17 | not recorded | **INSTRUMENT (table)** |
| 81 | 50_invoice_coloured_total_row | 0.00 | 0.10 | +0.10 | not recorded | **INSTRUMENT (table)** |
| 82 | 58_header_rule_footer_rule | 0.00 | 0.04 | +0.04 | not recorded | **UNDECIDED** |
| 83 | 52_one_cm_margin_wide_body | 0.00 | 0.01 | +0.01 | not recorded | **INSTRUMENT (table)** |
| 84 | 36_embedded_subset_font | 0.00 | 0.01 | +0.01 | not recorded | **INSTRUMENT (table)** |
| 85 | 44_coloured_underlined_hyperlinks | 0.02 | 0.03 | +0.01 | not recorded | **UNDECIDED** |
| 86 | 333_datasheet_spec_tables | 0.07 | 0.08 | +0.01 | not recorded | **INSTRUMENT (table)** |

Two rows are where the committed evidence contradicts itself and are worth naming: `script-mixed-indian-07`
and `script-kannada-05` are listed in `RENDERER-REBASELINE.json` as *"not touched by the engine
change — identical .docx bytes, so the movement is the renderer alone"*, and their `document.xml` also
changed on 18–19 Dec. The table above classes them DAMAGE on the byte evidence; on the renderer
evidence they are instrument rows. Either way they are not rows a fixer can act on.

---

## 7. Answer

* **Damage to a document: 10 of 86.** Their `word/document.xml` changed inside the interval that wrote
  the score — `66_two_col_footnotes_bottom +65.03`, `gst-invoice-horizontal-rules-only +39.49`,
  `69_two_col_legal_numbered_clauses +15.18`, and seven smaller. All ten across the 18–19 Dec engine
  runs; the 19 Dec commit `f8e22bf28` claims a radius of *"2 of 244"* and `DOCX-CHANGED.json` at that
  run lists two documents, so these ten were touched by the 18 Dec 18:45 run that changed 24.
* **Change in the instrument: 46 of 86.** 46 rows first crossed their baseline on a commit that
  changed only `RANKING.csv`/`CENSUS` (27 on the 8 Dec whole-table re-measurement `0d7d7a223`, 19 on
  the 27 Nov one `560986db8`); of those, 44 stand as instrument rows, 1 is re-classed DAMAGE and 1
  INSTRUMENT (bytes) by the stronger byte evidence. Adding the 1 row that moved with the bytes frozen
  and the 1 row the repo itself attributes to the LibreOffice build on identical bytes, the instrument
  total is 46.
* **Not decidable from committed data: 30.** Their score was last written by an engine commit inside
  the 29 Nov → 16 Dec hole in the byte manifest. Of the 49 rows whose current value was written by
  `e46dc8b21` (10 Dec), 18 sit here (31 of them were first crossed by a table-only commit and are
  classed instrument), and here also sits the repo's own committed claim that *"59 of the 89
  regression rows … sit on documents the commit that landed it (e46dc8b21) made worse — 114 worse, 3
  better, 126 unchanged"* (`FINDINGS/66-PERCENT-OF-THE-PENDING-LIST-IS-ONE-COMMITS-DEBT-19DEC-agent.md`).
  That claim is an agent's measurement, not reproducible from committed data: no byte snapshot covers
  10 Dec. My crossing count for that commit is 6 rows, not 59 — the difference is that the finding
  counts re-renders, this analysis counts rows whose *current* number that commit wrote.
* **Scorer commits that could move a score without touching a document: 1 of 56** — `559552528`
  (9 Dec, orientation normalisation), and only downward. The instrument that does raise scores with
  the document frozen is the renderer (`d0ef2fa26` + `RENDERER-REBASELINE.json`: six rises, four on
  identical bytes) and the table itself (two whole-table re-measurements).
* **Baseline provenance: not stated.** Last written 2026-12-03 by `586327f1e`; 115 of its 213 original
  `share5` values rewritten since; 31 rows added after 17 Nov, 7 of them copied from the current
  table; no engine, scorer, renderer or date field anywhere in the file or its header; and the repo's
  own `RENDERER-REBASELINE.json` says the table it replaces *"was measured by a LibreOffice build
  nobody recorded"*.

**What this means for the queue.** The 89/86 rows are not 89 documents that a fixer can repair. 10
are. 46 are rows about a table and can only be closed by re-measuring, not by changing the engine —
which is what `pending.py` already does with its `regression-proxy` table, one filter short. 30 need
one thing the repo does not have: a committed `document.xml` manifest covering 29 Nov → 16 Dec, and a
byte record taken with the 15 Nov baseline.

---

## 8. Limits — what is *not* stated in the committed record

1. **No byte record for the 15 Nov baseline.** The earliest committed `document.xml` hash is
   2026-11-24T16:40. No row can be shown to have changed *relative to 15 Nov*; only relative to a
   later snapshot.
2. **A 17-day hole, 29 Nov 04:32 → 16 Dec 05:10.** Every crossing that landed in it is undecidable.
   That is 49 of the 86.
3. **`document.xml` only.** A change confined to `styles.xml`, `numbering.xml` or `settings.xml`
   would be invisible to the manifest, so "bytes identical" means "`word/document.xml` identical".
   The repo's own tooling takes that as equivalent to "the .docx did not change" (`corpus-changed.py`:
   *"Re-measuring the ones the bytes did not change cannot produce a different verdict"*).
4. **Google's check set moves.** The `total` a verdict was offered varies (41/42/44/47), so a "lost
   check" is only comparable when `pre_total <= now_total`; 11 rows have no pre-rung verdict at all.
5. **The queue is not reproducible run-to-run** in its count: `pending.py` reads `ATTEMPTS.json` and
   `RUN.json` state, so the 86 is the count at `06486f7ce` with the state committed there.
6. Nothing was converted and no engine was run, per the brief. Every attribution here is a statement
   about what a *commit* did to a *table*, not about what the engine does to a *document*.
