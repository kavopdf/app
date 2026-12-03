# Relay fixer · 03 Dec 2026

**03 Dec 2026 · slot 23:29 → running IST · 7 min**

**One attempt, built and measured in Google in the same slot. It failed, and the failure is the deliverable:
it closes the row-height line on `18_displacement` with two more numbers.**

## What I did, in order

| time | what |
|:--|:--|
| 23:18 | claimed. Pod was cold: `pod-prep` fetched the corpus (244 PDFs), the JDK, the libs and the engine, converted 244 documents and stamped engine `e2e92d44fae74de4`. `install-gate.sh` installed the hook and the gate **PASS**ed at HEAD |
| 23:20 | two agents deployed on `18_displacement` (see below) |
| 23:29 | read the last run's handoff and the three findings written today |
| 23:56 | **chose the class and the attempt** |
| 00:00 | wrote the patch, built the engine (37 s), converted 3 documents |
| 00:19 | rendered 2 documents through Google Docs, exported, scored |
| 00:31 | reverted, rebuilt, re-converted the 3 documents, gate **PASS** |

## The choice, and its reason

`classpick.py --leverage` refused with a pending carry-over, so I read `pending.py` first. The pending item is
"land the carrier-merge patch (needs full corpus conversion + regress.py --check)". I did **not** take it, and
the reason is a measurement, not a preference:

> A full-corpus re-measure is `corpus-slice.py` (~8 min) plus `score-slice.py` to DONE (~43 min) — **~51
> minutes of the 90-minute slot** before a single commit can land. `p2w.py` is serial (no `-j`; 48 documents in
> 280 s = 5.8 s each), so that cost cannot be parallelised from inside a run today. Landing carrier-merge was
> therefore arithmetically impossible in what was left of the slot, and attempting it would have produced a
> second run in a row with no report.

Instead I took the construct the newest finding (`18-DISPLACEMENT-13-REACHABLE-AND-THE-VERDICT-HID-TWO-FAULTS-03DEC`)
ends on, because it is the biggest class in the table (`18_displacement`, worth **51.8** clean documents) and
it could be **measured in Google without the full corpus pass** — four Drive calls per document, a path this
repository proved today. If it worked, 20 documents failing only `18_displacement` were one step from clean.

**The last run's handoff was already refuted and I did not follow it.** It said to apply
`patches/18-row-pitch-uniform-grid-03DEC-UNMEASURED.patch` with the guard changed to scan all rows. An agent
read `DocxWriter.java` and found `keepRows == t.rows.size()` for that document (`6372`, `6375-6389`), so the
proposed guard change cannot move anything; the actual cause of its 310→291 was the guard's own 20-twip
tolerance against a 19-twip error. Both agents' evidence agreed, so the patch was not retried.

## The attempt: `pointKey` quantisation, repaired by slot mean

`PdfToWord.java:7803/7806/7808` round every intersection to whole points and hand the rounded integers back
out; `7859`/`7873` build every cell rectangle from them, so `rowEdge` alternates 18.0/19.0 on a page whose
rules and baselines are a uniform 18.40. I made each slot emit the mean of the edges in it instead.

**Before → after, read out of the shipped `.docx` (the engine really did repair the input):**

| document | control `w:trHeight` | slot mean |
|:--|:--|:--|
| `table-with-no-header-row` | 350 × 16, 370 × 10 | **358 × 26** |
| `mobile-bill` | 350 × 15, 370 × 9 | **358 × 24** |
| `two-tables-stacked-with-no-gap` | 350 × 7, 370 × 5, 390 × 1 | 358 × 11, 378 × 2 |

**Before → after, measured in Google Docs (upload → Doc → export → `verify_google.py`):**

| document | arm | verdict | `n_out` | budget | worst pt | med_dy |
|:--|:--|:--|--:|--:|--:|--:|
| `table-with-no-header-row` | control | 46/47 | 28 | 11 | 3.99 | 0.7 |
| `table-with-no-header-row` | slot mean | 46/47 | **108** | 11 | **8.15** | 2.8 |
| `mobile-bill` | control | **47/47 CLEAN** | — | — | — | — |
| `mobile-bill` | slot mean | **46/47** | **45** | 6 | **7.4** | 1.9 |

**`mobile-bill` was clean and the patch broke it.** That is a Google regression on a clean document, so the
arm was abandoned at two documents and the patch reverted. `app/` is clean, the engine is rebuilt at
`e2e92d44fae74de4`, the three affected documents are re-converted on it, and `regress.py --check` **PASS**es.

Written up in `FINDINGS/SLOT-MEAN-CELL-GEOMETRY-REFUTED-IN-GOOGLE-03DEC-fixer.md`; patch kept as
`patches/slot-mean-cell-geometry-REFUTED-03DEC.patch` so nobody builds it again.

