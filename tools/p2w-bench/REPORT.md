# Fixer report - 2026-11-30 03:57

```
# P2W Fixer - Run Report

**30 Nov 2026 · slot 03:57 → running IST · 1h 07m**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 213 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; subagents: 2 deployed vs no FINDINGS filename carries 00_pB-02 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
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
| Working on | `18_displacement` - taken from the pending list (56 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:03 | **lead** | 0/None | row-border-pair patch built and probed in Google on 4 held-out documents (303 46/47->47/47 CLEAN, 326 43/47->44/47 with 18_displacement cleared, 324 unchanged 44/47, electricity-bill unchanged CLEAN 4 |

## Why nothing moved, in this run's own words

> **One engine change was built, probed in Google on four documents, and reverted - not because the
> fix failed, but because the gate that must certify it cannot be fed inside a 90-minute slot.**
>
> The change is the row-pitch correction: Google lays every `w:trHeight` row at its own horizontal
> border pair above the declaration, so a ruled table's pitch is declared 15 twips short. Applied to
> `app/`, built in 35 s, and measured in Google Docs through `probe-docx.sh` on four documents chosen
> before the numbers were seen:
>
> | document | before | after | |
> |:--|--:|--:|:--|
> | `303_discharge_summary` | 46/47 | **47/47 CLEAN** | the class's own proof document |
> | `326_itr_computation` | 43/47 | **44/47** | held-out; `18_displacement` cleared, no new failure |
> | `324_loan_amortisation_schedule` | 44/47 | 44/47 | held-out off-rung test; unchanged, not worse |
> | `electricity-bill` | 47/47 | **47/47** | the document the 29 Nov form broke; the guard holds |
>
> Nothing got worse on any of the four. That is the whole of the evidence, and it is in Google, the
> renderer the user opens.
>
> **It was not landed because `regress.py --stamp --only docx` refuses, and it refuses correctly.**
> The stamp requires `benchmarks/RANKING.csv` newer than the engine change, and `rank.py` will not
> write that table without a per-document measurement pass (`benchmarks/p2w.py`). That pass stalled:
> two consecutive chunks both printed `measured 48 of 261` while the LibreOffice prerender retried
> documents that produced nothing, 9 s of budget left, nothing recorded against them. So the
> measurement that certifies the engine cannot complete, and an uncertified engine change is exactly
> what the gate exists to refuse. The engine was reverted to HEAD; `regress.py --check` passes there.
>
> **What the slot did buy.** The 214-document corpus was converted on the patched tree (4 slices,
> 0 failed, stamp `b9b378edc03a1fb7`), so the conversion leg of the gate is no longer the wall - the
> measurement leg is. And two agents went out: one produced a census of all 295 corpus tables (115 at
> a 15-twip pair, 69 at 20, 80 unruled) plus the join that says **111 of 206 scored documents fail
> `18_displacement`**; the other named all 8 page-count refusals with a cause each and a ranked fix
> (`PAGE_ROUNDING_TW` to ~240 would fix 6 of 8, and risks the 16 documents measured within 400 twips
> of the paper edge, 4 of them currently clean).
>
> **The 30.9-minute silence is the two agents.** Both were asked for `background=true` and both ran
> inside the turn - 1,381 s and 455 s. That is the same process failure the previous run recorded, and
> it cost this slot its second and third attempts. A run that waits is a run that cannot work in
> parallel. It is recorded here rather than smoothed over.
>
> **The one self-check disagreement is the attempt counter**, and it is the claim: `RUN.json` reads 2
> attempts where `ATTEMPTS.json` holds 1. The claim resets the counter; nothing was recorded twice.

### The run before this one said

> **The engine change is proven on two documents in Google and is parked in `PATCHES/` because the
> corpus restamp did not fit the slot - not because the fix failed.**
>
> `303_discharge_summary` was 46/47, failing `18_displacement` alone. Its Google export stepped
> **-0.75 pt per table row** (-2.97, -2.22, -1.47, -2.22, -2.97) against a source row pitch of
> 15.00 pt, and 0.75 pt is 15 twips. 15 twips is the table's own horizontal border pair: `w:top`,
> `w:bottom` and `w:insideH` are all `w:sz="3"`, and `w:sz` is in eighths of a point, so the pair is
> `6/8 pt`. The renderer rounds the declaration to a 15-twip rung and **adds the pair back**, so a
> `w:trHeight` of 300 is laid at 315. The engine has been declaring the pitch instead of the pitch
> minus the pair, and every ruled table in the corpus has been paying 0.75 pt a row for it - which
> is the whole of `18_displacement`'s ruled population, the largest class in the corpus (53.2 clean
> documents by leverage).
>
> The patch declares the pitch minus the pair, on the renderer's own ladder, and shortens the cell's
> line by the same pair so content+rule cannot exceed the floor. Measured in Google, built by this
> engine, uploaded, converted, exported:
>
> | document | before | after |
> |---|---|---|
> | `303_discharge_summary` | 46/47 | **47/47 CLEAN** |
> | `325_demat_holdings_statement` | 46/47 | **47/47 CLEAN** |
> | `341_shipping_manifest` | 46/47 | 46/47 (not this construct) |
> | `electricity-bill` | 47/47 CLEAN | 47/47 CLEAN |
>
> **The second attempt is the one that bounds the fix, and it is why the first form was refused.**
> Applied to every ruled table, the full pair took `electricity-bill` - 0.5 pt rules, sz 4, pair
> 20 twips - from **47/47 CLEAN to 46/47**. A change that cleans two documents and dirties one is
> not a fix. The ladder model does not hold at sz 4: that family answers a declaration change at
> about a fifth of it (+0.13 pt/row for a 1 pt change, `DocxWriter:6324`), so the pair is not what
> its rows are paying. The correction is now bounded to a pair that fits inside one rung of the
> ladder it corrects, and re-probing confirmed `electricity-bill` back at 47/47. The refutation is
> in `FINDINGS/ROW-BORDER-PAIR-30NOV.md` with the numbers, because a bound invented from three
> documents is a fit and the next run has to be able to overturn it.
>
> **Why it did not land.** It changes the engine, and the gate refuses an engine change whose corpus
> table is not stamped on that engine. The pod was cold: `corpus-slice.py` converted 55 of 213 in its
> first 212-second slice and 106 were still to go when the slot ran out. Two more slices, a stamp and
> a build were all that stood between this and a commit. The patch, the finding and the four
> documents to re-probe are committed, so the next run's first calls are `corpus-slice.py` twice,
> `regress.py --check`, apply, build, probe.
>
> **The two self-check disagreements are named, not hidden.** The attempt counter reads one higher
> than the history because the claim resets it; the "code commit with no kept record" is this run's
> own `FINDINGS/` and `PATCHES/` commit, which is not an engine change and is recorded as a `lead`,
> not as kept.
>
>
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
>
> Accounts share 18% of their significant words - a different account (the cut is 50%).

Accounts share 25% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **5.5 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-05` | the corpus-wide condition under which the 15-twip ro | 05:04 | - | - |
| `00_pB-02` | why 8 documents draw the wrong page count in Google  | 05:04 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 03:57 → running · 1h 07m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 108 |
| Longest silence | **30.9 min** — from 04:02:37, after `pending.py: reading the pending gate` |
| Silences over 2 min | 10 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `###` |
| build - compiling the engine | **3 min** | `#` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **34 min** | `###########` |
| other - not attributed to a tool | **16 min** | `######` |

The unattributed row is 9 distinct beat(s) that matched no phase. They said:

- `deploying agents done, preparing pod`
- `applying row-pitch patch, building`
- `corpus conversion slice 1 of ~4 on patched engine`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 26 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
