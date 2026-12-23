# p2w fixer — 23 Dec 2026 · slot 06:56 → running IST · 30 min

## Stage

**STAGE B.** The two refusal counts that decide the stage, read from `gverify.py --report`:

    Google       refused 0 of 244
    LibreOffice  refused 0 of 244

Both zero, so Stage A is clear. `pending.py` printed 170 rows at the claim, so Stage B is the work,
and `classpick.py` refused with exit 3 "PENDING FIRST" — the mechanism agreed with the reading.

## Clean counts, Google first

| measurement | value |
|---|---|
| **Documents clean in Google** | **27** |
| Clean across **all** engines | **27** of 244 |
| **Documents clean in LibreOffice** | **71** on the engine in the tree, **71** across all engines, 0 refused |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 121 documents |
| **Fixed - Google, every applicable check** | **27** of the **241** re-measured on this engine |
| Fixed - LibreOffice proxy | 10 of the 243 compared |
| Google refused (page count) | 0 |
| LibreOffice refused (page count) | 0 |

The clean count on this engine is **27** in Google and **71** in LibreOffice, both read from `gverify.py --report` at the end of the run.

The pending list rose 170 → 216 during the run and **that is measurement catching up, not damage**:
at the claim 5 documents were not built on this pod and 35 rows carried no verdict; by the end all
244 are built and rows that could not be scored are now scored and listed. `regress.py --check`
passed on the full corpus at every commit ("PASS - nothing got worse in both formats"), and
`selfcheck.py --save` exited 0.

## Patches in hand, and which one landed

**Landed — 3 commits from `eeba597`:**

1. `910b16490` — `tools/p2w-bench/18disp_rank1.py` no longer dies on the store schema. `store` was a
   hard subscript on `rec["displacement"]`, a key `gverify.collect()` writes only when the check
   carried a per-check detail (`gverify.py:847`); measured today **0 of 244** records carry it as a
   top-level dict, so the tool raised `KeyError` before doing any work. It is the only instrument that
   fits `18_displacement`, the class owning 130 pending rows — it could not run at all before this.
2. `77d2a1703` — the finding below, and the attempts ledger.
3. `eeba597ea` — run state, plus the refreshed charter header.

**Not landed: no engine patch.** Said plainly, as required.

## The attempt

**1 attempt, on the class `18_displacement` — recorded attempt 43, outcome `reverted`, moved 0,
completed 0, Google 0.**

It was the attempt `FIXER-BRIEF.md:2151` demands — run the census and read `rewindWho`:

    -Dp2w.census=<file> -Dp2w.debugFlow=1, engine 64b0ff96fafdab9b, seven solo documents

Every page of all seven returned **`rewind=0`, `rewindWorst=0.00`, `rewindWho` empty**, and `overTw`
**negative** on every page (proof document `flowTw=16228 budgetTw=16836 overTw=-608`; the others
−4316, −1490, −1556, −856, −267, −371). The flow never moves up the page and no page overruns its
budget, so there is no writer to name. **The standing rewind hypothesis is falsified for this class.**

I then verified the check's own semantics in `verify_google.py:6366-6406` instead of trusting them:
`tol = min(max(0.35*size, 1.5), 4.5)`, `budget = max(2, ceil(5% of runs))`, tail factor `2.0`, and
`ds = google_baseline − our_baseline` with **no registration step**.

**Why no engine patch landed.** The one candidate the evidence produced is `SPACER_SPEND_FRAC`
0.70 → 1.00 at `DocxWriter.java:160`, safe by construction (`:9213-9221`: `before + line` still equals
`spacerTw` to the twip, so Word and LibreOffice cannot regress). It is **already measured per document
on 131 documents** in `FINDINGS/SPACER-SPEND-100-PER-DOCUMENT-20DEC-fixer.csv`:

    arm better      3 documents   (each +1 check)
    arm worse       7 documents   (041122-Account_Opening_Form, 373_leave_application_form,
                                  390_wide_data_appendix, Account_Opening_Form_Fillable_filled,
                                  eway-bill, script-devanagari-heavy-08, script-tamil-01)
    unchanged     121 documents

And `med_dy` falls on 97 of the 131 (median 15.80 → 14.10) while the product gets worse. Landing it
would have regressed seven documents to move an instrument. Recorded as rejected.

**Rows closed: 0.** One class attempt, measured, no document became clean.

## Document moves this run

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| Document-moves this run | **0** — 1 attempt(s), 0 kept |

## The .txt half

| | |
|:--|:--|
| Measured | **2026-12-23 07:24** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **235** (96.3%) |
| Failing at least one check | **9** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

The .txt half was not worked this run; it stands at 235 of 244 and is recorded here because the
third line of the goal is not optional.

## Timing

| | |
|:--|:--|
| Slot window | 06:56 → running · 30 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from |
| Tool beats | 57 |
| Longest silence | **11.5 min** — from 07:09:46, after `corpus-slice: 2 of 2 converted` |
| Silences over 2 min | 2 |
| Time with no tool call | **16 min of 28 = 56%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **11 min** | `########` |
| build - compiling the engine | **6 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **11 min** | `#########` |

## Stage D — the pipeline itself

`selfcheck.py` at the start: **211 tools, 188 start, 16 raise**. I took the one that blocked the most
work — `18disp_rank1.py`, the only instrument for the class owning 130 rows — and fixed it.

Revert leg after my commits: `selfcheck.py --save` exited **0**. Nothing that was working is broken;
`classify.py` moved from BROKEN to FIXED and `18disp_rank1.py` no longer raises.

`report.py` also flagged a real defect in its own self-check — the charter header at the top of
`FIXER-BRIEF.md` was stale: it carried a clean count from an older, smaller store than the one the
tools now read. That is the first file every run reads, so a stale number there is a defect, not a
typo. `charter.py --write` refreshed it from the live stores. The self-check disagreement is gone.

## Sub-agents: 2 deployed, and what each found

1. **Check semantics.** Independently described the same mechanism I then verified myself in
   `verify_google.py` — tolerance clamp, 5 % budget, 2× tail, no registration. Its corpus figures were
   **not used**: I opened the stored record myself and `displacement` is `null` there, so only what I
   read in the source is reported.
2. **Engine-side cause.** Ranked the constructs that produce vertical placement and named
   `SPACER_SPEND_FRAC` with the exact edit. Its sign claim (Google draws `w:line` at 1.70×) contradicts
   the code's own documented 21.6 % measurement at `DocxWriter.java:9196`; I acted on neither. What
   settled it was the existing 131-document measurement, which rejects the arm whichever law holds.

## What remains, and next in order

- **216 pending rows**, 188 closeable by a patch.
- `18_displacement`: 130 of the original 170 rows, 40 of them failing it and nothing else. The
  class-level row is now parked by the skip rule at 43 attempts, but **every one of those documents is
  still in `pending.py`** — verified this run: `313_power_of_attorney`, `415_inline_images`,
  `370_offer_letter`, `341_shipping_manifest` are all still listed. Only the class row is parked.
- Next, in order: (1) carry "rewindWho is empty on 7 of 7 solo documents" beside
  `FIXER-BRIEF.md:2151` so no run spends itself there again; (2) store the per-page
  `n_out / budget / worst_over_tolerance` that `verify_google.py:6393` already computes and
  `gverify.collect()` throws away — that is the number that separates a near miss from a moved page;
  (3) `docpick.py --next` named `report-2col-table-spanning-both-columns` as proof document this run,
  and `pending.py` row 189 already closes that row as a `regression-proxy` whose `share5` rise is a
  LibreOffice artefact — `docpick.py` should not offer a proxy row as proof.
