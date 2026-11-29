# Fixer report - 2026-11-30 01:54

```
# P2W Fixer - Run Report

**30 Nov 2026 · slot 01:54 → running IST · 49 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 213 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - kept change: 1 code commit(s) in this window, first: relay 30 Nov 01:24: score pass measured at 2.8 s vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 02:25 | **lead** | 0/None | drop-cap line reserve is where 70_magazine_drop_cap_photo_caption's +3pt comes from: measured in Google, 41/42 -> 42/42 with the next paragraph's w:before reduced by 34 twips; general rule needs a sec |
| 02:38 | **lead** | 0/None | attempt 2: brochure-3col-with-sidebar-box is NOT the drop cap - it is a +0.306pt/row gradient in a bottom-anchored sidebar; the w:line->w:before correction was measured and DOUBLED the gradient to 0.6 |
| 02:43 | **lead** | 0/None | attempt 3+4: Google draws every w:trHeight atLeast row 15 twips LONGER than declared (hRule=exact changes nothing - check numbers byte-identical). val 300->285 makes 303_discharge_summary 46/47->47/47 |

## Why nothing moved, in this run's own words

> Four attempts, all in `18_displacement`, all measured in Google Docs through `probe-docx.sh` — a
> locally built `.docx` to Drive in **15-20 seconds, no `s3key`**. Nothing was landed, and the reason is
> the last attempt, not the first three.
>
> **Attempt 1 — `70_magazine_drop_cap_photo_caption`, 41/42 → 42/42.** The page carried a single
> +1.67 pt step created inside the drop-cap paragraph (a 34 pt glyph in a 0.65 pt exact line box) and
> every paragraph below inherited it. Reducing the next paragraph's `w:before` by 34 twips cleared it:
> med_dy +3.00 → +1.42, `n_out` 8 → 0, the top three runs identical to the twip. Measured, and not
> landed — 34 twips is *this* glyph's reserve and the curve has one point on it.
>
> **Attempt 2 — `brochure-3col-with-sidebar-box`, and a refutation.** It is not the drop cap: its
> 18_displacement is a +0.306 pt/row gradient in a sidebar that is anchored at its *bottom*. The
> predicted fix (move 6 twips from `w:line` into `w:before`, the spacer split again) was tried and
> **doubled the gradient to 0.606 pt/row, `n_out` 7 → 15**. `w:line` is already on Google's floor at 10
> and 4 twips alike, so there was no room there to spend. The prediction failed in sign and in size.
>
> **Attempts 3 and 4 — the row reserve, and why it is not landed.** Google draws every
> `<w:trHeight … hRule="atLeast">` row **15 twips longer than declared**. `hRule="exact"` changes
> nothing at all — the check's own numbers are byte-identical. Subtracting 15 twips from the declared
> value makes `303_discharge_summary` **46/47 → 47/47** and `342_packing_list` **46/47 → 47/47**, both
> clean in Google. The same 15 twips on `341_shipping_manifest`'s 25 rows takes its `worst_dy` from
> **+21.4 pt to +239.1 pt**.
>
> Two documents clean and one destroyed by one constant is exactly what the gate is for. The rule needs
> a condition — the tables that fix are bottom-anchored and 5 rows, the one that runs away is 25 — and a
> condition invented from three documents is a fit, not a rule. So the engine is unchanged, and the
> next run has a constant that is measured, a fourth document to test it on, and a number to beat.
>
> The run also cleared a real blocker on the way: `regress.py --check` now **PASSES at HEAD** (the table
> matches engine `94a1bbbf417eb7d0`), so the "no producer for `benchmarks/RANKING.csv`" wall recorded in
> `BLOCKERS.md` at 09:07 no longer refuses a docx-side change. What refuses one now is the evidence, not
> the gate.

### The run before this one said

> No engine change was landed this slot, and the honest reason is that I spent it testing the
> arithmetic that the last two runs used to refuse one - and that arithmetic is wrong.
>
> The last report refused the `18_displacement` engine change because "a full score pass is ~43
> minutes" and "re-converting cost 440 s", so 50 minutes did not fit beside a report. I measured both
> halves on this pod instead of inheriting them. `corpus-convert.py --ensure -j 2` brought the corpus
> from 183 to 214 documents in **64 s** and stamped it for engine `f4ce54f257d15f1c` - `--ensure` is
> incremental, so an engine edit rebuilds only what the hash invalidates, not all 214. Then
> `benchmarks/p2w.py --budget 250` scored **79 of 213** in 220 s of measurement, which is **2.8 s per
> document** and extrapolates to **~10 minutes for the full 213**, not 43.
>
> So the price of an engine change is ~15-20 minutes, not 50. `18_displacement` - 26 documents failing
> it and nothing else, the largest single block in the corpus - was affordable all along. Refusing it
> on a cold-pod number cost the last two runs their slots.
>
> Having refuted the excuse, I looked for what is actually in the way, and it is not the clock.
> **soffice is failing in batches.** `chunk 8` and `chunk 9` both printed `measured 79 of 273` - two
> consecutive chunks advanced the count by zero - after `prerender` logged `12 of 12 produced nothing in
> the batch` for `407_id_card_front_back`, `40_devanagari_shaping_font`, `410_form_xobject_reused`,
> `411_nested_xobject_transforms` and eight more. Twelve one-second timeouts, then the whole batch
> abandoned, and `1s of budget left - not launching the rest`. That is why a warm pass measures 79 and
> stops. No `--budget` value fixes it and no engine change can be scored past it: **134 documents are
> unmeasurable per pass until `prerender()` stops letting one dead soffice poison twelve.**
>
> I did not land the one-line fix I found in `benchmarks/p2w.py`, and that is a choice, not an omission.
> `:1956` sets `end`, then `:1985-1991` runs `corpus-convert.py --ensure` with `timeout=2700`, unbounded
> by `end` - on a cold pod that pre-step converts all 214 at ~11 s each, the call is killed inside it,
> `_conv_end` collapses to `_now` at `:1993`, `run()` breaks on its first chunk at `:1720`, and the pass
> prints an honest-looking `measured 0/N`. That is the `0 of 213` three runs reported. The fix is
> `timeout=max(30, int((end - time.time()) * CONVERT_SHARE))`. **It is unmeasurable on this pod**: my
> first `--ensure` returned `could not be prepared (2)` in about a second, so the pre-step spent no
> budget and my before-run measured 12 documents, not 0. A change whose effect I cannot show differs
> from its absence does not get committed here. It is written up in
> `FINDINGS/30NOV-SCORE-PASS-IS-10-MIN-NOT-43-AND-SOFFICE-STARVES-IT.md` with the commands, and it is
> worth landing the moment soffice is cleared - it is the difference between a silent `0 of 213` and a
> pass that says why it measured nothing.
>
> What the next run should do, in order: (1) give each document its own soffice process, or a longer
> first timeout, in `prerender()` - worth up to 134 documents a pass and it is one edit; (2) then land
> `ROW_RUNG_UNDER_TW = 10 -> 0` at `DocxWriter.java:54`, the change the 27 Nov finding proved restores
> four named documents digit for digit, and measure it in the ~15 minutes that is now known to be
> enough.
>
>
> No document moved this run, and the reason is arithmetic, not effort.
>
> **The gate is not the obstacle any more.** I converted the whole corpus on HEAD (three
> `corpus-slice.py` slices, 440 s measured) so that the third leg could actually run instead of
> skipping with "no .docx output directory". `regress.py --check` now reports all three legs and
> **PASSES** in 15 s. The carried blocker that said the gate was starved is closed.
>
> **What is left is the price of an engine change, and it is ~50 minutes.** `corpus-slice.py` keys
> each document on *(engine fingerprint, pdf content hash)*, so one engine edit makes all 214
> documents stale - there is no "only the affected ones" shortcut. Re-converting them cost 440 s
> measured this slot. Then `score-slice.py --status` reads `scored 0/213, 213 to go`, and a full
> score pass is ~43 minutes. Only after that can `rank.py` publish, `--stamp` be earned and the
> commit land. 50 minutes does not fit beside a report inside the slot, and a run that loses its
> report loses everything it learned. I chose not to start a 43-minute scoring pass at minute 55.
>
> **So I spent the remaining time on the one thing that could move a document for free: the Google
> truth.** I re-measured all eight residual `18_displacement` documents in real Google Docs at HEAD,
> through `probe-docx.sh` (13-25 s each). The prior run's table reproduced exactly - and then I
> proved part of its conclusion wrong:
>
> - `31_times_body_arial_headings` is **42/42 PASS** in Google, *and* `benchmarks/gverify-lo/` already
> carries it at `"passed": 42, "total": 42, "ok": true` on this engine. The prior run wrote "the
> store does not know it"; the live store does know it. The stale row it was reading is in
> `benchmarks/RANKING-25NOV.csv`, a 25 November snapshot that is historical by construction.
> - The other seven genuinely fail, 35/42 to 41/42, with real one-signed vertical errors. None of
> them is recoverable by bookkeeping.
>
> **Which means `18_displacement` has 7 real residuals, not 8, and not one of them can be moved
> without the engine change that the 50-minute measurement gates.** That is the whole finding of
> this slot, and it is written down in
> `FINDINGS/18-DISPLACEMENT-RESIDUAL-8-REMEASURED-AND-GATE-WHOLE-29NOV-2345.md` with every number
> and the commands that produced it. `HANDOFF.md` now carries the exact seven-command sequence the
> next run must spend its slot on, including the two prepared patches that apply clean and the
> warning that step 4 must start by minute 25 or not at all.
>
> **What I did not do:** I did not hand-edit a measurement store to turn a failing verdict into a
> passing one. A store written by hand is not a measurement.
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).

Accounts share 12% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **3.2 h ago** |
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
| Slot window | 01:54 → running · 49 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 72 |
| Longest silence | **23.3 min** — from 01:59:51, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `##` |
| build - compiling the engine | **9 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **23 min** | `##########` |
| record - attempt, handoff, class rows | **4 min** | `##` |
| other - not attributed to a tool | **7 min** | `###` |

The unattributed row is 13 distinct beat(s) that matched no phase. They said:

- `checking gates and the pagetop patch`
- `checking build/probe readiness`
- `probing 70_magazine_drop_cap_photo_caption in Google`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 25 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
