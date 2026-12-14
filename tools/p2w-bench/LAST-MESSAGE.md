# P2W Fixer - Run Report

**15 Dec 2026 · slot 00:55 → running IST · 52 min**


**Stage A.** Google refused **15 of 244**, LibreOffice refused **6 of 244**. Both must read 0 before any other row may be taken, so `[page-count]` was the only work and this run took it.

I took the arm this repository had carried unlanded for six runs — the floored box declared `exact` — because it was the one with a measurement behind it (LibreOffice 6 → 2, one Google refusal closed) and the only thing it lacked was the full-corpus Google leg. I built it, reproduced the LibreOffice result to the page, then measured Google on **all 244 documents**. Google refusals went **15 → 31**: seventeen documents that are clean today became refused, bought with four LibreOffice ones. Reverted, measured, committed as a finding. Nothing landed, and that is the correct outcome — Google is primary.

**The arm, and why it fails.** `DocxWriter.spacing()` floors a paragraph whose pitch is under one line box and wrote the floored value under `lineRule="auto"`, where `w:line` is 240ths of a line, not twips. Declaring the floored box `exact` reads the same number in the unit it was solved in, and LibreOffice lays the pitch the page drew: **refusals 6 → 2**, four documents cleared, reproducing the 14 Dec measurement exactly. In Google it is the opposite: under `auto` Google honours a short `w:line` and lays the paragraph short; under `exact` it ignores the declaration and lays a full line of its own. The floored paragraph gets taller in Google by exactly the amount it gets shorter in LibreOffice, and it compounds down the page. The 14 Dec finding's sentence *"Google ignores `exact` and lays its own line height either way"* is false.

**Why the sample could not see it.** The 14 Dec run measured six of the fifteen documents that were **already refused**, and every one of the seventeen new refusals is a document that was **clean** — outside the population that sample looked at. A refusal-count arm must be measured on the documents that are clean today, because that is the population it can lose.

**What this run fixed in the instrument.** The full-corpus Google page-count leg was quoted at ~3.4 hours and was the mechanical reason six runs ended "measured, not landed". Counting pages needs only the upload, the convert and the export, and the four Drive calls are latency rather than work: at `--jobs 12` this run measured **244 of 244 in four calls of ≤285 s**, about 13 minutes. The leg is affordable; what was missing was chunking it.


**Two research agents ran.** The first mapped every measured arm already tried on the 15 refusals; the second ranked what is left and produced `FINDINGS/NEXT-ARMS-ON-THE-15-RANKED-AND-THE-WALL-IS-NOW-THE-PIXEL-LEG-15DEC-fixer.md`. The headline of that work is that the wall has moved: the Google leg is now ~13 minutes, and the long pole is `score-slice.py` at ~43 minutes, because `regress.py --check` will not accept an engine change until `RANKING.csv` carries a measurement from the tree's own engine — and this pod has one CPU.

**The next arm, named with its evidence.** `autoSlack` clears `300_prescription_rx` (2 → 1) and `59_landscape_mixed_portrait` (3 → 2) with ink identical on both, but the gate at `DocxWriter.java:2451` compares a few hundred twips against an 8,000–17,000 twip budget, so the arm has never run at HEAD, and the two properties the 4000 probe used (`p2w.autoSlackAll`, `p2w.autoSlackTw`) do not exist in the tree. That is two Google refusals sitting behind a dead comparison and a missing switch.

**What remains.** Stage A is still the whole job. The three LibreOffice-only refusals (`78_mixed_english_devanagari_line`, `legal-indian-court-03`, `script-tamil-01`) cannot be closed by this construct at all: a 0.65 pt paragraph is representable under `exact`, which Google ignores, or under `auto`, which LibreOffice floors at glyph height — not both. Any future arm on those three has to leave `w:lineRule` alone.

**Committed:** `662c8de6f` — the finding and three attempt records on `page-count-lo:78_mixed_english_devanagari_line` (2 of 3), `page-count-lo:legal-indian-court-03` (1 of 3) and `page-count-lo:script-tamil-01` (1 of 3). Engine reverted, corpus re-converted on `ee5a5b45773ee07f`, `regress.py --check` PASS on the full corpus, `git status` clean. Rows closed: **0**. Patches in hand: **1 built and measured, 0 landed.**

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 42 documents |
| 3 or more | 142 documents |

## Progress

