# P2W Fixer - Run Report

**10 Dec 2026 · slot 18:19 → 18:42 IST · 22 min**

> **STAGE A.** Google refuses pages, so refusals were the only work and nothing else ran. One
> `[page-count]` arm was measured through a real Drive round trip, it cleared one document of three
> sampled, and it was **reverted**: `regress.py --check` refused it on seven documents whose `.docx`
> are byte-identical to HEAD. That refusal is the finding, and it blocks every engine change here.

## The two numbers that decide the stage

| | |
|---|---|
| **Google - refused (page count)** | **52 of 244** measured on the engine in the tree (`807d2127417fe090`), from `gverify.py --report` |
| **LibreOffice - refused (page count)** | **0 of 244** on the same engine - both halves are now on one engine, `--matrix` reads every pair on the tree engine |
| Google clean - every check offered | **10 of 244** |
| LibreOffice clean - every check offered | **50** documents, of the 192 pairs that carry both halves |

Google is primary and LibreOffice is the second gate. Both are quoted, and neither is quoted alone.

## Patches in hand, and which landed

| arm | measured | landed |
|---|---|---|
| the 400-twip Google reserve applies to **every** page the Google rewrite touched, not only to a rewrite that still overruns the paper (`DocxWriter.java`, `fitReserveTw`, one condition) | `17_three_column_widths_txtpos` **2 Google pages -> 1**; `29_dot_leaders_txtpos` and `33_sans_nondefault_body` **stay at 2** - their model sits 404 and 439 twips under the paper, just outside the 400 reserve | **no, reverted.** `regress.py --check` refused on 7 documents and all 7 carry `word/document.xml` byte-identical to HEAD, so the refusal is the ratchet, not the arm |

Nothing landed, so the engine in the tree is byte-identical to HEAD and the corpus was rebuilt on it -
244 of 244 in 1.3 min - so the next run inherits a pod that matches its tree.

## Rows closed

**0.** One `[page-count]` row was attempted (`36_embedded_subset_font`, group `defect-group:page-count`);
its attempt is recorded in `BLOCKERS.md` and in
`FINDINGS/RATCHET-REFUSES-BYTE-IDENTICAL-DOCUMENTS-10DEC-relay.md`, not in `ATTEMPTS.json`:
`attempt.py --class` printed the group's member list and wrote nothing for either the document id or the
group id. That is a tool defect and the next run should look at it before spending a row.

## What remains

| | |
|---|---|
| Pending rows | **283** - 190 closeable by a patch, 86 blocked on a Google measurement |
| Google refusals | **52** documents still render a different number of pages in Google than their source has; `406_passport_mrz_page` was re-collected through Drive on this engine today and is still 1 page rendered as 2, so the refusal set is live, not stale |
| The `[page-count]` debt | two arms have now been measured on this class and neither landed. 29 and 33 sit 404 and 439 twips under the paper and Google breaks them anyway, so a 400-twip reserve is below what these pages need - the next arm is the judged height itself |
| What blocks all of it | the ratchet scores worse on bytes that did not change (`374_org_chart` 5.82 -> 15.51, `302_radiology_report` 1.75 -> 4.62), so `regress.py --check` refuses a byte-neutral change. Proof and next step in the findings file named above |

## Why the arm was reverted rather than landed

`OWNERSHIP.md` says a commit may not land without `regress.py --check` passing on the full corpus, and it
refused. The rule for a refused gate - "drop the one change responsible and land the rest" - does not
apply, because the change is provably not responsible: seven of seven flagged documents convert to the
same bytes with the arm and without it, and the one document the arm does move is not in the flagged
list. Landing it anyway, or re-stamping the table over a measurement this run could not trust, would make
the gate pass while measuring nothing.

## What this run did, in its own order

1. `--phase` read fix; the slot was held by the 17:58 run, whose last beat was 18:03 and which had
   already run `lastmessage.py` - it had finished and had not released. Its claim was 12 min old, inside
   `CLAIM_STALE_MIN` (45), so `--release-fixer --force` was not used; `--claim-fixer` took the slot.
2. Read `OWNERSHIP.md` in full, then the live numbers: `gverify.py --report`, `--matrix`, `pending.py`,
   `classpick.py`.
