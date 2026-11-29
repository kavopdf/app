# P2W Fixer - Run Report

**29 Nov 2026 · slot 20:29 → running IST · 51 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - kept change: 6 code commit(s) in this window, first: watchdog 21:07: report wording tightened, number vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; .txt age: measured 10.7 h ago vs nothing re-measures it on a schedule; run window: RUN.json says this run began at 20:29 vs TIMELINE.jsonl records the claim at 19:22, so the window was reset and the duration is short |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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

## This run: the slot was lost to a claim that never reached origin

The slot was taken at 14:48 UTC and lost at 15:41 UTC to the :45 fixer cron, which was right to take
it: origin still showed a claim from 13:52 whose last beat was 11:12.

The reason origin never saw this run's claim is a defect in `round.py`, not in the run's work.
`claim()` pushed with `timeout=250` and, on failure, retried with `timeout=180`. That is 430 s of
possible work inside a 300 s call. The push hung, the call was killed at 300 s, the claim commit
stayed in this sandbox, and nothing was printed - not success, not failure. Everything local then
said "you hold the slot", and the heartbeats kept saying it for 53 minutes.

Fixed in this commit, both halves of the same fault:

1. Every push in `claim()` is bounded so the function returns inside one call: 250 -> 90 s, retry
   180 -> 60 s, fallback 180 -> 60 s (worst case 210 s).
2. The claim is verified against `origin/main:ROUND.json`, not against the push's exit code. A claim
   that is local only prints `WARNING: the claim is LOCAL ONLY (origin says ...)` and returns 1.

Evidence: `--claim-fixer` on the live tree returns `fixer busy - last activity 4 min ago` in 4.4 s
(the fast path, and it did not steal the rival's slot); the new verdict was exercised on the two cases
it must separate and printed `LOCAL ONLY` for this run's unpushed 14:48 claim and `on origin` for the
rival's. The timeout path itself was not reproduced - it needs a slow network on demand - so that half
rests on the killed call, the timestamps and the arithmetic 250 + 180 > 300.

Written up in `FINDINGS/claim-push-race-lost-slot-1529-f1x.md`.

## The one number that moved: the gate

The corpus was 134 documents short of a build when this run started, and the commit gate rebuilds what
it needs. A first commit attempt was killed at 250 s inside `regress.py --check`. After finishing the
conversion in `corpus-slice.py` slices (214/214, stamp written for engine `f4ce54f2`), the same commit
with the same hook took 68 s and printed `PASS - nothing got worse in both formats, and the table
matches this engine`. So the gate is not what refused this run.

## Two agents, and what each returned

- **google-render-route.** Proved `ConvertOne` -> local .docx -> Drive import -> export PDF -> 42
  checks can run from a fixer slot in one command, and built `gverify-local.py` for it. Proved the
  limit honestly too: bytes not already in Drive cannot be uploaded - the platform `upload` tool is
  not bound to this agent, and a sandbox path as `s3key` returns `HTTP 403: The file key does not
  belong to this project or session`. Its control matched the committed verdict (41/42,
  `60_text_column_right_edge`).
- **gate-producer-leg.** Diagnosed the starved leg to file:line: `check()` calls only
  `corpus-slice.py` (regress.py:654) and `google_safe.py` (682) and never `rank.py`; also found
  `benchmarks/STATE.json` stores `"engine": "fatal: not a git repository ..."`, so
  `_measured_on_this_tree()` compares against a git error string. It ran out of budget before
  implementing the fix.

## The class I would have taken

`18_displacement` - 53.2 clean documents by `classpick.py --leverage`, the largest block, and its
patch is already ruled: it converts 214/214. It is blocked on the gate's producer, not on the engine.

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 20:29 | **lead** | 0/203 | P-A fit-reserve patch built (44s), converted 214/214 on it, then scored 203 of 213 documents: 56 worse, 10 better, 137 identical, net -222.7 share5, page count unchanged everywhere. Patch reverted. Th |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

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
| Measured | **10.7 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `googResearch-01` | prove a local .docx can reach Google render + 42 che | 21:18 | - | - |
| `gateExplore-01` | find why regress.py --check's third leg is starved a | 21:18 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 20:29 → running · 51 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 15 |
| Longest silence | **35.8 min** — from 20:32:41, after `relay: probing soffice render failure on the 10 unmeasured documents` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **35 min** | `###############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **14 min** | `######` |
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
