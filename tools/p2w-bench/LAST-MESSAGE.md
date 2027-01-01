# P2W Fixer - Run Report

**01 Jan 2027 · slot 08:02 → running IST · 58 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **46** |
| **Clean - every check offered, derived by truthnow.py** | **46** of 244 |
| Engine the count describes | 0bb317f05f7da4c8 |
| Age of that measurement | 579 min |
| Clean across **all** engines | **46** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **80** on the engine in the tree, **80** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **46** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9923** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **716** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **46** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **46** of those 46 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 8.4 h ago vs nothing re-measures it on a schedule |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (112 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.38%** — mean 6.71 → 14.26 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **46** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 08:57 | **reverted** | 11/None | attempt 112 (1 Jan, this run): THE TABLE SPACER'S REMAINDER IN AN AUTO LINE, NOT AN EXACT ONE. Measured in Google first on a synthetic probe (release p2w-probe-spacerauto-01jan, tools/p2w-bench/probe-spacer-auto.py): an EXACT line is charged max(2.65 pt, 2.29 x declared) - the 2.65 pt floor IS the e |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Attempt 111 built the narrowing attempt 109's own finding named as untried - the DejaVuSans auto
> box ceilinged at the written w:line HEAD already declares (240 twips, size <= 9.76 pt) - and the
> ceiling did not close the refusal direction: Google refused 0 -> 1 on 300_prescription_rx while
> clean stayed 46.
>
> What the measurement proved: the refusal is not the page's declared height growing above 240. The
> construct rewrites 300_prescription_rx's 25 auto paragraphs (w:line="240" auto) as w:before="79"
> w:line="189" exact, so spacingTw reads 268 twips where HEAD read before'+240 - the sum MOVES in
> either direction, and the squeeze that kept the sheet at one page stops firing. A scope that
> holds the declared page sum FIXED (before + line as HEAD wrote it) is the untried one.
>
> No document became clean in Google; LibreOffice went 80 -> 81 on the secondary renderer only,
> which does not pay for a primary refusal.
>
>
>
>
>
>
> Accounts share 6% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2027-01-01 00:38** - 8.4 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 08:02 → running · 58 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 33 |
| Longest silence | **33.5 min** — from 08:21:10, after `Stage C open (0 refusals, snapshot clear). Diagnosing 18_displacement:` |
| Silences over 2 min | 3 |
| Time with no tool call | **51 min of 55 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `##` |
| fix - diagnose and change the engine | **36 min** | `##############` |
| measure or build - a conversion, screen or compile writes no beacon | **14 min** | `######` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 106 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. 18_displacement: the cell Google-box arm is refuted (attempt 100, 16 docx moved, all 16 measured in Google: 0 clean, 2 checks gained, 3 lost, med_dy worse on 12 of 16) - do not re-widen DocxWriter's googleBoxTw arm past ctx.autoPage. NEW LAW measured by sub-agent B this round (its finding file is not in the repository; the measurement is quoted here): Google lays a table row at max(w:trHeight, cell content) + the border strokes and in a cell it IGNORES w:line, charging w:before + its own box; eway-bill's 27.1 pt = ~+12.1 pt of exact-line spacer over-charge + ~+9 pt of 0.5 pt border strokes over 18 ruled rows - 7 pt rung, and NOT row pitch. The border stroke is a renderer disagreement (LibreOffice charges 0) so it cannot come out of w:trHeight without shortening LibreOffice's row. The build-time proxy for the attempt-98 face-box predicate does NOT exist (sub-agent A, same round, no finding file in the repository).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*


---

# WHAT THIS RUN DID

## STAGE

**STAGE C — new document fixing.** The two refusal counts that decide it read **Google refused 0 of
244, LibreOffice refused 0 of 244**, and `snapshot.py` says the frozen queue is CLEAR (68 frozen,
0 still open, 106 deferred). Stage A and Stage B are both done; the gate is open.

| | count |
|---|---|
| Google clean (primary) | **46 of 244** |
| LibreOffice clean (secondary) | **80 of 244** |
| .txt clean | 243 of 244 |
| Google refused (page count) | **0 of 244** |
| LibreOffice refused (page count) | **0 of 244** |
| snapshot (Stage B gate) | CLEAR — 0 of 68 frozen rows still open |

Class taken: **18_displacement** (189 documents name it; 46 documents fail ONLY it). `classpick.py`
suggested it and said it is the only class in the .docx half with a document its check alone can
finish.

## PATCHES IN HAND

| # | construct | landed? |
|---|---|---|
| 112 | the table spacer's remainder in an AUTO `w:line` | **REFUTED, reverted** |

**What attempt 112 did.** Measured in Google first, on a synthetic probe
(`tools/p2w-bench/probe-spacer-auto.py`, release `p2w-probe-spacerauto-01jan`): an EXACT line is
charged `max(2.65 pt, 2.29 x declared)` — the 2.65 pt **floor is the whole excess** — while an AUTO
line is charged `(w:line/240) x 2.65 pt` with **no floor**. LibreOffice ignores `w:line` under
`lineRule=auto` and lays the natural box, **1.35 pt** for the `sz=2` spacer paragraph. So the
spacer is emitted `before = spacerTw - 27`, `line = 27`, `lineRule=auto`: LibreOffice lays
`before + 1.35 = spacerTw` to the twip (neutral by construction), Google lays `spacerTw - 1.05`
instead of `spacerTw + 2.54`, and `before + line` is still `spacerTw` so `spacingTw()` and the
page's own sum do not move — the failure attempt 111 died on.

**Measured on the whole corpus in Google** (engine b4d08bdae029e243, 131 of 244 `word/document.xml`
moved, all 131 measured, release `p2w-att112-spacerauto-01jan`, suffix `att112spacer`):

    Google clean    46 -> 48        refused 0 -> 0        LibreOffice 80 (unchanged)
    GAINED clean    362_price_list_dense 41/42 -> 42/42,
                    68_journal_wide_table_spanning 40/42 -> 42/42
    LOST clean      0
    22 documents lost ONE check (21 of them 59_shape_anchor)

`regress.py --check` **REFUSED** it: "22 document(s) fail MORE of Google's 42 checks". Reverted —
`DocxWriter.java` and both stores restored from git, engine 0bb317f05f7da4c8 rebuilt, 244/244
reconverted, `gverify --report` 244 verified / 46 clean / 0 refused, `regress.py --check` PASS.

**Why it fails.** The rock is the shape anchor. Every loser carries drawings (306 95, 314 79,
322 77, 325 74, 326 88, 342 37, 344 58, 374 24, 375 456, 390 400); the gainers carry 0 and 14. Same
rock attempts 90 and 99 hit from different constructs. The one narrowing the data supports is
**zero drawings**, which keeps `362_price_list_dense` alone (+1 clean) — not built: one document for
a full build/convert/measure cycle, and the class needs 240.

Finding: `FINDINGS/01JAN-ATT112-SPACER-AUTO-LINE-REFUTED-ON-59_shape_anchor-01JAN-fixer.md`.

## ROWS CLOSED

Stage B is CLEAR, so no frozen row is owed. **0 frozen rows closed; 0 opened.**
Attempt 112 recorded on `18_displacement` — `outcome reverted, moved 11, completed 2`.
`18_displacement` now stands at 111 recorded attempts.

## ATTEMPTS

1 attempt this run, on **18_displacement** (attempt 112). One class, one construct, measured before
and after on the full corpus in Google.

## SUB-AGENTS — 2 deployed, both read-only

| # | question | what it found |
|---|---|---|
| 1 | Where does the offset of the 46 solo-18 documents come from? | A **constant whole-page shift on 26 of 46**, accumulation down the page on 10. A model of Google's charge built from the .docx declarations reproduces the measured dy *gradient* (slope 1.000, R² = 1.00 on four documents, ≥ 0.90 on 17 of 42) but not the *level* (Pearson r = 0.30; the residual is not the chain above the first table, r = −0.07). Named the table spacer as the largest single term. → `ATT112-OFFSET-ORIGIN.md` |
| 2 | Is the `18_displacement` check itself measuring the wrong thing? | **The check is sound, the offset is real.** dy is baseline-to-baseline, matching is a distance-ordered 1:1 assignment, the tolerance reads the SOURCE span size, and the same .docx rendered by LibreOffice passes on 13 of the 46. One named defect at `verify_google.py:6268` (the exact-text pass has no distance ceiling) which cannot drive these 46. → `ATT112-CHECK-AUDIT.md` |

## WHAT REMAINS

* 198 documents still fail at least one check in Google; 46 of them fail only `18_displacement`.
* The class is blocked on **59_shape_anchor**, not on the offset: any construct that moves flow text
  relative to page-anchored shapes costs a check on the 22 shape-carrying solo-18 documents. Further
  `18_displacement` work must be scoped to documents with **zero drawings** or it dies there.
* Two new instruments committed: `tools/p2w-bench/probe-spacer-auto.py` (the Google spacer charge
  probe) and `tools/p2w-bench/gprobe.py` (a one-document Drive render that stamps no verdict).
* `selfcheck.py` 221 tools, 0 raise; `selfcheck.py --save` after the revert — nothing to revert.

## RUN

About **95 minutes**, 07:58–09:32 IST. Beacons sent at start and mid-run. Slot released at the end.
