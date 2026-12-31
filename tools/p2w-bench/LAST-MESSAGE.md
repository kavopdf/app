# Fixer run — 01 Jan 2027 · slot 02:54 → running IST

**Stage: C.** Google refused **0** of 244, LibreOffice refused **0** of 244, `snapshot.py` CLEAR
(68 frozen, 0 still open, 106 deferred), `classpick.py` names `18_displacement` — the only check id
in the suite with a document that fails ONLY that check.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **46** |
| **Clean - every check offered, derived by truthnow.py** | **46** of 244 |
| Engine the count describes | 0bb317f05f7da4c8 |
| Age of that measurement | 250 min |
| Clean across **all** engines | **46** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **80** on the engine in the tree, **80** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **46** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Patches in hand

**None landed. One attempt recorded, and it was a diagnosis.** Google clean 46 → 46, LibreOffice
80 → 80. No document moved. This is stated plainly: a patch that cannot be committed this run is a
finding, not a success.

## Attempt 108 — 18_displacement, the AUTOPAGE rewrite's effect on the page's own sum

- **What was asked.** Every attempt since 89 was about the pitch of a *line*. None asked whether the
  page the writer finally emits has the height the source drew in total.
- **Measured.** `-Dp2w.debugFlow=1` on each of the 46 solo-18 documents. The AUTOPAGE rewrite fires
  on **42**; it **shrinks** the writer's own page sum on **31** (57 570 twips total, median 1 604 tw
  = 80.2 pt, largest 4 094 tw = 204.7 pt on `table-with-no-header-row`) and grows it on 11; it does
  not fire on 306_clinical_protocol_synopsis, 335_msds_safety_data_sheet, 393_spectrum_peak_table,
  417_rotate180_and_mirrored.
- **Decomposed.** A temporary `-Dp2w.dumpExact` (added, used, reverted, nothing committed) wrote the
  page the rewrite replaced. The shrink is two terms: (1) the running foot leaves the flow for a real
  `word/footer1.xml` — **correct**, and 4 171 of the 4 094 twips on `table-with-no-header-row`;
  (2) the **page-top gap is dropped**, `before=1040 -> 0` (40.6 pt), on **5 of 5** documents
  checked. Only (2) is a defect, and it is small.
- **The honest negative.** Pearson r(page-sum delta, `worst_dy`) = **-0.267** over the 42; shrinkers
  average `worst_dy` 83.0 pt against 74.7 pt for the growers. The collapse is the footer moving, not
  the reflow. No patch was written on it.
- **Left for the next run.** The page-top gap. Its exact-pass arithmetic is confirmed
  (`topGap = 52.5 - 0.8*0.65 = 52.0 pt = 1040 tw`); the rewritten page writes `beforeTw=0` with
  `line=240`, the shape `spacing()` emits when `beforeTw` is already 0, so the loss is upstream of
  `spacing()` — in the `fitPage` squeeze that `beforeTw = fit[0]` goes through.
- Recorded: `attempt.py --class 18_displacement --outcome lead --moved 0 --total 46`, finding
  `tools/p2w-bench/FINDINGS/01JAN-18_DISPLACEMENT-AUTOPAGE-REWRITE-PAGE-SUM-CENSUS-46-01JAN-fixer.md`.

**Not re-tried (each has a measured refutation in ATTEMPTS.json):** the face box (95-104, landed
only under the drift-chain scope), the staircase rung (106, reverted), the auto-line over-read
(107, reverted: 5 new page-count refusals), the cell Google box (100, refuted), the spacer fold
(91b, landed).

## The txt

| | |
|:--|:--|
| Measured | **2027-01-01 00:38** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-06` | is 18_displacement really the only check id with a d | 03:30 | 03:31 | 1 min |
| `18_dB-12` | what produces the constant vertical offset in the 6  | 03:31 | 03:31 | not recorded |

Both read-only, both new evidence, neither an attempt.

1. **A — one-check-from-clean census.** Recomputed the failing-check table from the 244 store
   records three independent ways. Answer: **`18_displacement` is the only check id with any solo
   document (46)**; every other check id has 0. It also caught that the 31 Dec finding's "47 solo"
   is stale by one: `61_two_col_abstract_spanning` is now clean (attempt 104).
   Finding: `FINDINGS/01JAN-ONE-CHECK-CENSUS-CONFIRMED-18_DISPLACEMENT-ONLY-01JAN-agent.md`.
2. **B — the constant-offset cause in the 6 single-constant solo documents.** Cloned, fetched the
   corpus, built the engine, converted all 244, compared the docx's declared cumulative advance with
   the source PDF's own top-to-top gaps. Result: the **body pitch is exact to 0.00 pt in 5 of 6**,
   so the offset is created above the first body line; the constant is a declared top-block excess
   plus a **line-box term the .docx cannot express**. 29 candidate docx quantities tested; none
   explains the constant in 3 or more of the 6.
   Finding: `FINDINGS/01JAN-18_DISPLACEMENT-CONSTANT-OFFSET-NO-DOCX-QUANTITY-EXPLAINS-IT-01JAN-agent.md`.

## Timing

| | |
|:--|:--|
| Slot window | 02:54 → running · 36 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 45 |
| Longest silence | **21.7 min** — from 03:00:52, after `stage C open (google 46/244 clean, 0 refused both); reading 18_displac` |
| Silences over 2 min | 3 |
| Time with no tool call | **29 min of 36 = 80%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `#####` |
| fix - diagnose and change the engine | **11 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **9 min** | `#######` |
| record - attempt, handoff, class rows | **2 min** | `##` |

## Gates and state

- `regress.py --check`: **PASS** — nothing got worse in the .docx, debt ratchet 175 frozen and no
  document joined or deepened it, google-safe clean, all 244 Google results carry the engine in the
  tree.
- `selfcheck.py --save`: **exit 0** — 221 tools, 0 raise, 0 parse failures, nothing to revert.
- Engine unchanged at `0bb317f05f7da4c8`; corpus warm 244/244; both stores restored to HEAD; the
  temporary debug edit was reverted before anything was committed.

## What remains

- 18_displacement: 46 documents one check from clean, still 46. The class is open, not parked.
- Refusals 0/0 on both renderers; the frozen snapshot is clear, so Stage C stays open.
- `.txt` at its goal (243 of 244).
