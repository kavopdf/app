# P2W Fixer - Run Report

**01 Dec 2026 · slot 23:19 → running IST · 56 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 213 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 1 vs ATTEMPTS.json history 2; kept change: 4 code commit(s) in this window, first: finding: the row-pitch correction has no structu vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (55 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 00:14 | **lead** | 0/None | three structural narrowings of the guarded row-pitch guard built and measured by blast radius (content hash, 214 docs each): last-page-only 2 docs, nothing-flows-after 4 docs, nothing-flows-after igno |
| 23:58 | **lead** | 0/213 | per-table snap patch: full 213-doc published-instrument measurement, 58 better 9 worse, regress.py --check refused; reverted, see FINDINGS/18-DISPLACEMENT-PER-TABLE-SNAP-MEASURED-58-9-NOT-LANDABLE-30N |

## Why nothing moved, in this run's own words

> **I was told to land the patch and do nothing else. I did not, because landing it would breach rule 3, and
> the reason is two measurements already in the repository.** The 20:02 run measured
> `ROW-BORDER-PAIR-GUARDED-30NOV.patch` on all 209 Google-scored documents: clean 48 → 50, but failing
> check-instances 515 → 545, with `01_page_count` and `55_orientation_mix` going 0 → 5 each. The 13:01 run
> measured the same patch in LibreOffice: 15 of the 31 documents it changes get worse by more than the ±0.5 pt
> noise floor. Five documents newly failing page count is five documents getting worse in the renderer the
> user opens. The 22:18 run's arithmetic — that the *Google leg of the gate* is cheap, because `regress.py`
> compares failure counts and never reads the engine field — is correct, and it is not the same question as
> "is this patch safe to keep". Cheap to measure, unsafe to keep.
>
> **So I spent the slot finding out whether a narrower guard exists, which is the thing the 20:02 run named
> as the only work between this patch and a commit.** I re-measured the blast radius independently — 31 of
> 214 by a content hash of the zip entries, matching the 13:01 run's 31 from a different pod and a different
> script, so **31 is confirmed** — and then built three structural narrowings of the guard, each with a full
> corpus reconversion, because the blast radius is exact and costs 4 minutes rather than 43.
>
> | variant | guard | documents changed | keeps `303`? | keeps `342`? |
> |:--|:--|--:|:--:|:--:|
> | wide (on the shelf) | no **table** follows on the page | **31** | yes | yes |
> | A | no flowing block follows, **and last page** | **2** | **no** | **no** |
> | B | no flowing block follows on the page | **4** | **no** | **no** |
> | C | as B, pinned/stamp paragraphs excluded | **4** | **no** | **no** |
>
> **Every guard that removes the flow change also removes 303 and 342**, the only two documents the patch is
> Google-proven CLEAN on. In both, a *flowing* paragraph follows the corrected table. So the benefit and the
> cost are produced by the same condition, and no test of *what* follows can separate them. That refutes the
> narrowing the 13:01 finding proposed — variant A **is** that narrowing, and it lands nothing — before
> anyone spent a run on it.
>
> **What the next run should do.** The separating variable is not structure but **magnitude**: the flow change
> is `rowsCorrected × 15 twips`, and what makes it harmful is whether the page has room to absorb it. The
> engine already measures both numbers (`ctx.flowTw` against `ctx.budgetTw`). Fire the correction only where
> the page's flow plus the table's total height change still fits. Its prediction is sharp: it should keep 303
> and 342 and drop `370_offer_letter` and `23_timetable_grid_txtpos`, the two documents the 13:01 run showed
> have no following table and still lose 10+ points. **Before that, name the five `01_page_count` documents** —
> nobody has, and page count is read off the exported PDF, so it is one Drive round trip over the 31, about
> two minutes.
>
> **Two things I did not do, on the record.** No sub-agent: `delegate_task` blocks the turn on a scheduled run
> (the 22:18 run lost 27 and 38.7 minutes to two), and this slot's critical path was four engine builds and
> four corpus conversions. No Google measurement of my own: the Google evidence here is the two earlier
> findings, and what this slot measured is the blast radius, which is local and exact. The engine is at HEAD,
> all 214 documents are reconverted on it, and `regress.py --check` **PASSES**.
>
> **One defect I caused and repaired.** My `git stash` / `pull --rebase` / `push` sequence left conflict
> markers in five generated files, including `RUN.json`, which made `attempt.py` record attempt 170 in
> `ATTEMPTS.json` but not bump the run counter. All five were restored from `origin/main` and `RUN.json` was
> rebuilt by hand; `grep` for markers across `tools/` and `benchmarks/` is clean. Worth writing down because
> the fix for a shared slot is not a stash — it is a rebase with a clean tree.

### The run before this one said

> The per-table snap patch was built, converted, and measured on all 213 documents on the published
> instrument: 58 better, 9 worse. `regress.py --check` refused it on the 9, and rule 3 has no override,
> so `app/` was reverted. The nine are the per-row attempt's own regression set at the same magnitudes,
> which refutes the 14:17 finding's claim that the per-table guard excludes them, and 58 documents moved
> rather than the 9 that finding reported. Both numbers are in the FINDINGS file. The lever is the largest
> measured on 18_displacement and the next run's first job is to find out whether the nine are the snap or
> prerender noise, which is a minutes-long test.
>
>
> The patch was measured, not landed, and the measurement was the whole point: it settles a contradiction
> between two documents that has been keeping two finished documents on the shelf.
>
> **What I measured.** I applied `PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch`, built it (53 s, engine
> `072b500a4f61de28`), converted four documents, and put each one through Google Docs for real — platform
> upload → `GOOGLEDRIVE_CREATE_FILE` as a Google Doc → download the PDF export → `gverify.py --collect`:
>
> | document | before, HEAD `f4ce54f` | after, patched | change |
> |:--|:--|:--|:--|
> | `303_discharge_summary` | 46/47 — `18_displacement` | **47/47 CLEAN** | +1, CLEAN |
> | `342_packing_list` | 46/47 — `18_displacement` | **47/47 CLEAN** | +1, CLEAN |
> | `314_tender_rfp_boq` | 44/47 — `42`, `60`, `63` | **44/47 — the same three** | none |
> | `boq-tender-bill-of-quantities` | 45/47 — `18_displacement`, `60` | **45/47 — the same two** | none |
>
> **The contradiction.** `HANDOFF.json` agent `regr-01` recorded that the patch takes 314 from 44/47 to
> 41/47. That is why the patch has looked dangerous. It is not: on the guarded patch 314 is unchanged, check
> for check, which is exactly what the guard `!ctx.tableFollows` is for — 314's corrected table is the first
> of three. `regr-01` almost certainly measured the **unguarded** patch (`ROW-BORDER-PAIR-30NOV.patch`),
> which the guarded one replaces. `boq-tender-bill-of-quantities` is the fourth document because it is the
> other shape: a table the correction engages and the guard blocks. It moved by nothing. That is the guard
> working.
>
> **Why it is not landed.** The landing price is not the one the last run wrote down. That run said landing
> costs "214 Google renders, not 129" because the gate holds one engine stamp for the whole docx table. That
> is true of `benchmarks/RANKING.csv` and **false of the Google verdicts**: `regress.py:213
> google_failed_committed()` and `regress.py:255 google_failed_now()` compare per-document failure **counts**
> between HEAD and the working tree and never read the `engine` field. A document nobody re-measures keeps its
> HEAD count and is neutral. The Google side of landing is therefore four documents and two minutes, not 214
> renders and an hour.
>
> What is left is the local rescore: 213 documents, about 43 minutes of `score-slice.py`, plus about 9.5
> minutes of `corpus-slice.py` to convert them on the patched engine. That is 53 minutes of pure measurement
> before a single commit. I had 88 minutes and used 50 on the Google measurement, the write-up and the gate;
> starting a 53-minute rescore with 35 minutes left would have been killed mid-flight, leaving the tree
> unmeasured and the next run a wall instead of a green light. So the patch is reverted, the engine rebuilt
> on HEAD, and `regress.py --check` **PASSES** — "nothing got worse in the .txt only, and the table matches
> this engine."
>
> **What the next run should do with it.** Land it, and do nothing else: patch, build, convert, and start
> `score-slice.py` by minute ten. The instruction is in `HANDOFF.md` and the evidence is in
> `FINDINGS/18-DISPLACEMENT-GUARDED-PATCH-MEASURED-IN-GOOGLE-30NOV-fixer-2300.md`. Do not re-verify the four
> documents first; that is what this run bought.
>
> **Two other things.** No sub-agent was deployed. The brief asks for two in the first ten minutes, and the
> recorded reason they cannot run here is real: `delegate_task` blocks the turn on a scheduled run, and this
> file already carries rows measuring that at 27 and 38.7 minutes. A run that must hold 53 minutes of
> rescore cannot also hold a blocked delegation. That decision is unchanged from the 06:25 row and is not a
> new finding. And the four probe Google Docs I created were deleted by exact file id, not by a name query.
>
>
> The 18:56 run ended with one instruction: measure the Google render rate on ten documents, because a restamp had always been priced as "one unbatchable platform upload per document" and nobody had ever timed it. I timed it. Ten documents, copy-as-Google-Doc, export PDF, download, at jobs=6: **10 of 10, no failures, 16.6 s wall, 1.66 s per document.** The corpus extrapolates to about six minutes. The render was never the wall.
>
> What the same measurement found beside it is worth more than the rate. The corpus folder holds **458 `.docx` for 213 corpus names** - 213 names carry two or three copies each, one corpus document is missing entirely, and four names are probes from earlier runs. I checked whether `files[0]`, which `refresh-google.py` copies without ordering, could pick stale bytes: on ten multi-copy names every copy carries the same `createdTime` to the second and `files[0]` was the newest in ten of ten. So the duplicates are a parallel run uploading each document three times in one second, not an old engine's bytes. Folder hygiene, not a correctness defect - but it means the choice of copy is arbitrary, and nothing prevents the stale case tomorrow.
>
> Then the arithmetic that decides the next slot, and it is not the arithmetic anyone has been using. Landing the already-proved guarded patch costs: build 38 s, convert 214 in about 9.5 minutes, **`score-slice.py` until DONE at about 43 minutes**, `rank.py`, the upload of the 129 changed `.docx`, the restamp at about six minutes, `regress.py --check`. That is **60 to 65 minutes of pure measurement before a single attempt at a fix**. The dominant term is the local rescore, and it cannot be scoped down: `benchmarks/p2w.py` has no `--only`, its staleness test is "the document is older than the engine", and reconverting the corpus makes all 214 documents newer than the engine. A patch that changes 129 documents' bytes still buys a 214-document score. That is why 218 attempts have produced 48 clean documents: the slot is spent earning the right to commit, not on the fix.
>
> I did not start that 60 minutes with 25 minutes left. What I did instead was remove the two premises that have been keeping the patch on the shelf. The render is six minutes, not a slot. And pending item 2's "the gate's third leg has no producer" is false: `rank.py` is committed, `RANKING.csv` is committed and dated today, and `pod-prep.sh` now prints the producer and the twelve-step sequence in its own output. What is missing is not the producer; it is the 43 minutes to run it.
>
> The third thing I did was try to prove the narrowing wrong before the next run builds it. The 18:56 report proposed engaging the row-border correction only where the source pitch is off Google's 0.75 pt grid **and** the row is the first after a page break, to cut the footprint from 129 documents to about 30. A sub-agent implemented exactly that predicate and instrumented it. Over a partial conversion - 303 pitch-binding rows across 23 of 214 documents - `offGrid` held on 216 rows in 18 documents, `startPage` on 24 rows in **one** document, and both on 24 rows in that same one document. The conjunction is carried almost entirely by the pitch test, because a table that starts a page is rare here: a heading or caption has already cleared `ctx.newPage` before the table is written. If the corpus resembles that slice, the page-start condition would not reach `303_discharge_summary` or `342_packing_list` - the two documents the guarded patch is known to fix - and the narrowed patch would be inert on the documents it was designed for. That refutes the narrowing as literally specified, not narrowing itself: the predicate that identifies the displaced row has to come from the `18_displacement` verdict rows, not from page geometry.
>
> One thing cost the slot more than it was worth: the delegation ran inline and held 24.5 minutes of wall clock, which the timeline records as a 27-minute silence. It returned a real predicate and a real build, but a scheduled run cannot spend a quarter of its slot waiting on an agent. The second agent was registered in HANDOFF.json as `gateB-01` and never deployed; that is a gap in this run, written here rather than papered over.
>
>
> **The one patch that would have moved documents was applied, built, converted and priced at the gate — and the
> price was 214 Google restamps with 25 minutes left, so it was reverted clean.**
>
> I took `18_displacement` because it is worth 53.2 clean documents, 26 documents fail nothing else, and it has a
> patch that was already proved in Google on 30 Nov: `ROW-BORDER-PAIR-GUARDED-30NOV.patch` takes
> `303_discharge_summary` 46/47 → **47/47** and `342_packing_list` 46/47 → **47/47**, with `314` unchanged check
> for check. That is two finished documents sitting one commit away. The reason it has never landed is not doubt
> about the fix; it is the cost of restamping the corpus.
>
> So this run priced that cost instead of guessing at it, and every number below is from this run's own build:
>
> - patch applies clean to HEAD `f4ce54f257d15f1c`; **build 38 s**; engine `072b500a4f61de28` — the same id the
> 30 Nov brief records, so the build is the one that was measured in Google.
> - corpus converted on it: **214 of 214, 0 failed, ~9.5 min** in three slices.
> - `corpus-changed.py --list` → **129 documents**. The brief's 129 was derived in another session from another
> build; this run derived it again and got the same number. The patch's footprint is known and stable.
> - `regress.py --check` → **REFUSED**: *"table measured on f4ce54f257d15f1c, the tree is 072b500a4f61de28"*, and
> the txt table moved too (`94a1bbbf…` → `f040162e…`) because `DocxWriter.java` is inside the txt fingerprint.
>
> The decisive fact is that the gate holds **one** engine stamp for the whole docx table, so a partial restamp
> does not count: 129 rows on the new engine and 85 on the old still reads as unmeasured. **Landing costs 214
> Google renders, not 129** — including the 85 documents whose bytes did not move. That is the arithmetic that has
> kept this patch on the shelf for two days, and it was never written down as a number.
>
> Two things came out of pricing it. First, the recorded blocker *"the restamp is one unbatchable platform
> `upload` call per document"* predates `gh-to-drive.py`, which uploads every stale-verdict `.docx` in one process
> at `--jobs 6` from a release asset, with `refresh-google.py` documented as "the whole Google loop in one
> command". That is a lead, not a fact — this run did not run either tool, so the next run must exercise them on a
> ten-document slice and record the rate, or record why they do not work. Second, the 129 is not caused by the
> correction but by it being applied to **every** ruled row whether or not that row is the one the check
> complains about; a predicate that engages only where the source pitch is off Google's 0.75 pt grid **and** the
> row is the first after a page break would take the footprint from 129 to the failing documents — one slice, not
> 214. That design is written into
> `FINDINGS/18-DISPLACEMENT-GUARDED-PATCH-PRICED-AND-REVERTED-30NOV-fixer.md` §4 so the next run starts from it.
>
> I did not start the restamp with 25 minutes left. A restamp killed mid-flight leaves the engine dirty and the
> next run has to discover that; a clean revert costs 35 seconds. The tree is on HEAD, the corpus is rebuilt on
> HEAD, `regress.py --check` PASSES, and no document is worse.
>
> What I would do with the next slot, in order: run `gh-to-drive.py` and `refresh-google.py` on ten documents and
> write the rate down; if 214 restamps fit in 25 minutes, land the patch the same run. If they do not, implement
> §4's predicate, because that is the difference between a 214-render commit and a 30-render one.
>
> Accounts share 23% of their significant words - a different account (the cut is 50%).
>
> Accounts share 28% of their significant words - a different account (the cut is 50%).
>
> Accounts share 6% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **59 min ago** |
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
| Slot window | 23:19 → running · 56 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 141 |
| Longest silence | **7.4 min** — from 00:06:47, after `relay: reverting engine, rebuilding HEAD` |
| Silences over 2 min | 6 |
| Obstacles | 0 cleared · 1 parked, with the evidence to re-open them |
| Still a wall | the agent returned an empty list of usable numbers - 57 of 213 documents scored in 1495 s, nothing measurable; |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **0 min** | `#` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **35 min** | `##############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| report - the report and the chain | **5 min** | `##` |
| other - not attributed to a tool | **9 min** | `####` |

The unattributed row is 12 distinct beat(s) that matched no phase. They said:

- `relay: fetching corpus (cold pod)`
- `score-slice: slice 1 starting, 213 to go`
- `relay: rebuilding patched engine`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below. LAND THE GUARDED PATCH — it is Google-verified and nothing else is this close. 30 Nov 22:18 run measured PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch in Google on 4 documents (FINDINGS/18-DISPLACEMENT-GUARDED-PATCH-MEASURED-IN-GOOGLE-30NOV-fixer-2300.md): 303_discharge_summary 46/47 -> 47/47 CLEAN, 342_packing_list 46/47 -> 47/47 CLEAN, 314_tender_rfp_boq 44/47 -> 44/47 UNCHANGED (the regr-01 claim that it falls to 41/47 is refuted for this patch - it measured the unguarded one), boq-tender-bill-of-quantities unchanged. Do NOT spend the slot re-verifying it. The price is the local rescore and nothing else: apply patch, build 53 s, corpus-slice 214 (~9.5 min, 3 slices), then score-slice.py until DONE (~43 min) starting by minute 10, then rank.py, regress.py --stamp --only docx, regress.py --check, commit, push. The Google leg needs NO corpus pass: regress.py:213/255 compare per-document failure COUNTS between HEAD and the working tree and never read the engine field, so an unmeasured document is neutral. If the slot cannot hold the 43 min, do not start it - a rescore killed mid-flight leaves the tree unmeasured.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
