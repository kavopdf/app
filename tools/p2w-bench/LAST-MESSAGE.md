# P2W Fixer - Run Report

**14 Dec 2026 · slot 02:12 → running IST · 57 min**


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
| Slot window | 02:12 → running · 57 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 16 |
| Longest silence | **4.4 min** — from 03:04:06, after `fixer: dead claim cleared by a force release - ran 56 min` |
| Silences over 2 min | 1 |
| Time with no tool call | **4 min of 5 = 75%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `###########` |
| other - not attributed to a tool | **0 min** | `###########` |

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

## A defect in the pipeline itself

A watchdog force-released this run's slot while it was alive and beating, because it read
`fixer_last_beat` - which the claim had not refreshed - rather than the beacon. Re-claiming then
failed twice on a conflicting beacon commit and cost two rebases. Same class of fault as
`FINDINGS/BEACON-FROM-A-SANDBOX-THAT-HOLDS-NOTHING-11DEC-relay.md`: a slot's liveness answered from a
file rather than from the sandbox that holds it.

The slot is released with `--force` for one reason: `round.py --release-fixer` reads the run's
`class` out of `RUN.json`, and this run worked two different `[page-count]` rows rather than one
class, so that field is empty and the gate reads the slot as having produced nothing. Both
attempts are in `ATTEMPTS.json` and in `CLASS-HISTORY.jsonl` and are committed - the record is
there, the field the gate reads is not.

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 237 item(s) you can close - run pending.py and take them in its order before the class below. READ FINDINGS/ATLEAST-IS-THE-CONSTRUCT-GOOGLE-HONOURS-AND-THE-GUARD-IS-THE-READERS-FACE-13DEC-fixer.md FIRST. STAGE A is still the only work: Google refused 16, LibreOffice refused 7. The construct is measured and does not need re-deriving - lineRule=atLeast with the drawn pitch as w:line clears SIX Google page-count refusals with no Google document worse and no LibreOffice page-count move on any of the 19 refused documents. It was refused only because its guard used the embedded font's descriptor instead of the line height the READER lays for the family in w:rFonts (Liberation Serif 1.277, Liberation Sans 1.164, DejaVu 1.164, Noto Serif Devanagari 1.555). Measure that per family, put the table in the guard at DocxWriter.spacing(), and re-run the 19 through gpage.py against a tree-HEAD control built with -Dp2w.lineRule=exact - that control is byte-identical to a clean-tree build and reproduced the store's Google page counts on 16 of 19. Patch: FINDINGS/patches/atleast-line-rule-13DEC-fixer.patch. SECOND: the cached corpus in /scratch/work/p2w/out is the corpus-v1 RELEASE build, not what a clean build of the tree emits (Prakashan document.xml md5 a332e480 vs 036d7312; Google page counts 12/12/13 vs 14/14/19 on the three 9/10-page forms). Decide which build the store must describe before quoting any corpus number, and note that corpus-convert --ensure re-downloads the release rather than compiling, so a stamp matching the tree does NOT mean the bytes do.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 237 item(s) you can close - run pending.py and take them in its order before the class below. READ FINDINGS/ATLEAST-IS-THE-CONSTRUCT-GOOGLE-HONOURS-AND-THE-GUARD-IS-THE-READERS-FACE-13DEC-fixer.md FIRST. STAGE A is still the only work: Google refused 16, LibreOffice refused 7. The construct is measured and does not need re-deriving - lineRule=atLeast with the drawn pitch as w:line clears SIX Google page-count refusals with no Google document worse and no LibreOffice page-count move on any of the 19 refused documents. It was refused only because its guard used the embedded font's descriptor instead of the line height the READER lays for the family in w:rFonts (Liberation Serif 1.277, Liberation Sans 1.164, DejaVu 1.164, Noto Serif Devanagari 1.555). Measure that per family, put the table in the guard at DocxWriter.spacing(), and re-run the 19 through gpage.py against a tree-HEAD control built with -Dp2w.lineRule=exact - that control is byte-identical to a clean-tree build and reproduced the store's Google page counts on 16 of 19. Patch: FINDINGS/patches/atleast-line-rule-13DEC-fixer.patch. SECOND: the cached corpus in /scratch/work/p2w/out is the corpus-v1 RELEASE build, not what a clean build of the tree emits (Prakashan document.xml md5 a332e480 vs 036d7312; Google page counts 12/12/13 vs 14/14/19 on the three 9/10-page forms). Decide which build the store must describe before quoting any corpus number, and note that corpus-convert --ensure re-downloads the release rather than compiling, so a stamp matching the tree does NOT mean the bytes do.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
