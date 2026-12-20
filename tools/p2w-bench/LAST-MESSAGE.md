# Fixer run — 20 Dec 2026 — slot 19:59 -> running IST

## Stage: **B** — pending zero. Refusals are already zero on both renderers.

    google  refused (page count):  0 of 244
    libreoffice refused:           0 of 244

So the only work available is the pending list, and it is not empty.

| | Google Docs (primary) | LibreOffice (secondary) |
|:--|--:|--:|
| pass **every** check offered | **21 of 244** | **70 of 244** |
| refused (page count) | 0 of 244 | 0 of 244 |
| measured on the engine in the tree (`52aee07e3fb0f26f`) | 244 of 244 | 244 of 244 |

`gverify.py --report`: `244 verified | 21 pass every check offered | 223 fail at least one | 0 refused`.
`gverify.py --matrix`: `LibreOffice : 70 of 244` / `Google Docs : 21 of 244`.
Pending: **184** rows (159 closeable by a patch, 25 with no verdict).

## Patches in hand

| patch | state |
|:--|:--|
| `pending.py` — print **every** failing check on a regression row, not the first four | **LANDED**, `c06d5c08f`, pushed |
| `06_rect_paid_stamp_red_transparent` — `w:before`-only arm (three values cut by the measured over-charge) | measured **37/42 → 39/42 in Google**, not landed — needs a full-corpus Google pass (below) |

**What the landed patch was worth, and how it was found.** Row 1 described its own defect as
`failing 04_chars_missing, 13_text_colours, 18_displacement, 35_rotation` — four checks. Its record,
`benchmarks/gverify/06_rect_paid_stamp_red_transparent.json`, carries **five**: the fifth is
`59_shape_anchor`, the one check nobody had looked at. The row string was built with
`", ".join(_failed[:4])`. Measured: **65 of the 244 Google records fail more than four checks**, so 65
rows were under-describing their defect. Fixed, `pending 184 → 184` (no row added or dropped),
`regress.py --check` **PASS**, google leg 244 of 244 on the tree engine.

## Rows closed: 0. Attempts: 1 recorded, on row 1.

Row: `regression:06_rect_paid_stamp_red_transparent` (pending row 1). Recorded as **lead**, and the
record says so plainly: **no engine source changed, nothing was built**, so it is not one of the five
things a real attempt has to be. The counter reads attempt 3 of 5.

Two Google renders of that document this run, through `probe-docx.sh`, nothing deleted, both Drive Docs
kept in the verify subfolder:

| | tree bytes | `w:before`-only arm |
|:--|--:|--:|
| Google | **37/42** | **39/42** |
| `18_displacement` | FAIL, `med_dy 10.6`, `n_out 101/108` | **PASS** |
| `59_shape_anchor` | FAIL | **PASS** |
| still failing | 5 checks | 3 (`04_chars_missing`, `13_text_colours`, `35_rotation`) |

The arm cut three `w:before` values by exactly the over-charge measured from the two renders — 96→60,
85→26, spacer 135→9, 221 twips (11.05 pt) in all — and moved the whole page from **+10.66 pt** to
**±0.4 pt** without touching a table, a cell, a row height or a line box.

What that proves, and what it stops the next run rebuilding:

* the table's own row pitch is **exact in both renders** (16.50 pt every row), so the cell-line-box arm
  (`DocxWriter.java:10417`), the `atLeast` row rung, the cell-wrap charge and `SPACER_SPEND_FRAC` are all
  **zero or near-zero** on this document — `SPACER_SPEND_FRAC 1.00` was already measured here on 20 Dec at
  `10.6 → 9.5`, gained 0, lost 0;
* the 10.66 pt enters **above** the table in three steps (+1.80, +2.94, +6.32) and is constant through
  every row;
* one of the three is provable without Google at all: paragraph 0 declares a line box of **9.20 pt for
  12 pt text (0.77 em)**, which no renderer draws.

Finding: `FINDINGS/20DEC-ROW1-THE-10.66PT-ENTERS-ABOVE-THE-TABLE-IN-THREE-STEPS-20DEC-fixer.md`.

## Why the arm is not landed

It is a corpus-wide change to every table that follows prose. 19 Dec and 20 Dec both measured that shape
trading one document for another (`19DEC-THE-ATLEAST-ROW-STAIRCASE…`: 4 worse, 7 better, refused), and the
hard rule of 19 Dec admits no trade. Landing it needs: build, convert all 244, diff the bytes, render
**every** changed document in Google, refuse on the first one that gains a check. This run did not have
that measurement, and does not claim it.

## What remains

184 pending rows, in `pending.py`'s order. Next run takes row 1 again, and its step 1 is now written down:
instrument the engine's box computation (`-Dp2w.debugFlow`) and compare its five boxes above this table
with the five measured here, rather than fitting a ratio to five points.

## How long this run took

Slot `19:59 -> running IST` — **12 minutes** at the moment this report was generated (report.py's own clock). One sub-agent deployed (an `Explore` pass on the
regression window, which ran inside the turn rather than in the background and cost 4 minutes). Two Google
renders. One commit landed and pushed.

## The one thing that must not be misread

The Google clean count did not move: **21 of 244 before this run, 21 of 244 after**. No document became
clean this run. What the run bought is a landed tool fix that stops 65 rows lying about their own defect,
and a measured lead that turns row 1 from "the table sits 10.66 pt low" into "the paragraph gap above the
table is 10.66 pt over, here are the three values and here is the arm that clears two checks".

---

## The .txt leg, and report.py's own tables, copied verbatim

The .txt side is not this stage's work but it is reported because the charter asks for both:
**244 scored, 233 clean, 11 failing** (`report.py`, measured 2026-12-20 18:05).

# P2W Fixer - Run Report

**20 Dec 2026 · slot 19:59 → running IST · 12 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 1 documents |
| 3 or more | 0 documents |

## Progress

| Check-instances passing | **9786** of 10638 (92.0%) on 244 documents |
| Check-instances still failing | **852** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify-lo engines: 1 engine over the 234 row(s) that are not this tree's document vs 10 row(s) are the tree's document and were measured for it; restamped rows: 172 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-18T08:55:19 (54 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **36** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-124.41%** — mean 6.71 → 15.07 |
| Regressions | **144** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **26** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:06_rect_paid_stamp_red_transparent` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 20:10 | **lead** | 0/42 | LEAD, not an attempt: no engine change, nothing built. Google render of the tree docx 37/42 reproduced the stored verdict. A hand-edited w:before-only docx (three values cut by the measured over-charg |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **2026-12-20 18:05** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `Expl-01` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 19:59 → running · 12 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 23 |
| Longest silence | **5.8 min** — from 20:00:04, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **8 min of 12 = 67%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `######` |
| fix - diagnose and change the engine | **2 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `##########` |
| record - attempt, handoff, class rows | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 184. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 184 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
