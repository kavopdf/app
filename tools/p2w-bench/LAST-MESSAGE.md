# P2W Fixer - Run Report

**26 Dec 2026 · slot 20:01 → running IST · 34 min**


## Stage

**Stage B - the frozen rows.** The two refusal counts that decide it, from `gverify.py --report`:

| | |
|:--|:--|
| Google refused (page count) | **0 of 244** |
| LibreOffice refused (page count) | **0 of 244** |

So the gate is the frozen snapshot: `snapshot.py` reads **68 frozen, 8 still open** after this run
(9 before it), and `classpick.py` still refuses with PENDING FIRST. Stage C is not open.

| | |
|:--|:--|
| Google clean | **28 of 244** (engine 658d89848a3cca19) |
| LibreOffice clean | **75 of 244**, 0 refused |
| .txt clean | **241 of 244**, 3 failing |
| Patches in hand | **0** - the one engine arm built this run was refused by `regress.py --check` and reverted |
| Rows closed | **1** of the 9 open frozen rows: `defect-group-big:margin` reached 10/10 and is SKIPPED at its limit |
| Attempts | **1** - `defect-group-big:margin` attempt **10/10** (reverted) |
| What remains | 8 frozen rows: chars-missing, column, encoding, field, font, table, image, stamp |
| Subagents | **2**, both read-only, both answered the question they were given |


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 658d89848a3cca19 |
| Age of that measurement | 179 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 123 documents |

## Progress

| Check-instances passing | **9820** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **819** |
| Kept attempts vs documents clean | **42** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries defeA-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | gate watermark: 8 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-121.97%** — mean 6.71 → 14.90 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 20:27 | **reverted** | None/None | ATTEMPT 10/10 (26 Dec, this run) - THE OFF-CENTRE CENTRED LINE IN A SUBSTITUTED FACE, PLACED BY w:ind. The landed 07 Dec construct (DocxWriter.flowFromBox, the p.align==1 branch) places a line by indent only when it is centred ON THE PAPER (/centre - pageWidth/2/ <= 2 pt). A line centred inside a ba |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## Why nothing moved, in this run's own words

The row was already out of levers before the attempt: a read-only sub-agent read all nine of the
row's prior attempts and the `47_margins` check itself and found that all 42 documents still failing
`47_margins` in Google also fail `18_displacement` or `43_within_10pt_x` - so after the three landed
margin constructs (sz>=8 border inset, the i>0 lead-tab stop, the page-centred indent) there is no
document left on which `47_margins` is an independent defect. The one construct never touched was the
off-centre centred line in a substituted face; this run spent the row's last attempt measuring it.

It was not inert: on `332_bom_on_drawing` it gained `47_margins` and `60_text_column_right_edge`
(44/47 -> 45/47 in Google, LibreOffice unchanged at 45/47) and lost `61_blank_not_filled` - ink drawn
into a region the source shows blank is the price of dropping `w:jc center` on that line.
`regress.py --check` refused the commit on exactly that, and no document gets worse, so the arm was
reverted.

So the row did not get a document clean, and could not: it closed the only way it had left - its
tenth attempt - and the gate snapshot went from 9 open frozen rows to 8.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-26 17:36** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **241** (98.8%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-01` | is there ONE untried evidence-backed engine lever fo | 20:34 | 20:35 | 1 min |
| `defeB-02` | which open frozen row has an untried lever, and does | 20:34 | 20:35 | 1 min |

## Timing

| | |
|:--|:--|
| Slot window | 20:01 → running · 34 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 32 |
| Longest silence | **21.3 min** — from 20:05:49, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **29 min of 34 = 85%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **11 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **21 min** | `##############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 143. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 143 item(s) you can close - run pending.py and take them in its order before the class below. defect-group-big:chars-missing (3/10): build the scoped wps:txbx text hoist from FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch with the hoistable stamp flag; take the Google verdict on the same documents (gcheck) before regress.py --check so the LO-proxy allowance at regress.py:1734-1743 can fire

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

### What the two subagents found

1. `defeA-01` - is there ONE untried, evidence-backed engine lever for `47_margins` on
   `defect-group-big:margin`? **No** - all 42 Google `47_margins` failures also fail
   `18_displacement` or `43_within_10pt_x`; the only untouched construct is the off-centre centred
   line, which this run then measured. `FINDINGS/26DEC-AGENT-MARGIN-NEXT-LEVER-THE-LEVER-SPACE-IS-CLOSED-26DEC-agent.md`
2. `defeB-02` - which open frozen row has an untried lever, and does any row close by measurement
   already in the stores? **`defect-group-big:chars-missing`** (7/10) is the only row with an untried
   engine lever (a per-line placement test inside the hoist flush; base patch
   `FINDINGS/26DEC-HOIST-ARM-ATTEMPT7-RECONSTRUCTED.patch`, applies clean at HEAD). No row closes by
   measurement - the only 0-of-244 own checks are the vacuous ones (encoding, image, stamp).
   `defect-group-big:stamp` is NOT closable on the gate's rules: a kept attempt is not a closed row
   and `35_rotation` still fails on 2 of 244.
   `FINDINGS/26DEC-AGENT-FROZEN-ROWS-NEXT-ATTEMPT-AND-CLOSABILITY-26DEC-agent.md`

State left in the tree: `DocxWriter.java` at HEAD, engine `658d89848a3cca19` rebuilt, corpus 244/244
reconverted, both `gverify` records restored, `regress.py --check` PASS, `gverify.py --report`
google 28 / LO 75 / refused 0 of 244 both gates, `selfcheck.py --save` clean (219 tools, 0 broken).
