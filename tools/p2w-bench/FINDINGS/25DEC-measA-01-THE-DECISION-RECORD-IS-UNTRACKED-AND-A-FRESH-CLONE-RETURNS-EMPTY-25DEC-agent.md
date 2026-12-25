# 25 Dec — measA-01 (sub-agent A): is the page-fit decision record committed, and does a fresh clone re-derive it?

Read-only, HEAD `216cbd458`. Answer: **no — untracked, absent from every clone.**

* `git ls-files tools/p2w-bench/ | grep -i page-fit` -> no `.jsonl`;
  `git show HEAD:tools/p2w-bench/PAGE-FIT-DECISIONS.jsonl` -> "path does not exist in 'HEAD'".
* `corpus-convert.py:672-688`: `_pf_decisions()` opens `HERE/PAGE-FIT-DECISIONS.jsonl`, the
  FileNotFoundError is swallowed at `:686-687`, it returns `{}`. So `_fit_costs` (`:706-756`) falls
  through to two LibreOffice renders exactly as before the 25 Dec commit (`16dd460c1`).
* Store evidence (`benchmarks/gverify/table-across-page-break-repeated-header.json`, 109 revisions,
  59 with a docxml): two alternating pairs, one-for-one with the score —
  `20c50434` 45/47 <-> `d677f6a8` 44/47, and `52181ee5` 44/47 <-> `dab66ccb` 45/47; 56 records across
  11 engine stamps, 46 of 55 adjacent transitions differing. The newest record predates the fix
  (25 Dec 04:05 vs commit 05:59), so the store cannot yet show whether the fix holds.
* The key is engine-dependent: `_pf_key` = sha256 of `word/document.xml` of the unfitted docx
  (`:657-666`), and the store's docxml for this document takes 7 values across engine stamps — a
  recorded key expires when the engine moves (a cache, not a rule).
* Also noted: `_pf_record` skips a key already in memory ("first wins", `:693`) while `_pf_decisions`
  overwrites on each line (`:683`) — duplicate lines resolve last-wins; and a failed render records
  nothing (`:744`).

Acted on this run as `defect-group-big:measurement` attempt 8 (the record was committed).
