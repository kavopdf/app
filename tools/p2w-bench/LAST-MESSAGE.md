# Fixer run, slot 16:05 -> running IST, 22 Dec — STAGE B, one attempt on pending row 1, measured in Google on all 21 documents it touched, refuted and reverted

**Stage: B (pending).** Both refusal counts read **0**, so Stage A is closed and `pending.py`'s list is
the work in its own order. Row 1 was `open:balance-sheet-and-profit-loss`.

| | count | source |
|---|---|---|
| Google refused (page count) | **0 of 244** | `gverify.py --report` |
| LibreOffice refused (page count) | **0 of 244** | `gverify.py --report` |
| **Google CLEAN, every check offered** | **21 of 244** (0 measured on this engine + 21 carried) | `gverify.py --report` |
| **LibreOffice CLEAN** | **70 of 244** (63 measured on this engine + 7 carried) | `gverify.py --report` |
| Pending rows | **184** (155 closeable by a patch) | `pending.py` |
| Patches in hand | **0** — no `agentfix-*` release carried a patch | `gh release list` |

Google is the primary renderer and its number is quoted first; LibreOffice is the second gate and
reports 70. They are not the same measurement.

## What was tried, and what it measured

**Row 1, `open:balance-sheet-and-profit-loss`, attempt 1 of 3.** 45/47 in Google, failing exactly
`18_displacement` and `44_header_footer`, with the foot band recorded at dy **-184.09 pt** on page 2
and -178.12 on page 1.

The cause is in the engine's own instrument. `-Dp2w.debugBudget=1 -Dp2w.debugFlow=1` on the tree's
build:

    page 1: written=16314 flow=16584 extra=1250 pinned=62  cellGrow=4000
            FOOTERGAP grow=4000 gave=4000
    page 2: written=16319 flow=16549 extra=1704 pinned=57  cellGrow=3520
            FOOTERGAP grow=3520 gave=3520

`cellGrowPinnedTw` — the growth a row's own `w:trHeight` cannot absorb, i.e. the growth the renderer
actually applies — is **62 and 57 twips**. The FOOTERGAP arm shaved **4000 and 3520 twips of the
footer's gap to pay it**: 1.6 % of the charge, the ratio `DocxWriter.java:2776-2783` already calls an
invented growth. The footer's `w:before` is 1294 tw (64.7 pt) against the source's 248.2 pt gap, and
248.2 − 64.7 = 183.5 pt against the measured 184.09 — the shave is the displacement, to the twip.

The arm: the same quarter bound the CELLGAP arm at `:2640` has used since 11 Dec,
`cellGrowPinnedTw * 4 >= cellGrowTw`. The four page-count refusals FOOTERGAP cleared on 10 Dec sit at
38–84 % pinned, so the guard keeps every one of them.

**Blast radius, measured not reasoned:** all 244 documents converted one at a time on the tree's
engine with both debug properties — 78 pages had `FOOTERGAP` pay something, and the quarter bound
removes it on 10 pages in **21 documents**.

**All 21 measured through Google Docs** (release `fix22dec-footgap-quarter`, `gcheck.py --suffix fgq1
--jobs 4`): 21 of 21 measured, 0 refused-or-failed, each record compared against
`HEAD:benchmarks/gverify/<stem>.json`:

* **0 documents gained a check**
* **2 lost one** — `balance-sheet-and-profit-loss` 45 → 44 and `boq-tender-bill-of-quantities` 45 → 44, both `23_line_pitch`
* **0 page counts moved, 0 new refusals**; the other 19 documents score identically

OWNERSHIP 4d refuses that, so the engine was reverted, the corpus reconverted at
`bd92cc904b0c3beb`, and `regress.py --check` prints **PASS — nothing got worse in both formats**.

## What the refutation bought

1. The shave accounts for **120 of the 184 pt**: with it gone the document reads `med_dy -14.4 /
   worst 184.1` → `med_dy -8.0 / worst 63.9`. Measured, not inferred.
