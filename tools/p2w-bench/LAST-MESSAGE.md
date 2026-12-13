
  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
# P2W Fixer - Run Report

**13 Dec 2026 · slot 20:00 → running IST · 55 min**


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
| **Self-check** | **4 disagreement(s)** - .txt age: measured 13.6 h ago vs nothing re-measures it on a schedule; restamped rows: 239 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (34 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said


## The txt

| | |
|:--|:--|
| Measured | **13.6 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 20:00 → running · 55 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 21 |
| Longest silence | **10.3 min** — from 20:17:27, after `box-charge arm built+converted: LO refusals 7->3, 0 broken; running re` |
| Silences over 2 min | 3 |
| Time with no tool call | **26 min of 27 = 97%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| fix - diagnose and change the engine | **10 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **16 min** | `#############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 236 item(s) you can close - run pending.py and take them in its order before the class below. READ FINDINGS/ATLEAST-IS-THE-CONSTRUCT-GOOGLE-HONOURS-AND-THE-GUARD-IS-THE-READERS-FACE-13DEC-fixer.md FIRST. STAGE A is still the only work: Google refused 16, LibreOffice refused 7. The construct is measured and does not need re-deriving - lineRule=atLeast with the drawn pitch as w:line clears SIX Google page-count refusals with no Google document worse and no LibreOffice page-count move on any of the 19 refused documents. It was refused only because its guard used the embedded font's descriptor instead of the line height the READER lays for the family in w:rFonts (Liberation Serif 1.277, Liberation Sans 1.164, DejaVu 1.164, Noto Serif Devanagari 1.555). Measure that per family, put the table in the guard at DocxWriter.spacing(), and re-run the 19 through gpage.py against a tree-HEAD control built with -Dp2w.lineRule=exact - that control is byte-identical to a clean-tree build and reproduced the store's Google page counts on 16 of 19. Patch: FINDINGS/patches/atleast-line-rule-13DEC-fixer.patch. SECOND: the cached corpus in /scratch/work/p2w/out is the corpus-v1 RELEASE build, not what a clean build of the tree emits (Prakashan document.xml md5 a332e480 vs 036d7312; Google page counts 12/12/13 vs 14/14/19 on the three 9/10-page forms). Decide which build the store must describe before quoting any corpus number, and note that corpus-convert --ensure re-downloads the release rather than compiling, so a stamp matching the tree does NOT mean the bytes do.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

---

## This run — stage, attempts, what it proved

### Stage A, and the two counts that decide it

Google refused **16** > 0, so `[page-count]` was the only row allowed and `classpick.py`
agreed (`refused: PENDING FIRST`). No new class was taken, no report polish, nothing else.

| | refused (page count) | clean, pass every check |
|---|---:|---:|
| **Google (primary)** | **16** | **13** |
| **LibreOffice (secondary)** | **7** | 66 |

Read from `gverify.py --report` and `benchmarks/gverify-lo/` on the engine in the tree
(`a8562a56bb5e7cb3`). Google is the answer; LibreOffice is the second gate.

### Patches in hand: none landed. Two attempts, both measured on the full corpus, both refused.

The arm was `PATCHES/13DEC-BOX-DEPENDENT-LINE-CHARGE-85-BETTER-4-WORSE.patch`. It corrects a
real over-charge: `googleLineExcessTw` charged 246 twips of excess for a hairline
(`w:line="1" exact`) line that Google lays at 3. On `newspaper-2col-fullwidth-headline` the
guard's own debug read `google=29252` against a 16836 budget on a one-page document.

| attempt | change | LO refused | fixed | broken | gate |
|---|---|---:|---:|---:|---|
| 1 | the stored arm, unmodified | 7 → **3** | 4 | 0 | **REFUSED** — `12_stamp_across_page_break: w:before-after-pagebreak 1 now, the mark has 0` |
| 2 | narrowed: a hairline box keeps the constant charge | 7 → 7 | 0 | 0 | not run — every gain lost |

Attempt 1 fixed `newspaper-2col-fullwidth-headline` (1 page), `legal-indian-court-03` (2),
`78_mixed_english_devanagari_line` (1) and `script-tamil-01` (1), and broke nothing on the LO
leg. It died on one structural check in one document. Attempt 2 proved the hairline credit is
the entire mechanism: removing it from the charge removes every fix, so the two cannot be
separated by that cut.

Neither attempt was measured on Google — attempt 1 died on the LO leg first, and Google is
primary, so no Google number is claimed for either. Both are in `ATTEMPTS.json` with their
numbers, and the mechanism is written up in
`FINDINGS/THE-HAIRLINE-CREDIT-FIXES-FOUR-LO-REFUSALS-AND-COSTS-ONE-CHECK-13DEC-fixer.md`.

### Rows closed

**0.** Both attempts were reverted and the row stays open. Nothing was parked, nothing was
exempted, no detector was touched.

### What remains, and the lead

16 Google refusals, 7 LO refusals, 236 pending rows, 13 clean in Google. The next run should
scope the credit by page proximity to the budget rather than by line, so
`12_stamp_across_page_break` keeps its old charge while the hairline-dominated page-count
documents see the truth. Do not re-run either cut above.

### How long the run took

70 minutes. Build 8 s, full corpus convert 1.7 min per engine, 244 LibreOffice renders 4.5 min.
The loop that now exists: `build-engine.sh` → `corpus-convert.py --force -j 8` → parallel
`soffice` with one `-env:UserInstallation` per worker → page count against the source.
**Without the per-worker profile, 161 of 244 renders silently produce no file and a naive
comparison reads "0 refused"** — that mistake was made and caught inside this run, and it is
why the LO number above is the second reading, not the first.

### Tree state

Engine reverted to HEAD, corpus reconverted and stamped `a8562a56bb5e7cb3`,
`benchmarks/gverify-lo/` reverted to its committed rows. Nothing left half-built.

### Update, same run: the one refusal is cured

A second agent took this finding's own follow-up and it worked. `pageTopBeforeArm(xml)`, called
beside `foldTopGapIntoMargin`: scan every hard break and every next-page section break, take the
paragraph that begins the page, and if it carries `w:before="N"` act on it — no document name, no
threshold, no scope key. Saved as
`PATCHES/13DEC-BOXCHARGE-PLUS-PAGETOPBEFORE-CURES-THE-REFUSAL-UNSCORED.patch`.

| variant | LO refusals | fixed | broken | `regress.py --check` |
|---|---:|---|---:|---|
| HEAD `a8562a56bb5e7cb3` | **7** | — | — | baseline |
| box-charge patch alone | **3** | 4 | **0** | REFUSED — `12_stamp_across_page_break: w:before-after-pagebreak 1 now, the mark has 0` |
| box-charge + `pagetopbefore=zero` | **3** | same 4 | **0** | REFUSED — unmeasured engine `92fd5576b8884df9` |
| box-charge + `pagetopbefore=box` | **3** | same 4 | **0** | REFUSED — unmeasured engine `5d89a8d63791f07a`, google-safe leg **passes** |

The named refusal disappears under both modes, all four fixes survive, nothing breaks on the
page-count leg, and `zero` and `box` are page-for-page identical. What still blocks the landing is
evidence, not a defect: with the construct refusal cured, `--check` falls through to its
unmeasured-engine leg — `RANKING.csv` and `RANKING-TXT.csv` were not scored on these engines, and
45 of 243 documents were scored before the agent's budget ran out. The gate is BLIND, not failing.

The next run applies that patch, takes `box` (height-preserving by construction, and page-for-page
identical to `zero`), and finishes the scoring sequence the gate names: `score-slice.py` until DONE,
`rank.py`, `regress.py --stamp --only docx`, `--check`. The Google leg for this arm is unmeasured;
it needs a release tag, `grefresh.py` with `names=`, and about 20 minutes for the 16 refused
documents.