3. Measured `406_passport_mrz_page` through a real Drive round trip on the tree engine: still refused.
4. Built the arm, rebuilt the corpus, measured three refusals through Drive, then the full corpus and
   `regress.py --check`, then proved the seven flagged documents byte-identical, then reverted and
   rebuilt on HEAD.
5. `charter.py --write`, because the stale FIXER-BRIEF header made `report.py`'s own report fail
   `lastmessage.py`'s validation.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **10** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **36** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 114 documents |

## Progress

| Check-instances passing | **7682** of 8365 (91.8%) on 192 documents |
| Check-instances still failing | **683** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **10** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 10 were scored on the full 47-check set; the other 10 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **42** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.40%** — mean 6.71 → 14.66 |
| Regressions | **131** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **10** of the **192** re-measured on this engine - **0** of the 192 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 12 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **52** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> **STAGE A.** Google refused 57 of 244 and LibreOffice refused 0 of 244, so refusals were the only
> work this run and nothing else ran. The row taken was a `[page-count]` row, which is the only kind
> Stage A allows.
>
> The `[page-count]` row told every run that "the scoped auto line box closes this class where the
> document-wide construct could not". That sentence was measured on the bytes, on the document it was
> first measured on, and it is false.
>
> `76_devanagari_table` renders 1 source page as 2. The surplus sheet carries the running footer and
> nothing else - 44 characters - and page 1's text already ends at 830.0 of 842.0 pt. Six arms, each a
> single edit to `word/document.xml`, through a real Drive round trip: footer gap 517 -> 360, -> 117,
> -> 0 all leave 2 pages; a real auto line box on the footer leaves 2 pages; footer gap 0 with a real
> auto line box leaves 2 pages; taking 400 twips out of the last BODY gap leaves 2 pages; taking 600
> twips out of the last body gap gives 1 page. The footer's gap is inert and the body's last gap is the
> payer.
>
> `370_offer_letter` refuses the same arm: its last two gaps are 297 and 607 twips, so there is no 600
> twips to give, and Google lays its table 1.37x taller. The class splits.
>
> The number that matters more than the arms is the writer's own sum at the moment the ladder decides:
> `76_devanagari_table` written=12447 budget=16836 extra=3458, and `370_offer_letter` written=11929
> budget=16836 extra=4585. The model believes both pages have 931 and 322 twips of slack and writes
> them with no rewrite, no squeeze and no shave. Google overflows both. The measured truth sits between
> the -400 arm and the -600 arm, so the height the page is judged against under-counts Google by
> 700-930 twips. That under-count, not how the page is written, is the arm the next run should take,
> and it is now written into the `[page-count]` row itself.
>
> Nothing was carried into the engine, so there is no corpus regression number for these arms and none
> is claimed. The engine is byte-identical to the claim.
>
> One thing that was found and not fixed: `txt-gate/regress-txt-gate.sh` prints GATE FAILED on a clean
> HEAD, on three fillable-form documents, and every reason is a population that shrank rather than a
> verdict that flipped. Proven pre-existing by stashing to a clean tree and re-running the same gate,
> and `restamp_txt.py --report` reads 244 unchanged, so a re-stamp does not fix it. It is item 6 in
> BLOCKERS.md.
>
>
> Both arms clear Google refusals and both destroy LibreOffice layout, and the gate is
> `no document gets worse` on the full corpus.
>
> A (the 13:58 cell-budget patch) clears 2 of 6 sampled refusals in Google through a real Drive round
> trip and moves 5 documents the wrong way on the LO leg, one by 35.83 points.
> B (A plus the table growth in the rewrite trigger) clears 4 of 6 and moves 14 the wrong way, worst
> 80_gstin_pan_cin_ifsc_table 5.41 -> 84.88 and 76_devanagari_table 8.10 -> 63.28.
>
> The reason is located, not guessed: the rewrite re-emits a page that ends inside a table, and those
> rows come back differently in LibreOffice. The guard that would make B landable is a rewrite guard of
> the same shape as the 10 Dec shave guard, and it has to be measured on all 244.
>
> Accounts share 12% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **23 min ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **225** (95.3%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 18:19 → 18:42 · 22 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 141 |
| Longest silence | **6.8 min** — from 18:19:27, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **9 min of 22 = 41%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **16 min** | `##################` |
| record - attempt, handoff, class rows | **1 min** | `##` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 283 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
