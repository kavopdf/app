# A BEACON FROM A SANDBOX THAT HOLDS NOTHING - THE PIPELINE REPORTS ITSELF HEALTHY

11 Dec 23:14 IST, the `:10` relay. Found in its own first command, before it had claimed anything.

## What was measured

The relay's mandated startup sequence is

```
git clone …
python3 tools/p2w-bench/round.py --heartbeat --doing "relay: cloned, checking the slot"
git checkout -- tools/p2w-bench/
git pull --rebase origin main
bash tools/install-gate.sh
```

The heartbeat printed **`fixer claim refreshed - doing: relay: cloned, checking the slot`** from a
sandbox that held **no claim at all**. Origin's `fixer_last_beat` was `17:37:17Z`; the relay's beat
was `17:44:35Z`. Nothing was pushed, but the file it wrote is the file `status.py`, `gaps.py` and the
next relay all read.

Then `install-gate.sh` → `pod-prep.sh` → `corpus-slice.py` converted the whole corpus, and every one
of its beats — 228 documents at ten a beat, then 16 more — was stamped on the **dead baseline slot**:

```
23:16:04  beat  corpus-slice: 10 of 228 converted
…
23:17:25  beat  corpus-slice: 228 of 228 converted
23:17:33  beat  corpus-slice: 16 of 16 converted
```

`baseline_started` was `17:37:57Z` (a run that claimed and died inside forty seconds, the subject of
`78d987428`) and `baseline_last_beat` was `15:47:12Z` — 122 minutes dead. After the conversion its
beacon read **0.1 minutes old**.

## The two lines responsible

`round.py`, the `--heartbeat` branch:

```python
_slot = "fixer"
if "--slot" in argv:
    _slot = argv[argv.index("--slot") + 1]
key = "%s_started" % _slot
if not s2.get(key):          # <-- "is there a claim in this FILE", not "does THIS SANDBOX hold it"
```

`s2` is the working copy's `ROUND.json`. It is committed and pushed, and the documented order
(`git checkout -- tools/p2w-bench/`) brings origin's copy into every fresh sandbox, so that test is
true for a run that has never claimed anything. The `--slot` fix of 10 Dec stopped a baseline run
refreshing the **fixer**; it did not stop a run refreshing a slot it does not hold at all.

`corpus-slice.py`, `_beat_slot()`:

```python
return max(claimed)[1]        # <-- "the newest claim in the file wins"
```

The newest claim in the file was the dead baseline's, so 244 conversion beats refreshed a dead slot
and the live fixer's beacon — the one thing that says the pipeline is working — was never touched.

## Why it matters more than a cosmetic field

This is the failure mode that has no alarm. A relay reads `fixer_last_beat`, sees eleven minutes, and
stands down: *"the :50 run is alive"*. The beacon it wrote itself makes the next relay stand down
too, and the one after that. Nothing errors. `status.py` prints WORKING. The corpus does not move.
`78d987428` measured that 43% of claims die without releasing the slot; this is the mirror image —
a beat that certifies a slot nobody is holding, from a process that is not the slot's owner.

It also mis-dates the ledger: the heartbeat's run-window repair rewrote `RUN.json` to the baseline
run's `started_ts` (`23:07`), so the fixer's attempts and agents would have been recorded against
another run's window. That is the fault the `RUN.json` repair comment in `round.py` already describes
("Every run in the ledger has been mis-dated by one slot for as long as this order is in the brief").

## The fix

The witness is the sandbox-local marker `claim()` already writes (`round._own_claim_stamp`, added
earlier today for the 18:13 stolen slot). It cannot be inherited: a fresh sandbox has no marker,
whatever origin's `ROUND.json` says.

* `round.owned_slot(s, prefer=None)` — the slot this sandbox holds a claim on, matching the marker
  against the claim within one second, or `None`.
* `round.py --heartbeat` resolves the slot through it. With no `--slot` it beats the slot this
  sandbox holds (newest, if it holds more than one). With an explicit `--slot` it beats that slot
  **only if it holds it**. When it holds none, the beat goes to `TIMELINE.jsonl` alone and no state
  is written — the run still leaves a beacon that it existed, which is what `gaps.py` reads, but it
  cannot certify a slot.
* `corpus-slice._beat_slot()` returns `round.owned_slot(...)` or `"unclaimed"`. A conversion in a
  clone that holds nothing is not evidence about anyone's slot.

Fails closed on *liveness*, never on *work*: a run that holds a slot and loses its marker (a pod
restart) stops beating rather than beating the wrong slot, and the stale window then frees the slot
as it would for any silent run.

## Proof

`tools/p2w-bench/test_heartbeat_owns_slot.py`, seven cases, subprocess against a throwaway clone.
On the code as it stood (`git checkout -- round.py corpus-slice.py`) six of the seven fail, and the
two failures reproduce the measured signature above verbatim — `"fixer claim refreshed"` from a
sandbox with no marker, and `_beat_slot()` answering `baseline` for the dead slot. On the patched
code all seven pass.

```
  PASS fresh sandbox, rival fixer claim, no marker
  PASS sandbox holds the fixer (marker == claim)
  PASS sandbox holds only the baseline, no --slot
  PASS sandbox holds the baseline, asks --slot fixer
  PASS corpus-slice: no owned claim                     got 'unclaimed' want 'unclaimed'
  PASS corpus-slice: fixer owned, dead baseline newer   got 'fixer' want 'fixer'
  PASS sandbox holds the baseline, asks --slot baseline
```

`test_claim_remote.py` still passes all six of its cases (the marker is read, not changed).
`regress.py --check`: **PASS - nothing got worse in both formats, and the table matches this
engine.** No engine file, no corpus file and no measurement was touched, so there is no
`ATTEMPTS.json` row and no class is affected.

## What would overturn this

If a run that legitimately holds a slot stops beating, the marker is the suspect: `claim()` must
write it (`_write_own_claim` at `round.py:645`) and `P2W_OWN_CLAIM_DIR` must be the same directory
for the claim and the beat. Both are true for every `--claim-*` path in this tree. A caller that
beats with an explicit `--slot` it does not hold is now silent by design — `score-slice.py` is the
one such caller and it passes no `--slot` at all, so it beats whichever slot its own sandbox holds.
