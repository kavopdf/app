# P2W Fixer - Run Report

**14 Dec 2026 · slot 02:12 → 03:10 IST · 58 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 142 documents |

## Progress

| Check-instances passing | **9117** of 9932 (91.8%) on 228 documents |
| Check-instances still failing | **815** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - .txt age: measured 19.8 h ago vs nothing re-measures it on a schedule; restamped rows: 239 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (40 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.41%** — mean 6.71 → 14.66 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **228** re-measured on this engine - **0** of the 228 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **16** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:07 | **reverted** | 0/None | atleast-reader-face-guard-13DEC patch rebuilt and put through the FULL-CORPUS ink gate for the first time: 19 documents worse in LibreOffice (script-devanagari-heavy-08 1.69 -> 47.62, script-kannada-0 |
| 03:07 | **reverted** | 0/None | The 'partial payment' arm BAND-GAP-ARM-LANDED section 5 names as the next attempt is arithmetically dead on its own budget numbers, measured with -Dp2w.debugBudget=1 on the tree engine a8562a56b: bus- |

## Why nothing moved, in this run's own words

> Nothing moved because the only lead on this class that had a measured Google win behind it — the
> `atLeast` reader-face-guard patch, which clears 6 Google refusals — turns out to move 47 percent of
> the ink on `script-devanagari-heavy-08`, and the ink gate refuses it. The interesting part is not
> that it failed; it is *why*, because the same "why" explains the five arms before it.
>
> Under `lineRule="atLeast"` LibreOffice places the baseline the face's descent above the bottom of
> the declared box; under `exact` it places it at the bottom. A box of `pitch` therefore advances by
> `pitch` in both forms but puts its text 6.7 pt higher, once per page. Measured by rendering both
> `.docx` and diffing every line's y: every delta is the same 6.7 pt and it does not accumulate. The
> construct preserves the pitch, which is what Google needed, and loses the baseline, which is what
> LibreOffice needed. That is a structural conflict, not a tuning error — and it is why replacing the
> PDF descriptor with a per-family table of the reader's real line height (the fix the previous slot
> asked for) changed the number not at all: 47.62 either way.
>
> Two defects made it worse than it had to be, and both are now fixed in a saved patch. The patch's
> own page-first lead — the one correction that would have put the page back where it belongs — is
> dead code: `ctx.newPage` is cleared 77 lines before the `spacing()` call that reads it, so the lead
> fired on 0 of the 153 documents the arm touches. And the lead's formula is `0.2 x pitch` where the
> quantity to give back is the face's descent, `0.4 x naturalEm x size`. With both fixed the arm is
> 19 documents worse instead of 20. Still refused, and I did not land it.
>
> The second attempt did not need a build. The previous finding names "partial payment on the band gap"
> as the next thing to try on `bus-timetable` and `price-list-right-aligned`; the engine's own debug
> budget says their band-placement gaps are 414 and 1898 twips against 4224 and 6128 owed. Ten and
> thirty-one percent. Even `min(gap, debt)` leaves the page over. Those two documents are not waiting on
> the band gap, and a future run does not have to build that arm to find out.

## The txt

| | |
|:--|:--|
| Measured | **19.8 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pageA-01` | inventory the 16 Google page-count refusals, their m | 03:09 | - | - |
| `pageA-06` | audit FINDINGS/patches - which apply, which already  | 03:09 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 02:12 → 03:10 · 58 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 21 |
| Longest silence | **4.4 min** — from 03:04:06, after `fixer: dead claim cleared by a force release - ran 56 min` |
| Silences over 2 min | 1 |
| Time with no tool call | **4 min of 6 = 67%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `############` |
| other - not attributed to a tool | **0 min** | `##########` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `fixer released (forced)`
- `fixer: dead claim cleared by a force release - ran 56 min`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |


## Rows closed, patches in hand

| | |
|:--|:--|
| Rows closed | **0** |
| Refusal counts | **16 Google / 7 LibreOffice**, unchanged from the start of the run |
| Documents clean, Google | **13**, unchanged |
| Patches in hand, not landed | **1** - `FINDINGS/patches/atleast-reader-face-guard-LEAD-FIXED-13DEC-relay.patch`, 228 lines, applies to `a8562a56b`, builds; held back because with it the arm is still a 19-document ink regression |
| Engine | back at `a8562a56bb5e7cb3`, the engine the committed tables describe |

## What remains, and the next attempt

16 Google refusals (11 of them 1 page -> 2) and 7 LibreOffice; 237 pending rows. The next attempt on
this class is small and written down: give the `atLeast` construct a page-first signal that is true on
**both** flow paths (`DocxWriter.java:5595` and `:6522`) with the lead `0.4 x naturalEm(face) x size`,
and check it on `script-devanagari-heavy-08` alone - the first line must land within 0.5 pt - before
any corpus build. If that offset does not go to zero, the flow line box is not this class's lever and
the work is the row/cell content box.

## Next run

STAGE A is still the only work: Google refused 16, LibreOffice refused 7, Google clean 13 of 244, LibreOffice clean 66 of 228. DO NOT RE-TRY THE atLeast ARM AS A PAGE-WIDE DEFAULT. It was run through the full-corpus ink gate on 13 Dec and refused: 153 of 244 bodies differ from HEAD and rank.py returns REGRESSION 19 documents worse (script-devanagari-heavy-08 1.69 -> 47.62 - the identical number the descriptor-guarded arm produced, so the per-family reader-height table is NOT the missing piece; it is already in that patch and changes nothing). Read FINDINGS/THE-ATLEAST-ARM-MEASURED-ON-THE-INK-GATE-19-WORSE-AND-ITS-PAGE-FIRST-LEAD-IS-DEAD-13DEC-relay.md before touching the class. The mechanism is measured: under lineRule=atLeast LibreOffice puts the baseline the face's descent ABOVE the bottom of its advance, so a box of the drawn pitch advances by the pitch but places the page 6.7 pt high - one offset per page, not per line, so the pitch is right and only the page's first line is wrong. The arm's own page-first lead is dead code (ctx.newPage is cleared 77 lines before the spacing() call that reads it, so it fired on 0 of 153 documents) and its formula is wrong (0.2 x pitch where the quantity to return is 0.4 x naturalEm(face) x size). Both are fixed in FINDINGS/patches/atleast-reader-face-guard-LEAD-FIXED-13DEC-relay.patch (228 lines, applies to a8562a56b, builds) - with them the arm is still 19 worse, so it was not landed. NEXT ATTEMPT, in order: give the construct a page-first signal true on BOTH flow paths (DocxWriter.java:5595 and :6522) and check it on script-devanagari-heavy-08 ALONE - render the arm's .docx and HEAD's and diff every line's y; the first line must land within 0.5 pt - before any corpus build. If that offset does not go to zero, the flow line box is not this class's lever and the work is the row/cell content box. ALSO CLOSED BY MEASUREMENT, do not build it: the 'partial payment' band-gap arm (bus-timetable band gap 414 twips against 4224 owed, price-list-right-aligned 1898 against 6128 - 10% and 31%). CORPUS: python3 tools/p2w-bench/corpus-convert.py --force -j 4 converts all 244 in 1.5 minutes; score-slice.py --budget 240 then rank.py gives the ink verdict. That is a full corpus build plus a verdict in about 6 minutes, and it is how this arm was measured.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
