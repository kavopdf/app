worked. The cause is unchanged from the four entries above and is structural, not this run's:
`health.py` defines `superseded` as `current AND not failing`, and 11 .txt checks genuinely fail, so
`current` alone could never print it; and RANKING-TXT.csv has no diff to commit, so its commit date
cannot move past the engine's 15:44 UTC commit. Two independent confirmations that the published
numbers still hold on this engine: scope.py proved the 15:44 engine change is docx-only and cannot
move a .txt score, and a full rescore of all 244 moved none of them. No docx-side table, no CENSUS,
no app/ touched.

## 09 Dec 18:16 IST - baseline, sixth `.txt` refresh: scores reproduced, release forced again

Phase `fix`, so BASELINE-BRIEF.md section 0 applied. Slot claimed 18:04, released 18:16 with
`--force`; the unforced release refused with `the .txt table is moving, not superseded`.

What ran: `p2w.py --validate` printed GATE PASS (14/14 calibration rows); `p2w.py --budget 250`
built the corpus from an empty pod - corpus 244/244, docx 244/244, measured 243/243 (1 exempt) in
three passes - so the engine built from `/scratch/work/p2w/repo` (engine dir fe6d8f0bc, the same
commit as the tree) is the engine that was measured. `restamp_txt.py --run` rescored all 244 in
13 s, `--report` said `244 scored | 0 newly clean, 0 newly failing, 244 unchanged`, so `--apply`
wrote a byte-identical RANKING-TXT.csv (244 rows, 233 clean / 11 failing, 0 not measured) and moved
STATE-TXT.json to engine d4a98ed8996f9fa1, instrument 48cac55d97742147 - both recomputed against the
live tree and matching. Committed only the .txt evidence as be143aa31; the push was rejected once
(a watchdog commit) and landed after `git -c rebase.autoStash=true pull --rebase`.

The refusal is the same structural one recorded on 08 Dec, not this run's failure. `health.py`
defines `superseded` as `current AND not failing`, and 11 .txt checks genuinely fail, so no honest
refresh can reach it; independently, `current` is false because RANKING-TXT.csv has no diff and so
its commit date (00:54 UTC) cannot move past the engine directory's (03:48 UTC). Two confirmations
that the published numbers still hold on this engine: the rescore moved none of the 244, and the
stamp now names the tree's engine and verifier. No docx-side table, no CENSUS, no app/ touched.

### 09 Dec 22:20 IST - baseline released with `--force` in `fix`, after a real refresh

Phase was `fix`. `health.py` read the `txt` row `moving`, so BASELINE-BRIEF.md section 0 applied:
`p2w.py --validate` printed GATE PASS, three `p2w.py --budget 250` passes took the measurement to
243 of 243, and `restamp_txt.py --run/--report/--apply` re-scored all 244 documents against the
engine in the tree. The rescore moved **0** documents: 233 of 244 clean, 11 failing, unchanged.
`STATE-TXT.json` and `RESTAMP-TXT.jsonl` were committed alone (`6e5f349c1`) and pushed; the pre-commit
gate passed in both formats.

`--release-baseline` then refused, because `_txt_state()["current"]` is true but `superseded` also
requires `not failing`, and 11 checks genuinely fail - that is the fixer's work, not a stale table.
Released with `--force` for that reason. No docx-side table, no CENSUS, no `app/` touched.

## 10 Dec 02:35 UTC - baseline txt refresh during `fix`, released with --force

Phase `fix`; `health.py` read the txt row `moving`, so section 0 applied. Corpus was already on disk
(244/244 PDFs, docx and txt), `p2w.py --validate` printed GATE PASS, and `p2w.py --budget 250`
finished the docx measurement at 243 of 243 over three passes. `restamp_txt.py --run` re-scored all
244, `--report` said 0 newly clean and 0 newly failing (244 unchanged), `--apply` wrote the table on
engine `d4a98ed8996f9fa1`: 233 of 244 clean, 11 failing, 0 not measured.

`_txt_state()["current"]` is now True - the table is newer than the engine, `verify_txt.py` and
`restamp_txt.py`. `--release-baseline` still refuses, because `superseded` also requires zero
failing documents and 11 checks genuinely fail; that is the fixer's queue, not a stale table. Same
guard, same reason as the previous entry. Released with `--force`. Committed the .txt files only
(`RANKING-TXT.csv`, `RESTAMP-TXT.jsonl`, `STATE-TXT.json`); no docx table, no CENSUS, no `app/`.

## 10 Dec 12:1x IST - baseline, seventh `.txt` refresh in `fix`: scores reproduced, release forced

Phase `fix`, so BASELINE-BRIEF.md section 0 applied. The tree arrived with an uncommitted
`TIMELINE.jsonl` (state left by a dead run), which made `--claim-baseline` refuse with "the claim
never reached origin"; cleared it with `git checkout -- tools/p2w-bench/` and `git pull --rebase` as
the brief prescribes, then the claim landed at 12:06 IST.

`p2w.py --validate` printed GATE PASS (14/14). This pod was empty, so `p2w.py` rebuilt the corpus:
244/244 PDFs converted, and four `--budget 250` passes took the measurement to 243 of 243 (1 exempt).
The fresh measurement wrote no diff to `benchmarks/RANKING.csv` - the committed table reproduced row
for row on this engine. `restamp_txt.py --run` rescored all 244 in 13 s, `--report` said `0 newly
clean, 0 newly failing, 244 unchanged`, `--apply` wrote RANKING-TXT.csv (244 rows, 233 clean / 11
failing, 0 not measured) and STATE-TXT.json on engine `d4a98ed8996f9fa1`, instrument
`48cac55d97742147`. Committed only the .txt evidence (`60124fa8e`) and the report (`0c286f886`).

