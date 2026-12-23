# Fixer report — 23 Dec 2026, slot 15:00 → running IST

## Stage, and the two numbers that decide it

**STAGE B.** Stage A is clear and is not what stops the work:

| gate | refused (page count) |
|---|---:|
| Google | **0 of 243** |
| LibreOffice | **0 of 244** |

Source: `python3 tools/p2w-bench/gverify.py --report` — *"refused (page count), both gates: google 0 of 243,
libreoffice 0 of 244"*.

Stage B is the frozen snapshot, not the live list:

    python3 tools/p2w-bench/snapshot.py
    snapshot taken 2026-12-07 17:06: 68 frozen, 23 still open, 130 deferred (added since)
    python3 tools/p2w-bench/classpick.py
    refused: PENDING FIRST: 12 frozen row(s) carry no attempt record

68 frozen · 23 open · **12 undecided** · 40 closed · 5 non-work · 130 deferred.

**One disagreement worth naming.** `report.py` prints *"gate watermark: 20 of 68 frozen row(s) still open"*
while `snapshot.py` prints **23**. `snapshot.py` owns the gate and `classpick.py` reads it, so 23 is the
number this run worked to; the two tools differ by 3 and nothing in this run reconciled them.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **27** |
| **Clean - every check offered, derived by truthnow.py** | **27** of 244 |
| Engine the count describes | 64b0ff96fafdab9b |
| Clean across **all** engines | **27** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| **1 check from clean** | **45** documents - one class fix finishes each outright |

Google is primary. LibreOffice is secondary and is not the same measurement: it calls 43 documents fine
that Google does not, and that gap moves with every engine.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-23 15:28** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

The four failures are `Prakashan_Print_Fidelity_Handbook`, `eq-inline-01`, `legal-pleading-us-02`,
`script-telugu-03`. **The .txt leg is 3 documents from its 243 target.**

## Patches in hand

**No engine patch landed. One tool was fixed.** A patch that cannot be committed this run is a finding,
not a success, so it is stated that way.

### Landed — `pending.py` could not print a queue at all

`_apply_skip()`'s "no skips" early return yielded **two** values while `main()` unpacks **three**:

    items, _n_skipped, _n_spent = _apply_skip(items)
    ValueError: not enough values to unpack (expected 3, got 2)

Hidden because `_skipped_ids()` is normally non-empty (59 records today), so the branch was never taken.
The moment the ledger could not be read — which happened this run — the empty skip set took it and
`pending.py` printed nothing. `snapshot.py` then fell back to `live = {}` and reported **57 frozen rows open
where the honest number is 23**, and `classpick.py`'s gate read the same broken payload. Now returns
`items, 0, 0`; both call sites checked (line 1776 slices `[:2]`, line 1844 wants three).

### A mistake of mine, and its repair

My first commit carried `tools/p2w-bench/ATTEMPTS.json` with **two unresolved git conflict markers** at line
2427, from a `git pull --rebase` that timed out earlier in the run. That corrupted ledger is what made
`_skipped_ids()` read empty and exposed the crash above. Both sides of the conflict were real records and
both were kept — the 15:11 arm's `text-position` measurement and mine — and the file is valid JSON at HEAD.
`regress.py --check` PASS, no marker anywhere in the tree.

### In hand, not landed — the `lineRule="exact"` hairline box

`18_displacement` is the **only** failing check on 44 documents. Three of them are 2-line pages that share one
signature, measured this run from the source PDF, the emitted `.docx` and the committed verdict:

    415_inline_images  source line gap 19.99 pt
                       declared 20.00 pt  (w:before=387tw + w:line=13 "exact" hairline 0.6485 pt)
                       Google renders 31.99 pt
    -> Google charges 12.64 pt = 1.149 em where the writer paid a hairline
    same page: w:pgMar top 261.5 pt vs source first text top 250.18 pt = 11.32 pt low

