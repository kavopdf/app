# P2W Fixer - Run Report

**29 Nov 2026 · slot 21:11 → running IST · 1h 24m**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 12.0 h ago vs nothing re-measures it on a schedule |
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
| Working on | `-` - taken from the pending list (67 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 21:56 | **kept** | 0/214 | launch attribution: a conversion granted < 10 s, or one that returned in under 10 s having written nothing, is no longer charged to the document. Stub-renderer probe, before 2 of 3 scenarios charged the never-ran case, after 0 of 3 with the real no-render still charged (the control) |
| 22:14 | **lead** | 0/214 | the ten unrenderable documents are 13-65 s each, three over a minute, ~300 s for all ten; a 250 s `prerender()` pass from a clean cache renders 3 of 10 and never launches six. `ConvertAll` on a shard of symlinks does 10 in 90 s where the corpus slicer does 7 per 240 s |

## Why nothing moved, in this run's own words

> Nothing moved because the thing in front of this pipeline is not a document, it is the gate. The last
> run left a precise instruction - the ten documents that stop `rank.py` publishing "render in 7-9 s by
> hand and 6 of 6 in one 9 s batch", so the failure is the launch and the fix is to stop charging a
> 0-second no-render to the document. I took that as the hypothesis and tried to refute it before
> building on it.
>
> The first half does not reproduce. One plain soffice launch over the same ten `.docx`, fresh profile,
> no warm-up, does not finish in 200 s. Run one at a time, the ten take 14.6, 17.8, 17.0, 13.2, 14.3,
> 15.9 and 34.6 s, and three of them (`041122-Account_Opening_Form`,
> `Account_Opening_Form_Fillable_filled`, and `324_loan_amortisation_schedule` on a bad day) produce
> nothing inside 60 s. That is ~300 s of renderer time for ten documents, which does not fit one
> `p2w.py --budget 250` call - so the pass that has to feed `rank.py` cannot complete in a call on the
> strength of the cache alone, and the retire rule is what turns "not this call" into "never".
>
> The second half is real, and I could reproduce it deterministically instead of hoping for it. With a
> stub in place of soffice that exits 0 and writes no PDF, the old code charged the document 1 of 2
> when the launch never ran at all (0.2 s of conversion, 30 s granted), and two of those retire it.
> The clock that decided the charge started before `_soffice_warm()`, so warm-up, the profile sweep and
> the fresh-profile recursion all counted as the document's own time. `benchmarks/p2w.py` now records
> what the conversion was granted and how long it ran, measured after the warm-up, keeps the best
> attempt in a call rather than the last, and charges only when both are at least the 10 s floor. The
> control still charges: a 20 s conversion with a 60 s window that writes nothing is a fact about the
> document, and the ledger keeps saying so.
>
> The gate is the other half, and it is worse than reported. `regress.py --check` never finished - 4 m
> 45 s and still running, killed - because it reads 214 committed Google verdicts with 214 separate
> `git show` calls at 0.8-2.7 s each on this pod. One `git cat-file --batch` does the same 206 verdicts
> in 16.5 s, verified against 8 sampled blobs and against the 515 failing check-instances the report
> quotes. That was one of two costs; the other is the corpus build inside the same check, which is 194
> documents short on a cold pod and pays a JVM start per document. `ConvertAll` on a directory of
> symlinked PDFs reuses one JVM and converted all ten of mine in 90 s, 0 failed. Making the slicer use
> it is worth more than any class in the table: it is the difference between a gate that can be earned
> inside a slot and one that cannot, and it is the first thing the next run should do.


---

### The run before this one said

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

## The txt

| | |
|:--|:--|
| Measured | **12.0 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 21:11 → running · 1h 24m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 24 |
| Longest silence | **33.4 min** — from 21:45:19, after `relay: isolating the slow batch - warm-up vs plain soffice` |
| Silences over 2 min | 8 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `##` |
| build - compiling the engine | **3 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 00m** | `################` |
| report - the report and the chain | **13 min** | `####` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 37 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
