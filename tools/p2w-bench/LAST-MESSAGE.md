# Fixer report - 2026-12-28 18:05

```
# P2W Fixer - Run Report

**28 Dec 2026 · slot 17:22 → running IST · 28 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **30** |
| **Clean - every check offered, derived by truthnow.py** | **30** of 244 |
| Engine the count describes | 2adf93eb9e144e04 |
| Age of that measurement | 756 min |
| Clean across **all** engines | **30** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **53** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 110 documents |

## Progress

| Check-instances passing | **9862** of 10639 (92.7%) on 244 documents |
| Check-instances still failing | **777** |
| Kept attempts vs documents clean | **48** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **30** of those 0 were scored on the check code in the tree (sha1:7f52ee3e2); the other -30 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (25 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.08%** — mean 6.71 → 14.91 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **30** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 17:51 | **reverted** | None/None | measured the suggested class's document set from txt/RANKING-TXT.csv: 0 rows fail t12_word_invention - the only failing rows are 2 on t01_word_accuracy. The class existed only in the 25 Dec txt/DEFECT-CLASSES-TXT.md (stale since 26 Dec). Root cause: restamp_txt.py --apply writes RANKING-TXT.csv and  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
> Nothing became clean this run because the one arm I built was refused by a gate, not by Google.
>
> The arm was the textbox hoist - the 12:58 run's own lead - given the two things that run said it
> needed: a page-level fit rule (a page that does not fit with its hoists is rewritten with every box
> left anchored) and, after two sub-agents read the code, the run's own face and colour preserved and
> Google's line excess charged for a hoisted line. With those in, the measurement came back clean on
> the primary renderer: two documents gained Google checks, none lost one, no page went to a second
> sheet, and both losses and both refusals of the earlier form disappeared. What stopped it was the
> LibreOffice pixel proxy: two of the moved documents scored worse there, and the docx gate refuses a
> table that got worse, whatever Google did. That is the gate doing its job and I reverted.
>
> The next run should take the same arm and ask the one question this run could not answer: why does
> a hoisted line score worse on the LibreOffice proxy on those two documents. The hoisted line is
> placed by the flow's own pitch to the previous line rather than by the box's own top, which is the
> most likely reason and is checkable on the two documents alone.
>
>
> Nothing moved in the clean count because this run's patch is a pipeline one (the gate was
> pointing at a class skip.py had closed) and it touched no engine code. The run that follows
> now gets an honest suggestion: `51_field_values` on the .docx half and `t12_word_invention` on
> the .txt half, instead of two rows the ledger had already closed. The blocker on the clean
> count is unchanged and is named above: 18_displacement, skipped, holds all 53 one-check-away
> documents.
>
> Accounts share 6% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-28 14:31** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `TXT-STRUCTURE-CLEAN-COUNT` | Explore | 17:45 | - | not recorded |
| `GOOGLE-STORE-CURRENCY` | Explore | 17:45 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 17:22 → running · 28 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 80 |
| Longest silence | **13.7 min** — from 17:37:13, after `committed the txt class-table staleness fix; picking the class for an ` |
| Silences over 2 min | 1 |
| Time with no tool call | **13 min of 28 = 49%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **14 min** | `######################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 130. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 130 item(s) you can close - run pending.py and take them in its order before the class below. STAGE C: new document fixing, target 243 of 244 clean on Google and LibreOffice and .txt. Google clean 30 of 244. The sub-agent census of benchmarks/gverify/*.json (FINDINGS/28DEC-AGENT-STAGE-C-TARGETS-18_DISPLACEMENT-SOLE-FAILURE-ON-53-OF-244-28DEC-agent.md): 18_displacement fails 206 of 244 and is the ONLY failing check on 53 documents (Google clean 30 -> 83 if cleared); no other check is the sole failure on even one document. 51 documents fail exactly two checks. 18_displacement is PARKED at 43 attempts (state skipped) and the second sub-agent found NO untried google-safe lever on the 53 (all construct families measured and refused; w:position is on google_safe IGNORED). classpick.py suggests 04_chars_missing (open lead). PENDING FIRST is still the live list: 133 rows, deferred, not blocking. Also open: the ratchet row for 51_field_values (kept, 2/243 moved, never ratcheted at corpus scale).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
```

## What this run did (Stage D - the pipeline; one attempt, on a class with no document in it)

**Stage C is open**: Google refused 0 of 244, LibreOffice refused 0 of 244, snapshot CLEAR (68
frozen, 0 still open). The class the gate named was a class with no document in it.

**Attempt 1 (recorded on `t12_word_invention`, the class classpick.py suggested).** Measured its
document set from `txt/RANKING-TXT.csv`: ZERO rows fail t12_word_invention - the only failing rows
are 2 on t01_word_accuracy. The class existed only in the 25 Dec `txt/DEFECT-CLASSES-TXT.md`, stale
since the CSV moved on 26 Dec (Prakashan t12 FAIL->PASS). Root cause: `restamp_txt.py --apply` is
the one supported writer of that CSV and never ran `classify_txt.py`. **Fixed in `3b0d175d0`**:
the four .txt records regenerated (244 scored, 2 failing) and restamp_txt.py now refreshes them
after the write. 0 documents in the class, 0 moved.

**Second fix, `46a15d2d1` - `truth.py` called a current Google store stale.** It read only the
engine stamp and printed WARNING "this store is from an older engine". The store is current: 244
of 244 records carry the `word/document.xml` hash this build emits (3 by stamp, 241 by byte proof -
the rule `gverify.py --report` already applies, OWNERSHIP 4b). truth.py now counts that proof.

Also added four per-run state files to `tools/regressions-known.txt` (REPORT.md, LAST-MESSAGE.md,
ROUND.json, RUN.json) that `check-regressions.py` flagged on unmodified HEAD, so precommit passes.

**Patches in hand: 0 new. Landed: those two pipeline commits. Document rows closed: 0.**

## The .txt number, corrected

`242 of 244` is true of the twelve checks `verify_txt.py` scores and NOT of the sixteen the
project's own tools offer. `STRUCTURE-LAST.json` reads fail 25 (t15_page_width 21, t16_columns 4,
t18_structure 2); none of t15-t18 is in the scored universe, the gate or the ratchet. Under every
check offered the .txt clean count is at most 219 and most likely 218. Quote both, never the bare
242.

## Sub-agents (2 deployed, both answered, both filed in FINDINGS/)

| Agent | Question | What it found |
|---|---|---|
| `TXT-STRUCTURE-CLEAN-COUNT` | what is the honest .txt clean count under every check offered? | 242/244 is the 12-check number; 25 documents fail a structure check; the 16-check count is at most 219, most likely 218 |
| `GOOGLE-STORE-CURRENCY` | is the Google store current for the engine in the tree? | yes - 244 of 244 current by the word/document.xml byte proof (3 by stamp, 241 by byte proof), 30 clean; truth.py's WARNING was a false alarm |

## What remains

- 53 documents fail exactly ONE Google check and it is `18_displacement` in all 53 (clean 30 -> 83
  if cleared). 51 fail exactly two. No other check is the sole failure.
- .txt: 2 documents fail t01_word_accuracy (upstream in PdfToWord, not TxtWriter), 25 fail a
  structure check.
- Engine unchanged at `2adf93eb9e144e04`; corpus 244/244 at HEAD; `regress.py --check` PASS.

## How long the run took

Claimed 17:22 IST, released 18:05 IST - 43 minutes. Two commits, both pushed; precommit PASS
(only check-permissions could not run - no pyaxmlparser here); regress.py --check PASS.