`--release-baseline` refused for the same structural reason as the six entries above, and for one
extra: `_txt_state()["current"]` is False because RANKING-TXT.csv has no diff, so its commit date
(02:28 UTC) cannot pass the engine directory's (03:48 UTC); and `superseded` also requires zero
failing documents while 11 checks genuinely fail - that is the fixer's queue, not a stale table.
Released with `--force`. No docx-side table, no CENSUS, no `app/` touched.

## 11 Dec 09:1x IST - baseline, eighth `.txt` refresh in `fix`: scores reproduced, release forced

Phase `fix`, `health.py` read the .txt row `moving` (`current: false`, engine moved 0.4 h before the
run), so BASELINE-BRIEF.md section 0 applied. The tree arrived with an uncommitted `TIMELINE.jsonl`,
and `--claim-baseline` refused twice with "the claim never reached origin": the first attempt left a
`claim: baseline takes the slot` commit that never pushed, and the retry then died mid-rebase with
`ROUND.json` holding conflict markers - so the next `round.py` call could not parse its own state
file (`JSONDecodeError` at line 20). Cleared with `git rebase --abort` and `git reset --hard
origin/main` after confirming `origin/main:ROUND.json` said `baseline_started: 0` (no rival run held
the slot), then the claim landed at 09:08.

`p2w.py --validate` printed GATE PASS (14/14). The pod had already built the corpus, and three
`--budget 250` passes took the measurement to 243 of 243 (1 exempt) and published `RANKING.csv`.
`restamp_txt.py --run` re-scored all 244 in 12 s, `--report` said `0 newly clean, 0 newly failing,
244 unchanged`, and `--apply` wrote `RANKING-TXT.csv` (244 rows, 233 clean, 11 failing, 0 not
measured) plus `STATE-TXT.json` on engine `d4a98ed8996f9fa1`, instrument `48cac55d97742147`.
Committed the .txt evidence only (`195439bd8`); no docx table, no CENSUS, no `app/`.

One instrument defect seen twice this run and worth naming: `p2w.py` resolves its own bench
directory as `dirname(HERE)/tools/p2w-bench`, so the documented `cp benchmarks/p2w.py /scratch/work/`
workflow makes `import regress` raise `ModuleNotFoundError` and the corpus stamp is never written by
`p2w.py` (`corpus-convert.py` wrote it instead, so the table published). Not patched here - an
instrument change that decides whether a stamp is written needs its own verification, and this was
not a measure phase.

`--release-baseline` refused with "the .txt table is moving and not current" although the refresh was
done and committed: `_txt_state()["current"]` is False because `RANKING-TXT.csv` has no diff to
commit, so its commit date cannot pass the engine directory's, and `superseded` also requires zero
failing documents while 11 checks genuinely fail. That is the fixer's queue, not a stale table.
Released with `--force`, as the refusal text itself instructs.

## 12 Dec 01:55 IST - fixer released the slot with --force after four refuted arms

`round.py --release-fixer` refuses while the pending queue has rows (243 of them), so it could not
release on its own. The reason it is forced rather than worked further is not a broken build and not
a blocked Drive - both were exercised end to end this run (engine built, 244 documents converted,
243 scored, three Google renders through Drive). It is that every arm reachable inside the paragraph
was built and measured and refuted: the auto box costs LibreOffice pages, the pitch-in-line construct
costs 53 documents on the debt ratchet while clearing one Google refusal, and narrowing it by the
baseline shift removes the fix. The next arm is the row (`w:trHeight hRule="exact"`), which is a new
construct and a new measurement round, not a variant of these. The tree is at a known-good state:
`regress.py --check` passes, the engine is reverted, and the corpus on disk is the HEAD engine's.

## 12 Dec 2026, 00:45 IST - fixer slot 00:00 forced release, 0 document attempts

**Why forced.** The release gate refused with "0 attempt(s); the release gate wants 3", and that
refusal is correct: this run recorded no document attempt. It is forced rather than earned, and the
number in the report says so.

**Why there was no attempt.** STAGE A (both refusal counts above zero: Google 23, LibreOffice 7)
permits only `[page-count]` rows. Four arms on that class were measured and refuted earlier the same
day. The fifth candidate - `w:trHeight hRule="exact"` on the general table path, proposed in
`FINDINGS/12DEC-THE-CELL-LINE-BOX-...` - was checked in the bytes before any code was written:
`payslip-label-left-amount-right.docx` carries 18 `atLeast` declarations, and `atLeast` is deliberate
(`DocxWriter.java:1417`, `:83`). Under `exact` a row whose declared height is the model's own sum
clips what the renderer puts in it, so the arm trades a page count for lost text. It was not written
and it was not recorded as an attempt, because a change nobody made is not an attempt.

**What the slot did produce, committed and pushed.** `round.py` (three measured defects: the run
clock dated by the write rather than the claim, the archive reading the record it had just written
and so labelling every live run killed, and an agent ledger the release gate read that nothing
maintained) and `pagecount.py` (the page-delta table STAGE A lacked). `regress.py --check` PASS on
the full corpus; no engine file touched.

**Evidence.** `FINDINGS/runcA-01-*`, `FINDINGS/pageA-01-*`, `/tmp/why-nothing-moved.md`.
