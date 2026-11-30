<<<<<<< HEAD
# Fixer report - 2026-11-30 09:10
=======
# Fixer report - 2026-11-30 08:24
>>>>>>> 405c649a65dd43788215dda01a634bbe88ee1d49

```
# P2W Fixer - Run Report

<<<<<<< HEAD
**30 Nov 2026 · slot 09:10 → running IST · 4 min**
=======
**30 Nov 2026 · slot 08:24 → running IST · 37 min**
>>>>>>> 405c649a65dd43788215dda01a634bbe88ee1d49

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 213 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
<<<<<<< HEAD
| **Self-check** | **4 disagreement(s)** - kept change: 1 code commit(s) in this window, first: p2w: the 15-twip unruled snap buys 2 Google docu vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; .txt age: measured 9.7 h ago vs nothing re-measures it on a schedule; run window: RUN.json says this run began at 09:10 vs TIMELINE.jsonl records the claim at 08:04, so the window was reset and the duration is short |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
=======
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; subagents: 1 deployed vs no FINDINGS filename carries 18_dExplore-02 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
>>>>>>> 405c649a65dd43788215dda01a634bbe88ee1d49
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
<<<<<<< HEAD
| Working on | `-` - taken from the pending list (58 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |
=======
| Working on | `18_displacement` - taken from the pending list (57 still open), not a new class |
>>>>>>> 405c649a65dd43788215dda01a634bbe88ee1d49

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
<<<<<<< HEAD
| 09:10 | **lead** | 0/None | 15-twip unruled row snap: 51 documents move, 8 worse in LibreOffice on the guarded variant, 5 still worse on the down-only variant - net negative, reverted, finding written |

## Why nothing moved, in this run's own words

> The run opened the lead the previous report left: a 29 Nov patch that took `16_right_aligned_amounts_txtpos`
> and `22_invoice_four_columns_txtpos` from 41/42 to 42/42 in Google, blocked only by a table measured on an
> older engine. The table was the excuse, so this run cleared it - a full 213-document score, five slices,
> 23 minutes - and then measured the patch properly instead of trusting the two documents it was proved on.
>
> | variant | documents whose bytes move | 16 | 22 | worse in LibreOffice |
> |---|--:|:--:|:--:|--:|
> | 29 Nov, unguarded | 51 | 42/42 | 42/42 | not measured |
> | guarded, `snapTw >= typeFloorTw` | 45 | moves | **no longer moves** | **8** |
> | down-only, never lengthen | fewer | moves | moves | 5 of the 8 remain |
>
> `rank.py` on the guarded engine returned `REGRESSION: 8 document(s) worse than baseline`:
> `68_journal_wide_table_spanning` 5.29 to 12.09, `marksheet-subject-left-marks-right` 2.15 to 7.93,
> `purchase-order` 14.34 to 16.80, `76_devanagari_table` 6.25 to 8.04, `itr-computation-with-slab-table`
> 38.49 to 39.93, `salary-slip-corporate` 2.45 to 3.75, `370_offer_letter` 7.63 to 8.58,
> `600_reviewed_invoice_with_annotations` 61.86 to 62.38.
>
> Two guards were built and both were refuted. The first, refusing the snap when it falls under the type's own
> line, removes only 6 of the 51 documents and removes `22`, one of the two the patch was proved on. The
> second, snapping only downward, restores `22` and reverts three of the eight regressions, and still leaves
> five worse. The engine was reverted to HEAD, `regress.py --check` PASSes, and nothing was committed to
> `app/`. The finding is `FINDINGS/18-DISPLACEMENT-UNRULED-SNAP-COSTS-8-IN-LIBREOFFICE-30NOV-fixer.md`, with
> both diffs beside it as `.patch` files.
>
> **The construct is not in doubt.** A 15-twip grid for unruled rows was measured in Google on two documents
> and moved both to clean. What is wrong is the SCOPE: it is applied to every unruled pitch-binding row of
> every table, and 51 documents move for the 2 that are known to gain. A per-row decision has now been tried
> three ways and costs more than it buys. The untried narrowing is per-TABLE - snap only when a table's pitch
> is one repeated value off the grid and the drift returns to zero across it - and that is the next run's
> first attempt, aimed at a measurement rather than a guess.
>
> **The instrument is the real cost, and it is worth more than this patch.** `p2w.py` will measure only the
> documents whose bytes moved: `P2W_CHANGED_ONLY=1`, 45 documents, 3 minutes. `rank.py` then refuses to
> publish it - *"measured 45 document(s), the corpus expects 212"* - so the shortcut that exists to make a
> 90-minute slot afford an attempt cannot produce the table the commit gate wants, and the full 23-minute
> pass still has to happen first. That gap is why the changed-only path has never landed a change, and it is
> the one thing here that would pay for itself on every future run.

### The run before this one said

=======
| 09:00 | **lead** | 2/3 | guarded row-pitch correction measured in Google: 303 46/47->47/47, 342 46/47->47/47, 314 44/47 unchanged (same three checks). Unlanded: the patch moves 129 docx and 3 of them exceed the 120KB upload c |

## Why nothing moved, in this run's own words

> **The fix works and I measured it in Google before believing it.** The row-pitch correction - Google lays
> every `w:trHeight` row at its own horizontal border pair above the declaration - takes
> `303_discharge_summary` from 46/47 to **47/47 CLEAN** and `342_packing_list` from 46/47 to **47/47**. The
> unguarded version also broke `314_tender_rfp_boq` from 44/47 to 41/47, and last run correctly refused it.
>
> An explore agent root-caused that break instead of guessing at a fourth scoping rule: the correction moves
> the page's **flow**, not its **drawing**. Row rules are page-anchored shapes at fixed offsets; the text is
> laid by table flow. Every run after the table slides by the table's height change while the boxes those runs
> are judged against stay where the page drew them. On 303 and 342 the corrected table is the page's last one,
> so what slides is a few body lines and the slide is corrective. On 314 the corrected table is the first of
> three, 54 of the page's 66 cells sit below it, and 59% of the page slides against boxes that do not move.
> The guard is one line - **correct a row only when no table follows it on its page** - and it fires on 5 of
> the 78 documents the correction engages, four of which fail `18_displacement` today anyway. Measured on the
> guarded build, exactly as predicted before the run: 303 **47/47**, 342 **47/47**, 314 **44/47 with the same
> three failures**, check for check. Zero documents worse.
>
> **It did not land because the restamp is 129 documents, not 3.** `corpus-changed.py --record` refuses with
> 129 documents changed and no verdict on the new engine, and three of them -
> `041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook` -
> are over the platform upload tool's ~120 KB ceiling and cannot be measured by this path at all. 126 are
> staged and ready; one upload call per document is the bottleneck and the slot ran out. `app/` is reverted and
> the guarded patch is committed at `PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch`.
>
> **The second thing this run did was close a hole the first thing exposed.** Collecting the probe verdicts
> stamped them with `/scratch/work/p2w/.stamp`, which `corpus-convert.py` writes only when a conversion run
> finishes its last slice. A run killed between slices leaves `out/` holding `.docx` from two engines and
> `.stamp` describing the older one - which is what happened here - so three verdicts were written as
> `"engine": "f4ce54f257d15f1c"` on documents that engine never produced. `regress.py` compares the table's
> stamp with the tree, so that verdict **passes the gate** while describing an engine that no longer exists:
> the one attribution error the gate trusts this field too much to catch. `collect()` now compares the build
> stamp with `regress.engine_fingerprint("docx")` and refuses, exit 5, before doing any work. Before and after
> on identical inputs: HEAD collects and stamps the wrong engine; patched refuses and names both. No verdict
> written this run was kept - the three were restored to their committed state, because they carried the
> stale stamp.
>
> **Next run, first thing.** Apply `PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch`, run `pod-prep.sh`, then
> `corpus-changed.py --list` and spend the whole slot on the 126 staged documents in `/scratch/output/gv/` -
> one upload each, then one `run_program` that creates, exports and collects. It is resumable; commit every
> slice of verdicts. Expect 303 and 342 to be the first two documents this class has ever put at 47/47.

### The run before this one said

>
>
>>>>>>> 405c649a65dd43788215dda01a634bbe88ee1d49
> Two agents were deployed first, on the class with the most leverage. The first root-caused
> `18_displacement` and returned a law: a table row passes in Google when its pitch is a multiple of
> 15 twips. The second was told to falsify it against the corpus's own committed data. It did, hard -
> 19 true positives, 41 false positives, 23 false negatives, accuracy 54% against a 69.8% base rate,
> Fisher exact p = 0.85. Its own worked example is the counter-example: `303_discharge_summary` and
> `314_tender_rfp_boq` have the same 300-twip pitch and opposite outcomes. The rung law is dead and
> is recorded as dead.
>
> That is attempt 158 on a class that has had 157, and the honest reason not to attempt 159 today is
> arithmetic, not mood. I measured the wall rather than guessing at it: the pod is capped at ~1.05
> cores (`benchmarks/p2w.py:1980`, measured: two workers gave 1.10x), so the ~43-minute score pass
> cannot be parallelised, and an engine change makes all 214 documents stale at once. Fifty minutes
> of measurement does not fit beside a report in a 90-minute slot.
>
> So the attempt went at the instrument that sets that cost, and it found a live forgery. `--record`
> reported 51 documents changed, then 0 on the very next call, on the same corpus and the same
> engine - it diffs the build against the manifest and then rotates the manifest forward, so the
> second call compares the new bytes with themselves. `p2w.py CHANGED_ONLY` consumes the list the
> first call wrote. The chain "record, score nothing, publish the old numbers under the new engine
> id, stamp" completes without one document being measured. That is the forgery the gate exists to
> refuse, reached through an instrument outside the gate.
>
> It now refuses, exit 4, when the list still holds documents with no verdict on the engine in the
> tree - keyed on each verdict's own `engine` field, because "a verdict file exists" is true for all
> 214 and a guard built on that never fires. Measured before and after, both above. `regress.py
> --check` PASSes on all three legs with the change in.
>
> ## What the next run should do first
>
> The shortcut is now sound but still unused for a landing: with it, a patch that moves 2 documents
> should cost 2 scores, not 213. The 29 Nov Google-proven patch for `16_right_aligned_amounts_txtpos`
> and `22_invoice_four_columns_txtpos` (41/42 -> 42/42, `n_out` 24->0 and 41->0) is still unlanded.
> Apply it, convert, `--record` (now trustworthy), score only what it lists, `rank.py`, `--stamp`.
> That is the first attempt that fits in a slot.
>
>
>
>
>
>
> Two things were done and neither moved a document. The first was deliberate: the gate.
>
> Last run built the row-pitch fix, probed it in Google on four documents, and reverted it because
> the commit gate needed a full converted corpus and the corpus took five 240-second slices. So this
> run's first attempt was not a document, it was the gate. `corpus-slice.py` gave every document its
> own JVM (3.8 s/doc at 4 workers); `ConvertAll` converts a whole directory in one JVM and
> `corpus-convert.build()` already used it that way. Sharding the slice through `cc.convert_shard()`
> took the corpus from five slices and ~888 s to ONE 265 s slice with the stamp written. It was
> proven output-neutral before it was believed - five documents converted both ways, .txt
> byte-identical, every .docx zip entry sha256 identical - and `regress.py --check` PASSes.
>
> The second was the attempt the gate was unblocked for, and it failed honestly. Three guard
> variants of the row-pitch patch, each built and probed in Google Docs:
>
> A  type-only guard     303 47/47 CLEAN      314 44/47 -> 41/47   breaks a document
> B  seat-the-line guard 303 46/47 unchanged  314 44/47 unchanged  moves nothing
> C  single-line rows    303 47/47 CLEAN      314 44/47 -> 41/47   breaks a document
>
> A and C make `303_discharge_summary` CLEAN - the class's own proof document, and the first time
> that document has ever passed every check. But both take `314_tender_rfp_boq` from 44/47 to 41/47,
> gaining `18_displacement` and `25_invisible_text`. No document gets worse, so neither landed; app/
> is reverted and the engine is at HEAD.
>
> The useful part is what C falsified. C was written on the hypothesis that A broke 314 by pushing
> overflow out of a wrapped cell - so C fires only on single-line rows. 314 passes that test and
> breaks anyway. The discriminator is not the row's line count. What C exposed instead: under the
> patch 314 reports `59_shape_anchor` source=68 render=14, and unpatched it does not report it at
> all. A row-height change that moves anchored shapes is a document whose rows are not what sets its
> geometry. That is where the next run starts, with the gate already green.
>
>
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
>
>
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
>
> Accounts share 25% of their significant words - a different account (the cut is 50%).
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).

<<<<<<< HEAD
Accounts share 15% of their significant words - a different account (the cut is 50%).
=======
Accounts share 20% of their significant words - a different account (the cut is 50%).
>>>>>>> 405c649a65dd43788215dda01a634bbe88ee1d49

## The txt

| | |
|:--|:--|
<<<<<<< HEAD
| Measured | **9.7 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
=======
| Measured | **16 min ago** |
>>>>>>> 405c649a65dd43788215dda01a634bbe88ee1d49
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
<<<<<<< HEAD
| `18_dblast-radius-01` | diff the emitted w:trHeight for all 214 documents un | 09:13 | - | - |
=======
| `18_dExplore-02` | root-cause the 59_shape_anchor break on 314 under th | 09:01 | - | - |
>>>>>>> 405c649a65dd43788215dda01a634bbe88ee1d49

## Timing

| | |
|:--|:--|
<<<<<<< HEAD
| Slot window | 09:10 → running · 4 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 15 |
| Silences over 2 min | 0 |
=======
| Slot window | 08:24 → running · 37 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 66 |
| Longest silence | **16.2 min** — from 08:24:28, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
>>>>>>> 405c649a65dd43788215dda01a634bbe88ee1d49
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
<<<<<<< HEAD
| build - compiling the engine | **0 min** | `###` |
| record - attempt, handoff, class rows | **1 min** | `########` |
| report - the report and the chain | **2 min** | `###########` |
=======
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **11 min** | `#######` |
| measure or build - a conversion, screen or compile writes no beacon | **17 min** | `##########` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **1 min** | `#` |
| other - not attributed to a tool | **5 min** | `###` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `relay: status + classpick`
- `relay: building guarded engine`
- `relay: staging 3 docs for Google probe`
>>>>>>> 405c649a65dd43788215dda01a634bbe88ee1d49
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