**Not landed, deliberately.** Neither renderer was re-rendered this run, so there is a measured *before* and
no *after*. An engine change on the primary renderer with no Google measurement of it is the failure this
pipeline has already paid for. `FINDINGS/23DEC-EXACT-RULE-HAIRLINE-CHARGED-AS-A-FULL-LINE-BOX-413-414-415-fixer.md`
names the one-document probe that decides it and its falsifier.

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 15:23 | **reverted** | None/None | 18_displacement mechanism on 413/414/415: `w:line=13` exact hairline charged by Google as a 1.149 em box, render gap 31.99 pt vs declared 20.00 pt, source 19.99 pt; plus a top margin 11.32 pt below the source's first text top |
| 15:23 | **reverted** | None/None | `legal-pleading-us-01`: 25 out-runs in an exact arithmetic progression, dy 3.54 → 7.67 over 24 lines = 0.1721 pt/line; `w:before=250tw` + `w:line=240 auto` means the writer charged 12.5 + 1.15 em and Google laid 12.5 + 11.328 = 23.828 pt. Patch 0002 in the group is stale, already applied at `DocxWriter.java:129-135` |

Both are recorded against frozen rows: `defect-group-big:gate` **2 of 10**,
`defect-group-big:text-position` **2 of 10**. **Undecided 13 → 12.** No row closed, because nothing landed.

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `stagA-01` | which of the 12 undecided frozen rows can actually be closed, and in what order | 15:41 | - | - |
| `txtcB-01` | is the txt leg at 149, 233 or something else, and which tool owns the true number | 15:41 | - | - |

**`stagA-01` found the thing that matters most this run:** *none* of the 12 undecided rows owns a check that
is a document's only failure. The store has exactly two solo-failing checks — `18_displacement` (44
documents) and `40_link_targets` (1) — and `18_displacement` belongs to `defect-group-big:gate`, a row that
is **already decided**. So Stage B is blocked by 12 rows that cannot make a Google document clean this cycle,
while the leverage waits one row outside that list. Of the 42 patch files across those 12 groups, **15 are
applied or superseded and 6 refuted or rejected in their own headers**; only `chars-missing`, `font` and
`column` hold an unapplied unrefuted engine patch. `audit`, `ledger` and `measurement` are pure
infrastructure and can only be exhausted.

**`txtcB-01` found a number that has been lying to every run.** `tools/p2w-bench/RANKING-TXT.csv` is a frozen
first-pass table over a **213**-document corpus and its own README says *"STALE. Do not read this file for
the txt state."* I read it first this run and quoted 64 failing `.txt` documents; the live store
`tools/p2w-bench/txt/RANKING-TXT.csv` has 244 rows and 4 failing. The brief's "233 with 11 failing" is a
past measurement of the same population under an older verifier, preserved in `txt/HISTORY-TXT.jsonl`
(244,233,11 → 244,235,9 → 244,239,5 → 244,240,4).

## Timing

| | |
|:--|:--|
| Slot window | 15:00 → running · 41 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 43 |
| Longest silence | **19.9 min** — from 15:04:22, after `claimed, gathering work` |
| Silences over 2 min | 2 |
| Time with no tool call | **31 min of 40 = 78%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **30 min** | `#################` |
| record - attempt, handoff, class rows | **1 min** | `#` |

## The pipeline itself

    python3 tools/p2w-bench/selfcheck.py --save
    tool(s) 219, start 197, do not start 0  (192 s)
    parse clean: all 219

0 broken tools (219 checked), so no revert was owed; `selfcheck.py --save` exited 0. The one real defect found this run
was `pending.py`'s two-value return, and it is fixed and pushed.

## Next run

Row 1 of the work is not a frozen row. `18_displacement` is the only check standing between 44 documents and
clean, and it has **two** measured mechanisms now separated: the per-face line-box residue of 0.0172 em
(0.1721 pt/line on `legal-pleading-us-01`) and the `exact`-rule hairline charged as a full 1.149 em box
(12.0 pt/line on `413`/`414`/`415`). The second is the larger by 70× and its probe costs one `.docx` edit and
one Drive round trip — the recipe is in `FINDINGS/60-JUSTIFY-PIN-REFUTED-IN-GOOGLE-28NOV-fixer.md` §6, four
tool calls per document. Do that before any corpus conversion.

And read `tools/p2w-bench/txt/RANKING-TXT.csv`, never the file one directory up.
