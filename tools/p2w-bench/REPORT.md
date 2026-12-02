# Fixer report - 2026-12-02 19:58

```
# P2W Fixer - Run Report

**02 Dec 2026 · slot 19:58 → running IST · 1h 03m**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **0** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1 |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (58 still open), not a new class |
| Findings vs landing | **83** finding(s) on this class and **0** documents moved - writing is cheaper than landing, and nothing else says so |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 21:01 | **lead** | None/None | Google sample of the documents the patch moves: 390_wide_data_appendix 44/47 -> 43/47, newly fails 18_displacement; bus-timetable unchanged 41/42; 74_balance_sheet 42/42. Patch not landed - Google reg |

## Why nothing moved, in this run's own words

> ## Why nothing moved
>
> **Because the change was measured in Google and Google refused it.** Not for want of a patch, not for want
> of a slot: the patch was applied, built, the whole corpus converted on it, and three of the documents it
> rewrites were rendered in Google Docs and checked. One improved, one was unchanged, **one regressed**.
>
> `390_wide_data_appendix` — the document with the most half-row boxes in the corpus, 399 of them — passed
> `18_displacement` on the baseline engine (44/47) and fails it on the patched engine (43/47). That is a
> Google regression on a document the patch moves, so non-negotiable 3 refuses the change. The patch is not
> landed and the source tree is back at HEAD's engine.
>
> That refutation is the run's product. The carried recommendation ("land it, it is free once the score pass
> is paid") rested on a one-document Google proof of a patch that rewrites 39-67 documents. The sample the
> 18:56 correction asked for took 25 minutes of slot and returned a no.
>
> **The narrower lead.** The patch fires on every single-line cell whose box is a hairline. On a 30-cell
> two-column balance sheet that is a fix (41/42 -> 42/42). On a 399-cell wide data appendix it is the
> displacement. A version scoped by table width rather than by cell is untested and is where the next run
> should start.
>
> **The instrument defect this exposed, and did not fix.** `gverify/` stores one row per document, keyed by
> name, with no engine on the row. Writing the patched engine's result over the baseline engine's result made
> `regress.py --check` report a regression of the tree against itself; restoring the committed rows made it
> pass. A store that cannot hold two engines' results for one document cannot prove an engine change - it can
> only remember the last one. The after-numbers of this run survive only in
> `FINDINGS/02DEC-GOOGLE-SAMPLE-REFUTES-CELLBOX-LANDING-1920-fixer.md`.

### The run before this one said

> # Why nothing moved
>
> The handoff said the first attempt was a same-pod A/B of the cell-box patch on the twelve documents where
> it fires. The 18:56 finding said the revert/apply cycle costs "1.2-2.0 min each way" for 214 documents at
> `-j 4`, which makes an A/B look like a ten-minute job with a 49-minute score pass behind it. So I did the
> cheap half first: apply, build, convert, and time it.
>
> The build is 39 s. The conversion is **not** 2 minutes: one 290 s call converted **54 of 214** documents
> and reported `resuming`, which is 5.4 s/document and **19.2 minutes for the corpus**, paid twice for an
> A/B. Add the 49-minute score pass and one side of the A/B is **68.8 minutes**; both sides is **137.6
> minutes**, and a 90-minute slot cannot hold that. That is the arithmetic, and it is the first time it has
> been done on a cold pod rather than inherited from a warm one.
>
> **So the run did not spend the rest of the slot on a half-measurement.** It reverted the engine change so
> the tree carries no unlanded patch, wrote the arithmetic into
> `FINDINGS/18-DISPLACEMENT-COLD-POD-CONVERSION-IS-19-MIN-02DEC-relay.md`, and recorded the attempt as a
> lead with 0 moved. A measured construct, no document moved - stated plainly rather than dressed up.
>
> **The correction matters more than the complaint, and it is arithmetic, not opinion.** The 18:56 finding
> converted all 214 documents to answer "which documents does the patch move?". The question that decides a
> landing is narrower: the **20 documents whose only stored Google failure is `18_displacement`**, read
> straight out of `benchmarks/gverify/*.json`. Nineteen of them converted on the patched engine inside this
> slot at 5.4 s each. Twenty documents is **1.8 minutes to convert and 4.6 to score**, so both sides of that
> A/B plus a report is **24 minutes** - not 137. Convert the twenty, not the corpus, and the experiment four
> runs have called unaffordable fits in a third of a slot with room for a second attempt.
>
> So the slot went to the one question that decides whether the patch in hand is even landable: how
> many documents does it move? 67 of 214. That answer is worth more than a half-run score pass, because
> it stops the next run from spending its own 49 minutes landing a 31%-of-corpus change on a
> one-document Google proof.
>
>
> > **The gate was not blocked by the engine patch. It was blocked by a merge marker, and then by a render
> > timeout that is shorter than the documents it renders.** Both are now measured, one is fixed and pushed.
>
> **1. Every commit on this clone was refused, by a markdown file.** `regress.py --check` answered
> `conflict markers: 1 tracked file(s) carry a committed merge marker` on
> `tools/p2w-bench/LAST-MESSAGE-relay-1611.md` - a run report committed with eight `<<<<<<<`/`=======`/
> `>>>>>>>` blocks in it. No engine change, no patch, no finding could land behind it. Resolved by keeping
> both sides in order (nothing dropped, nothing deleted) and committed as `2947366f`; the gate then PASSed
> `both formats` with `google-safe : no construct Google ignores has spread`. That commit is the run's kept
> change, and it is the reason the next run can commit at all.
>
> **2. The 18_displacement cell-box patch still applies, builds, converts and gates - and the score pass is
> now paid except for the documents that do not render.** `git apply --check` clean on today's HEAD, engine
> `ffff788a45e8e14f`, corpus `214 of 214` converted on it, `0 failed`. Seven `score-slice` calls then
> measured `202 of 213`; `rank.py` refuses with `measured 202 document(s), the corpus expects 212`.
>
> **3. The twelve unmeasured documents are not unrenderable. The instrument gives them 45 seconds and they
> need more.** The missing set is `041122-Account_Opening_Form`, `324_loan_amortisation_schedule`,
> `412_page_labels_roman`, `416_many_tiny_pages`, `602_bookmarked_annual_report`,
> `Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook`, `bank-statement-5-pages`,
> `gst-invoice-multipage-item-table`, `landscape-page-inside-portrait-document`,
> `table-across-page-break-repeated-header`, `very-long-single-column-table` - every one of them a
> multi-page document. Two earlier runs read this set as "part of the unrenderable set is the document".
> It is not: run by hand through `soffice --headless --convert-to pdf` with a fresh profile,
> `041122-Account_Opening_Form` produced its PDF in **1m54s of wall clock**. `benchmarks/p2w.py`'s
> prerender waits `timeout=45` (its own comment says the 45 is deliberate) and `soffice_pdf` gives a
> document less than that again, so the longest documents in the corpus are the ones the instrument
> declines to read, and they are exactly the ones whose page breaks the corpus was built to test.
>
> That reframes the wall the last four runs hit. The score pass is not 43 minutes of render - it is 43
> minutes of render *plus* a set of documents the renderer is told to give up on. Nothing in this run
> changed a timeout: a 45-second budget is a decision about a slice that fits one call, and changing it
> without measuring the slice it lands in is the trade rule 3 forbids. The next run should measure a
> document at a 240-second budget and record what it does to the number of documents a 250-second slice
> can hold before it changes anything.
>
> **4. Two things this run did not do, and why.** No delegation: `pending.py` carries five separate rows
> saying `delegate_task` returns synchronously on a scheduled run and blocks the turn, so handing work to
> one here would have spent the slot rather than saved it. No Google leg: `regress.py` reports
> `google-leg : BLIND - no Google result is newer than the engine source`, so every number below is a
> LibreOffice number and the .docx half of this run is unverified in the renderer the user opens.
>
>
> **The fix was not refused by the tool that was blamed for it.** Two runs said the serif rename could not land
> because `benchmarks/p2w.py` scores a clone at `/scratch/work/p2w/repo` and cannot score a fixer's tree. That
> is now refuted by measurement: `P2W_ENGINE_SRC=/scratch/work/CS` scored **213 of 213** documents on the
> patched engine in six calls and `rank.py` published the table. Six calls, about 17 minutes - that is the whole
> cost of making an engine patch scoreable, and it is the first thing any run holding an engine patch should do.
>
> With the publisher out of the way the gate refused for the reason it has always refused, and this run measured
> what that reason costs. The pod has **22 DejaVu faces and 0 Libre Baskerville**. The corpus's DejaVu documents
> are drawn in DejaVu, so today's `.docx` renders as a near-perfect match in LibreOffice
> (`313_power_of_attorney` share@5 = 0.11) and the renamed one falls back to a face that is not DejaVu at all
> (10.94). Nine documents, +7.68 to +11.25, every one of them a DejaVu Serif document.
>
> Libre Baskerville is in Google Docs' font menu; the pod did not have it, so the pod was not modelling the
> renderer it exists to model. Fetched from `google/fonts`, installed, `fc-cache -f`, then the 37 documents that
> declare the new face re-rendered and re-scored with their cached PNGs and stored rows **moved** aside rather
> than deleted. The same change now reads **27 documents up by 0.01 to 1.22 points, worst +1.22**. `rank.py`:
> *"OK: no regressions against baseline"*. `regress.py --check` still refused, on the stricter last-commit
> comparison.
>
> So the proxy inflated this change's penalty by roughly tenfold, silently, because nothing in the pipeline
> records which fonts a table was measured under. The rename was **reverted rather than landed**: 27 documents
> up is a trade, and rule 3 does not authorise a trade. What the next run needs is the leg that can see the
> gain - the gate's own `google-leg` reports `BLIND - no Google result is newer than the engine source` - so
> either collect fresh Google results for those 27 into `benchmarks/gverify/` and re-run the gate with its
> Google leg awake, or park the rename with the proof that it is a LibreOffice-only cost.
>
> Sub-agent results also change the next run's plan. **`59-C` is not 15.1 documents clean** - the 24 Nov
> finding measures step 1 at 2 of 45, 15.1 is `clean_leverage()` (a share of a check's weight, not a count), and
> 0 or 1 documents would go clean; `HANDOFF.md` already says not to open it as written. And the DejaVu **Sans**
> plan (69 documents) has its patch shape confirmed but its predicted pass is optimistic: -0.94 % against Work
> Sans's own 2.47 % mean absolute error, so the check's window decides it, not the mean.
>
>
>
>
>
>
> **The fix was already measured and was never committed.** `grep -rn librebaskerville app/ tools/` on main this
> morning returned nothing. The 01 Dec run measured `dejavuserif -> Libre Baskerville` at 5 documents clean in
> Google and wrote it up; the change never landed, so the corpus still renders DejaVu Serif as Arial and 29
> documents still fail `60_text_column_right_edge` for a reason that was solved three days ago. This run rebuilt
> it, rebuilt the engine (28 s), converted the five solo-60 documents and pushed two of them through Drive.
>
> 313_power_of_attorney   source max right 538.6 pt   Google before 480.1 pt   after 544.8 pt   42/42
> 321_auditors_report     source max right 538.6 pt                            after 538.7 pt   42/42
>
> Both measured with PyMuPDF on the exported PDF, not with the instrument that was just edited, and all line
> texts identical in both - advance width, not a re-break. The `.docx` for all five now declares
> `Libre Baskerville` where it declared `DejaVuSerif`; 302, 316 and 370 still carry `DejaVuSans`, which is
> correct and is the next piece of work (Work Sans, 2.47 % mean absolute against Arial's 11.16 %, 69 documents).
>
> **Then the gate refused, and the refusal is the finding.** `regress.py --check` wants the docx score table
> re-earned on the new engine. The corpus was converted on it - 214 documents, stamp written, 37 `.docx` now
> declare the new face, the same 37 the 01 Dec run counted - so conversion is not the blocker.
> `benchmarks/p2w.py` is: it builds the engine it scores from `REPO = ROOT + "/repo"`, a separate clone of
> origin/main, and that clone has none of the patch.
>
> [09:11:15] engine -- building from /scratch/work/p2w/repo
> grep -c "Libre Baskerville" /scratch/work/p2w/repo/.../DocxWriter.java  ->  0
>
> So the publisher scored the OLD engine and wrote a table that cannot certify the new one. That is the
> mechanical reason a fixer's engine patch is unlandable, and it is a different cause from PENDING-NOW item 5
> (the missing RANKING.csv producer). **The publisher already has the switch** - `p2w.py:101`,
> `ENGINE_SRC = os.environ.get("P2W_ENGINE_SRC") or REPO`, with a comment at line 1742 recording this same
> defect being fixed once before. This run started the scoring pass without it, watched 36 documents
> score from the stale clone, and had 11 minutes left when it caught the path.
>
> The honest miss, second: 25 minutes went to the sub-agents that ran *inside* the turn. `background=true` was
> passed and both returned `note: "Ran inside this turn, not in the background (an unattended run has no one to
> answer later)"` after 1,376 s and 1,489 s. Their work was real and is in FINDINGS and in this report - the
> corpus census (68 DejaVu-only documents, 8 partial, 138 none), the advance-width tables, and the finding that
> SETTLED.md's "53.2 % of text is in textboxes" is one document's number (Prakashan_Print_Fidelity_Handbook),
> not the corpus: the corpus figure is 8.1 %, and 90.5 % of it comes from a single line, `DocxWriter.java:3192`,
> where one line that misses by 6 pt flips a whole page to `positioned`. But PENDING-NOW items 6, 7 and 12 said
> this would happen and it cost a third of the slot. **A scheduled run should not delegate.**
>
>
> The 5 documents I picked all fail exactly one Google check, `60_text_column_right_edge`, so "if this works,
> which documents become CLEAN" had a clean answer: five. What I found instead is that the check is correct
> and the documents are genuinely wrong - Google renders their text 15 % narrower than the source because the
> engine names a face Google does not have.
>
> That was right, and the answer to it was already in `FINDINGS/` from the previous day. The chain was broken
> at the commit, not at the measurement.
>
> Accounts share 20% of their significant words - a different account (the cut is 50%).
>
> Accounts share 20% of their significant words - a different account (the cut is 50%).
>
> Accounts share 11% of their significant words - a different account (the cut is 50%).

Accounts share 13% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **5.5 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-01` | timing probe: does delegate_task return in the backg | 20:36 | - | - |
| `18_dB-01` | independent arithmetic check of the A/B conversion a | 20:36 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 19:58 → running · 1h 03m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 18 |
| Longest silence | **24.4 min** — from 19:58:56, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| fix - diagnose and change the engine | **9 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **51 min** | `##################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `pod prep`
- `applying 18-displacement cell-box patch`
- `building engine with cell-box patch`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 29 item(s) you can close - run pending.py and take them in its order before the class below. Land the single-line cell-box patch: git apply tools/p2w-bench/patches/18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC.patch, build (engine ffff788a45e8e14f), corpus-convert --ensure, score-slice the full corpus (~28 min), regress.py --stamp, then attempt.py --moved <n> --outcome kept. Both content legs already PASS on that engine (FINDINGS/18-displacement-CELLBOX-PATCH-GATE-VERIFIED-ON-TODAYS-TREE-02DEC-relay.md). Do NOT open 59-C as written - falsified 29 Nov.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
