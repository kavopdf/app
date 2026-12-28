# Verification of the PRE-RUNG-GOOGLE.json fallback (pending.py)

Repo: https://github.com/kavopdf/app, HEAD 2a5f6c1e8c4e0a81145010768bb597abad5b9a8b
("fixer (Stage D): the proxy split no longer depends on git history - commit the pre-rung Google
verdicts and fall back to them"). Full-history clone (not shallow, 18022 commits).
RUNG_CUT = 2026-11-27T02:13:46.

Nothing in the repo was modified and nothing was pushed. All runs were done in a throwaway copy
(`/scratch/work/app-run`) with `P2W_BEAT_QUIET=1` so beacon.py would not append to TIMELINE.jsonl;
`git status --porcelain` in both /scratch/work/app and /scratch/work/app-run is empty after the work.

## Verdict in one line

The cache reproduces the git-derived pre-rung verdict exactly: 213 of 213 documents, no mismatch,
and a run with no git history produces byte-identical output to a full-history run (count 129,
proxy_docs 68). The one caveat is that the "comparable verdict" guard compares only `total`, and
6 proxy rows carry pre-rung failed check ids that no current record reports at all.

## Commands run

    git clone https://github.com/kavopdf/app /scratch/work/app
    cd /scratch/work/app && git rev-parse --is-shallow-repository   # -> false
    cp -a /scratch/work/app /scratch/work/app-run                   # run copy

    # history map: one git log call, same command pending.py uses
    git -C . log --format='@@%H|%cI' --name-only -- benchmarks/gverify
    # per-document blob read
    git -C . show <sha>:benchmarks/gverify/<doc>.json

    # run 1, full history
    cd /scratch/work/app-run && P2W_BEAT_QUIET=1 python3 tools/p2w-bench/pending.py --json
    # run 2, git history unavailable (script that patches subprocess.run, then pending.main(["--json"]))
    cd /scratch/work/app-run && P2W_BEAT_QUIET=1 python3 /scratch/work/run_nogit2.py

Scripts kept at /scratch/work/run_nogit2.py (and the too-blunt first attempt /scratch/work/run_nogit.py).
Outputs: /scratch/work/run_full.json, /scratch/work/run_nogit2.json.

## 1. Does the cache reproduce git history? YES - 213 compared, 0 mismatches

- Documents with at least one pre-rung commit touching benchmarks/gverify/<doc>.json: **213**
  (2428 doc-commit pairs).
- Documents in benchmarks/PRE-RUNG-GOOGLE.json "verdicts": **213** - the same 213 names, no
  document in one set and not the other.
- Compared against the blob at the NEWEST pre-rung commit touching each document:
  **205 exact matches on failed / passed / total**; **8** differ, and in all 8 the newest pre-rung
  commit holds a `status: page_count_refused` record (no `failed`, no `total`, no `passed`) - for
  example `git show 3c211359d04b79cb5105678b6bd8d5ae539a0a20:benchmarks/gverify/041122-Account_Opening_Form.json`
  is 457 bytes of `{"status":"page_count_refused","pages":11,"want":9,...}`. pending.py's own loop
  skips those (`if isinstance(j.get("failed"), list) and (j.get("total") or 0) > 0`) and falls back
  to the next older pre-rung commit, so those 8 are not defects in the cache.
- Compared against the newest USABLE pre-rung verdict (the rule pending.py actually implements):
  **213 of 213 exact match on failed, passed, total, at and engine. 0 mismatches.**
  The 8 refused records skipped over: 041122-Account_Opening_Form, 05_round_company_seal_curved_text,
  350_question_paper, 401_trifold_brochure, 60_page_border, Account_Opening_Form_Fillable_filled,
  itr-computation-with-slab-table, newsletter-3col-header-footer.

So: count compared = 213, mismatches = 0 (8 documents compare against an older commit because the
newest pre-rung commit for them carries only a page-count refusal, exactly as the git-reading code
does).

## 2. Full history vs no git history: identical

| | run 1 (full history) | run 2 (git history unavailable) |
|---|---|---|
| count | 129 | 129 |
| proxy_docs | 68 | 68 |
| pending items | 129 | 129 |
| regression | 62 | 62 |
| open | 62 | 62 |
| ratchet | 3 | 3 |
| measure | 1 | 1 |
| defect-group | 1 | 1 |
| skipped | 56 | 56 |

- Set of (kind, who) rows: **identical**, zero rows only in one run.
- Row "what" text: **identical** for every row.
- proxy_docs list: identical, same order.
- `_RUNG_UNAVAILABLE` False in both (the cache lifted the "cannot classify" note), and
  `_PRE_RUNG` held 139 entries in both - the 139 of the 153 share5 regressions that have a pre-rung
  verdict in git (the other 14 have none, so they are regression rows on a full clone too, as the
  code comment says). 213 - 139 = 74 cached documents are never consulted because they are not on
  the regression list.
- Difference found: **none**.

Method note: the "no history" simulation must block only the history reads. The script returns
`true` for `git rev-parse --is-shallow-repository`, fails the `git fetch --unshallow`, and returns
empty output for any git command mentioning benchmarks/gverify, while letting other git calls
through. A first, blunter attempt that blocked ALL git calls (run_nogit.py) gave count 159 and
proxy_docs 1 - but that is an artefact of the harness, not of the change: gverify._record_current
(run through pending._verdict_current) itself calls git for the engine hash, so blocking every git
command made every current verdict read as not-current and the rows fell to the generic
"restore it to baseline" branch before the pre-rung comparison was ever reached. Blocking only the
history reads, which is what a shallow clone actually looks like, gives the exact match above.

## 3. Did the cache ever pick an older pre-rung commit than it should? NO - 0 cases

- For all 213 documents, the commit recorded in the cache is the newest USABLE (has a failed list
  and total > 0) pre-rung commit touching that document. 0 exceptions.
- 8 documents have the cache's commit one pre-rung commit behind the newest commit that touched
  them, and in every case the newer commit is a `page_count_refused` record with no verdict - the
  same 8 listed in section 1. That is the correct pick, not a stale one.

## 4. Could the cache make a real regression look like a proxy row? Not via `total` on this tree - but the guard is total-only

- Cached total vs current total, for all 213 cached documents: **213 equal, 0 with cached <
  current, 0 with cached > current** (totals present: 137x42, 74x47, 2x44; identical distribution
  before and after). So `_pre["total"] <= _total` never blocks a row here, and no document has a
  check set that shrank by count.
- Of the 68 proxy rows, 67 come from the pre-rung comparison (current failed is a subset of the
  cached failed list for 67 of 67 - no lost check) and 1, checkbox-mixed-07, comes from the
  separate "CLEAN in Google" branch (42/42, no failed checks), not from the cache at all.
- The residual risk, and it is real but unquantifiable from the records: the guard compares only
  the COUNT of offered checks, never the composition. `checks_stamp` is null in all 213 cached
  (pre-rung) records, so the offered set cannot be reconstructed. And the check-id universe did
  drift: 7 check ids appear in pre-rung failed lists and in no current record anywhere in the
  corpus (01_page_count, 28_clipped_at_edge, 35_rotation, 39_image_position, 40_link_targets,
  55_orientation_mix, 61_blank_not_filled), and 36_underline_rules appears in current records only.
  **6 proxy rows carry a pre-rung failed check id that no current record reports at all:**
    01_stamp_rotated_15deg_upright - 35_rotation
    05_round_company_seal_curved_text - 01_page_count, 55_orientation_mix
    11_stamp_with_signature_image - 35_rotation
    43_red_stamp_over_black_text - 35_rotation
    44_coloured_underlined_hyperlinks - 40_link_targets
    60_page_border - 01_page_count, 55_orientation_mix
  For these, "lost nothing" is asserted against a check set that is not the same set (a renamed or
  retired check cannot show as newly failed). Whether those are renames or genuine removals is not
  stated in the records and cannot be decided from them. This is a pre-existing property of the
  comparison, not something the cache introduces - the git path computes the same answer - but it
  is the only way a row could read as proxy while something was in fact lost.

## Other observations

- The cache is consulted only for a document git did not answer (`if _d in _PRE_RUNG: continue`),
  so on a full clone git still wins and the cache is inert. Verified: in run 1 the cache supplied
  nothing; in run 2 it supplied all 139.
- `_RUNG_UNAVAILABLE` is cleared whenever the cache filled at least one document, which is the
  intended behaviour here (139 of 139 filled).
- A repo copy was used for the runs, and no repo file was written: `git status --porcelain` is
  empty in /scratch/work/app and /scratch/work/app-run.
