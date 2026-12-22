## Fixer 22 Dec · slot 12:24 -> running IST · STAGE B · Google 0 refused, LibreOffice 0 refused · 21 of 244 clean on Google, 70 of 244 on LibreOffice

**Stage A is finished. Refusals are zero on both renderers** — `gverify.py --report` prints
`refused (page count), both gates: google 0 of 244, libreoffice 0 of 244`, and all 244 rows carry a
page number, so none of them is merely unmeasured. That is the gate the user put first, and it is
closed.

So the work is Stage B, the pending list, and `pending.py` prints **177** — not zero, so no new
class was taken and `classpick.py` refused every one: *"PENDING FIRST: 32 item(s) you can close."*

**Clean, side by side, Google first:** Google Docs **21 of 244** pass every check offered;
LibreOffice **70 of 244**. Both on the engine in the tree (`bd92cc904b0c3beb`). The 49 documents
LibreOffice calls fine and Google does not are why Google is the number that matters.

## What I did — three attempts on row 1, all measured, none landable

Row 1 is `regression:52_one_cm_margin_wide_body`: share5 0.00 → 0.01, Google 40/42 failing
`18_displacement`. The commit that moved it (`4ea28cc4c`, 11 Dec) put the page into the `autoPage`
rewrite. I took three different approaches at it. **All three are now recorded, so the row stands
at 5 of 5 attempts.**

**Attempt 3 — the box.** The auto construct removes `AUTO_LINE_EM * size` from `w:before` while the
reader puts back its own line height, and the source says in its own comment that the two must be
equal. So I made the box a constant 240 twips. On that document it is a perfect repair — share5
0.01 → 0.00, share1 31.04 → 1.37, median 1.44 → 0.96 pt, its pre-regression numbers to the digit.
On the corpus it is a catastrophe: 243 documents measured, **145 worse, 34 better, 63 same**;
`48_form_coloured_border_coloured_values` 0.00 → 100.00, `boq-tender-bill-of-quantities` 2.01 →
72.02, `form16-part-b` 3.74 → 70.31. The cause is a misreading that is in the source as a comment:
`w:lineRule="auto"` does not mean 12 pt, it means the reader's line height for the face it
substitutes — `r*size`, which is exactly what `AUTO_LINE_EM` estimates. A 240-twip box is exact only
near 10.4 pt text; at 12 pt every line on a rewritten page grows 1.8 pt and it accumulates. The
comment at `DocxWriter.java:373-382` claiming the identity is exact at 240 for every size is false
for the branch it sits in, and it is still there.

**Attempt 4 — the page-first correction.** `-Dp2w.autoFirst=0`, dropping the one term in the branch
that does not cancel. Measured on the row: share5 0.01, share1 31.04, median 1.44 pt — identical to
HEAD to the digit. The term does not contribute on this page. Ruled out.

**Attempt 5 — the term that puts the page in the rewrite.** Dropping `cellUnpaidTw` from the
page-over test at `DocxWriter.java:2699` keeps a page whose flow fits on the exact line model. It
**fixes the row** — share5 0.01 → 0.00, share1 31.04 → 1.37, median 1.44 → 0.96 — and it is still
not landable: `370_offer_letter`, one of the two documents `4ea28cc4c` was landed for, goes
**6.14 → 8.58 (+2.44 share5)**. A 0.01 gain traded for a 2.44 loss is not a fix. The term is
load-bearing for 370 and damaging for 52, and that is now measured at both ends — which is the
useful thing this run produced for row 1: the boundary lies between the two documents, not at either
end of the switch.

Every engine change was reverted. The tree is at `bd92cc904b0c3beb`, the corpus is rebuilt and
stamped for it, and `regress.py --check` **PASS** — no document joined or deepened the debt.

## What landed: a full-corpus check that finally fits a run

Every one of those attempts needed the corpus measured to be falsified, and that is the check that
used to not fit a run: `p2w.py` measures one document at a time at ~19 s, so 243 documents are ~77
minutes against a 300 s command cap. Measured this run: **14 documents in 260 s sequentially against
114 in 245 s across three processes**; the corpus in **~8 minutes instead of ~77**.

