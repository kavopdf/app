# P2W Fixer - Run Report

**21 Dec 2026 · slot 21:55 → 23:02 IST · 1h 07m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 127 documents |

## Stage, and the two refusal counts that decide it

**STAGE B — pending zero, still nothing new.** Read this run, not remembered:

    refused (page count), both gates: google 0 of 244, libreoffice 0 of 244
    pending 176

Stage A is satisfied (both refusals zero); the pending list is not empty, so the work is its rows in
its own order and no new class may be taken.

## What this run changed before it changed anything else: the corpus was not built

The clone arrived with **59 of 244 verdicts carrying a `word/document.xml` hash whose `.docx` was not
on the pod**, so `--report` answered over 199 documents and `pending.py` printed 185 rows, 57 of them
"with no verdict". `corpus-convert.py --ensure -j 6` built the corpus for the engine in the tree (244
converted in 3.0 min). The numbers moved without a document being touched:

| | before | after |
|---|---:|---:|
| Google verified | 199 of 244 | **244 of 244** |
| pending | 185 | **177** |
| closeable by a patch | 128 | **152** |
| with no verdict | 57 | **25** |

A measurement gap closed - not a document fixed, and reported as what it is.

## The patch in hand, and why it landed dormant

**`tools/p2w-bench/linebox.py`**, the fifth post-pass: wired into `corpus-convert.py` at all three
conversion paths, into `measure1.py`, and listed in `regress.py`'s `BUILD_INPUTS`. It landed
**DORMANT** (`P2W_LINEBOX=1`); unset, every document is byte-identical and `regress.py --check` prints
PASS on the full corpus.

The mechanism it was built on is measured, not assumed: the emitter writes each text line as an exact
line box whose height is a residual (`before="387" line="13"` for two 11 pt lines whose source
baselines are 20.00 pt apart, so `387 + 13 = 400 tw = 20.0 pt`). LibreOffice honours it to the twip.
**Google charges the box a floor of 1.15 x the font size.** One live Google render per arm on
`415_inline_images`, same source and engine:

| arm | line 1 dy | line 2 dy | `18_displacement` | `verify_google.py --docx` |
|---|---:|---:|---|---|
| control (the tree) | +11.68 | +23.69 | FAIL, 2 of 2 runs out | **41/42 FAIL** |
| this pass | **-0.32** | **-0.31** | **PASS, 0 of 2** | **42/42 PASS** |

It did not land because the LibreOffice leg was measured on the **whole corpus**, both forms of the
arm, on a copy of each already-built `.docx` scored with `benchmarks/p2w.py measure_doc` against the
baseline `share5` in `RANKING.csv`:

| arm | changed | measured | BETTER | WORSE | IDENTICAL |
|---|---:|---:|---:|---:|---:|
| tier 1 + tier 2 (as built) | 135 | 134 | 25 | **78** | 31 |
| tier 1 only (no margin change) | 135 | 134 | 21 | **76** | 37 |

Worst: `371_experience_certificate` 0.00 -> 79.90, `script-mixed-indian-07` 13.37 -> 88.87,
`05_round_company_seal_curved_text` 0.78 -> 54.76, `413_tagged_pdf_actualtext` 0.38 -> 98.63,
`script-devanagari-heavy-08` 1.69 -> 93.04. The transform's premise - the baseline sits at the box's
bottom edge, so `before' + L' == before + L` is neutral - holds in Google, which is why the 415 render
is clean, and does not hold in LibreOffice, which is why 76 of the 134 documents measured move.

Finding: `FINDINGS/21DEC-THE-LINE-BOX-FLOOR-IS-1-15X-THE-FONT-SIZE-AND-THE-ARM-IS-NOT-LO-NEUTRAL-21DEC-fixer.md`.

### The narrowing, measured after the first report was written

The first LO result had a **code defect** behind part of it: the pass raised the box unconditionally
and clamped the payment at whatever `before` held, so a paragraph with `before="0"` kept the bigger
box and pushed everything below it down. A third form was built and measured on the whole corpus -
raise the box only where `before` can pay the whole surplus, and leave every other paragraph alone:

