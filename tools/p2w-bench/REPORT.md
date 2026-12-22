# Fixer report - 2026-12-22 08:54

```
# P2W Fixer - Run Report

**22 Dec 2026 · slot 08:54 → running IST · 30 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 127 documents |

## Progress

| Check-instances passing | **9740** of 10590 (92.0%) on 243 documents |
| Check-instances still failing | **850** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       0 clean of 28 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       0 clean of 29 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Restamp proof | 154 restamped row(s): 154 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-18T08:55:19 (91 h ago); gate watermark: 24 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> No document became clean this run, and the reason is not that the lever was missing — it is that the
> lever is wider than one run's evidence can authorise.
>
> `18_displacement` fails on 217 of 244 documents and is the ONLY failing check on 47 of them. This run
> found the construct behind it and proved it on one document, in Google, with a same-run control:
> the writer emits body paragraphs as `w:line="13" w:lineRule="exact"`, a 13-twip line box that
> LibreOffice honours and Google does not. Google lays its own 1.18 em box, so every body baseline sits
> 1.18*size below where the page drew it and the error accumulates down the page. Declaring Google's own
> box and giving the same twips back to the gap that places each line moved 415_inline_images from
> 40/42 to 41/42 in Google, cleared 18_displacement, and left LibreOffice at 41/42 on both arms.
>
> That is one document. The same paragraphs number 8 002 across 164 of the 244 documents. The commit gate
> refused the writer-side version for exactly the right reason - "An unmeasured change is not a pass" -
> and this run had no full Google pass left after four corpus conversions. So the change is committed as
> a gated patch, built, and proven content-identical when off (243 of 244 document.xml hashes match the
> stored verdicts), and the tree is reverted to the engine the table describes.
>
> The honest summary: the run built the corpus that 59 documents were missing from, and it turned the
> largest class in the corpus from "unknown cause" into a measured, reproduced, one-line arithmetic
> defect with a switch and a guard. It did not land it, because landing it needs a measurement this run
> could not finish.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-22 05:34** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 08:54 → running · 30 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 33 |
| Longest silence | **14.5 min** — from 09:00:23, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **17 min of 24 = 70%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `####` |
| build - compiling the engine | **4 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **14 min** | `#############` |
| other - not attributed to a tool | **1 min** | `##` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 32 min, last heartbeat`
- `stage B: diagnosing 18_displacement drift on the 47 one-check docs`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 175. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 175 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

## This run, in its own words

**Stage B. Google refused 0, LibreOffice refused 0 — Stage A was already closed when the slot was
claimed. Google clean 21 of 243, LibreOffice clean 70 of 243. Pending 175.**

**One patch built, measured, REVERTED. None landed. No document became clean and no refusal count
moved.** The patch was a `regression-subpixel` clause in `pending.py` — close a `[regression]` row
when five identities hold (share10, median_pt, max_pt, text_recall, pages) and the extra ink is
monotone in the closer bands. It passed `regress.py --check` and moved **no row**:

```
git stash push -- tools/p2w-bench/pending.py ; pending.py --json  ->  count 175  proxy 55  all 230
git stash pop                ; pending.py --json                  ->  count 175  proxy 55  all 230
same pair on a --depth 1 clone                                    ->  count 175  proxy 55  all 230
```

The four rows it found were already closed by `pending.py`'s own verdict comparison, so the clause was
redundant and was reverted rather than committed. Recorded here because a patch that cannot be
committed is a finding, not a success.

**Done and kept: the corpus is built on this pod, 244 of 244 `.docx`.** It was not when the run
started — `gverify.py --report` opened with `NOT BUILT HERE: 48 of 244`, so 48 verdicts could not be
compared to a document at all. `corpus-convert.py --ensure` converted 244 in 3.2 min on engine
`bd92cc904b0c3beb`, and every number above is taken after that.

**The one structural fact, and it is the whole of Stage B: 47 documents fail exactly one check, and
for all 47 that check is `18_displacement`.** No other check has even one document one-away. Of the
47, **41 sit LOW** (positive `med_dy`), `med_dy` median +10.10 pt, range −11.10 … +33.10 pt, and the
magnitude grows with the number of runs on the page — an error charged once per line.

**The load-bearing correction: the charge law written in `DocxWriter.java:288-292` does not describe
Google.** Two committed Google exports of `415_base_control` lay **12.649 pt for a declared 0.65 pt**
(a floor near 1.15 em, `LINE_FACTOR`) and **13.000 pt for a declared 13.000 pt** (honoured exactly).
The comment's `0.069 em` floor and its quadratic in `size` are both wrong, so every arm built on that
arithmetic was built on the wrong renderer. The next run's first move is the measurement the 20 Dec
decomposition could not make — **declared pitch against the source's own baselines, on all 47** — which
is now a local computation because the corpus is on this pod.

**`18_displacement` is OPEN, not skipped.** `skip.py --status` prints `OPEN 18_displacement attempts
40/10`; the 22 Dec `:10` finding's "SKIPPED at its 3-attempt limit" does not reproduce on this tree,
and a run that believed it would have concluded the whole of Stage B was closed to it.

Four findings committed with this report: this run's Stage B finding, the dead-ends brief for the top
25 pending rows, the first-8 regression-row verdict table, and its CSV.
