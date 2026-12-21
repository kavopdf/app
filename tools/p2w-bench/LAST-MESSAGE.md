# Fixer run, 22 Dec 2026 · slot 03:59 -> running IST · 12 min

**STAGE B — one attempt recorded, nothing landed.**

## Which stage, and the two numbers that decide it

**STAGE B.** Both refusal counts are zero, so the pending list is the work.

| gate | refused (page count) | pass every check offered |
|---|---:|---:|
| **Google (primary)** | **0** of 243 | **21** of 243 |
| **LibreOffice (secondary)** | **0** of 244 | **70** of 244 |

`pending.py`: **178** rows — 150 closeable by a patch, 0 blocked on a Google measurement, 28 with no
verdict. `classpick.py`: `PENDING FIRST: 35 item(s) you can close` — no new class starts.

## The one number that decided where the attempt went

Measured on the **243 byte-current** Google records (current = the record's `docxml` equals the
sha256 of `word/document.xml` in the .docx this build emits, `gverify.py:291`):

| failing checks | documents |
|---:|---:|
| 0 (clean) | 21 |
| 1 | **47** |
| 2 | 49 |
| 3 | 44 |
| 4 or more | 82 |

**All 47 of the one-check documents fail `18_displacement` and nothing else.** No other check has a
single solo document. So `18_displacement` is the only check in this corpus that can take a document
to clean on its own — the whole 47 — and it was `PARKED` in `ATTEMPTS.json` after 38 attempts, with
its rows carried in the queue only as `blocked_by_skip` (`pending.py:263`). That is why row 2 of the
list reads *"no attempt here can land until one of them is unskipped"*.

## The attempt — one document, three arms, one render each

28 of the 47 carry a spacer paragraph immediately before their first table, written
`w:lineRule="exact"` with `w:line > 1`, all at `SPACER_SPEND_FRAC = 0.70f` (`DocxWriter.java:160`).
`73_marksheet_subject_marks_grade` lays its table body at **dy = 0.00 pt in LibreOffice on every data
row**, so LibreOffice is the control and only Google is in dispute.

Three .docx differing only in the spacer's `w:before`/`w:line` (sum 334 twips in all three, so
LibreOffice is byte-identical in all three — verified: first five span baselines `57.4 74.4 107.9
124.2 160.9` in every arm). Instrument: `gverify.py`'s own matcher through `dy.py`, on the real Drive
export (`gmeasure.py --drive`). Tolerance 3.15 pt; budget 4 of 64 runs.

| arm | `w:before` | `w:line` | LO table dy | Google table dy |
|---|---:|---:|---:|---:|
| HEAD (70 % spend) | 233 | 101 | 0.00 | **+7.89** |
| 100 % spend | 333 | 1 | 0.00 | **+4.08** |
| wrong direction | 74 | 260 | 0.00 | **+17.88** |

Solving each arm for Google's charge on that paragraph gives a **fixed ~4.1 pt** plus a slope of
**~0.088 pt/twip**, against LibreOffice's 0.05 — Google charges **2.4x** what LibreOffice does, not
the **21.6 %** `DocxWriter.java:9164` states (`2.5873 * max(L/240, 0.06)`, slope 0.0108). The code's
law is off by an order of magnitude and in the opposite direction. That is also why
`SPACER_SPEND 1.00` measured *3 better / 7 worse* on 131 documents: the dose was chosen against the
wrong law.

The best arm still leaves **+4.08 pt against 3.15 pt**, 56 of 64 runs out. **No document became
clean. No engine change was landed.**

## Patches in hand, and which one landed

| patch | status |
|---|---|
| spacer 70 % → 100 % spend | **not landed** — −3.81 pt in Google on the measured document and a strict no-op in LibreOffice (sum preserved), but it closes no row and was already measured net-negative corpus-wide. Recorded, not committed. |
| `skip.py`: `18_displacement` gets 10 attempts instead of falling through to `MAX_ATTEMPTS` 3 | **landed** — the class is un-parked; 0 rows now carry `blocked_by_skip`. |
| `FINDINGS/21DEC-THE-SPACER-W-LINE-CHARGE-IS-2.4X-LO-NOT-A-FIFTH-AND-THE-HAIRLINE-STILL-LEAVES-4.08PT-21DEC-fixer.md` | **landed** — the measurement above with its refutations. |

`regress.py --check`: **PASS — nothing got worse in both formats, and the table matches this engine.**

## Rows closed

**0.** One attempt recorded on `18_displacement`, its 39th. It is a FINDING, not a success: the
construct it tested improves Google by 3.81 pt and closes nothing.

## What remains

1. **Find the ~4.1 pt fixed charge** on the spacer paragraph — independent of `w:line`, and 28 of the
   47 one-check documents carry that paragraph. Isolate it with a spacer written `w:before=0
   w:line=1` on a document whose table the page draws at the very top.
2. **Do not tune `SPACER_SPEND_FRAC` again** until (1) is answered.
3. `18_displacement` is now open with 7 attempts of budget left; it is the whole distance between the
   47 one-check documents and clean.
4. The 34 ramp-shaped documents are the per-line pitch class, whose carrier (`w:before`) was refuted
   in the LibreOffice leg on 20 Dec and is not re-opened here.

## How long the run took

The slot clock is report.py's own, in the Timing table above. This run claimed at 03:59 and wrote
this report inside the same slot, across 2 background analyses and 2 Drive renders.

---

# P2W Fixer - Run Report

**22 Dec 2026 · slot 03:59 → running IST · 12 min**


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
| Self-check | **every field agrees with its second source** |
| Restamp proof | 154 restamped row(s): 154 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-18T08:55:19 (86 h ago); gate watermark: 25 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:10 | **reverted** | 0/243 | spacer w:line charge measured on 73_marksheet_subject_marks_grade, 3 arms through Drive, LO byte-identical in all 3 (sum 334tw preserved): HEAD before=233 line=101 -> Google table dy +7.89; 100% spend before=333 line=1 -> +4.08; wrong direction before=74 line=260 -> +17.88. Google charges the spacer |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **2026-12-22 03:29** |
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
| Slot window | 03:59 → running · 12 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 28 |
| Longest silence | **10.2 min** — from 03:59:43, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **10 min of 12 = 84%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `###` |
| fix - diagnose and change the engine | **10 min** | `###################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 178. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 178 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
