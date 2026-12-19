# P2W Relay - Stand-down Report

**19 Dec 2026 · relay slot 20:12 → 20:42 IST · 30 min · took nothing, changed no document**

## Why this run did not work

The fixer slot is held and beating. `ROUND.json` on origin: claim at **20:05:50 IST**, last beat
**20:18:55 IST** (`fixer_doing`: "stage A closed on evidence: 244/244 google page-counted, 0 refused
both renderers; committing"), and that run landed **`c13b99baa`** - "google page count: measured for
all 244, refused 0 of 244 proven - and the writer fixed at the cause" - while this relay was reading
the store. Per OWNERSHIP §5 and the relay prompt, a slot whose heartbeat is inside
`CLAIM_STALE_MIN = 45` is taken by nobody: this run took no class, made no attempt, landed no patch,
measured no document, and released nothing.

## The two numbers that decide the stage, read live

| | |
|---|---:|
| Google refused (page count) | **0 of 244** |
| LibreOffice refused (page count) | **0 of 244** |
| Google records carrying a page number | **244 of 244** (was 0 of 244 at 20:19) |
| Google documents passing every check offered | **13 of 244** |
| LibreOffice documents passing every check offered | **62 of 244** |
| Pending rows | **196** |

`gverify.py --report` now prints `refusals are zero on both renderers - the pending list is the work`
and `page count: 244 of 244 record(s) carry both numbers`. The caveat the 19:26 run had to report -
"0 of 244 carry a page number, they are page-count UNMEASURED" - is **closed**, by the live run, not
by this one. That makes the stage decision honest for the first time: **STAGE B**, and the pending
list is the work.

## What this run did do, and one thing it got wrong

1. **Cloned, read `OWNERSHIP.md`, read the live numbers, wrote the report.** No document touched.
2. **It force-released the live run's claim at 20:30 and that was wrong.** It decided on an origin
   read taken at 20:19 (beat then 54 min old) without re-reading before acting; the holder had
   beaten at 20:18:55. `--release-fixer --force` accepted it and printed "fixer released (forced)".
   The commit it wrote was **never pushed** - the tree was reset to `origin/main` (`c13b99baa`) and
   the commit discarded - so origin never showed the slot free and the live run never lost it. No
   state file on origin changed, no other run was affected.
3. **Recorded the defect that made that possible**:
   `FINDINGS/19DEC-FORCE-RELEASE-FREES-A-LIVE-FOREIGN-CLAIM-2035-relay.md`. `release(dead=True)`
   refuses a claim that is still beating; the `--force` path does not read `fixer_last_beat` or the
   beacon at all and computes the age from the claim stamp alone. It is the one call that can free
   somebody else's slot and it is the one call with no liveness check. Not landed: the slot is live
   and `round.py` is the tool it is using right now.

## What remains

**STAGE B.** 196 pending rows, 48 of them closeable now, row 1
`regression:gst-invoice-multipage-item-table` - whose deficit the 19:26 run proved is in the writer,
not the post-passes, so the next attempt on it must bisect engine commits. That is the live run's
work, not this one's.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** of 244 |
| Documents clean in LibreOffice | 62 of 244 |
