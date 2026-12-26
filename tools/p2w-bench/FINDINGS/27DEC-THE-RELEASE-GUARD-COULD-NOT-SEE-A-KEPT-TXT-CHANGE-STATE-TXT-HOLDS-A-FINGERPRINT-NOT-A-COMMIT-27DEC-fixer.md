# 27 DEC — the release guard could not see a KEPT `.txt` change: `STATE-TXT.json` holds the `.txt` fingerprint, not a commit hash

**Stage D (pipeline), 27 Dec 00:56 IST slot.** `tools/p2w-bench/round.py`, release guard.

## What was measured

This slot landed `defect-group-big:encoding` attempt 7 (`TxtWriter.java`, txt-gate PASS,
`regress.py --check` PASS, `restamp_txt --apply` 244 scored, `.txt` 242 of 244, 1 check newly
clean). `round.py --release-fixer` then refused:

    refused: the engine changed this run (45f4cc867 -> 870690bea) and no attempt was kept.

The attempt IS recorded kept (`ATTEMPTS.json` `defect-group-big:encoding` history[-1] outcome
`kept`, 2026-12-27 01:28), and the state record proves the measurement:
`tools/p2w-bench/txt/STATE-TXT.json` `engine` = `6c484e951aeb6c7e`, which is exactly
`regress.engine_fingerprint("txt")` on the tree.

## Why

`round.py:2306-2313` compared `STATE-TXT.json["engine"]` to `_now` = `_engine_hash()` = the last
commit touching `app/.../engine/` (a 9-char commit sha). `restamp_txt.py --apply` writes the `.txt`
FINGERPRINT into that field (the same string `regress.py --check` compares the .txt table against),
so the equality can never hold. It also set `_have_state = True`, which skipped the ledger
fallback - so no kept `.txt` attempt could ever satisfy the guard.

RUN-HISTORY shows the cost: the last twelve released runs read
"released the slot itself (forced)" - every `.txt` landing released with `--force`, i.e. with the
guard bypassed rather than satisfied.

## The change

In the STATE-TXT branch only: when `_stt["engine"] != _now`, also compare it to
`regress.engine_fingerprint("txt")` on the tree (imported from `HERE`). The docx branch
(`benchmarks/STATE.json`, whose engine really is `<commit>+<diffsha>`) is untouched.

## Measured effect

Before: `refused: the engine changed this run ... and no attempt was kept.`
After: that refusal is gone and the release gate reaches its next (correct) refusal -
`7 frozen row(s) still owed by the snapshot ... The slot is not spent while work is left.`
A `.txt` landing is now provable without `--force`.
