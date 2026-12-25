# P2W Fixer — Run Report

**26 Dec 2026 · slot 01:55 → running IST · 20 min**

## Stage

**STAGE B.** Both refusal counts read **0** (`gverify.py --report`: "refused (page count), both
gates: google 0 of 244, libreoffice 0 of 244"), so Stage A is clear. `classpick.py` answers
`PENDING FIRST: 12 frozen row(s) still open` and the gate is `snapshot.py`: **68 frozen, 12 still
open, 135 deferred** — unchanged from the run before this one.

## The clean counts, side by side

| | |
|---|---:|
| Google — clean of 244 (every applicable check) | **28** |
| LibreOffice — clean of 244 | **75** |
| Google refused (page count) | **0** of 244 |
| LibreOffice refused (page count) | **0** of 244 |
| .txt — clean of 244 (`txt_gate.py --gate`) | **240** (4 failing) |

## What this run did — one measurement, no attempt

**`defect-group-big:field` — `51_field_values` fails on 3 of 244 and on none of them is a field
value lost.** Release `p2w-fieldprobe-26dec` held the three HEAD `.docx`;
`gcheck.py --tag p2w-fieldprobe-26dec --suffix fp26` scored 3 of 3, 0 refused, verdicts unchanged
(601_fillable_admission_form 38/42, checkbox-acroform-08 39/42,
Account_Opening_Form_Fillable_filled 24/47). The check's own stderr detail, read against the two
PDFs:

- 601: `category (ink=False text=False)` — the render carries `General` at y 341.6-358.4 where the
  source draws it inside the widget rect at y 244.9-265.5. Line pitch source 26.0 pt, render
  34.6 pt; the docx is `<w:spacing w:before="509" w:line="11" w:lineRule="exact"/>` — the
  flow-paragraph hairline construct (cluster 3, 63 documents).
- checkbox-acroform-08: `member_name`, `membership_no` — the render's `Sundar V. Raghavan` sits at
  the `membership_no` rect, one box lower.
- Account_Opening_Form_Fillable_filled: 28 answers (142 asked) `ink=True text=False`; its docx carries
  `w:sz w:val="2"` 1,585 times — the 1-pt font defect of the 041122 pair, refused in both
  renderers on font-row attempts 2 and 3.

So the field row has no field lever: its own check is downstream of `18_displacement` (skipped at
10/10) and of the 041122 font defect (refused). Written up in
`FINDINGS/26DEC-FIELD-51-FIELD-VALUES-THREE-FAILURES-ARE-DISPLACEMENT-NOT-LOST-VALUES-26DEC-fixer.md`.

## Attempts and rows closed

| | |
|---|---:|
| Attempts this run | **0** |
| Rows closed this run | **0** (12 frozen rows still open) |
| Patches in hand | **none** — no engine change is in the tree; engine is `108b18688a15b3fc` |
| Commits this run | 3 — the field finding + the 3 re-measured records, the two agent findings, this report |

No attempt was recorded: a measurement is not an attempt, and none of the twelve rows has a named
untried arm left (see the two agent reads below).

## Subagents — two, both read-only audits, both landed

| Agent | Question | What it found |
|---|---|---|
| `26DEC-closA-01` | is any of the 12 open frozen rows closable without a new attempt? | **none**: no own check is 0 of 244 (the four keyless rows encoding/audit/image/stamp are vacuous — no check id carries their key), and no row is at its attempt limit (highest header-footer 7/10). Nearest: field 3 of 244, font 10 of 244. |
| `26DEC-hairB-01` | was a "hairline floor" arm (keep `exact`, raise `w:line` to a normal value, cut `w:before` to keep the pitch) ever measured? | **yes, five times** — one doc 28 Nov, ten docs 16 Dec, full corpus 9 Dec, page counts 16 Dec, and 25 Dec as a default: 99 of 244 changed, 99 measured in Google, 0 refusals, **35 checks gained / 4 lost**, clean 28 → 29, reverted; the text-position row closed at 10/10. `HAIRLINE_EM` is `DocxWriter.java:288`, `hairlinePt` at `:6750` caps at 0.6485 pt, no minimum clamp. |

## What remains

12 frozen rows still open: chars-missing, column, encoding, field, font, table, audit, colour,
header-footer, image, margin, stamp. Every one of them has a recorded attempt history and none has
a named untried arm; they close only at their kind's limit (10 for defect-group-big, 6 for
defect-group) or by a change that lands.

---

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 108b18688a15b3fc |
| Age of that measurement | 9 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9818** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **821** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 202 restamped row(s): 202 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-23T20:42:18 (48 h ago); gate watermark: 12 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.70%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> Why nothing moved this run.
>
> I took the smallest own-check set among the twelve frozen rows - the field row, whose check
> `51_field_values` fails on the fewest documents - and asked the one question that decides whether
> that row can close by measurement: is a field value actually missing from the render? It is not.
> The value is in the Google export on every failing document; it is simply not inside the source
> rectangle any more, because the whole page flows differently there. On one document the paragraph
> is written as a pitch in `w:before` plus a sub-point "hairline" in `w:line` with `lineRule=exact`,
> and Google will not lay a sub-point exact line as the tiny value the writer asks for - so the
> pitch grows and every line, the field values among them, drifts down the page. On the other two
> documents it is the one-point font size defect of that pair, which has already been built and
> measured twice on the font row and refused in both renderers at both doses.
>
> So the field row has no field lever: its own check is downstream of a displacement construct that
> is already refuted in every form I or the two agents could find in the record. I did not spend an
> attempt pretending otherwise, and I did not record the measurement as an attempt - a measurement
> is not an attempt.
>
> What I would do differently: nothing on this row. The next run should not open the field group
> looking for a value to put back.
>
> What would have to be true for the next run to move a document: one of the twelve frozen rows
> needs a change that clears its own check on every document that fails it without losing a check
> anywhere else - and for the field row that means a fix to the hairline construct that does not
> cost the documents the auto-box and line-box arms already cost, or the row runs out its attempts
> and closes by its limit.

### The run before this one said

>

Accounts share 5% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-26 01:48** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `26DEC-closA-01 frozen-row closability audit` | Explore | 02:13 | - | not recorded |
| `26DEC-hairB-01 hairline floor arm audit` | Explore | 02:13 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 01:55 → running · 20 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 17 |
| Longest silence | **5.2 min** — from 01:58:41, after `claimed, reading state: Stage B, 12 frozen rows open` |
| Silences over 2 min | 2 |
| Time with no tool call | **9 min of 14 = 66%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `#######` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `########` |
| other - not attributed to a tool | **4 min** | `#######` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `Stage B: diagnosing 51_field_values on the 3 field-group docs`
- `Stage B: wrote the field-row diagnosis finding, committing`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 147. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 147 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

---

**26 Dec 2026 · slot 01:55 → running IST · 20 min**
