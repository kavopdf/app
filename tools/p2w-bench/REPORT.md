# Fixer report - 2026-11-30 01:54

```
# P2W Fixer - Run Report

**30 Nov 2026 · slot 01:54 → 02:44 IST · 49 min**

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
>
> **The one self-check disagreement is the rebase, and it is named.** The report says a code commit sits
> in this window with no kept record in the ledger, and names it: `relay 30 Nov 01:24`. That commit is the
> previous run's relay, not a change this run made. It lands inside the window only because a
> `git pull --rebase` replayed the remote commits and git rewrote their committer dates to now, and
> `report.py` reads `--since` on the committer date. Nothing was kept, so there is no kept record to find —
> the two sources disagree because the window was rewritten under them, not because a change went
> unrecorded. I have not touched another run's commit to make the number go green.
>
> **One process failure, recorded because it cost 23 minutes of the slot.** The two-agent brief says
> `background=true`, never wait. I asked for a background agent and it ran **inside this turn** instead —
> the tool returned its finished result, 1,376 s later, and that is the 23.3-minute silence in the timing
> table. It was worth its cost (its census is `FINDINGS/18dA-01-AGENT-CENSUS-111-IN-GOOGLE-TWO-CONSTRUCTS-0200.md`
> and it is what turned "46 documents" into the real 111 in the Google store), but a run that waits is a
> run that cannot work its own third angle in parallel. Only one agent went out; the second angle was the
> fixer's own.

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

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18dA-01` | root-cause 18_displacement across the whole class: w | 01:56 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 01:54 → 02:44 · 49 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 77 |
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

The unattributed row is 15 distinct beat(s) that matched no phase. They said:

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
