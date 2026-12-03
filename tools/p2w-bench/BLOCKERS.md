# BLOCKER - 03 Dec, watchdog pass 12:02

## This watchdog has no cron tool

My declared tool list carries no `cron` operation, and one `tool_search` for it returned only unrelated
Hugging Face, Drive and Sheets tools. So STEP 4 A (a zombie run) and STEP 4 B (a stale `next_fire_at`)
cannot be executed from this run: a paused or zombie cron cannot be moved by automation here.

The exact calls I would have made, with the ids from HEALTH-BRIEF's table, never from memory:

    cron(action="list")
    cron(action="runs", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6")      # fixer :50
    cron(action="runs", cron_id="01M7Y6DSBB2KBYAREFVMHYAB4D")      # fixer relay :10
    cron(action="pause", cron_id="<id>"); cron(action="resume", cron_id="<id>")     # stale next_fire_at
    cron(action="delete", cron_id="<id>"); cron(action="create", name=..., schedule=..., prompt=...)  # zombie

On this pass's evidence none of them was needed: `health.py --stalled` exits 0, every stage reads
done or moving, and the fixer slot was claimed by a live run while this pass ran. The gap is the missing
tool, not a decision anyone has to make - and it is the one fault this watchdog exists for that it
cannot fix itself.

## Both formats moved backwards today

`progress.py` today against 2026-12-02: docx open 116 -> 136, txt failing 3 -> 16, google 206 -> 236
(clean 52 -> 54). `health.py` records the fix stage at 4 attempt(s) in 3 h, so this is not a stalled
pipeline - it is a pipeline whose last attempts cost ground in both formats while the Google
measurement advanced.

Also found: today's committed PROGRESS row said `txt failing 3` while RANKING-TXT.csv reads 16 failing
of 236 applicable. Corrected with `progress.py --amend`, which rewrites only today's row and keeps the
old values in its note; no past row was touched.

Decision (STEP 5, on the evidence): not a stall, so nothing is parked and no class is exhausted. The
next pass reads the next row: if docx open and txt failing are unchanged or worse again while the fixer's
attempt count keeps rising, the construct being tried is the wrong one and the entry will name the
approach to replace it, not the coordination.

What would overturn this: the next row with docx open and txt failing lower than today's, or a fixer
attempt that lands a document in Google and keeps it.

# BLOCKER - 03 Dec, fixer slot 08:49

**The corpus stamp cannot be written, so no engine change can be recorded, so no engine change can land.**

`corpus-convert.py --force -j 8` on the patched engine converts **236 of 244** in 189 s and then writes
**no stamp**, because `_docx_ok` reads "no .docx on disk" as a corpse left by a killed worker. The other
eight are image-only sheets with **zero extractable characters** (`hand-note-ruled-01`, `hand-note-stamp-04`,
`scan-form-clean-05`, `scan-form-shadow-06`, `scan-receipt-07`, +3). The engine correctly writes nothing for
them, and `p2w.py --status` already counts them as present - it prints `docx 244/244`, `measured 0/235`.
So the engine and the scorer agree and the converter is the odd one out.

Consequence, measured this run: `gverify.py --collect` refuses every document with
`out/ was built by engine e2e92d44fae74de4, the tree is b4732e49b5588163`, so a Google verdict cannot enter
the store, and `attempt.py` cannot credit a kept attempt even when the construct is fixed.

The one-line repair is to make `_docx_ok` mirror `p2w.py --status`'s own rule. It was not made in this slot
because the slot was spent proving the construct (see
`FINDINGS/PAGE-TOP-PATCH-TAKES-TWO-DOCS-TO-42-OF-42-IN-GOOGLE-03DEC-fixer.md`), and it is the first item of
the next run.

## 03 Dec - the second agent, and why it was not deployed

| date | what I was doing | the obstacle | status |
|:--|:--|:--|:--|
| 2026-12-03 | the page-top patch measured on all 243 documents | `pending.py` printed NOTHING PENDING - no findings to answer, an empty list - and delegation runs SYNCHRONOUSLY in this unattended slot: the one agent deployed (the page-count refusals) ran 21 minutes inside the turn. A second agent would have taken the 20 minutes the 243-document convert-and-score needed, and that measurement is what decides whether a patch lands. Recorded so the next run does not read the missing second agent as an oversight | open |

## 03 Dec 15:06 watchdog - the fixer slot was held by a dead run, released

`round.py --phase` says `fix` and `health.py` read the fix stage `stopped`. The evidence behind that row,
read from the state files rather than from any report:

* `ROUND.json` `fixer_started` 14:01 IST (08:31 UTC). `RUN-LOG.md` shows the 13:51 slot FORCED released, so
  this claim was taken *after* that release, by the **gverify** run - `fixer_doing` read
  `gverify: stage classify - filling 1-doc LibreOffice backlog, then capability table`, and the commit
  after the claim (`50e59e0a`) is the classifier's class table, not an engine change.
* `fixer_last_beat` 14:34:55 IST (09:04:55 UTC). The last seven beats are all `lastmessage.py: running a
  tool for its numbers` - the run finished its report and stopped speaking.
* `RUN.json` `ended_ts` null, `ended` null. So the run never released: 32 minutes of silence with the slot
  still held, which is the exact state that makes every later run stand down.

Decision (STEP 4 D, needs no `cron`): `round.py --release-fixer --force` at 15:06 IST, which printed
`fixer: releasing after 64 minute(s) with 1 attempt(s), nothing pending` and `fixer released (forced)`.
The engine tree was clean (`git diff` on `engine/` empty), so the release guard had nothing to revert and
the kept work in the tree was not touched. `status.py` now reads `IDLE - no fixer claim - the slot is free`.

What this buys: the :10 relay can claim the slot at 15:10 instead of standing down until the 45-minute
stale window (15:19) and the :50 fixer (15:50).

**No cron tool exists in this watchdog's tool list.** STEP 3 and STEP 4 A and B cannot run, so a paused or
zombie cron cannot be moved by automation from here. The exact calls, with the ids from HEALTH-BRIEF's
table and never from memory:

    cron(action="list")
    cron(action="runs", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6")      # fixer :50
    cron(action="runs", cron_id="01M7Y6DSBB2KBYAREFVMHYAB4D")      # fixer relay :10
    cron(action="pause", cron_id="<id>"); cron(action="resume", cron_id="<id>")     # stale next_fire_at
    cron(action="delete", cron_id="<id>"); cron(action="create", name=..., schedule=..., prompt=...)  # zombie

This pass needed none of them: the fault was a held slot, which `round.py --release-fixer --force` clears
without a cron. The gap is the missing tool, not a decision anyone has to make.

## 03 Dec 15:10 watchdog - health.py reported a phantom fix stall after every release

**This was the instrument lying, and it was the one line a reader acts on.** `round.py` `release()` clears
`fixer_started` but deliberately leaves `fixer_last_beat` (the autopsy in the same function reads it to stamp
the dead run's `ended_ts`). `status.py` handles that correctly - it gates the verdict on `fixer_started`, so a
released slot reads `IDLE` - but it still *returns* `claim_age_min` from the surviving beacon, and `health.py`
read `claim_age_min` without reading the verdict beside it.

Measured: two minutes after this watchdog force-released the dead claim, `status.py --json` printed
`verdict IDLE, claim_age_min 32`, and `health.py` printed `fix stopped - a run is still marked running but has
not beaconed for 32 min`. Both read the same file. `RUN-LOG.md` shows eight FORCED releases on 3 Dec alone
(04:18, 04:30, 05:38, 06:43, 08:10, 11:10, 11:38, 13:51), so this phantom stall was printed after most of them.

Fixed in `health.py`: the hang test now runs only when `status.py`'s verdict is not `IDLE`. `IDLE` means
`fixer_started` is 0, so no run holds the slot and no later run can be blocked by it - the only thing the
check exists to catch. `SILENT` and `LIKELY DEAD` both mean a claim is held and still read as hung. Verified
both branches: with `fixer_started` restored to the dead claim's value, `health.py` printed `stopped` and
`status.py` printed `SILENT, claim_age 35.1`; with the release in place it printed `moving`.

What would overturn this: a run that holds the slot, is alive, and beacons less often than 20 minutes while
its verdict is still `WORKING` - then the 20-minute beacon test is the thing that is wrong, not this gate.
Also, if `status.py` ever returns a verdict other than `IDLE` for a free slot, this gate stops suppressing
and the phantom stall returns.

## 03 Dec - today's row moved backwards in both formats, beside the fixer's attempt count

`progress.py` today against 2026-12-02: docx open 116 -> 136, txt failing 3 -> 16, google 206 -> 236,
google clean 52 -> 54. The fix stage records **4 attempt(s) in 3 h** (`health.py`), and the 13:12 fixer's own
report says no change was kept that run.

How much of this is the denominator is not decidable from the row, and I am not going to assert it. Google's
scored set grew 206 -> 236 today, so 30 documents entered the comparison and some of the .docx movement can be
documents that were never scored before now failing rather than documents that regressed. The txt figure is
harder to explain that way: `PROGRESS.md` records today's row as amended from `txt 3` to `txt 16` while its own
google column already read `236/54`, so the .txt worsening happened inside today at a Google count that had
already reached 236.

Decision: not a stall, so nothing is parked and no class is exhausted. The row did move, so STEP 5's 24-hour
test is not met. The next row decides which of the two readings is right: docx open and txt failing both
lower than today means the measurement filled in and the engine is fine; both unchanged or worse means the
construct being tried is the wrong one, and the next entry names the approach to replace it rather than the
coordination.

What would overturn this: a fixer attempt that lands a document in Google and keeps it, or a row with docx
open below 136 and txt failing below 16.