| Check-instances passing | **9157** of 9974 (91.8%) on 229 documents |
| Check-instances still failing | **817** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - restamped rows: 244 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (62 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (177 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-113.25%** — mean 6.71 → 14.32 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newspaper-2col-fullwidth-headline, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **229** re-measured on this engine - **0** of the 229 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **15** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 01:40 | **reverted** | None/None | floored box declared exact: LO 6->2 refused (this doc cleared), but Google refusals 15->31 over all 244 - 17 newly refused. Reverted. FINDINGS/15DEC-FLOORED-EXACT-COSTS-17-GOOGLE-REFUSALS-MEASURED-ALL |
| 01:40 | **reverted** | None/None | floored box declared exact: LO 6->2 refused (this doc cleared), but Google refusals 15->31 over all 244 - 17 newly refused. Reverted. FINDINGS/15DEC-FLOORED-EXACT-COSTS-17-GOOGLE-REFUSALS-MEASURED-ALL |
| 01:40 | **reverted** | None/None | floored box declared exact: LO 6->2 refused (this doc cleared), but Google refusals 15->31 over all 244 - 17 newly refused. Reverted. FINDINGS/15DEC-FLOORED-EXACT-COSTS-17-GOOGLE-REFUSALS-MEASURED-ALL |

## Why nothing moved, in this run's own words

> # Why nothing moved: the arm everyone wanted to land is a Google trade, and Google is primary
>
> The repository had one arm sitting unlanded with a measurement behind it:
> `FINDINGS/14DEC-FLOORED-BOX-DECLARED-EXACT-CLOSES-4-LO-AND-1-GOOGLE-MEASURED-NOT-LANDED-relay.md`.
> It closes 4 LibreOffice refusals and 1 Google refusal, it reproduces on a clean build, and the only
> thing it lacked was the full-corpus Google leg — quoted at ~3.4 hours, longer than any slot this
> pipeline has had. Six runs in a row ended "measured, not landed" on that cost.
>
> So this run paid the cost instead of assuming it. Two things made the leg affordable:
>
> * the four Drive calls are latency, not work, and `--jobs 12` turns ~50 s a document into ~3.2 s;
> * a **page count** needs only the upload, the convert and the export. The 42-check instrument is
>   not needed to count pages, and counting pages is the whole refusal question.
>
> 244 of 244 documents measured. Google refusals **15 → 31**. Seventeen documents that are clean
> today become refused. LibreOffice refusals 6 → 2, exactly as recorded.
>
> That is the trade `OWNERSHIP.md` §4 forbids, and the reason the 14 Dec sample could not see it is
> the point worth keeping: the sample was drawn from the **15 documents that were already refused**,
> and every one of the 17 new refusals is a document that was **clean** — outside the population that
> sample looked at. A refusal-count arm has to be measured on the documents that are clean today,
> because that is the population that can be lost.
>
> Reverted. Nothing landed. The measurement is committed in
> `FINDINGS/15DEC-FLOORED-EXACT-COSTS-17-GOOGLE-REFUSALS-MEASURED-ALL-244-fixer.md`.
>
> What it leaves for the next run: the floored box is not a LibreOffice-only lever. Under
> `lineRule="auto"` Google honours a short `w:line` and lays the paragraph short; under `exact` it
> ignores the declaration entirely and lays a full line. The two renderers cannot both be given a
> 0.65 pt paragraph, so the three LibreOffice-only refusals (`78_mixed_english_devanagari_line`,
> `legal-indian-court-03`, `script-tamil-01`) cannot be closed by this construct without paying 17
> Google refusals for them. Any future arm on those three has to leave `w:lineRule` alone.

## The txt

| | |
|:--|:--|
| Measured | **27 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pageA-05` | which arms are proven inert on the 15 Google page-co | 01:44 | - | - |
| `nextA-01` | ranked arms on the 15 Google refusals + the pixel le | 01:47 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 00:55 → running · 52 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 86 |
| Longest silence | **17.2 min** — from 01:11:26, after `corpus-slice: 2 of 2 converted` |
| Silences over 2 min | 7 |
| Time with no tool call | **38 min of 51 = 75%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **10 min** | `#####` |
| build - compiling the engine | **19 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **18 min** | `########` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `STAGE A: built LO page-count harness, confirming the 6 LO refusals at HEAD`
- `STAGE A: arm refuted on all 244 (Google 15->31), finding committed; cleaning up Drive copies`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 232 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 15, LibreOffice refused 6 (corrected 14 Dec: the tool that owns both numbers, pagecount.py, says 15 and 6, and a 244-document Google page-count baseline measured the same 15). DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
