# P2W Fixer - Run Report

**02 Dec 2026 · slot 19:39 → running IST · 1 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **0** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - run window: RUN.json says this run began at 19:39 vs TIMELINE.jsonl records the claim at 18:10, so the window was reset and the duration is short |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (58 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:39 | **lead** | 0/None | measured the patch's blast radius independently: 67 of 214 documents' document.xml change (carried claim said a handful, sampled 7). Not landed: a 67-document change on a 1-document Google proof, and |

## Why nothing moved, in this run's own words

> # Why nothing moved
>
> Not for want of a patch, and not for want of a proof. For want of a score pass that can finish.
>
> **The circle.** `p2w.py` keeps one LibreOffice result per document in `/scratch/work/p2w/dist2`, and
> `rank.py` refuses to publish a table that holds fewer scores than the corpus expects. That directory
> is on the pod. The pod dies with the run. Nothing in the tree seeds it - `benchmarks/` carries no DIST
> files. So every run starts at `measured 0/213 remaining 213`.
>
> **The manifest cannot break the circle.** `corpus-changed.py --record` is the step that makes the
> changed-only path cheap, and it refuses to rotate while changed documents have no verdict on the
> current engine. On a fresh pod no document has a verdict, so it refuses, so `score-slice.py` does the
> full pass, so the slot is gone. Measured this run: `REFUSED to record: 129 document(s) are listed as
> changed and have no verdict on engine ffff788a45e8e14f`, manifest recorded 2026-11-29T04:25:21.
>
> **The full pass cannot finish either.** 21 documents in a 290 s slice is 13.8 s/document, so 213 is
> ~49 minutes of a 90-minute slot. The run before this one got to 202 of 213 and `rank.py` answered
> `measured 202 document(s), the corpus expects 212` - twelve documents do not render inside the
> per-document budget, so the pass tops out short of what rank requires. A store that cannot be
> completed cannot be seeded, and a table that cannot be published cannot stamp an engine change.
>
> So the slot went to the one question that decides whether the patch in hand is even landable: how
> many documents does it move? 67 of 214. That answer is worth more than a half-run score pass, because
> it stops the next run from spending its own 49 minutes landing a 31%-of-corpus change on a
> one-document Google proof.

### The run before this one said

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

Accounts share 11% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **4.1 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 19:39 → running · 2 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 6 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| report - the report and the chain | **1 min** | `###############` |
| other - not attributed to a tool | **0 min** | `#######` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `18_displacement -> lead`
- `writing report`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below. Land the single-line cell-box patch: git apply tools/p2w-bench/patches/18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC.patch, build (engine ffff788a45e8e14f), corpus-convert --ensure, score-slice the full corpus (~28 min), regress.py --stamp, then attempt.py --moved <n> --outcome kept. Both content legs already PASS on that engine (FINDINGS/18-displacement-CELLBOX-PATCH-GATE-VERIFIED-ON-TODAYS-TREE-02DEC-relay.md). Do NOT open 59-C as written - falsified 29 Nov.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## This run's own account

### The class, and why it was this one

`classpick.py` suggested `t12_word_invention`. I took `18_displacement`, because the leverage table puts
it at **48.3 clean documents** - the largest single check in the corpus - and because a Google-proven
patch for it was one step from landing when the slot opened. I did not take it because the tool printed
it, and not because it looked easy: it looked *cheap*, and the run's job was to find out whether it was.
It was not.

### Attempt 1 - the patch's blast radius, measured instead of assumed

`18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC.patch` applies clean to today's HEAD, builds
(`ffff788a45e8e14f`, 39 s) and converts `214/214`. The carried finding says it fires only where
`rowParts <= 1 && cellBoxTw * 2 < rowTwHere`, and counted `w:spacing` pairs on **seven** documents:
30 half-row boxes on `74_balance_sheet_indented_subitems`, 1 on two others, 0 on four.

`word/document.xml` is byte-identical across conversions of one PDF on one engine, so hashing it
isolates what a patch changed. I ran it over the whole corpus, in both directions - apply, build,
convert 214/214, hash; revert, build, convert 214/214, hash; compare:

| | count |
|:--|--:|
| documents whose `word/document.xml` the patch changes | **67** of 214 |
| documents it leaves untouched | 147 |
| of the 67, documents that now carry a `w:spacing ... w:line=` | 67 |
| documents the carried finding sampled | 7 |

31% of the corpus, on a proof of one document in Google and six in LibreOffice - and the seven it was
measured on are the seven it was built for. The documents it moves include `36_embedded_subset_font`,
`38_faux_bold_italic_synthesised`, `16_right_aligned_amounts_txtpos`, `41_coloured_headings_white_bg`
and `401_trifold_brochure`: none is a half-row box, none was in the six LibreOffice documents.

**I did not land it, and the carried "land it because it is free once the score pass is paid" is
withdrawn in the finding that carries it.** A first pass of this comparison ran against a corpus whose
conversion had been killed at the 290 s call limit and reported 62 text differences; that number was an
artefact of a half-converted corpus and is discarded. The 67 comes from two conversions that each
reached 214/214.

### What the score pass actually costs, and the one measurement that changes it

- `p2w.py --status` on a fresh pod: `measured 0/213 remaining 213`. The store is
  `/scratch/work/p2w/dist2` - on the pod, gone with the run, and nothing in `benchmarks/` seeds it.
- One 290 s slice measured 21 documents: **13.8 s/document**, i.e. ~49 min for 213 in the default
  configuration. **But the run before this one measured `P2W_ENGINE_SRC=/scratch/work/CS` scoring
  213 of 213 in six calls, about 17 minutes, with `rank.py` publishing the table.** Both numbers are
  measurements; they differ by configuration, and 17 minutes is the one that matters, because it fits
  inside a slot. This run did not know that when it began and did not have the remaining minutes to
  use it.
- `corpus-changed.py --record` **refuses** to rotate: `129 document(s) are listed as changed and have no
  verdict on engine ffff788a45e8e14f`; manifest recorded 2026-11-29T04:25:21. On a fresh pod nothing has
  a verdict, so it can never rotate, so the changed-only path is unreachable in the situation every run
  is in.
- `rank.py` refuses a table holding fewer scores than the corpus expects, and the run before this one
  reached only `202 of 213` because twelve multi-page documents do not render inside the
  per-document budget.

### Gates, checked before blaming the slot

| gate | result |
|:--|:--|
| `regress.py --check` on the restored tree | **PASS** - "nothing got worse in both formats, and the table matches this engine" |
| `google-safe` | no construct Google ignores has spread |
| docx debt | 84 documents still worse than the 15 Nov baseline - frozen, not forgiven |
| commit gate | both commits this run passed it |

The tree is engine-clean: `git checkout -- app/`, rebuilt to `2d7332b40254490c`, corpus reconverted
`214/214`, gate PASS. No engine change was committed.

### The next run should NOT do what the auto-generated line above says

That line tells it to land the cell-box patch. Do not: the patch moves 67 documents and its evidence is
one Google document. In order:

1. **Make the store survive the pod.** One full `score-slice.py` with `P2W_ENGINE_SRC=/scratch/work/CS`
   (measured ~17 min, six calls), then copy `dist2/` into `benchmarks/DIST/` and have `pod-prep.sh`
   restore it. That is the only change that turns the score pass into seconds, and it pays back on
   every slot after it. The twelve non-rendering documents must be solved first or the pass tops out at
   202 of 213 and `rank.py` refuses.
2. **The cell-box patch needs a Google sample of the 67, not of the 7.**
3. `t12_word_invention`'s `.docx` half is still the strongest untouched lead, still unmeasured.

### Files

- `FINDINGS/18-DISPLACEMENT-CELLBOX-MOVES-67-DOCUMENTS-NOT-A-HANDFUL-02DEC-fixer.md`
- `FINDINGS/18-displacement-CELLBOX-PATCH-GATE-VERIFIED-ON-TODAYS-TREE-02DEC-relay.md` - correction appended
