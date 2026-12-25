# 25 DEC — the self-check ran every tool's main, and `step.py --help` claimed the slot in the middle of the run

Fixer slot 08:54 IST (25 Dec). Stage D pipeline fix, recorded as attempt 2/6 on `defect-group:audit`
(frozen row). **Landed.**

## What happened

`selfcheck.py` runs every `.py` in `tools/p2w-bench/` with `--help` and calls a traceback broken.
**125 of the 195 tools do not answer `--help` at all - they run their main with argv `--help`.**

Proof, every line inside the one 203.4-second selfcheck run this slot made at 09:05-09:08 IST
(TIMELINE.jsonl):

    09:05:24  beat  archive.py: housekeeping
    09:05:24  beat  attempt.py: recording an attempt
    09:05:50  beat  chain.py: deciding whether to chain
    09:06:07  beat  classrow.py: refreshing the class file
    09:06:14  beat  gaps.py: reading the timeline
    09:06:18  beat  handoff.py: reading or writing the handoff
    09:07:56  claim fixer claimed the slot
    09:07:58  beat  claimed, gathering work            <- step.py's own line
    09:08:03  beat  archive.py: housekeeping

and the commit `6d9f48c09 claim: fixer takes the slot` at 03:37:46Z - written by `step.py --help`,
which ran the whole session driver (claim, archive, handoff, pending, gaps, build) from a detector.

The prompt tells every fixer run to call `selfcheck.py` early and `selfcheck.py --save` at the end,
so every run was re-claiming its own slot, recording attempts and running housekeeping by asking a
detector what it does.

## The change

`selfcheck.run_one`: after the compile check, a tool is asked only when its **source names
`--help`**; otherwise it is reported NOT ASKED and is not started. `argparse` alone is not enough -
`attempt.py` builds its parser and writes its beat before parsing, and one beat per run was still
measured at 09:28:28 / 09:28:35 / 09:28:45. The compile check still covers every file. The
unknown-bucket label now separates "does not answer --help" from "the environment refused a thread"
(it printed the thread sentence over 214 tools whose real reason was the first).

## Measured

| | before | after |
|---|---:|---:|
| TIMELINE lines added by one selfcheck run | 12+ and a **claim** | **0** |
| tools started | 195 | 5 |
| ok | 195 | 5 |
| broken | 0 | 0 |
| parse clean | 195 | 219 of 219 |
| seconds | 203.4 | 4.4 |

`selfcheck.py --save` exit 0. No engine or corpus effect; `regress.py --check` PASS.
