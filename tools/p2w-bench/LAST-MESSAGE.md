**30 Dec 2026 · slot 05:00 → running IST · 56 min**


**Stage C.** Refusals are zero on both renderers (Google 0 of 244, LibreOffice 0 of 244) and the
frozen snapshot is CLEAR (68 frozen, 0 still open), so new document work is open.

| measurement | before this run | after |
|---|---:|---:|
| Google clean (primary) | 38 of 244 | **39 of 244** |
| LibreOffice clean (secondary) | 76 of 244 | 76 of 244 |
| .txt clean | 242 of 244 | 242 of 244 |
| refused (page count) Google / LO | 0 / 0 | 0 / 0 |

## What landed

One patch, in hand, committed and pushed: **`47_margins` attempt 3 — KEPT**
(`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, commit `a08bc71f1`).

`392_statistical_console_output` was the only document in the corpus that was one
non-`18_displacement` check from clean (41/42 Google, 42/42 LibreOffice, failing only
`47_margins`). I did not take the classpick suggestion (`51_field_values`, one document that is
19 checks from clean) for that reason.

Mechanism, measured on the Google export: the two indented console rows are drawn with leading
spaces, Google substitutes `DejaVuSansMono` with the proportional Verdana, and the ink lands
8.7 pt and 34.1 pt left of the page. `DocxWriter.flowFromBox` already carries the fix — a `w:tab`
stop at the run's ink x — but it required `i > 0` and `b.runs.size() > 1`, and these are the
paragraph's first and only run. The change admits that form and gives the tab run the same rPr as
the text it precedes.

- **392_statistical_console_output 41/42 -> 42/42 CLEAN in Google** (LO 42/42 unchanged)
- 380_runbook_terminal_output 38 -> 39 and 383_api_docs_page 42 -> 43 (47_margins cleared on both)
- 7 of 244 docxml moved, all 7 measured in both renderers
- `regress.py --check` PASS; txt gate PASS (2 improved); `selfcheck.py --save` clean

Two narrowings, each forced by a measurement, not by taste: the tab run's bare rPr cost 392 its
`18_displacement` (n_out 14, worst_dy 9.4), and applying that rPr to every lead-tab run cost
365_recipe_card `60_text_column_right_edge` in LibreOffice (41 -> 40). Both were dropped and
re-measured.

## Rows and attempts

1 attempt this run: `47_margins` attempt 3, kept (`skip.py --attempt 47_margins --kept`).
0 rows closed elsewhere. Nothing reverted — the two interim forms were measured and narrowed
before the commit, and the tree that was committed is the tree that passed the gate.

## Sub-agents: 2

- **18_displacement — is there an untried lever?** Answer: the construct space is exhausted
  except one family never built — a ruled table's horizontal rule carried by a zero-height
  paragraph BETWEEN rows (or a line shape) instead of `w:tblBorders/insideH`. Cheapest
  discriminator: one byte edit on `303_discharge_summary`'s .docx and one Google render; expected
  n_out 37 -> ~33, still failing (the 2.80 pt staircase against a 15 pt median). 26 of the 51
  solo-18 documents carry an `insideH`.
- **txt — is there a route on the two remaining `t01_word_accuracy` failures?** Answer: not "no
  route". Best untried candidate: merge the orphaned row-mates into their OWNER's existing line
  rather than releasing them as a new line (attempts 1-3 added lines and broke t04 at 35-36 vs a
  ceiling of 34; a merge adds none and simulates t01 92.3 -> 100.0 with t04 unchanged at 32
  lines). Risk: `t12_word_invention` on `69_two_col_legal_numbered_clauses` and `eq-integral-04`,
  measured for the release variant and unmeasured for the merge. A second candidate on Prakashan:
  a narrow empty-ToUnicode fallback for single-byte ASCII destinations, which recovers the 5
  missing characters and lets the check's zero-deficit cap fire (simulated t01 100.0).

## What remains

- **Google 39 of 244, goal 243.** 205 documents fail at least one check.
- `18_displacement` is still the wall: 51 of the 52 documents that are one check from clean fail
  it and nothing else, and it is parked at 68 attempts.
- .txt: 242 of 244, two `t01_word_accuracy` failures (`Prakashan_Print_Fidelity_Handbook`,
  `eq-inline-01`). The route above is the next thing to build.
- Snapshot CLEAR, refusals 0/0 — Stage C stays open.

## Time

Run started 04:56 IST, released about 05:53 IST — roughly 57 minutes.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-30 05:53** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Timing

| | |
|:--|:--|
| Slot window | 05:00 → running · 56 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 51 |
| Longest silence | **32.4 min** — from 05:06:51, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **45 min of 52 = 86%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `###` |
| fix - diagnose and change the engine | **32 min** | `#############` |
| measure or build - a conversion, screen or compile writes no beacon | **13 min** | `#####` |
