# Fixer run — 23 Dec 2026, slot 11:23 -> running IST - 39 min

## Stage: B. Both refusal counts are zero, so Stage A is closed and the frozen snapshot is the work.

    gverify.py --report   google 0 refused of 244   libreoffice 0 refused of 244
    snapshot.py           68 frozen, 23 still open, 20 undecided at claim
    classpick.py          exit 3, PENDING FIRST: 20 frozen row(s) carry no attempt record

| | |
|---|---|
| Google clean | **27 of 244** — 27 measured on this engine + 0 carried |
| LibreOffice clean | **70 of 244** — 63 measured on this engine + 7 carried |
| Google verified | 244 of 244 on the engine in the tree |
| refused, both renderers | 0 and 0 |

## What was found before anything was changed

The slot could not be claimed. `--claim-fixer` answered *"fixer busy - last activity 40 min ago
(stale after 45 min)"* against a claim that had produced nothing but `claimed, gathering work`
(claim 77 min old, last beat 41 min old). The 23 Dec commit `176603408` had added `BEACON_MAX_MIN =
25` so that silence longer than the beacon contract is death — and the block immediately below it
read the beacon REF, took its 41-minute-old stamp, and wrote it back into `newest`, re-arming the
exact age that had just been declared dead. The fix never fired on the case it was written for.

## Patches in hand, and which landed

| patch | landed | measured |
|---|---|---|
| `round.py`: a beacon older than the beacon contract is not a heartbeat | **yes**, `c3d7e9833` | claim failed before, succeeded after; `test_claim_remote.py` 11 of 11 cases agree, including *"rival beacon also stale -> free"* and *"rival beacon 2 min old -> busy"* |
| `ATTEMPTS.json`: two frozen rows decided, with the measurement in the reason | **yes**, `2aa05f3e8` | `snapshot.py` 20 undecided -> 18 |
| two Google records re-measured after a rebuild retired them | **yes**, `4e40e920d` | `gverify --report` 242 verified -> 244 verified |
| `step.py`: a path-scoped query in a shallow clone answers with the tree tip | **yes**, `eecb33190` | old query in a fresh `clone --depth 1` returns `2027ad0` (the tip); new `engine_hash()` unshallows and returns `d891234b6` (the engine commit) |
| `ROUND.json`: the fossil engine stamp corrected to the true engine commit | **yes** | `git diff fcba67e14 d891234b6 -- app/.../engine/` is EMPTY, so the engine never changed; the release guard's refusal was false |

`regress.py --check` PASS on the full corpus before each commit, 244 of 244 on the engine in the
tree on both renderers. `selfcheck.py --save`: 218 tools, 195 start, **0 do not** — nothing I
touched broke a tool.

The release was refused twice before it went through, and both refusals were the pipeline's own
fault, not this run's. The second is worth naming because it is the same refusal ROUND.json already
carried a hand-written note about from 22 Dec: `step.py`'s `engine_hash()` asks
`git log -1 --format=%h -- <engine path>` and `refresh_clone()` in the same file runs
`git fetch --depth 1`, and a depth-1 clone answers every path with the tip commit. So the field held
`fcba67e14` — this run's own findings commit, which touches no engine file — against `d891234b6`.
The engine was identical all along. The note from 22 Dec was the repair and the code stayed broken;
this run fixed the code.

## Rows closed: 2

`defect-group:instrument_failure_retirement` and
`defect-group:p2w_general_purpose_01_instrument_failur`. Both were created by a `# Moved`
redirection stub — a filename alias kept so an agent id appears in a filename — and each became a
group with 1 item, 0 patches, 0 documents: a queue row with nothing inside it, owed since 07 Dec.
The finding they point at is landed in `benchmarks/p2w.py` (`_failed()` :903, try count :932,
consumed :2030, :2082, :2304). Exercised on four synthetic records: `tries=1` -> False, `tries=2`
-> True, `tries=2` under another reuse key -> False, a successful record -> False. 4 of 4 match the
finding's own table. The instrument defect itself is written up and deliberately not changed blind.

## Attempts: 2 recorded, both decided

