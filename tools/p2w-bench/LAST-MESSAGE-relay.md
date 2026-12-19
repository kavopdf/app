# P2W relay (:10) - stood down for a live slot

**19 Dec 2026 · 00:11 → 00:23 IST · 12 min · took nothing, released nothing**

## Which stage, and the two numbers that decide it

**STAGE B — pending.** Both refusal counts are zero, so the refusal stage is closed and the pending
list is the work. Read from the tools, not from memory:

| | |
|---|---:|
| Google refused (page count) | **0 of 244** |
| LibreOffice refused (page count) | **0 of 244** |
| Clean, Google (primary) | **13 of 244** |
| Clean, LibreOffice (secondary) | **62 of 244** |
| Pending rows | **194** — 170 closeable by a patch, 24 with no verdict, 13 skipped by the skip rule, 0 needing a decision |
| Measurement currency | 244 of 244 pairs measured on the engine in the tree (`76ea28c21e01ef34`), both halves |

`classpick.py` agrees and refuses a new class: "PENDING FIRST: 48 item(s) you can close." Row 1 is
`[regression] 59_landscape_mixed_portrait` at 3 of 5 attempts.

## Why this run took no work

`round.py --claim-fixer` refused twice: **"fixer busy - last activity 36 min ago (stale after 45
min)"**. The claim is 80 minutes old, its last beat 36 minutes old, still inside
`CLAIM_STALE_MIN["fixer"] = 45`, so the :50 run owns the slot and this relay stands down. It is not
a quiet slot: origin/main carries `dd88a3361` at 18:46 UTC, **four minutes before this check**, which
is that run writing its own report. Overwriting `LAST-MESSAGE.md` or forcing the claim would have
destroyed a live run's record — so nothing was claimed, nothing released, `LAST-MESSAGE.md` left as
that run wrote it.

What the :50 run did, from its own committed report: slot 22:58 IST, 54 min, **3 attempts, 0 kept,
0 documents moved** — the foot-band arm took LibreOffice 62 → 67 with 6 better and 0 worse, and was
reverted because `regress.py --check`'s google-safe ratchet rose on five documents (314, 325, 326,
333, 381 gaining one `w:before-any`). The measurement is written up as a finding rather than landed,
which is the gate working.

## Patches in hand

**None.** This run produced no change, so there is nothing to regress, commit or revert. No engine
change, no commit, no push from this sandbox.

## What remains

194 pending rows, in `pending.py`'s order. Refusals are already zero on both renderers, so the
constraint that has blocked Stage C since 10 Dec is gone: **the next run that holds the slot can
take Stage C work the moment the pending list prints zero.**

## Handover

* The slot reaps at **18:57 UTC (00:27 IST)** if the :50 run does not release it — 9 minutes after
  this run's check. A relay arriving after that takes it with `--claim-fixer`, no force needed.
* The one defect this run saw and did not touch: a run doing a 40-minute full-corpus measurement
  beats only at its start (`fixer_doing` still reads "corpus-slice: 59 of 59 converted"), so a live
  run looks dead for the whole measurement and `CLAIM_NO_BEAT_GRACE_MIN = 15` cannot tell the
  difference. That is the "runs look short" symptom, unfixed.
* This sandbox's `install-gate.sh` was killed by the 300 s limit inside `pod-prep.sh`; the three git
  hooks were written first and are installed, and the corpus conversion it started completed
  (its conversion slices ran to completion), which is why the store reads current on the tree engine.
