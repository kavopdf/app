# P2W Fixer - Run Report

**22 Dec 2026 · slot 11:20 → 12:06 IST · 45 min**

## Stage, and the arm this run carried

**STAGE B - pending.** Google refused **0** of 243 and LibreOffice refused **0** of 244 on the page
count, so no [page-count] row is the work; the pending list is. The corpus was **not built on this
pod** when the run started ("NOT BUILT HERE: 244 of 244"); it is built now - 244 PDFs fetched,
engine `bd92cc904b0c3beb` compiled, 244 `.docx` converted, stamp written - and every number below is
measured on it. Pending went **186 -> 177** over the run.

**The row taken: pending row 1, `regression:02_stamp_rotated_15deg_upleft`, attempt 5 of 5**, now
recorded as a **lead**. The source draws 2 runs at 15.0 degrees; the `.docx` carried **0 anchors with
an angle**, so `35_rotation` read kept **0 of 2** and the document sat at 37/42 in Google.
`stampBox` anchors every stamp with `rotDeg = 0f` and draws the tilt as an `a:custGeom`
parallelogram: the outline tilts, the words do not, and the anchor never says what the page drew.

**The change** - `patches/stamp-angle-in-xfrm-rot-22DEC.patch`, opt-in `-Dp2w.stampRot=1`: the box is
written as the frame's own rectangle with `<a:xfrm rot=lineAngle>` and each run is re-expressed in the
frame's axes, guarded to shallow tilts and to runs that do not start left of the frame.

**Measured, Google (primary), same source PDFs:** `02` 35_rotation kept 0/2 -> **2/2**, 37/42 ->
**38/42**; **10 documents gain `35_rotation`, 0 checks lost, 0 angles invented**; 67 of 244
`word/document.xml` bodies change and 177 are byte-identical.

**Measured, LibreOffice, same engine, both paths:** 9 documents gain it;
`15_stamp_on_scanned_page` goes **41/42 -> 40/42** (`43_within_10pt_x`, `59_shape_anchor`).
LibreOffice ignores `<a:xfrm rot>`, so the text lands in the frame's axes unrotated - one construct
cannot place the text in both renderers. The angle guard restores `03` (38/44) and `04` (39/42).

**Patches in hand: 1. Landed as an engine change: 0. Landed as a finding + patch: 1.** See
`FINDINGS/22DEC-STAMP-ANGLE-IN-XFRM-ROT-22DEC-relay.md`. The default build emits the same bytes (all
244 hashes equal `benchmarks/DOCX-HASHES.json`), but the gate refuses a moved engine fingerprint with
no number behind it and 244 Google re-measures are ~65 minutes, so the arm ships as a patch.
`regress.py --check` on the committed tree reads **PASS**.

**Row 2 (Prakashan) got a diagnostic, not an attempt:** Google 28/47, missing **10,160 characters**,
and **12,042 of the document's 356,054 characters sit in its 349 `w:txbxContent` boxes** - the two
numbers are one population. Written up with the deciding probe in
`FINDINGS/22DEC-PRAKASHAN-THE-MISSING-TEXT-IS-THE-349-TEXTBOXES-22DEC-relay.md`.


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 126 documents |

## Progress

| Check-instances passing | **9741** of 10590 (92.0%) on 243 documents |
| Check-instances still failing | **849** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - subagents: 3 deployed vs no FINDINGS filename carries corpA-02, regrA-04 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       0 clean of 28 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       0 clean of 29 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Restamp proof | 154 restamped row(s): 154 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-18T08:55:19 (94 h ago); gate watermark: 22 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `02_stamp_rotated_15deg_upleft` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 12:00 | **lead** | 10/244 | stamp angle written in a:xfrm rot instead of a custGeom parallelogram: 35_rotation kept 0/2 -> 2/2 on this document (Google 37/42 -> 38/42); 10 documents +1 check in Google, 0 lost; LO loses 2 checks on 15_stamp_on_scanned_page (41/42 -> 40/42, same engine) so the arm ships as patches/stamp-angle-in |
| 12:04 | **reverted** | 0/244 | ARM 2 (stamp angle in a:xfrm rot), refuted guard: every run must fit the frame's own rectangle. Built and measured: 7 of the 12 gains fell back to the old path - 01, 02, 03, 04, 11, 15 and one of 08's four runs - because a stamp's ink legitimately overhangs its frame. Narrowed to the left edge only. |
| 12:04 | **reverted** | 0/244 | ARM 3 (stamp angle in a:xfrm rot), refuted guard: the frame's outline must be a rectangle. Built and measured: 10 of the 12 documents fell back to the old path - nearly every stamp frame here is a merged freeform - so the guard excluded the population it was meant to protect. Reverted. |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said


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
| `corpA-02` | how to build the converted corpus on a fresh pod fro | 12:02 | - | - |
| `regrA-04` | every attempt already recorded on this row, what 35_ | 12:02 | - | - |
| `regrB-01` | landed: the stamp angle written in a:xfrm rot - 10 d | 12:02 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 11:20 → 12:06 · 45 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 146 |
| Longest silence | **10.2 min** — from 11:36:58, after `corpus-slice: 16 of 16 converted` |
| Silences over 2 min | 6 |
| Time with no tool call | **30 min of 45 = 66%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `###` |
| build - compiling the engine | **17 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **19 min** | `##########` |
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

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 177. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 177 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
