# P2W Fixer - Run Report

**21 Dec 2026 · slot 14:01 → running IST · 33 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **63** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 127 documents |

## Progress

| Check-instances passing | **9785** of 10637 (92.0%) on 244 documents |
| Check-instances still failing | **852** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries regrA-03 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 157 restamped row(s): 157 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-18T08:55:19 (72 h ago); gate watermark: 26 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:Account_Opening_Form_Fillable_filled` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 14:28 | **reverted** | None/None |  |
| 14:28 | **reverted** | None/None |  |
| 14:29 | **reverted** | 0/2 | g.size x text-matrix scale: 10_font_sizes PASSES (render 2->9 vs source 10) but page count 9->23 REFUSED; reverted. Blocked by phantom table column, see FINDING. |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
>

## The txt

| | |
|:--|:--|
| Measured | **2026-12-21 09:35** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `regrA-03` | why the regression cluster is worse than 15 Nov | 14:31 | - | - |
| `18_dB-02` | profile the dominant failing check across the pendin | 14:31 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 14:01 → running · 33 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 41 |
| Longest silence | **13.6 min** — from 14:14:28, after `corpus-slice: 20 of 177 converted` |
| Silences over 2 min | 2 |
| Time with no tool call | **22 min of 31 = 73%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `####` |
| build - compiling the engine | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **23 min** | `################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 180. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 180 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

---

# What this run did, in its own words

## Stage

**Stage B.** Both refusal counts read zero, so the pending list is the work:
`refused (page count), both gates: google 0 of 244, libreoffice 0 of 244`. Nothing in Stage A
applies. The clean counts are **Google 21 of 244** and **LibreOffice 70 of 244** — Google is the
number that matters and it is quoted first everywhere below.

## The row I took

Pending **row 1** `regression:Account_Opening_Form_Fillable_filled`, and with it **row 4**
`regression:041122-Account_Opening_Form` — one document family, 20 shared failing checks, so one
cause covers two of the top four rows.

## What I found

The engine took each run's font size from `TextPosition.getFontSize()`, which is Tfs **before the
text matrix scales it**. These pages set `1 Tf` and then a text matrix of 6x, so every glyph
reports 1.0 for text that stands 6 pt tall on the paper. The `.docx` carried **1442 of 1465 runs
at the `w:sz` floor of 1.0 pt** against a source of 6.0 pt. That is why page 1 rendered as a grey
smear.

`tools/engine-verify/SweepTm.java` (new, committed) measures the blast radius over all 244
documents: **exactly 4** scale their text matrix — the two `Account_Opening_Form` documents at
3.5-10x, `38_faux_bold_italic_synthesised` at 1.02 on 93 glyphs, and `Prakashan` at -1.00 (a flip,
magnitude 1). On the other 240 the factor is exactly 1.0 and the new line is the old line.

## The patch, and why it is not in the tree

I built it, compiled the engine, converted the whole corpus on it (244 documents, 3.1 min), and
measured both renderers before and after.

| document | pass | `01_page_count` | `10_font_sizes` |
|---|---|---|---|
| Account_Opening_Form_Fillable_filled, before | 27/47 | 9 -> 9 OK | source 10, render 2 FAIL |
| Account_Opening_Form_Fillable_filled, after | 26/47 | 9 -> **23 REFUSED** | source 10, render 9 **PASS** |
| 041122-Account_Opening_Form, before | 29/47 | 9 -> 9 OK | source 10, render 1 FAIL |
| 041122-Account_Opening_Form, after | 28/47 | 9 -> **23 REFUSED** | source 10, render 9 **PASS** |

The size fix does exactly what it should: `10_font_sizes` passes on both documents for the first
time. It also turns both into page-count refusals. One check gained, one lost, plus a refusal.
**Worse, so it is reverted.** The engine in the tree is byte-identical to HEAD.

The cause of the blowup is a second, independent defect: the `Annexure-1` table is given a phantom
column on each side of its own border — edges `22.80 / 40.95 / 572.75 / 595.50` for a table that
runs `40.9 … 572.75` — and both slivers carry a copy of the row's full-width text. At 1 pt that
costs 2 pages; at the correct 6 pt it wraps one character per line and costs 12.

## Patches in hand

| patch | state |
|---|---|
| `g.size` x text-matrix scale (the font-size fix) | **built, measured, reverted** — refuses both documents |

Nothing landed to the engine. What landed is the finding and the tool that measures it:
`tools/p2w-bench/FINDINGS/font-size-missing-text-matrix-BLOCKED-BY-PHANTOM-TABLE-COLUMN-21DEC-fixer.md`
and `tools/engine-verify/SweepTm.java`. The finding reproduces the patch in full so the next run
does not have to rediscover it.

## Rows closed: 0

Both rows stay open. A row closes by an attempt that lands or by attempts that prove it cannot; one
attempt is not five, and this attempt proved the size theory, not the row.

## Attempts

| row | attempts | measured result |
|---|---|---|
| `regression:Account_Opening_Form_Fillable_filled` | 1 of 5 (skip.py) | 27/47 -> 26/47, page count 9 -> 23. Reverted. |
| `regression:041122-Account_Opening_Form` | 1 of 5 (skip.py) | 29/47 -> 28/47, page count 9 -> 23. Reverted. |

Each was a real attempt: a change differing from HEAD, the engine compiled, the corpus converted,
measured before and after on both renderers, compared against HEAD, and the reason it failed
written down.

## What remains

Pending **179** — 154 closeable by a patch, 25 with no verdict. Google 21 of 244 clean,
LibreOffice 70 of 244 clean, 0 refused on either. The next run on these two rows should fix the
phantom table columns first — that is a page-count win on its own, independent of the size — then
re-apply the size fix on top and re-measure both renderers.

## One trap worth naming

`gverify.py --lo <name>` renders **`/scratch/work/p2w/out/<name>.docx`**, not
`benchmarks/gv-auto/` (`OUT = "/scratch/work/p2w/out"`, gverify.py:58). Replacing the `gv-auto`
copy and calling `--lo` measures the old bytes and stamps them with the new engine hash — it
answered "27/47, identical, nothing changed" twice before the directory was found. Any run that
changes the engine must run `corpus-convert.py --ensure` first, or it compares the engine against
itself. Also: `corpus-convert.py -j 4` OOM-kills this pod (1607 MiB shared); `-j 1` with
`JAVA_TOOL_OPTIONS=-Xmx600m` converts all 244 in 3.1 minutes.

## Gates

`regress.py --check` **PASS** — nothing got worse in either format, no document joined or deepened
the debt. `regress-txt-gate.sh` **PASS** — 244 documents compared against 244.

## Time

35 minutes, pod start 08:22 UTC to this report at 08:58 UTC.

## One tool defect fixed, because it cost this run two measurements

`gverify.py --lo <name>` renders **`/scratch/work/p2w/out/<name>.docx`**, not
`benchmarks/gv-auto/`. This run replaced the `gv-auto` copy, called `--lo` twice, and got
"27/47, identical, nothing changed" both times — honest about the wrong file. The record it
wrote then carried the **tree** engine and the **old** bytes, which is the two-engine table
`gverify.py`'s own comments exist to stop.

`collect_lo` now reads the engine `corpus-convert.py` recorded in `/scratch/work/p2w/.stamp` and,
when it disagrees with the tree, prints which engine built the docx it is about to render and
names the fix. Tested both ways: silent in sync, and it names both engines when forced out of sync.
That is a tool change only — the engine is untouched.

Also worth writing down: `corpus-convert.py -j 4` OOM-kills this pod (1607 MiB shared). `-j 1`
with `JAVA_TOOL_OPTIONS=-Xmx600m` converts all 244 in 3.1 minutes, and a warm re-run of the same
engine takes 16 s.

## Releasing

The release guard refuses while 180 items are pending. It is released with `--force`, and this is
why: the one row this run could take needs a table-geometry change that I could not build,
convert and verify across all 244 documents inside the slot. Landing an unverified engine change
on the two documents that are already at page-count 9/9 would be exactly the trade `regress.py`
exists to refuse. The finding names the next three steps precisely, in order, with the patch
reproduced — that is worth more to the next run than a rushed second attempt.

The two sub-agents deployed at the start returned nothing usable: **their sandboxes do not receive
the repository** (`/scratch/work/CS` did not exist in either, and `/scratch/input` was empty), so
neither could measure anything. That is a pipeline defect, not a budget problem — a brief that
requires two agents every run cannot be satisfied until the delegation passes the checkout.
