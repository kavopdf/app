# The commit gate is 15 s when the corpus stamp matches the engine, and over 280 s when it does not

**29 Nov 2026, fixer slot 11:00 IST.** Measured twice in this slot, on one pod, one engine.

`regress.py --check` was carried into this run as a blocker: *"no longer fits in a 290 s call once a
.docx exists for all 214 documents (exit 124)"*. It reproduced, and then it went away. Both numbers:

| state of the pod | `regress.py --check` | outcome |
|---|---|---|
| corpus stamped for an engine the tree is no longer on (I had built `d5915508`, then reverted to `f4ce54f2`) | **4 m 40 s**, killed at the 280 s ceiling, no output | exit 124 |
| after one `corpus-slice.py` call — *"1 to go, converting 1 this slice … DONE, 214 documents converted, stamp written for engine f4ce54f257d15f1c"*, **5 s** | **15.0 s** | **PASS**, all three legs |

The 4 m 40 s is not the gate being too slow to fit a slot. It is the gate rebuilding a corpus whose stamp
no longer matches, one document at a time, inside a call that cannot finish it. The work is resumable —
`corpus-slice.py` finished it in a single 5 s slice because only **one** document (the one I had converted
on the patched engine) was stale.

## What this means for the next run

Any engine change costs **one `corpus-slice.py` call before the gate, every time**, and its length is
proportional to how many documents the engine change touches, not to the corpus size. Budget 1 call, not
9 minutes: the 240 s slices only bind when the whole corpus is stale, which is a cold pod, not an edit.

The consequence is the opposite of the carried-over blocker: **an engine change is landable inside one
slot.** This slot built the engine (43 s), converted one document, probed it in Google (17 s), reverted,
rebuilt (41 s), re-sliced (5 s), ran the gate twice (15 s each) and committed — and the binding constraint
was never the gate.

Also worth recording: with a `.docx` output directory present the third gate leg **runs** rather than
skipping. The earlier PASS in this slot printed `google-safe : SKIPPED - no .docx output directory`; the
PASS after the corpus slice printed `google-safe : no construct Google ignores has spread`. A green gate
on a pod with no corpus is two thirds of a gate.
