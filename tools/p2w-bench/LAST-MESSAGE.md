# P2W Fixer - Run Report

**29 Nov 2026 · slot 23:24 → running IST · 22 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - kept change: 1 code commit(s) in this window, first: findings: google render route without s3key (pro vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; subagents: 2 deployed vs no FINDINGS filename carries 18_dResearch-01, gateExplore-02 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (68 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> Nothing moved because I spent the slot opening the measurement loop and settling the one question the class
> work was waiting on, and both of those are prerequisites rather than documents.
>
> **The measurement half is now open, and I proved it in this sandbox rather than reading it.** `probe-docx.sh`
> takes a locally built `.docx` to Google without an `s3key`: publish the bytes on a public probe branch, tell
> Drive to fetch the raw URL, export the PDF, score it. I ran it eight times end to end — 13 to 28 seconds a
> document — and every render in the table below came back from Google Docs, not LibreOffice.
>
> **That settled the open question in `FINDINGS/DOCS-ROOT-CAUSES-24NOV.md`** — whether the 8 residual
> `18_displacement` documents are the check reading the paper or a real placement error. They are real: seven of
> the eight fail with a one-signed vertical error from 2.9 to 238 pt and six of them fail two to seven other
> checks besides. One of the eight, `31_times_body_arial_headings`, is **42/42 in Google at HEAD** while its
> stored verdict has it failing `18_displacement` — so the "48 clean" figure is a floor, and at least one
> document needs its row refreshed rather than a fix. Full table and reproduction in
> `FINDINGS/18_displacement-RESIDUAL-8-MEASURED-IN-GOOGLE-2350-relay.md`.
>
> **Two agents were deployed in the first ten minutes** and both came back with a finding that is now committed:
> the render route above, and `FINDINGS/GATE-PRODUCER-LEG-29NOV.md` — the gate's starved third leg is not missing
> a producer, it is missing a *caller*: `regress.py --check` converts the corpus (`corpus-slice.py:696`) and never
> scores or ranks it, so `rank.py` — complete, committed, verified working at HEAD — is never invoked from the
> gate path.
>
> **Why no engine change landed.** The commit half is still closed. An engine change needs a full-corpus docx
> re-measure: two `corpus-slice` calls (~8 min) plus `score-slice` to DONE (~43 min), and that does not fit
> beside a build-and-measure loop in one 90-minute slot. I chose not to start a 43-minute scoring pass with the
> report still unwritten, because a run that loses its report loses everything it learned. That is recorded as a
> blocker row with the exact command sequence the next run must spend its slot on.
>
> **What I did check before blaming the slot.** `regress.py --check` **passes** on this tree (engine fingerprint
> `94a1bbbf417eb7d0`, both content legs, google-safe skipped for want of a `.docx` output directory). The gate is
> not what refused me. And the `.txt` half is 209 of 214 clean with the last five failing on real `PdfToWord`
> defects, not on the checks: I converted all five and read them. `600_reviewed_invoice_with_annotations` carries
> 91 characters the source never drew, in both `.docx` and `.txt` — its free-text box's `/Contents` is hoisted as
> a paragraph *and* drawn by its own appearance stream, and the guard that stops the second copy exists nine lines
> above the loop that needs it. `601_fillable_admission_form` loses two `3`s in both outputs. `041122` writes 127
> `U+FFFD` because the glyph truth cannot map a symbol font the source's own text layer prints as Latin-1. None
> of the five is a quick win, and none of them is a check defect.

### The run before this one said

>
>
> Nothing moved because I chose to close the thing that stops every future run from moving anything, and a
> caller is not an engine change - it moves no document and it does not pretend to.
>
> The inherited blocker was precise: the gate's third leg refuses an engine patch until `benchmarks/RANKING.csv`
> was measured on the engine in the tree, and no run could produce that table inside a slot. The 29 Nov run
> before mine had already built the publisher - `rank.py`, complete, committed, with ten named refusals R1-R10
> and a documented USAGE block - and had concluded the remaining work was "the soffice retirement rule".
>
> I did not take that at face value. I grepped the tree for a caller of `rank.py` and there is none: the only
> references are `rank.py`'s own docstring, a comment in `gate.py`, and `test_rank.py`'s fixture. `pod-prep.sh`
> mentions `RANKING.csv` only as a line count for its corpus guard (`pod-prep.sh:78-82`) and `regress.py` only
> ever reads it. So the gate was not starved for want of a producer. It was starved for want of a caller, and
> `rank.py`'s own USAGE block names the missing piece in plain words: `benchmarks/p2w.py --budget 250 # as many
> times as it takes, on THIS tree`. Nine hand-written invocations, each of which must be read to know whether
> more work remains, is exactly the step that gets skipped or mistimed - and it was.
>
> So I wrote the driver that was missing, in the shape this repository already uses for the identical problem
> on the conversion side: `corpus-slice.py` converts in bounded resumable slices and prints "N to go"; the new
> `score-slice.py` scores in bounded resumable slices and prints "N to go", then "DONE - next: rank.py". It
> measures and reports. It never writes to `benchmarks/` and never publishes, because `rank.py` owns every
> refusal and one gate must not be reimplemented in two places. The completion signal is p2w.py's own
> `measured M/W ... remaining R` line, so the tool cannot disagree with the gate about what "done" means.
>
> Then I tried to prove it wrong, and it failed twice in ways reading it would not have shown.
>
> The first real slice printed nothing at all. The cause was Python buffering stdout when piped: the slice did
> its work, the caller's wall killed it, and every line it had written was lost, so a working slice read as a
> silent no-op - which is the exact signature of a dead run, and exactly the kind of thing a watchdog has
> already released a claim over. Fixed by line-buffering.
>
> The second slice overran its own wall, and the cause was a redundant second `p2w.py --status` call I had
> written to re-read the count. A p2w import costs ~30-40 s on this pod, and the number it fetched had already
> been printed by the slice itself. Now the slice's own output is read first and `--status` is only the
> fallback. Both defects are recorded in the tool's docstring with the measurement that found them, so the next
> person does not re-derive them.
>
> What it measures, on this pod, honestly: 42 documents pre-converted and 0 results. Slice one, `--budget 60`,
> measured 10 and p2w reported `remaining 203`. Slice two, `--budget 45`, measured 11 and reported
> `remaining 202`, and the tool printed "202 to go - run this again". Two consecutive slices, each inside one
> call, each resuming rather than restarting. That is the loop working.
>
> One thing the measurement says that the plan did not budget for: the fixed cost per slice is large. Slice two
> spent ~127 s of wall to gain one document, because `validate()`, the engine check and the census all run
> before the first document is scored. So a slice's `--budget` must sit well above ~120 s of overhead or the
> loop spends its whole slot setting up. On the 43-minute figure the previous run measured for a full score,
> that overhead is already included - but a run that tries `--budget 60` nine times will not finish, and now
> there is a tool that shows it rather than a run that guesses.
>
> I did not finish the score, and I will not claim otherwise. A full pass is ~43 minutes and this pod has 58 of
> 214 documents converted; the honest statement is that the caller is built, measured, committed and reachable
> from `pod-prep.sh`, and the next run that wants to land an engine patch runs one command repeatedly instead
> of nine by hand.
>
> Two gate checks, because a blocked gate and a dead run look identical from outside: `measure_gate.py` says
> READY, 213/213 scored, engine `f4ce54f257d15f1c` matching the tree. `regress.py --check` PASSES - "no document
> got worse in both formats, and the table matches this engine", with 84 documents still worse than the 15 Nov
> baseline frozen as debt. So the gate is healthy at HEAD and was never what refused me; the refusal was the
> absent caller, which is now present. One caveat I will not bury: that same run reported `google-safe :
> SKIPPED - no .docx output directory`, so the construct gate did not execute and this PASS covers the other
> legs only.
>
> The report's own self-check flags a disagreement I caused and should own: `RUN.json` says this run began at
> 22:48 while `TIMELINE.jsonl` records the claim at 22:01, so the window was reset when the attempt was
> recorded and the run reads as 4 minutes when it was about 70. That is a bookkeeping defect in `attempt.py`'s
> window handling, not a short run - and it errs in the direction that makes a long run look lazy, which is the
> opposite of the flattery the previous run found. It is worth fixing for the same reason: the number should be
> the number.
>
> What I would do next, in order: run `score-slice.py` to DONE on a pod that has the corpus converted (43 min,
> one command), then `rank.py`, then `regress.py --stamp --only docx` - and expect that last step to refuse,
> because a `DocxWriter.java` edit is scoped BOTH formats and the txt table needs `txt_rank.py` to re-earn its
> stamp too. That cost is not in anyone's budget yet and it is the next thing that will look like a mystery.
>
>
>
>
> Nothing moved because the change this run was sent to make is a trade, and this is the first run that could price it.
>
> The run inherited a precise, measured blocker rather than a hypothesis: the P-A fit-reserve patch (`00_page_count`) had been proved in Google on two documents (2 page-count refusals -> 1) and was content-clean on two of the gate's three legs, and it still could not commit, because the third leg compares `benchmarks/RANKING.csv` against a live fingerprint of the engine tree and nothing in the pipeline could produce a score table for a new engine inside a slot. So the question was not "is P-A right" - that was already half answered - but "can the score be produced at all, and what does it say".
>
> It can be produced. The measurement is 57 minutes of work, and this run measured both halves of that number instead of quoting it: conversion of all 214 documents on the patched engine in four `corpus-slice.py -j 4` calls, 51/51/51/26, 0 failed, 14 minutes; then scoring, 203 of 213 documents in nine `p2w.py --budget 250` calls, 43 minutes, 20 to 59 documents a call. The 48-72 documents per 250 s that `p2w.py:658` records is optimistic on this pod by about 2x. That is why eight earlier runs said "an engine change costs a full-corpus re-score and it does not fit the slot": it does fit, barely, and only if nothing else is attempted.
>
> And the score says no. Against the committed table on the same instrument, 137 of 203 documents land within +/-0.01 share5 - that is the control, and it is what makes the other 66 a measurement rather than an artifact - 10 improve, and 56 get worse, for a net -222.7 share5 points and a median delta of exactly 0.00. No document changed its page count on either engine. The shape is diagnostic: `max_pt` falls while `share5` collapses (`price-list-2col-dense-right-aligned` 27.89 -> 2.69 with max_pt 8.64 -> 7.20), which is what a squeeze does - it moves the page bodily and pulls in the worst single outlier. P-A buys its two Google page-count wins by moving body text on a quarter of the corpus, and `rank.py` would refuse that table, correctly. The patch is reverted.
>
> What is left is no longer "the gate has no producer" - `rank.py` and the `gate.py` extractions are committed and this run drove them with real `dist2` output for the first time. It is ten documents that `soffice` will not render: `041122-Account_Opening_Form`, `324_loan_amortisation_schedule`, `412_page_labels_roman`, `Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook`, `bank-statement-5-pages`, `gst-invoice-multipage-item-table`, `landscape-page-inside-portrait-document`, `table-across-page-break-repeated-header`, `very-long-single-column-table`. Two of them never even start - the log shows a whole batch of twelve "no render in 0s" once, which is a wedged soffice process, not twelve slow documents - and after two failures `p2w.py:766` retires a document permanently. A render timeout that permanently retires a document makes every engine change unclosable, whatever the engine does. That is the next run's work, and it is worth more than any class: it is the difference between a gate that can be earned and one that cannot.
>
> One self-check disagreement is real and not a bookkeeping accident: `RUN.json` says 2 attempts because `attempt.py` derives the counter from every ledger row inside the round's window, and the round window starts before the 18:06 run, so that run's record is counted here. This run made one attempt. The counter's definition and the report's "history" count disagree by design, and the design is wrong in the direction that flatters a run.
>
>
> Nothing moved because the change this run was sent to make does not exist. The lead it inherited said
> "raising the zero-gap floor clears the boxes on the two column documents, because their anchored errors
> are 108-139 pt". I instrumented the anchor rule and measured the number it acts on, per document, on the
> six largest carriers: policy-2col latches its page at 13.5 pt, 69_two_col at 15.5, academic-ieee at 34.6,
> and magazine-2col has 74 boxes with no zero-gap anchor at all. The 108-139 pt band the prediction rests
> on holds for one line of one document. So the floor is not the discriminator, and no value of it can be.
>
> The measurement also says where the boxes really come from: 124 boxes from a 13.5 pt miss is not a
> threshold effect, it is a page-level latch, and with the latch moved out of the way (zglatch=24, a new
> switch whose default is 0 and therefore changes nothing) policy-2col loses 4 boxes of 124 while 041122
> loses 114 of 378 and Prakashan 86 of 704. The 120 that stay on policy-2col are not the zero-gap rule's,
> so they enter through the wide-gap latch - an inference from the count, and the next thing to trace.
>
> Nothing was landed because the gate still cannot be fed inside a slot, and I measured that too rather
> than assuming it: the 18_displacement ruled patch converts 214 of 214 with 0 failures in four slices of
> 250 s, and then p2w.py scores 0 of the 214 documents in its first 250 s slice, so rank.py has nothing to publish and
> RANKING.csv cannot be stamped for the new engine. rank.py is the producer the gate is missing and it
> exists; pod-prep.sh and regress.py --check both stop one call short of it. That is a caller, not an
> engine change, and it is the cheapest thing in this repository that unblocks every proved patch.
>
>
>
>
> Nothing moved because the one change this class needs is a trade, and I measured both sides of it
> rather than the side I wanted. Turning the zero-gap anchor rule off recovers 100% of the text layer on
> two documents in Google (34/42 -> 41/42, 39/47 -> 43/47) and costs `69_two_col_legal_numbered_clauses`
> 19 points of share@5px to buy its 56 points of recall. The rule exists to serve `18_displacement`,
> which is worth 53.2 clean documents, so a global flip is a regression dressed as a fix. What is
> missing is not effort but a discriminator: the size of the placement error the box is correcting
> (`err`, already computed at DocxWriter.java:4647) has to decide which lines are anchored. That sweep
> is written down with a prediction in FINDINGS/04_chars_missing-ZGANCHOR-OFF-MEASURED-3DOCS-145400-relay.md
> and it did not fit the slot after the sub-agents and three Google probes.
>
>
>
>
> **The gate had no third leg, and now it has one.** `regress.py --check` compares `ENGINE-STAMP.json`
> against a live fingerprint of the engine tree, and refuses a commit when they differ - correctly, because
> an unmeasured change is not a pass. But nothing in the pipeline wrote the two files that evidence is made
> of, `benchmarks/RANKING.csv` and `STATE.json`, except a full `gate.py --budget 250` run that also owns a
> 54-minute scoring pass, a network ratchet and its own corpus rebuild. So *every* engine patch - including
> the one this project has already proved in Google - was refused by a gate whose evidence had no producer.
> `tools/p2w-bench/rank.py` is that producer: score from `p2w.rank()`, publish from `gate.publish_ranking()`,
> ten named refusals, exit 3 and nothing written when it cannot score the corpus. `test_rank.py` reports 0
> failures, each refusal fires, and `p2w.rank()` rebuilds the committed table byte for byte from its own rows.
> Two defects fell out on the way: `STATE.json`'s `engine` field held git's stderr (the tool ran `git log`
> with no cwd), so the evidence path the stamp depends on was dead for every run; and the stamp is forgeable
> because `_newer_than_engine()` compares commit times and an uncommitted edit has none. Reported, not fixed -
> that is a gate change, not a fixer's.
>
> **The patch this run went for is real, and the measurement that blocked it is a tool defect.** The
> unruled-row 15-twip snap (proved 41/42 → 42/42 on `16_right_aligned_amounts_txtpos` and
> `22_invoice_four_columns_txtpos` by the 07:13 run) applied clean, built, and converted all **214 documents
> with 0 failures**. Then `corpus-changed.py --record` said *"0 changed ... the engine did not move a single
> document"* - while the same two documents hash differently on the two engines
> (`5dedbd1f…`/`f58a9101…`, `7a0feaa7…`/`7af65a59…`). The reason is that `--record` diffs against the manifest
> it last wrote and rotates it forward, so a manifest recorded on a patched build reports the next patched
> build as unchanged - and the published table is measured on the unpatched engine. Follow that chain and
> `record → score nothing → rank.py publishes the old numbers under the new engine id → --stamp` completes
> without one document measured: the forgery the gate exists to prevent, reached through the tool built to
> make measuring cheap. The engine is back at HEAD and the corpus rebuilt on it.
>
> **One thing got better for everyone.** With the corpus complete for the first time, `regress.py --check`'s
> `google-safe` leg now **runs** - "no construct Google ignores has spread" - instead of being skipped for
> want of a `.docx` output directory. Every commit before this one passed without that leg.
>
> **And one class was closed as unrepairable rather than left to be retried.** The 127 `U+FFFD` in the two
> bank forms are not an extraction fault: the PDF's own `/ToUnicode` maps the ligature codes `<0123>`,
> `<0124>`, `<0126>` to `FFFD`, and the embedded subset carries **no `cmap` and no `post` table**, so the
> document holds no glyph→unicode fallback at all. Substituting by code number is fitted to one producer's
> subset layout; deleting the character turns "office" into "oce". Only glyph-outline matching is left, and
> that is a real option, written down, not a 20-minute one.
>
> **What the next run does first.** Fix `--record` to diff against `RANKING.csv`'s engine id rather than its
> own last write (a few lines), then: apply the patch, rebuild, convert (4 slices, ~14 min, measured this run
> at 0 failures), `--record`, `P2W_CHANGED_ONLY=1 p2w.py --budget 250`, `rank.py`, `measure_gate.py`,
> `--stamp`, commit. Two documents go clean in Google the moment it lands, and the 26 solo
> `18_displacement` documents are one row-height mechanism - the census is in
> `FINDINGS/18-DISPLACEMENT-CENSUS-26-SOLO-ROW-HEIGHT-29NOV-agent.md`.
>
> Accounts share 7% of their significant words - a different account (the cut is 50%).
>
> Accounts share 13% of their significant words - a different account (the cut is 50%).
>
> Accounts share 17% of their significant words - a different account (the cut is 50%).
>
> Accounts share 22% of their significant words - a different account (the cut is 50%).

Accounts share 17% of their significant words - a different account (the cut is 50%).

## What I measured in Google

Every row produced by `probe-docx.sh` from this sandbox on the engine at HEAD (`94a1bbbf417eb7d0`), each `.docx` built by this run with `ConvertOne`, each render exported from Google Docs.

| document | Google | failing checks | 18_displacement med / worst dy (pt) |
|---|---:|---|---|
| `31_times_body_arial_headings` | **42/42 PASS** | - | 0.9 / 2.1 |
| `601_fillable_admission_form` | 37/42 | 04, 18, 51, 53, 59 | 25.9 / 238.3 |
| `64_newspaper_uneven_columns_ad_boxes` | 39/42 | 18, 23, 26 | -23.7 / 58.6 |
| `70_magazine_drop_cap_photo_caption` | 41/42 | 18 | 2.9 / 3.1 |
| `78_mixed_english_devanagari_line` | 35/42 | 05, 17, 18, 26, 43, 47, 60 | 4.2 / 8.0 |
| `brochure-3col-with-sidebar-box` | 40/42 | 18, 59 | 0.9 / 4.1 |
| `gst-invoice-horizontal-rules-only` | 36/42 | 04, 18, 26, 44, 45, 60 | 4.3 / 6.9 |
| `newspaper-2col-fullwidth-headline` | 38/42 | 04, 18, 26, 45 | 4.6 / 5.1 |

Seven of eight are real placement errors; `31` is clean at HEAD and its stored verdict is stale.

## The txt

| | |
|:--|:--|
| Measured | **13 min ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dResearch-01` | prove a local .docx reaches Google render without an | 23:46 | - | not recorded |
| `gateExplore-02` | find why regress.py --check's third leg is starved a | 23:46 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 23:24 → running · 22 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 43 |
| Longest silence | **4.7 min** — from 23:24:44, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Obstacles | 1 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **9 min** | `#########` |
| build - compiling the engine | **4 min** | `####` |
| report - the report and the chain | **1 min** | `#` |
| other - not attributed to a tool | **8 min** | `########` |

The unattributed row is 10 distinct beat(s) that matched no phase. They said:

- `gaps+status`
- `report+classpick`
- `classpick leverage`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

**FIRST: spend one whole slot on the measurement, with a patch already in the tree.** The sequence is exact and measured this run: apply the patch, build (`pod-prep.sh` is warm, `javac` 43 s), 2 x `corpus-slice.py --budget 240 -j 4` (~8 min), `score-slice.py` until it prints DONE (~43 min, in 240 s slices), `rank.py`, `regress.py --stamp --only docx`, `regress.py --check`, commit, then `attempt.py --moved N`. Do not start it after minute 20 and do not stop it to write a report - write the report first, then start it.

**SECOND: `probe-docx.sh <name> [--docx path]` is the Google route and it works** - 13-28 s per document, no `s3key`. Use it for the after-number of any docx-side change, in a batch, instead of waiting for a gverify slot. It never deletes: it keeps its Drive Doc in the verify subfolder and adds a commit to the `probe-docx` branch.

**THIRD: refresh `31_times_body_arial_headings`.** It is 42/42 in Google at HEAD and the store has it failing `18_displacement`; the clean count is a floor until that row is re-measured. `FINDINGS/18_displacement-RESIDUAL-8-MEASURED-IN-GOOGLE-2350-relay.md` has the numbers and the command.

**FOURTH: `rank.py` has no caller** (`FINDINGS/GATE-PRODUCER-LEG-29NOV.md`): `regress.py:696` runs `corpus-slice.py` and never scores or ranks. Wire it, or the docx stamp stays a 51-minute manual sequence that no run has yet completed inside its slot.

**The .txt is 209/214 and the last five are real `PdfToWord` defects, not checks** - 600's free-text `/Contents` is emitted twice (`PATCHES/600-annotation-runs-subtype-25NOV.patch` has the fix, docx-scope), 601 loses two `3`s, `041122` writes 127 `U+FFFD`. `PATCHES/txt-meta-annotation-26NOV-relay.patch` is the txt-only variant of the 600 fix but still touches `PdfToWord.java`, so scope.py will call it docx.

---
