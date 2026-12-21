# THE DOCX LEG NOW REFUSES A CHANGE IT CANNOT SEE — MEASURED BOTH LEGS, 21 DEC

**21 Dec 2026 · relay run · the first item in
`FINDINGS/21DEC-THE-ROWGAP-ARM-WORSENS-25-DOCUMENTS-AND-THE-GATE-PASSED-IT-21DEC-relay.md`'s
"what a run reading this should do next" list, item 3.**

**Stage B.** Google refused 0 of 242, LibreOffice refused 0 of 244, pending 188. Nothing in the
order above allowed a new class, so the work was the pipeline defect that makes every engine
attempt unlandable.

---

## What was wrong, in one sentence

`regress.py --check` compares `RANKING.csv` against HEAD's `RANKING.csv`, and a BUILD does not
rewrite `RANKING.csv` — so for a document whose bytes this commit moved and nobody re-measured,
every clause compared the store with itself, and "did the store get worse" has the answer no.

Measured this run, not quoted: with the rowgap post-pass switched on (`rowgap.py enabled()`
0 → 1) and the corpus rebuilt, 61 of 244 documents' `word/document.xml` moved. On that tree:

| gate | verdict |
|---|---|
| `HEAD`'s `regress.py --check` (`git show HEAD:…`) | **PASS** — "nothing got worse in both formats, and the table matches this engine" |
| this run's `regress.py --check` | **REFUSED**, exit 1, naming **61** documents |

Same pod, same build, same corpus, same second. The only difference is the clause.


## Both legs, re-measured against the store as it stands

The first before/after was taken while HEAD was `21688bec0`. The `:20 gverify` cron then re-measured
Google and landed `ff22407d1`, so the pair was re-measured on the store that exists now, with the
corpus built with rowgap on and nothing else changed:

| gate | on the rowgap tree |
|---|---|
| `ff22407d1`'s `regress.py` (the pre-fix code, `git show ff22407d1:…`) | **PASS** — "docx: no document got worse, and no new one joined the debt" |
| this run's `regress.py` | **REFUSED**, naming **61** |

And the third leg, which is the one that keeps this from being a wedge: with rowgap reverted and the
corpus rebuilt, `moved_vs_head()` returns **0 of 244**, `moved_unmeasured()` returns **0**, and
`--check` prints **PASS** in 2.7 s.

## The clause

A verdict is a fact about BYTES, and the store names the bytes: all 244 rows in
`benchmarks/gverify/` carry the `word/document.xml` hash they were taken on. A built `.docx` whose
`word/document.xml` no verdict of its own names is a document the gate has **no number for**, and a
gate with no number may not print "no document got worse" about it.

    docx: 61 document(s) have NO measurement of the bytes this change produces:
      03_stamp_vertical_90deg  its verdict is on document.xml a7cc3773, this build emits f214f783
      ...
    The LibreOffice table clauses above compare RANKING.csv with HEAD's RANKING.csv, and a build
    does not rewrite RANKING.csv, so for these documents they compared the store with itself.
    ... Do not read this as a regression: it is the gate saying it has no number.

Three things make it a refusal and not a wedge:

1. **It fires only when the working tree differs from HEAD in something the conversion READS** —
   `app/src/main/java`, `benchmarks/p2w.py`, and the five post-pass modules the converter loads
   (`BUILD_INPUTS` in `regress.py`). A pod that has cloned HEAD and built it has changed no build
   input, so a rebuild whose bytes differ from the committed manifest does not stop a commit.
   `tools/p2w-bench/` is NOT a directory in that list on purpose: it also holds the state files
   every run rewrites, and a clause that fired on a heartbeat would refuse the whole pipeline.
2. **It costs 2.7 s.** `--check` was 2.7 s before and is 2.7 s after. It hashes `word/document.xml`
   from the corpus already on disk; it re-measures nothing.
3. **It says what to do**: measure them, or revert the change.

## Two populations this run rejected, and why

Both were measured, both were wrong, and the second one is the reason the clause is a scan.

| population | what it did | why it is wrong |
|---|---|---|
| `benchmarks/DOCX-CHANGED.json`'s todo list | refused on a population of **1** while the change had moved **61** | `corpus-changed.py --record` REFUSED to write the list ("score them first"), so the file still named the previous build's 1 document. A gate whose population comes from a file a run can forget to write is a number that does not describe the thing it is printed against. |
| whole-file sha256 vs HEAD's `DOCX-HASHES.json` | **244 of 244** moved on a plain rebuild | the zip carries a per-entry timestamp — the same reason `grestamp.py` compares entry CONTENT. A hash that moves when nothing did cannot separate a change from a rebuild. |

`word/document.xml` is stable across builds of the same sources and moves exactly when the document
moves. It is the test.

## What this does NOT do

* It does not make a document better, and it does not close a pending row. It makes the gate
  **able to refuse** the next change that would have landed 25 regressions with a PASS.
* It does not fix the Google leg's version of the same blindness. That leg already has its guard
  ("A GOOGLE LEG THAT CANNOT SEE THE CHANGE MUST SAY SO, NOT PASS") and its own refusal; this is
  the docx leg's missing half.
* It does not touch `18_displacement`. That class still fails 215 of 244 and 47 fail only it, and
  the rowgap route to it is closed by the 19:57 attempt (25 worse of 61 moved). The next route must
  not move a table's start gap.

## One number this run had to resolve before it could work

`gverify.py --report` printed "2 record(s) in the store are on an older engine and are queued for
re-measure". Both were named and both were fixed by the build, not by a restamp:

| document | was | is | how |
|---|---|---|---|
| `table-across-page-break-repeated-header` | verdict on `document.xml 20c50434` | build emits `d677f6a8` | the row carries no `docxml` match in either direction; it stays the ONE row the docx clause names on a clean tree (reported, not refused, because no build input moved). It needs a real Google render. |
| `Prakashan_Print_Fidelity_Handbook` | build emitted `5b98f13e` on the first build, `61e91480` with rowgap on | `223862c2` on the second plain build — which is what its verdict names | the first build of this pod was non-deterministic on this document. It is the reason a whole-file hash was rejected as the population: on this pod that document alone moved 1 → 1 → 1 across three builds. |

## Numbers, and where each came from

| number | tool |
|---|---|
| Google 21 of 244 clean, LO 70 of 244 | `gverify.py --matrix` |
| refusals 0 of 242 Google, 0 of 244 LO | `gverify.py --report` |
| 242 of 242 Google rows current, 244 of 244 LO | `gverify.py --report` |
| 244 PDFs, 244 .docx, engine `bd92cc904b0c3beb` | `corpus-fetch.sh`, `corpus-convert.py --status` |
| 61 documents moved with rowgap on | `corpus-convert.py --force` then the clause's own scan |
| PASS / REFUSED on the same tree | `regress.py --check`, HEAD's copy and this one |