2. It is **not** the row's root cause. `n_out` is still 168 of the page's 172 runs and the worst run is still 63.9 pt:
   the page's flow is genuinely ~64 pt longer than the source's, which is a **flow-length** defect and
   no gap shave can fix it.
3. Removing the shave **engages the AUTO rewrite** (`FLOW page=2 … f=0.98974824`), and that is where
   `23_line_pitch` comes from on both documents that lost a check. A gap returned without keeping the
   page under budget buys a gap and pays a line pitch.
4. The 19 documents that did not move are a clean control: `cellGrowPinnedTw` correctly describes the
   growth on them, so an arm aimed at the growth itself has a 19-document base to be measured on.

Evidence: `FINDINGS/22DEC-FOOTERGAP-PAYS-A-GROWTH-THAT-IS-NOT-THERE-AND-THE-FOOT-IS-184PT-HIGH-22DEC-fixer.md`.

## The run in numbers

| | |
|---|---|
| Stage | **B** — both refusal counts 0, `pending.py` is the work |
| Rows taken | **1** (`open:balance-sheet-and-profit-loss`) — attempt 1 (the arm) and attempt 2 (the diagnosis) |
| Rows closed | **0** |
| Attempts | **1**, recorded `reverted`, moved 0 of 47, Google 0 |
| Patches in hand / landed | 0 / 0 |
| Documents measured in Google this run | **21** — the arm's own blast radius, all of it |
| Documents that got worse | 0 landed — the 2 that lost a check were reverted with the arm |
| Sub-agents deployed | **0** — the question was answered by the engine's debug print and one Drive measurement; spending one would have been a spend with nothing to show |
| Gate | `regress.py --check` **PASS**, full corpus, both formats, engine `bd92cc904b0c3beb` |

## The txt half

| | |
|:--|:--|
| Measured | **2026-12-22 17:30** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

The .txt product is at 233 of 244 and is not optional: `pending.py` lists each failing .txt document
as kind `txt` and those are worked with the .txt writer, not the docx engine. None was taken this run.

## Timing

| | |
|:--|:--|
| Slot window | 16:05 → 16:40 · 35 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 38 |
| Longest silence | **16.3 min** — from 16:07:17, after `attempt.py: recording an attempt` |
| Silences over 2 min | 4 |
| Time with no tool call | **28 min of 35 = 81%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `###` |
| fix - diagnose and change the engine | **16 min** | `############` |
| measure or build - a conversion, screen or compile writes no beacon | **6 min** | `####` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 21 min, last heartbeat`
- `open:form16-part-b -> reverted`
- `heartbeat from a run that does not hold fixer: gverify: measuring the last 3 documents through Google`

## Second step on the same row: the answer the last run asked for

The 21 Dec handoff asked the next run to say whether this row's residual is **lines or pitch**. It cost
one Drive round trip (`gcheck.py --tag fix22dec-bsp-diagnose --suffix bspdiag1 --keep`) and no engine
change, and the answer is neither:

| | source | Google |
|---|---|---|
| text lines, whole document | **173** | **173** |
| page 1 dy, top line → last body line | — | **-1.0 → +27.9** |
| page 2 dy, top line → last body line | — | **-39.9 → -11.5** |
| page 1 / page 2 footer at y 811.4 | — | **-175.6 / -181.6** |

The line count is identical and every body line is within 28 pt. **The whole catastrophic run is the
footer**, and the row is three mechanisms, not one: the foot at -180 pt (the shave, refuted above), the
continuation page's 40 pt dropped top gap, and 0.35 pt a line of loose pitch. That is why attempt 1
cleared 120 of the 184 pt and still failed — a gap shave cannot fix a page whose pitch is loose, and
paying the gap without the pitch makes the page overrun and engages the AUTO rewrite, which is where
`23_line_pitch` came from.

## What remains

184 pending rows in `pending.py`'s order; row 1 is at attempt 3 of 3 with all three of its mechanisms
now separated and measured, and `HANDOFF.md` says to pay them in the order pitch → top gap → foot.
Google 21 of 244 clean, LibreOffice 70 of 244; both need 243.
