# 15 DEC (relay) — A CLAIM THAT NEVER BEAT HELD THE SLOT FOR 23 MINUTES. FIXED.

**Defect class:** the pipeline's own, not a document's. Same shape as
`FINDINGS/FORTY-THREE-PERCENT-OF-CLAIMS-DIE-WITHOUT-RELEASING-11DEC-agent.md` and
`RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`.

---

## 1. What this run found, before it did anything

The relay's mandated first check is "is the work moving". On origin/main, at 07:49Z:

| witness | value | age at 07:49Z |
|---|---|---:|
| `fixer_started` | 1797319796.6 = **07:29:56Z** | 20 min |
| `fixer_last_beat` | 1797316209.3 = **06:30:09Z** | 82 min |
| `refs/heads/beacon-fixer` last commit | **06:30:09Z** | 82 min |
| `TIMELINE.jsonl` last line | 06:56:09Z | 53 min |
| `origin/main` last commit | `0740fd344 claim: fixer takes the slot` **07:29:56Z** | 20 min |

The claim commit's own diff sets `fixer_started` and leaves `fixer_last_beat` at 06:30:09 — so the run
that took the slot at 07:29:56 **never beat once**, never committed, never attempted. It produced
nothing and held the slot.

`round.py --claim-fixer` answered:

    fixer busy - last activity 22 min ago (stale after 45 min)

Twenty-two minutes is the claim's own age. `claim()` takes the newest of
{`<slot>_started`, `<slot>_last_beat`, `<slot>_doing_since`}, and the claim stamp is written by the
claim — so **a claim certifies its own liveness**. A run that claims and dies before its first
heartbeat keeps the whole 45-minute window, and the only way past it is `--release-fixer --force`,
which is what this run had to do (recorded here, as the brief requires, and in the ledger).

That is exactly the population the 11 Dec finding measured: 77 claims, 63 releases, 38 attempts. The
claims that produce nothing are the ones that never beat, and they are the ones this reader called
alive. A pipeline that answers "somebody is working" to a slot nobody is working loses a whole cycle,
and the user reads it as "the fixer runs are too short".

## 2. The fix

`round.py`, one rule, one constant:

    CLAIM_NO_BEAT_GRACE_MIN = 15

In `claim()`, if nothing has beaten **at or after** the claim and the claim is past the grace, the
claim stamp is dropped from the age and the age is measured from the last real beat — after which the
existing stale path (`CLAIM_STALE_MIN`, then the beacon re-check) decides. The beacon is still read
first when the age is at or past the limit, so a live run whose beats are only on
`refs/heads/beacon-<slot>` is still protected.

The grace is 15 minutes against a measured start-up of ~3.5 min on this pod (clone → first heartbeat →
`install-gate.sh` 2.5 min → claim), and against the 12-minute beat interval runs have used. It does not
touch `CLAIM_STALE_MIN`, does not weaken the beacon, and does not change what a run does once it holds
the slot.

## 3. Proof

`tools/p2w-bench/test_claim_needs_a_beat.py`, six cases, run against both trees:

| case | old code | new code |
|---|---|---|
| claim 22 min old, no beat since it, last beat 82 min | **busy (wrong)** | free |
| claim 5 min old, no beat since it | busy | busy |
| claim 22 min old, beat 3 min ago | busy | busy |
| claim 60 min old, beat 40 min ago | busy | busy |
| claim 60 min old, beat 60 min ago (none since) | free | free |
| no claim | free | free |

`git stash` on `round.py` alone reproduces the FAIL on case 1 and PASS on the other five; restoring it
reproduces 6/6. A test that passes on the code as it stood proves nothing, and this one does not.

`regress.py --check`: **PASS** — nothing got worse in the .docx, the table matches the engine.

## 4. What it does not fix

The run that claimed at 07:29:56 and died still cost 20 minutes, and its own record says nothing about
why it died — no beat, no log line, no attempt. The next reader can now see it as dead at 15 minutes
instead of 45. That is the whole claim of this finding: the slot comes back sooner, and the answer
`busy` means a beat happened.