| form | changed | measured | BETTER | WORSE | IDENTICAL | worst loss |
|---|---:|---:|---:|---:|---:|---|
| tier 1 + tier 2 | 135 | 134 | 25 | 78 | 31 | 0.00 -> 79.90 |
| tier 1 only, clamped | 135 | 134 | 21 | 76 | 37 | 0.38 -> 98.63 |
| **payable only** | 112 | 111 | 21 | **53** | 37 | 19.50 -> 34.17 |

The catastrophic losses are gone and 21 documents still improve, but it is still not landable. The
residual is now one measured constant: two LibreOffice renders of `415_inline_images` show that
LibreOffice advanced a declared 253-twip line box by **205 twips**, i.e. **LibreOffice clamps an exact
line box to about 0.93 x the font size while Google floors it at 1.15 x**. The two renderers disagree
about the same property in opposite directions, and one number cannot satisfy both. Pinning LO's clamp
per size is a single-document measurement and it is what the next run should do first.


## Rows closed, and the attempts on them

* **`regression:05_round_company_seal_curved_text`** (pending row 1) - attempt **5 of 5**, now skipped
  by the rule. Measured on it: control 0.78, tier 1 **0.78** (exactly neutral), tier 2 **54.76**.
* **`open:415_inline_images`** - the document the mechanism was proven on: 41/42 -> 42/42 in Google
  with the arm, but the arm is dormant so the document in the tree is unchanged and the row is not
  closed. `skip.py` refused to record against it ("not one of the 36 rows the gate is waiting on").
* `attempt.py --class 18_displacement` was refused: **PENDING FIRST** - the class is skipped at 36
  attempts.

**Rows closed: 0.** Attempt budgets consumed: 1 (row 1).



## Progress

| Check-instances passing | **9785** of 10637 (92.0%) on 244 documents |
| Check-instances still failing | **852** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 1 deployed vs no FINDINGS filename carries pendExplore-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 155 restamped row(s): 155 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-18T08:55:19 (81 h ago); gate watermark: 25 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 22:19 | **reverted** | None/None |  |

## Why nothing moved, in this run's own words

> Both refusal counts read zero on both renderers before this slot opened, so the stage was B and the
> work was `pending.py`'s list. The list's own first thing pointed at `18_displacement`: 157 documents
> fail it, 47 fail nothing else, and clearing it alone is 21 -> 68 clean. The two arms already in the
> tree for that class move a table (`rowgap.py`, closed at corpus scale) or a row height (`w:trHeight`,
> refuted), so this run looked for a construct that moves neither.
>
> It found one, and proved it in Google: the emitter writes each text line as an exact line box whose
> height is a residual, LibreOffice honours it to the twip, and **Google charges the box a floor of
> 1.15 x the font size**. One live Google render per arm on `415_inline_images`: `18_displacement`
> +11.68/+23.69 pt -> -0.32/-0.31 pt, `verify_google.py --docx` 41/42 FAIL -> 42/42 PASS.
>
> It could not be landed. On the whole corpus, both forms of the arm move 76-78 of the 134 documents
> they change, by up to 98 points: `371_experience_certificate` 0.00 -> 79.90, `413_tagged_pdf_actualtext`
> 0.38 -> 98.63, `script-devanagari-heavy-08` 1.69 -> 93.04. The transform's premise - that the baseline
> sits at the box's bottom edge, so growing the box and shrinking the gap is neutral - holds in Google
> and does not hold in LibreOffice. Tier 2 (the top-margin debt) is the whole certificate damage; tier 1
> alone is worse on the scripts and the tagged-PDF forms.
>
> So nothing became clean because the construct that carries the mechanism was measured and refuted on
> the renderer that was already correct. The mechanism is kept, dormant, with both renderers' numbers in
> the finding; the next move it names is `w:position`, the only paragraph property that moves a run
> inside an unchanged box.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-21 22:33** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pendExplore-01` | ranked the 177 pending rows by failing check and nam | 23:02 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 21:55 → 23:02 · 1h 07m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 30 |
| Longest silence | **16.3 min** — from 22:45:45, after `report: writing the full report from report.py` |
| Silences over 2 min | 7 |
| Time with no tool call | **61 min of 66 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `###` |
| build - compiling the engine | **4 min** | `##` |
| fix - diagnose and change the engine | **7 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **32 min** | `##############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 177. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 177 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