`tools/p2w-bench/measure-parallel.py` shards `measure_doc` and writes `p2w.py`'s own
`DIST/<doc>.json` record, so `rank()`, `gate.py`, `regress.py` and `pending.py` read it without
knowing which process wrote it. Validated, because a faster instrument is not a better one: three
LibreOffice conversions sharing a profile could produce a wrong render, and a wrong render looks
exactly like a regression. Twelve documents drawn at random from `RANKING.csv` (share5 0.00 to
64.03), cached renders deleted, re-rendered by the tool: **12 of 12 matched to the digit.** The four
worst rows of the 145-row regression reproduced exactly when re-checked sequentially with fresh
renders — those numbers were the engine's, not the tool's.

**Patches in hand: 1** — the tool, validated, committed `4035fe7b4`, pushed. **Engine patches
landed: 0** — all three attempts were reverted by their own measurement. **Rows closed: 0.**
**Attempts: 3**, all on `regression:52_one_cm_margin_wide_body`, which now stands at 5 of 5.
**Documents worse in the tree: 0.**

## What remains

177 pending, 148 closeable by a patch, 0 blocked on a Google measurement. Row 1 is out of attempts
and has three ruled-out branches and one measured boundary: the pinned-growth term is the lever, and
the next run must find a scope between `52_one_cm_margin_wide_body` (wants the page written exact)
and `370_offer_letter` (needs the rewrite) — not switch it off. One document must not be read as a
pass: `Prakashan_Print_Fidelity_Handbook` has no measurement at all, `soffice` returns no render for
it twice on a fresh profile on every engine; it is pending row 2 and it is a MEASURE-ERROR row.
Also fixed: `charter.py --write`, because the charter every run reads first was stale (it said
"0 clean of 28 scored in Google", the store says 29) and report.py was flagging the disagreement.

**Run took about 2 hours** — claimed 12:24, released immediately after this message.


---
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

## Progress

| Check-instances passing | **9785** of 10637 (92.0%) on 244 documents |
| Check-instances still failing | **852** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries Regression bisec, Google check sur - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 154 restamped row(s): 154 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-18T08:55:19 (96 h ago); gate watermark: 21 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:52_one_cm_margin_wide_body` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 13:42 | **reverted** | 1/145 | autoBox=240 constant box in the auto line box. Fixed the row in isolation (share5 0.01->0.00, share1 31.04->1.37, the document's own pre-regression numbers) but broke the corpus: 145 documents worse, 48_form_coloured_border_coloured_values 0.00->100.00. Cause: lineRule=auto advances by the FACE line |
| 14:09 | **reverted** | 0/1 | Probe: -Dp2w.autoFirst=0, i.e. drop the page-first correction at DocxWriter.java:400-401, the one term in the auto branch that does not cancel. Measured on 52_one_cm_margin_wide_body: share5 0.01, share1 31.04, median 1.44 pt - identical to HEAD to the digit, so the term is not contributing on this  |
| 14:15 | **lead** | 0/1 | Probe: drop cellUnpaidTw from the page-over test at DocxWriter.java:2699, so a page whose FLOW fits stays on the exact line model. It FIXES the row - 52_one_cm_margin_wide_body share5 0.01 -> 0.00, share1 31.04 -> 1.37, median 1.44 -> 0.96, its pre-regression numbers - and it is not landable as it s |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>

## The txt

| | |
|:--|:--|
| Measured | **2026-12-22 10:28** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `Regression bisect on 52_one_cm_margin_wide_body` | Explore | 13:47 | - | not recorded |
| `Google check survey across 244 documents` | Explore | 13:47 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 12:24 → running · 1h 57m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 101 |
| Longest silence | **19.5 min** — from 13:22:13, after `relay: 115 of 243 measured on the patched engine` |
| Silences over 2 min | 15 |
| Time with no tool call | **95 min of 113 = 85%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `#` |
| build - compiling the engine | **24 min** | `#####` |
| fix - diagnose and change the engine | **31 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **48 min** | `##########` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 176. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 176 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