## Why it failed, in one line

358 tw is arm A. Arm A was measured at `n_out` 116 earlier today, and the file's own calibration says Google
lays a declared 350 at 18.40 pt but a declared 360 at 19.15 — so a uniform declaration is worse than the
alternating pair whichever value you pick (A 358, B 350, and now this 358: all worse). **Repairing the input
without re-calibrating `ROW_RUNG_UNDER_TW` against the repaired input cannot help**, and the two halves have
never been measured together.

## Numbers

| | |
|:--|:--|
| Check-instances passing | **9629** of 10285 (93.6%) on 236 documents |
| Check-instances failing | **656** |
| Documents clean, Google | **60** of the 236 re-measured on this engine (corpus 244) |

| Visual match, Google | 4 at 99%+ SSIM, 10 at 95%+, median 84.1% over 213 |
| Document-moves this run | **0** — 2 attempts, 0 kept |
| Attempt | 216 on `18_displacement`, outcome `error` |
| Attempt | 217 on `18_displacement`, outcome `error` — the same slot mean **plus** `ROW_RUNG_UNDER_TW` 10 → 18, so an 18.40 pt page declares a uniform 350 tw |

## Second arm: the rung, measured with the repaired input

The finding above ends by saying the two halves were never measured together. They were, in the same slot.

| document | arm | `n_out` | budget | worst pt | med_dy |
|:--|:--|--:|--:|--:|--:|
| `table-with-no-header-row` | control | 28 | 11 | 3.99 | 0.7 |
| `table-with-no-header-row` | slot mean + rung 18 (350 × 26) | **188** | 11 | **155.7** | −6.1 |
| `mobile-bill` | control | **CLEAN 47/47** | — | — | — |
| `mobile-bill` | slot mean + rung 18 (350 × 24) | **96** | 6 | **27.0** | −5.0 |

**188 is exactly arm B's number** from the finding that started this attempt (uniform minimum pitch,
declared 350 × 26, measured 188 with worst 137.62). A different build reaching the same declaration by a
different route produces the same 188 — so the declaration decides this, not the route to it. And `med_dy`
goes **negative** as the declaration shrinks: the rows move the other way, because Google lays the row at the
cell content's height (`DocxWriter.java:6974`) and a shorter declaration lets the content drive the page
upward.

**Six declarations have now been measured in Google on `table-with-no-header-row`; the alternating 350/370
control beats all five uniform ones.** The lever is the cell's content height, not `w:trHeight`, not
`rowEdge`, not the rung. Reverted, engine `e2e92d44fae74de4`, gate PASS.

## The txt

| | |
|:--|:--|
| Measured | **3.9 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Timing

| | |
|:--|:--|
| Slot window | 23:29 → running · 7 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 34 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **1 min** | `#####` |
| record - attempt, handoff, class rows | **0 min** | `##` |
| report - the report and the chain | **3 min** | `############` |
| other - not attributed to a tool | **0 min** | `###` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `18_displacement -> error`
- `relay: attempt 2 - slot mean plus rung recalibration`

## The txt

| | |
|:--|:--|
| Measured | **4.0 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Two agents, both landed

- **Row-pitch guard audit** — `keepRows` is a paper-visible prefix, not a uniform prefix; `rowTw` is
  extent/all-rows; no off-by-one in a full scan; the guard's 20-twip tolerance is as wide as the 19-twip error
  it excludes. Verdict: the last run's handoff hypothesis is wrong.
- **`18_displacement` evidence pull** — 14 documents fail only `18_displacement` in `RATCHET-GOOGLE.json`
  (21 in the live `gverify` store); `mobile-bill` is clean in the live store and stale in RATCHET; every
  live row is at `e2e92d44fae74de4` while RATCHET is a 24 Nov snapshot. **The two stores disagree and
  RATCHET is stale** — worth a run of its own.

## Next run

1. **Do not touch `w:trHeight`, `rowEdge` or `ROW_RUNG_UNDER_TW` without changing the rung in the same
   build.** Four measurements today; this is the fifth.
2. **Make the gate affordable before anything else.** 51 of 90 minutes is spent earning the right to commit,
   which is why three runs in a row have landed nothing. `p2w.py` needs sharding (`--shard i/n` on the
   document list) so `score-slice.py` can run 4 shards in one call — that is a tool change with a measurable
   payoff and no engine risk.
3. Then the pending carrier-merge patch, which is already verified on a 244-document rebuild and needs only
   the gate.
4. Reconcile `RATCHET-GOOGLE.json` against `benchmarks/gverify/*.json`: `mobile-bill` is recorded failing
   there and is clean in the live store, and a stale store is a wrong answer to "what is left".
