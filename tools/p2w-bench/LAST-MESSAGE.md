# P2W Fixer - Run Report

**13 Dec 2026 · slot 14:41 → running IST · 47 min**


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
| **Self-check** | **1 disagreement(s)** - .txt age: measured 8.2 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.41%** — mean 6.71 → 14.66 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **228** re-measured on this engine - **0** of the 228 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **16** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:newsletter-3col-header-footer` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 15:26 | **reverted** | 0/244 | ATLEAST LINE BOX (34th attempt), measured on all 19 refused documents in both renderers against a TREE-HEAD control rendered through the same Drive path. The drawn pitch declared as w:line with lineRu |
| 15:28 | **reverted** | 0/0 | fitreserve=700 swept on the 9 Google-refused documents that change bytes at that reserve: 0 of 9 cleared, and 041122 and Account_Opening_Form_Fillable_filled went 12 -> 14 pages in Google. Byte-identi |
| 15:28 | **reverted** | 0/0 | multi-line foot band moved whole into the section footer (footPart band walk): newsletter LO 2 -> 1 page but Google still 2, because a real footer reserves its height from the body and the KPI table's |


## This relay's own two arms - both measured, both reverted

**Arm 1 - the height a page is judged against (`p2w.fitreserve` 96 -> 700).** The 10 Dec measurement
said the model believes 931 twips of slack where Google needs 16500-16836. Measured on the bytes over
the whole corpus first: 64 of 244 documents change at `word/document.xml`, 180 byte-identical. Then
through Drive with `gpage.py` (a unique name per arm, its own copies deleted) on the 9 Google-refused
documents whose bytes change: **0 of 9 cleared, and 041122-Account_Opening_Form and
Account_Opening_Form_Fillable_filled went 12 -> 14 pages.** LibreOffice on those 64 went 5 -> 4
refusals with no new one. A page that must give up 604 twips to answer a 700-930 twip defect cannot
answer it.

**Arm 2 - a foot band of more than one line, moved whole.** `newsletter-3col-header-footer` is 1
source page and 2 in Google, and the surplus sheet carries the running foot alone. The pitch is not
the defect: median baseline delta 12.00 pt in the source against 11.90 pt in the Google render, 104
line pairs each. The foot is a body paragraph pair (`w:before="796"` then `w:before="0"`), and
`footPart()` declined on the second line (`before=0`, floor 673). Walking back to the paragraph that
carries the gap and moving the whole band clears **LibreOffice 2 -> 1 page and does not clear
Google**: page 1 then ends at 814 pt with the foot at the bottom, and the KPI table's tail (`₹412 cr`,
`14.2%`, `−11 days`, `+12 % YoY`) is pushed to sheet 2. A real footer costs the body its height, and
on this page the table is what overflows. 71 of 244 change at `word/document.xml`; LibreOffice
refusals on those 71 go 5 -> 3 with none new. Reverted.

Both are recorded in `FINDINGS/THE-RESERVE-AND-THE-FOOT-BAND-BOTH-MEASURED-NEITHER-CLOSES-A-REFUSAL-13DEC-relay.md`.

## The slot this run took

The :50 run claimed at 08:25:18Z and produced nothing - no beacon beat (beacon-fixer last beat
08:06:58Z, from the run that released at 08:09:49Z), no commit, no timeline line. At 09:08Z
`round.py --claim-fixer` still read it as busy at 43 of its 45 minutes; at 09:11:44Z it took the slot
and archived the claim as dead. Nothing was force-released. Recorded in `BLOCKERS.md`.

## What landed

**No engine patch.** Both arms were compiled, converted, measured through Drive and reverted; the
tree is at `a8562a56bb5e7cb3`, `regress.py --check` **PASS**, and `gverify.py --report` still reads
244 of 244 measured on the engine in the tree. Google 16 -> 16, LibreOffice refused 7 of 244 -> 7.
No document got worse.

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> The class is a PITCH overrun, and this run found the construct that fixes it. The engine writes a flow
> line as a hairline `w:line` under `lineRule="exact"`. LibreOffice honours exact, so it lays the pitch
> the page drew. Google does not implement exact: it lays its own natural line height and charges
> `w:before` on top, so every flow line is about 1.11 em too tall. `lineRule="atLeast"` is the one rule
> both readers expand to `max(natural, w:line)`, so when the drawn pitch is at least the face's natural
> height, both lay exactly that pitch.
>
> Measured on all 19 refused documents in both renderers, against a tree-HEAD control rendered through
> the same Drive path: the construct CLEARS SIX Google page-count refusals - 363_warranty_card 2->1,
> 59_landscape_mixed_portrait 3->2, bus-timetable-station-left-times-right 2->1,
> price-list-2col-dense-right-aligned 2->1, price-list-right-aligned-amounts 2->1,
> script-devanagari-heavy-08 2->1 - with no Google document worse and no LibreOffice page-count move.
>
> It cannot land, and the reason is the guard, not the construct. `atLeast` expands to the face wherever
> the pitch is tighter than the face, and the substitute face is taller than the embedded one. This run's
> guard asked the PDF's own font descriptor, `(ascent - descent)/1000`, which reads about 1.1-1.2 em for
> Noto Serif Devanagari while the reader lays 1.555 em. So it let the construct through exactly where it
> costs most: full-corpus rank.py reports 20 documents worse, worst script-devanagari-heavy-08
> 1.69 -> 47.62, script-kannada-05 8.47 -> 50.81, script-telugu-03 3.67 -> 42.70. Two narrower arms were
> built and refuted first - flow-only lines (041122 12->14, Fillable 12->14, and 363 loses its win) and
> 1-2 page sources (the same 20 documents worse).
>
> The engine is back at HEAD and the gate passes on the tree. What the next run inherits is the one number
> nobody has measured: the line height LibreOffice and Google lay for the FAMILY written into `w:rFonts`
> (Liberation Serif 1.277, Liberation Sans 1.164, DejaVu 1.164, Noto Serif Devanagari 1.555). Measure it
> per family, put that table in the guard, and this construct clears six refusals with nothing worse.
>
>
> Three arms were built and measured on the refusal class and none of them can land, and the reason is
> the same each time: this class cannot be bought without a document getting worse somewhere.
>
> The class is a PITCH overrun, not a line split. Four of the one-page-to-two refusals were rendered
> through Drive and measured line by line: every one draws the same number of lines as the source and
> lays them 2.9 to 6.0 pt further apart. So the fragment merge that this run built first was aimed at
> the wrong mechanism - and the measurement said so plainly, because it reached exactly one of the
> sixteen.
>
> The lever that does address a pitch overrun is the automatic line box, which moves the pitch out of
> `w:before` into `w:line` so Google lays its own box instead of its own box plus the whole pitch. Three
> scopings were measured. The unscoped flag clears 2 of 5 in Google and takes 300_prescription_rx from 1
> page to 2 on the LibreOffice render - a new refusal. Scoped to single-sheet documents and flow lines
> only, it is LibreOffice page-count free on all 19 refused documents and clears 1 of 12 in Google, but
> share@5px rises on 3 of 19 and the document it clears is the document it destroys:
> script-devanagari-heavy-08 goes 0.90 -> 87.53. Adding the cell box back with a guard that only applies
> it where the leading has room for it makes it worse, not better: 47 of 300's 56 paragraphs became auto
> where 13 had, and the page still went to 2.
>
> Google is primary, but primary does not license a document getting worse. Every version of this lever
> trades one renderer for the other, so the engine is back at HEAD and the gate passes on the tree.
>
> What the next run inherits is the number nobody has measured: Google's actual line box for the
> substituted face on one of these documents, taken directly. AUTO_LINE_EM is 1.15 em and
> GOOGLE_LINE_EM is 1.18 em, and the deltas measured here imply Google is laying 1.35 em or more. Both
> constants are corpus-wide, and script-devanagari-heavy-08 says the box is not one number across
> scripts.
>
> Accounts share 22% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **8.2 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 14:41 → running · 47 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 47 |
| Longest silence | **43.4 min** — from 14:44:38, after `corpus-slice: 16 of 16 converted` |
| Silences over 2 min | 1 |
| Time with no tool call | **43 min of 47 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **1 min** | `#` |
| fix - diagnose and change the engine | **43 min** | `####################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 238 item(s) you can close - run pending.py and take them in its order before the class below. READ FINDINGS/ATLEAST-IS-THE-CONSTRUCT-GOOGLE-HONOURS-AND-THE-GUARD-IS-THE-READERS-FACE-13DEC-fixer.md FIRST. STAGE A is still the only work: Google refused 16, LibreOffice refused 7. The construct is measured and does not need re-deriving - lineRule=atLeast with the drawn pitch as w:line clears SIX Google page-count refusals with no Google document worse and no LibreOffice page-count move on any of the 19 refused documents. It was refused only because its guard used the embedded font's descriptor instead of the line height the READER lays for the family in w:rFonts (Liberation Serif 1.277, Liberation Sans 1.164, DejaVu 1.164, Noto Serif Devanagari 1.555). Measure that per family, put the table in the guard at DocxWriter.spacing(), and re-run the 19 through gpage.py against a tree-HEAD control built with -Dp2w.lineRule=exact - that control is byte-identical to a clean-tree build and reproduced the store's Google page counts on 16 of 19. Patch: FINDINGS/patches/atleast-line-rule-13DEC-fixer.patch. SECOND: the cached corpus in /scratch/work/p2w/out is the corpus-v1 RELEASE build, not what a clean build of the tree emits (Prakashan document.xml md5 a332e480 vs 036d7312; Google page counts 12/12/13 vs 14/14/19 on the three 9/10-page forms). Decide which build the store must describe before quoting any corpus number, and note that corpus-convert --ensure re-downloads the release rather than compiling, so a stamp matching the tree does NOT mean the bytes do.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
