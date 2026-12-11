because the dispatcher calls `release("baseline")` with no `force`; released through
`round.release("baseline", force=True)` instead, which is what the flag is documented to do.

Two findings for whoever owns the tools. (1) The dispatcher bug is real and reproducible: the
refusal text offers `--force` as the way out and the CLI cannot deliver it. (2) The guard reads
`health.py` for a state that `health.py` refuses to print while any .txt check fails, so on a corpus
with 11 standing failures no honest refresh can ever satisfy it - it will refuse every baseline run
until the .txt checks are fixed or the guard stops requiring zero failures.

## 08 Dec 20:2x baseline - .txt refresh, released with `--force` because `superseded` is unreachable

Phase `fix`, `health.py` read the .txt row `moving`, so BASELINE-BRIEF.md section 0 applied. The claim
first failed to reach origin (`please commit or stash them` on a dirty TIMELINE.jsonl left by
install-gate.sh); `git checkout -- tools/p2w-bench/` then `git pull --rebase` conflicted on ROUND.json
over fixer heartbeat timestamps only - resolved by taking the later side, claim pushed.

`p2w.py --validate` printed GATE PASS 14/14. `p2w.py --budget 250` built the corpus from empty and
scored it: corpus 244/244, docx 244/244, measured 243/243 (1 exempt). `restamp_txt.py --run` rescored
all 244 in 13 s; `--report` said 0 newly clean, 0 newly failing, 244 unchanged, so `--apply` wrote a
BYTE-IDENTICAL RANKING-TXT.csv (244 rows, 233 clean / 11 failing) and a new STATE-TXT.json stamp
(engine 1b11915e86d04a22). Committed only the .txt evidence - STATE-TXT.json and RESTAMP-TXT.jsonl -
and pushed.

Release refused (`the .txt table is moving, not superseded`) and `--release-baseline --force` DID work
this time - the dispatcher bug the two entries above record is fixed. The refusal is still by
construction: `health.py` computes `superseded` as `current AND not failing`, and 11 .txt checks
genuinely fail, so no honest refresh can satisfy it. Two further causes keep `current` false:
RANKING-TXT.csv has no diff, so its commit date cannot move past the engine's 13:18 UTC commit.
No docx-side table, no CENSUS, no app/ touched.

## 08 Dec 22:2x baseline - fifth `.txt` refresh of the day, same unreachable `superseded`

Phase `fix`, `health.py` read the .txt row `moving`, so BASELINE-BRIEF.md section 0 applied again.
Claim needed `git checkout -- tools/p2w-bench/` + `git pull --rebase` first (install-gate.sh leaves
TIMELINE.jsonl dirty). `p2w.py --validate` printed GATE PASS 14/14; `p2w.py --budget 250` built the
corpus from empty and scored it in two passes - corpus 244/244, docx 244/244, measured 243/243
(1 exempt). `restamp_txt.py --run` rescored all 244 in 13 s and `--report` said 0 newly clean,
0 newly failing, 244 unchanged, so `--apply` wrote a byte-identical RANKING-TXT.csv (244 rows,
233 clean / 11 failing) and moved STATE-TXT.json's engine stamp 1b11915e86d04a22 -> df1896e27eeebd00.
Committed only the .txt evidence (STATE-TXT.json, RESTAMP-TXT.jsonl) as c063496d7; the push was
rejected once and landed after `git pull --rebase`.

Release refused again (`the .txt table is moving, not superseded`) and `--release-baseline --force`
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