| row | kind | attempt | outcome |
|---|---|---|---|
| `defect-group:instrument_failure_retirement` | defect-group | 1 of 6 | landed 01 Dec, verified in the tree, 4 of 4 behaviours measured |
| `defect-group:p2w_general_purpose_01_instrument_failur` | defect-group | 1 of 6 | same row one link up the pointer chain |

No engine arm was attempted, and the reason is measured, not a preference: 208 of 244 documents fail
`18_displacement` and 44 of the 45 one-check-away documents fail only that check, so it is the
largest lever in the corpus. Two sub-agents were sent to answer whether it can be taken safely and
what it is worth. Both answers say not the way the brief implies:

* **The face-typo-line-box lever — the only `18_displacement` lever still LIVE — closes 4 documents,
  not 44.** It is a rate, so it cannot produce the constant shift that 18 of the 44 show or the
  single far run that 6 show; only 4 accumulation documents match a measured face box to ~2 %
  (`310`, `313`, `321`, `legal-pleading-us-01`). `AUTO_LINE_EM = 1.15` is LiberationSans's own hhea
  box (1.1499), so the lever is a no-op on the Arial- and Times-dominant documents in both buckets.
* **A Google-wide change cannot be regression-checked cheaply.** 64 documents pass `18_displacement`
  in LibreOffice and fail it in Google, 46 of them LibreOffice-clean 42/42 — so `regress.py` can
  print PASS while the primary renderer breaks. A full 244 re-measure is 1220 Drive calls and 22–37
  minutes, 5–11 chunks at the 300 s command limit: it does not fit one run. But the byte proof already in the repo cuts
  244 to the 5–9 documents a change actually moves, 25–45 Drive calls, about a minute.

Landing an engine arm without that proof in hand would have left the Google measurement lagging
behind the engine, which is the one thing the brief forbids. The proof exists; the next run should
use it.

## Measurement lag: found and cleared

`build-engine.sh` reconverted the corpus and two documents' `word/document.xml` came out different
from the build the store held — `very-long-single-column-table` and
`table-across-page-break-repeated-header`. The denominator had quietly shrunk to 242. Both were
re-measured through Google Drive this run (upload, copy to Doc, export PDF, `--collect`), not
carried: GOOGLE 45/47 and 45/47, LIBRE 45/47 and 45/47. Neither verdict moved; only its provenance.

## What remains

* 18 frozen rows undecided, 23 open. The work order is unchanged and now two rows shorter.
* The next Stage D job, named in the finding: a `# Moved` stub must not become a group in
  `findings-group.py`. It feeds `pending.py`, `snapshot.py` and `classpick.py` at once, so it needs
  a `snapshot.py` before/after and a `pending.py --json` row-count diff, not a blind edit.
* The next Stage B job with evidence in hand: `defect-group-big:text-position`, worked through the
  byte proof — measure only the documents the arm moves, not 244.

## Sub-agents: 2 deployed, both named a result

1. `18_displacement` mechanism census — 18 uniform shift / 20 accumulation / 6 tail, and the finding
   that the live lever's ceiling is 4 documents. `FINDINGS/23DEC-18-DISPLACEMENT-MECHANISM-CENSUS-...-subagent.md`
2. Google-leg regression cost — 5 Drive calls per document, no renderless proxy exists, and the byte
   proof that cuts a re-measure from 244 to 9. `FINDINGS/23DEC-GOOGLE-LEG-REGRESSION-COST-...-subagent.md`

## Duration

140 minutes. 4 commits pushed: `c3d7e9833`, `2aa05f3e8`, `97dce6056`, `4e40e920d`.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-23 11:32** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-01` | which of the 44 one-check-away documents can the liv | 11:55 | - | - |
| `GoogA-01` | can a Google-only engine change be regression-checke | 11:55 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 11:23 → running · 39 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 45 |
| Longest silence | **17.0 min** — from 11:31:50, after `heartbeat from a run that does not hold fixer: gverify: measure very-l` |
| Silences over 2 min | 4 |
| Time with no tool call | **31 min of 38 = 82%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **11 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **16 min** | `#############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
