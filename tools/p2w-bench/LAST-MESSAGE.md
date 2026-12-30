# P2W Fixer - Run Report

**31 Dec 2026 · slot 04:00 → 04:43 IST · 43 min**

## Stage

**Stage C.** Both refusal counts read 0 — `gverify.py --report`: **google 0 of 244 refused, libreoffice 0 of 244 refused** — and `snapshot.py` reports the frozen snapshot CLEAR (68 frozen, 0 still open, 109 deferred), so the gate is open and new document work is legal. Class taken: `18_displacement` (49 documents one check from clean, all failing it alone).

| | count |
|---|---:|
| Google clean (every check offered) | **42 of 244** |
| LibreOffice clean | **76 of 244** |
| Google refused (page count) | 0 of 244 |
| LibreOffice refused (page count) | 0 of 244 |
| .txt clean | 243 of 244 (1 failing: Prakashan_Print_Fidelity_Handbook, t01_word_accuracy) |

`truthnow.py`: **clean 42 of 244**, engine `f3653aef41a937d4`, measured 129 min ago, CURRENT. `txt_gate.py`: 244 scored, 243 clean (99.6%), 1 failing.

## Patches in hand

**None landed.** One attempt was built, measured in Google on every document it moved, and **reverted**.

## The attempt: 18_displacement, attempt 88 (reverted)

The DejaVuSans auto-branch box-exact construct with the `(LO_BOX_EM - AUTO_LINE_EM)` term dropped — the half attempt 86 named and never tried. `DocxWriter`: `boxExactAutoEm` answers DejaVuSans/DejaVuSansMono at 1.215 em in the widened scope ahead of the 9.5 pt floor; in `spacing()`'s AUTO branch `w:line = r_g*size` exactly (the EXACT-branch construct of attempt 64/65), `w:before = pitch - r_g*size`.

Built, corpus converted (244 in 1.8 min), **36 of 244 `word/document.xml` moved**, all 36 rendered through Google (`p2w-att88-dvs-nolo-31dec`, suffix `att88dvsnolo`, 35 of 36 measured).

| | before | after |
|---|---:|---:|
| clean, every check, Google | 42 | 42 |
| Google page-count refused | 0 | **1** (`300_prescription_rx`, 2 pages for 1) |
| failed-check sets changed | - | 0 improved, 0 worse |
| med_dy better | - | 29 of 35 (303 15.0 → 9.1; 382 −55.8 → −4.4; 394 −43.8 → +5.1) |
| med_dy worse | - | 6 of 35 |

**It bought one real thing over attempt 86**: `334_patent_document` keeps every check (attempt 86 lost `59_shape_anchor` there). **It still fails on `300_prescription_rx`**: the trailing 1 pt paragraph that anchors the signature picture is pushed to page 2 (page 1's last text block at y 815.4 of 842). Stage A: a refusal outranks every clean count. **Reverted** — engine `git checkout`, store restored, corpus reconverted to `f3653aef41a937d4`, `regress.py --check` PASS, `gverify.py --report` 42 clean / 0 refused again.

Finding: `FINDINGS/31DEC-18_DISPLACEMENT-ATT88-DEJAVUSANS-AUTO-BOX-EXACT-NO-LO-TERM-ONE-REFUSAL-REVERTED-31DEC-fixer.md`. Recorded in `ATTEMPTS.json` (18_displacement → reverted, 34 of 244 moved).

## Rows closed

**0.** No pending row was worked: the gate snapshot is clear and the work order was a class from the ranking.

## Sub-agents — 2 deployed, both answered

1. **Agent A** — is there a document-visible predicate separating attempt 86's two losers (300, 334) from the other 34? Rebuilt the 36-document set by diffing the build, measured 25 features, swept 912 atomic threshold predicates plus all 2-term ANDs and ORs. **Verdict: no predicate**; the only zero-false-positive atom is `max w:sz >= 52 half-points`, which catches 300 alone.
2. **Agent B** — is there a document-level predicate separating 300 from the other 35 that took attempt 88's construct? 47 features over source PDFs, the att88 .docx and a LibreOffice render; 751 threshold atoms swept. **Verdict: no mechanism-shaped predicate.** 300 has 39.4 pt of free paper below its last ink — 11th of 36 ascending, and 10 others have less and did not refuse. The trailing text-less 1 pt anchor paragraph is shared by 5 others (303, 315, 361, 363, 365). What differs is a render quantity: 300 has the largest HEAD Google med_dy of the 36 (65.5 pt) and the largest residual after the construct (+28.4 pt).

## What remains

`18_displacement` is still the wall: 42 of 244 Google clean, 76 of 244 LibreOffice clean, 0 refused on both. The blocker for this arm is one document, one page, one trailing anchor (`300_prescription_rx`), and no static predicate separates it from the 34 that improve. The next two handles, both measured in the findings: the table spacer's Google over-charge (attempt 87: Google charges the spacer's `w:before` 1:1 on top of its own 8 pt box; the engine splits the gap 70/30) and the remaining +28 pt on 300. `selfcheck.py --save` exit 0 (no tool broken by this run's commits).




---

# P2W Fixer - Run Report

**31 Dec 2026 · slot 04:00 → 04:43 IST · 43 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **42** |
| **Clean - every check offered, derived by truthnow.py** | **42** of 244 |
| Engine the count describes | f3653aef41a937d4 |
| Age of that measurement | 140 min |
| Clean across **all** engines | **42** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **76** on the engine in the tree, **76** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9918** of 10639 (93.2%) on 244 documents |
| Check-instances still failing | **721** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **42** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **42** of those 42 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries 18_dB-11 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (84 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-119.30%** — mean 6.71 → 14.72 |
| Regressions | **149** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **42** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:31 | **reverted** | 34/244 | attempt 88 (31 Dec, this run): THE DEJAVUSANS AUTO-BRANCH BOX-EXACT WITH THE LO_BOX TERM DROPPED. DocxWriter: boxExactAutoEm answers DejaVuSans/DejaVuSansMono at 1.215 em in the widened scope ahead of the 9.5 pt floor; in spacing()'s AUTO branch the (LO_BOX_EM - AUTO_LINE_EM) term is dropped for tha |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>

## The txt

| | |
|:--|:--|
| Measured | **2026-12-31 04:33** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-12` | is there a document-visible predicate separating att | 04:43 | - | - |
| `18_dB-11` | is there a document-level predicate (page fullness,  | 04:43 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 04:00 → 04:43 · 43 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 74 |
| Longest silence | **19.2 min** — from 04:12:14, after `Stage C: reading attempt 86/87 and preparing attempt 88 (auto-branch b` |
| Silences over 2 min | 3 |
| Time with no tool call | **31 min of 43 = 73%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **13 min** | `#########` |
| fix - diagnose and change the engine | **19 min** | `############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 109 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 109 item(s) you can close - run pending.py and take them in its order before the class below. Stage C. 47_margins: three of the four lead-tab guards (!ctx.inColumn, p.align==0, i==0 floor) are now MEASURED to exclude 0 of 244 docxml (FINDINGS/30DEC-47_MARGINS-THREE-OF-THE-FOUR-GUARDS-EXCLUDE-NOTHING-MEASURED-30DEC-fixer.md) - do not re-run them; the only unprobed guard is tickStopTw<0 (needs the tick stop and the lead tab merged into one w:tabs). 18_displacement: the insideH three-term arm (26 solo documents, FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md). Do not retry trHeight tuning, footer parts, or the wrap-charge family.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
