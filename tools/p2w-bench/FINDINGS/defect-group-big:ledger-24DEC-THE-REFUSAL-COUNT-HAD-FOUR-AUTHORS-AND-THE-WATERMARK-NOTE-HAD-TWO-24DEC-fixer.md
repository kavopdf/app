# 24 DEC — `defect-group-big:ledger`: the refusal count had four authors, the watermark note had two

Row: `defect-group-big:ledger` (frozen 07 Dec, 0 attempts at the start of this run -> 3 attempts).
Three measured tool changes, all landed. No engine or corpus change; `regress.py --check` PASS
before each commit.

## 1. `report.py` — the gate watermark note read a weaker rule than the gate (23 -> 26)

`report.py`'s "gate watermark: N of 68 frozen row(s) still open" matched a frozen id against the
literal `id:` lines pending.py prints. `snapshot.status()` matches on the DOCUMENT as well, because
a frozen row can be re-keyed — the 08 Dec fix for exactly this ("13 of the 68 frozen ids were not in
the live queue, 8 were the same document re-keyed, and the gate reported 55 open when 63 were").

Measured before: `report.py` printed **23 of 68**; `snapshot.status()` said **open 26, undecided 4**.
The three missing ids were `snapshot.status()['rekeyed']` exactly:

    defect-group:stamp            -> defect-group-big:stamp
    page-count:401_trifold_brochure -> open:401_trifold_brochure
    regression:eq-inline-01       -> txt:eq-inline-01

After: the note reads **26 of 68**, equal to the gate. The block now calls `snapshot.status()`; the
old literal match stays only as a fallback for the case where snapshot.py cannot load (fail closed,
never print nothing).

## 2. `skip.py` + `attempt.py` — "a refusal stands" had two answers (1 vs 0)

`skip.count_refusals()` and `attempt._count_refusals()` counted every `page_count_refused` record in
the two stores. `gverify.py --report` counts only rows `_record_current()` accepts (a record that
names its `docxml` is current only when this build emits those bytes; the rule landed 19 Dec), and
`pending.py`'s summary said "0 blocked on a Google measurement".

Measured before, on this pod's build:

    305_vaccination_certificate: refusal recorded 2026-12-23T23:04, engine f909929be1cbc03c,
      docxml 7647966d09ed99d176fc6298b41eda7de3c0dbd24fdf9c318eca6b0c380d6e62
    build in the tree:            docxml 110fce4e0665c63d96f5edab1ee6b8c62dc5e44062a60f7e16681642c0bd95a4
    gverify.py --report: "refused (page count), both gates: google 0 of 238"
    skip.count_refusals(): 1   attempt._count_refusals(): 1

So `attempt.py` printed "1 Google refused, HARD RULE 0 orders those rows" over a clean gate and
admitted page-count rows past the frozen watermark.

Change: `skip.py` gained `_current_refused(store)`, which delegates to `gverify._record_current`;
`count_refusals()` and `count_refusals_by_store()` read it; `attempt._refusal_names()` delegates to
it and `_count_refusals()` sums the same sets. After: skip **0**, by_store **(0,0,0)**, attempt
**0 / "0 refusals"**, equal to the report. Both directions tested: a copy of the 305 record with
`docxml` set to the current build's hash IS counted; the real record is not.

## 3. `round.py` — the same number a third time, on the release gate (1 -> 0)

`round._stage_a_refusals()` counted raw `page_count_refused` records (and computed
`engine_fingerprint` into a variable it never used). It is an input to `--release-fixer`:
`_stage_a and _stage_a > 0` lets a slot be released with the pending list uncleared. Before: 1.
After: 0 (delegates to `skip._current_refused`). `round._snapshot_open()` unchanged at 26.

## What is still raw (measured by a read-only sub-agent sweep of all 219 tools/p2w-bench/*.py)

`pending.py:838 _page_count_refused()` and `:874 _lo_page_count_refused()` (this is what keeps
`page-count:305_vaccination_certificate` in the queue), `classpick.py:45-111 refusals()`,
`cronreport.py:148-168 google_state()` (engine-string compare, ignores the docxml route),
`charter.py:103-107`, `classify_google.py:127-138`, `docs-rank.py:88-90`, `health.py:194-195`.
None fixed this run. `pending.py`'s two are the next lever: the queue still carries a page-count row
for a refusal the report no longer counts.

## Second sub-agent read: the three undecided frozen rows

`defect-group:colour`, `defect-group:header-footer`, `defect-group:audit` — none has a landable
engine change that makes a document clean. colour: tick tab stop already in the tree, fill refuted
at every dose; header-footer: the one-token guard at DocxWriter.java:2814 is unmeasured in Google
on 26 documents (not refuted); audit: infrastructure topic, no Google check, its own findings say an
audit write-up is what decides it. Numbers from the agent, not re-measured here.
