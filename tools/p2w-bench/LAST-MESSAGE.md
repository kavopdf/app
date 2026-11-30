# P2W Fixer - Run Report

**01 Dec 2026 · slot 03:19 → running IST · 1h 14m**

> **9 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Progress

| Check-instances passing | **0** of 0 (0.0%) on 0 documents |
| Check-instances still failing | **0** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 3 vs ATTEMPTS.json history 2 |
| Document-moves this run | **9** — 3 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **0** of the **206** scored re-measured on this engine (a05b20eb05fe0fc8) - every row was measured on `f4ce54f257d15f1c` (206 of 206), newest 2026-11-30T13:00:22. **48** of the 206 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 206 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (56 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:44 | **lead** | 0/9 | f6814b7a falsified by a 9-of-9 paired measurement on one pod: the reverted engine reproduces the 28 Nov table to two decimals on every one of the 9 regressions, and 74_balance_sheet_indented_subitems |
| 04:33 | **kept** | 9/None | reverted f6814b7a cell-before LINE_BASE scaling: first full corpus pass on f4ce measured 9 table documents worse (5.29->12.09, 2.15->8.69, 14.34->16.80, 38.49->40.51, 6.25->8.04, 2.45->4.04, 7.63->8.5 |

## What this run did, in its own words

**The gate was the work, and the gate was refusing for a real reason.** `regress.py --check` refused
every commit for two days on `ENGINE CHANGED (docx): table measured on cb087222b584f145, the tree is
f4ce54f257d15f1c`. I traced the stamp: `cb087222b584f145` is the fingerprint of the *per-table snap
patch* that `f985d0c1` measured, found 58 better / 9 worse, and reverted - it stamped the patch's
engine and left the published table alone. The table under it was measured on `a05b20eb05fe0fc8`
(28 Nov), and the tree had moved to `f4ce54f257d15f1c` at `f6814b7a` (29 Nov) whose message claims
"corpus measured, no regression" and which never committed a table. So the stamp was wrong, but the
refusal was right: nobody had measured `f4ce54f257d15f1c`.

**So I measured it - 213/213, first complete pass on that engine, in one slot.** Against the committed
table: 56 better, 9 worse, 148 equal. The 56 are sub-0.15 noise. The 9 are all table documents and all
large: `68_journal_wide_table_spanning` 5.29 -> 12.09, `marksheet-subject-left-marks-right` 2.15 ->
8.69, `purchase-order` 14.34 -> 16.80, `itr-computation-with-slab-table` 38.49 -> 40.51,
`76_devanagari_table` 6.25 -> 8.04, `salary-slip-corporate` 2.45 -> 4.04, `370_offer_letter` 7.63 ->
8.58, `600_reviewed_invoice_with_annotations` 61.86 -> 62.40, `gst-invoice-3line-items` 1.12 -> 1.42.
**Not one table document improved.** That is the exact population `f6814b7a`'s one-line change can
reach - it moves a cell's text up by 0.1 x the row deficit - and it is a coherent regression, not noise.

**The 03:44 baseline run reached the same verdict independently**, by a paired 9-of-9 measurement on one
pod (`FINDINGS/f6814b7a-falsified-9of9-paired-01DEC.md`), and recorded it as a lead. Two independent
measurements of the same 9 documents agree, which is the evidence this needed.

**So I reverted the change and re-measured the whole corpus on the reverted tree.** `git checkout
f6814b7a^ -- DocxWriter.java`, recompile, re-convert 214, re-score 213, txt restamp 214:

* `regress.py --check`: **docx: no document got worse, and no new one joined the debt** - the 9 are back
  at their committed numbers, and the 84-document debt did not grow;
* txt: 214 scored, **0 newly clean, 0 newly failing, 214 unchanged** - the hunk cannot reach a .txt byte;
* `measure_gate.py`: **READY - every document measured**; the stamp is earned for both formats
  (docx `a05b20eb05fe0fc8`, txt `b030e6edde531cbf`) and `regress.py --check` **PASSES** on the pushed tree.

**The cost, stated plainly.** The engine moved, so the 206 Google measurements in the store were taken on
an engine that is no longer this one; the `:20 gverify` cron re-measures up to 60 a run, about 4 runs for
the 206. That cost was already being paid - the store has been on the wrong engine since 29 Nov - and it
is now paid against an engine that passes the gate.

**What would overturn this:** a Google render of the 9 showing `f4ce54f257d15f1c` better than
`a05b20eb05fe0fc8` on the same checks. LibreOffice is a proxy; if Google disagrees, re-apply
`git show f6814b7a -- app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` and measure those 9 in
Google *first*. Until then the instrument says regression and the gate is right.

**One instrument defect found, not fixed:** `regress.py --stamp` prints `stamped docx to engine <fp>`
using the all-java fingerprint while it writes the docx-only one - it printed the *txt* id
`94a1bbbf417eb7d0` for a docx stamp of `f4ce54f257d15f1c`. The file written was right; the line a run
reads to check its own work was not.

### The run before this one said

>
>
> **The last run asked for one thing and it was the right thing: name the five `01_page_count` documents.**
> It said nobody had, and it said the answer was one Drive round trip over the 31. Two delegated reads and a full
> render later, the answer is that **there are no five**. Measured on all 31 documents the patch changes, in
> Google, with a HEAD control on six of them: page count is identical to HEAD on every one, and the only two
> documents that mismatch their source PDF mismatch it at HEAD too - they are the two the store already
> carries as `page_count_refused`.
>
> **That contradicts the 20:02 finding, and the contradiction is worth more than a fix.** That finding is what
> has kept this patch on the shelf for four runs: 515 → 545 failing check-instances, `01_page_count` 0 → 5,
> `55_orientation_mix` 0 → 5. I could not reproduce any of it. Against the store as baseline, the 29
> comparable documents go **1261 → 1266 passing**, five checks stop failing, **none start failing**, and 24 of
> the 29 reproduce their stored failing set exactly - which is what says my render and scoring path is the
> store's instrument and not a lookalike. Two documents reach 47/47: `303_discharge_summary` and
> `342_packing_list`, the two the earlier run also found.
>
> **I did not land the patch, and the reason is the gate, not the evidence.** `regress.py --check` refuses an
> unmeasured engine, and the corpus table is still stamped `cb087222b584f145` against a tree at
> `f4ce54f257d15f1c`. I spent the middle of the slot finding out why that stamp could never be earned: a
> `sys.path` insert in `benchmarks/p2w.py` pointed at `<root>/p2w-bench`, a directory that does not exist.
> One line, and the stamp writes. The corpus pass then reached **206 documents measured, 7 short of the 213 the gate expects** before the slot ran out;
> `rank.py` will not republish the table on a partial pass, so `measure_gate.py` still says NOT READY and
> `regress.py --check` still refuses. **Those 7 documents are the whole of the work between this patch and a
> commit**, and they are named as the first job below.
>
> **Two refutations I got for free, before they cost a run.** The 30 Nov relay's next idea was to gate the
> correction on `ctx.flowTw` against `ctx.budgetTw`. A delegated read of the code: `budgetTw` is the paper's
> height, not remaining space; a table is charged to `flowTw` at line 7206, after the row loop; and line 6606
> sums `rowLineTw`/`rowTwHere` and never `rowHeightTw`, so the ledger cannot see the correction at all. The
> gate as stated is a tautology for a shortening. Measured over all 31 documents, the correction also **never
> makes a row taller** - every corrected row is 15 or 0 twips shorter, 31 of 31 documents net shorter - so a
> page-count *increase* was never available to it. Both go into FINDINGS.
>
> **What the next run should do.** (1) Finish the 7: `benchmarks/p2w.py --budget 200` until it prints
> `remaining 0`, then `rank.py`, then `measure_gate.py`, then `regress.py --stamp --only docx`. (2) With the
> stamp earned, commit `ROW-BORDER-PAIR-GUARDED-30NOV.patch` - the blast radius is exactly 31 documents,
> 29 of them measured here with 0 regressions. (3) Before committing, settle the contradiction the cheap way:
> re-render 5 of the 29 on the *store's* path (`gh-to-drive.py`, release asset + `UPLOAD_FROM_URL`) and see
> whether page count moves. If it does, the difference is the render path and this run's number is the one to
> trust; if it does not, the 20:02 table is wrong and every run that deferred to it lost a day.

## The txt

| | |
|:--|:--|
| Measured | **5.3 h ago** |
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
| Slot window | 03:19 → running · 1h 14m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 263 |
| Longest silence | **4.9 min** — from 03:42:56, after `score-slice: slice 1 starting, 5 to go` |
| Silences over 2 min | 5 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **7 min** | `##` |
| fix - diagnose and change the engine | **4 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **39 min** | `############` |
| other - not attributed to a tool | **20 min** | `######` |

The unattributed row is 13 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 213 to go`
- `score-slice: slice 1 starting, 153 to go`
- `score-slice: slice 1 starting, 93 to go`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 26 item(s) you can close - run pending.py and take them in its order before the class below. LAND THE GUARDED PATCH — it is Google-verified and nothing else is this close. 30 Nov 22:18 run measured PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch in Google on 4 documents (FINDINGS/18-DISPLACEMENT-GUARDED-PATCH-MEASURED-IN-GOOGLE-30NOV-fixer-2300.md): 303_discharge_summary 46/47 -> 47/47 CLEAN, 342_packing_list 46/47 -> 47/47 CLEAN, 314_tender_rfp_boq 44/47 -> 44/47 UNCHANGED (the regr-01 claim that it falls to 41/47 is refuted for this patch - it measured the unguarded one), boq-tender-bill-of-quantities unchanged. Do NOT spend the slot re-verifying it. The price is the local rescore and nothing else: apply patch, build 53 s, corpus-slice 214 (~9.5 min, 3 slices), then score-slice.py until DONE (~43 min) starting by minute 10, then rank.py, regress.py --stamp --only docx, regress.py --check, commit, push. The Google leg needs NO corpus pass: regress.py:213/255 compare per-document failure COUNTS between HEAD and the working tree and never read the engine field, so an unmeasured document is neutral. If the slot cannot hold the 43 min, do not start it - a rescore killed mid-flight leaves the tree unmeasured.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
