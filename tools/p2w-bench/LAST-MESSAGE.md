# P2W Fixer - Run Report

**30 Dec 2026 · slot 14:07 → 14:45 IST · 37 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **40** |
| **Clean - every check offered, derived by truthnow.py** | **40** of 244 |
| Engine the count describes | 7bea03028c7a2966 |
| Age of that measurement | 72 min |
| Clean across **all** engines | **40** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **76** on the engine in the tree, **76** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **50** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 103 documents |

## Progress

| Check-instances passing | **9913** of 10639 (93.2%) on 244 documents |
| Check-instances still failing | **726** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **40** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **40** of those 40 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify-lo: 6 row(s) on an older engine, queued for re-measure (238 current: 238 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-27T11:38:06 (70 h ago) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.69%** — mean 6.71 → 14.68 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **40** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 14:44 | **reverted** | 6/244 | attempt 70 (30 Dec): widen the box-exact arm scope from no-anchored-shape to no-anchored-TEXT (228 of 244 carry a wp:anchor, all page-relative, only 52 carry anchored text). Build 1 (both arms): 9 docxml moved, LO checkbox-blank-05 42/42 -> 39/42 (Arial arm) -> Arial arm back to anchor-free. Build 2 |


## This run

**Stage C is open and this run did not work a document class. It repaired the picker that
chooses one.**

Stage A clear: **Google refused 0 of 244, LibreOffice refused 0 of 244** (`gverify.py --report`,
both gates). Stage B clear: `snapshot.py` prints "the snapshot is CLEAR - the gate is open".
`.txt` 243 of 244 clean (1 failing: `Prakashan_Print_Fidelity_Handbook`, `t01_word_accuracy`).

**The picker was naming a class that cannot finish a document.** `classpick.py` answered
`suggest: 51_field_values` - one document (`Account_Opening_Form_Fillable_filled`) that fails **23
checks**, so no fix of that class can ever make it clean - while **50 documents fail exactly one
check and it is `18_displacement`** (measured from the store: 50 of 244 records with
`failed == ["18_displacement"]`).

### Patches in hand, and which landed

Three, all Stage D, all committed and pushed to `main`:

1. **`classpick._solo_counts()` read the engine stamp, not the bytes** (commit `108dde9ab`).
   It filtered records on `v['engine'] == .stamp['engine']` and answered `{}` on a pod whose store
   is 244 of 244 current - `gverify.py --report` prints "244 of 244 current" the same minute,
   because a record is also current when its `word/document.xml` hash is the one this build emits
   (`gverify._record_current`). Only 1 of the 244 rows carries the tree's engine string. So the
   completion value of every class read 0 and `by_expected_fixes` scored them on kept-rate alone.
   Measured after the fix: SOLO `{}` -> `{'18_displacement': 50}`, and the ranking becomes
   `18_displacement` 12.27, then `51_field_values` 0.23, `47_margins` 0.20.
2. **`classpick.exhausted()` counted reversions across a landed attempt** (same commit).
   `18_displacement`'s last five attempts are `[kept(moved 18), reverted, reverted, reverted,
   kept]` - three reversions, then attempt 69 LANDED at 13:59 today (415_inline_images 41/42 ->
   42/42, Google clean 39 -> 40). The tail rule read the three reversions and called the class
   spent. Reversions are now counted after the most recent kept/partial. The stale 25 Nov
   `18_displacement` exhaustion is overturned in `ROTATION.json` (its own overturn condition: one
   measured attempt that moves a document under this class on the current engine - attempts 65 and
   69 both did) and the docx rotation is set to `18_displacement`.
3. **`classpick.attempts_for()` compared mixed date formats as strings** (commit `671542084`).
   9 of 655 history records carry "30 Dec 04:27" instead of "2026-12-30 04:27"; 5 of them compare
   GREATER than an ISO `since`, so `attempts_for('18_displacement', '2026-12-30 15:05')` returned 1
   where the truth is 0, and `_pick`'s open-LEAD loop read that phantom row as a lead. Normalised
   before the compare; measured after: `attempts_for(...) = 0`.

`classpick.py` now answers `suggest: 18_displacement` (196 documents, .docx). `regress.py --check`
PASS on every commit; `selfcheck.py`: 221 tools, 0 raise.

**No document became clean this run, and no class attempt was made.** The attempt budget went to
the picker: the class the gate named could not finish a document, and the class that can was
hidden behind two state defects.

### Rows closed, attempts

- Frozen Stage B rows open: **0** (snapshot CLEAR since the 07 Dec freeze).
- Class attempts on a document row this run: **0**. Stage D fixes: **3**, each measured before and
  after and committed.
- `.txt` half: 243 of 244, at the goal; nothing taken.

### What remains

`18_displacement` - 50 documents one check away, 196 documents fail it. The 30 Dec census
(`FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md`) and this run's
sub-agent agree: the class is not one mechanism, the tail clause fails on its own on 47 of 50, and
the only construct that ever cleared a solo-18 document (the linebox arm) costs 29 LibreOffice
checks. The one family never built is the horizontal rule carried BETWEEN `w:tr` rows (26 of 51 in
blast radius) - untried, negative prior.

### How long the run took

Claimed 14:17 IST, reported 16:35 IST - about 2h 18m. The slot record above is the 12:02-claim
run's: it released at 14:45 IST after attempt 70, which superseded this run's claim. The commits
are on `main` regardless.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-30 14:24** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

Two deployed, both answered.

- **`0G2KF2HFN59WKRCZJ7FCAJQVNB` - the 50 one-check-away documents: staircase or block offset?**
  **Not a per-row staircase.** Across the 50, `med_dy` has median **10.2 pt** (range -11.9 to
  27.1); 47 of 50 have `|med_dy|` above the largest run tolerance (4.5 pt). `worst_dy` per table row
  runs 0.38-17.4 pt (median 3.88); only 3 of 47 table-bearing documents land in a 0.5-1.0 pt/row
  band. 47 of 50 carry a top-level `w:tbl`; 3 have no table at all and still fail. Classes: 4
  median-near-0 with an outlier tail, 12 uniform block offset, 34 mixed. **A construct that removes
  a 0.75 pt/row drift leaves them failing**: `worst_over_tolerance` > 2 on 47 of 50 (median 12.8,
  max 199.6) and `n_out` exceeds the summed budget on 49 of 50 (3,798 of 4,502 matched runs out,
  total budget 253). Table at `/scratch/input/18dis50.csv`.
- **`0DBRW759359HH9AVG3C5TJYC6D` - the classpick `since` filter.** Found the 9 non-ISO `at`
  records, 5 wrongly inside and 4 wrongly outside every `since` window, and that the phantom row is
  read as an open LEAD. That is patch 3 above.

## Timing

| | |
|:--|:--|
| Slot window | 14:07 → 14:45 · 37 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 28 |
| Longest silence | **21.2 min** — from 14:23:01, after `p2w.py: scoring Account_Opening_Form_Fillabl (6 in this pass)` |
| Silences over 2 min | 3 |
| Time with no tool call | **32 min of 37 = 87%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| fix - diagnose and change the engine | **21 min** | `############` |
| measure or build - a conversion, screen or compile writes no beacon | **15 min** | `#########` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 112 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 112 item(s) you can close - run pending.py and take them in its order before the class below. Stage C. 47_margins: three of the four lead-tab guards (!ctx.inColumn, p.align==0, i==0 floor) are now MEASURED to exclude 0 of 244 docxml (FINDINGS/30DEC-47_MARGINS-THREE-OF-THE-FOUR-GUARDS-EXCLUDE-NOTHING-MEASURED-30DEC-fixer.md) - do not re-run them; the only unprobed guard is tickStopTw<0 (needs the tick stop and the lead tab merged into one w:tabs). 18_displacement: the insideH three-term arm (26 solo documents, FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md). Do not retry trHeight tuning, footer parts, or the wrap-charge family.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
