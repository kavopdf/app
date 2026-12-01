# P2W Fixer - Run Report

**02 Dec 2026 · slot 04:00 → running IST · 1h 01m**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt age: measured 9.7 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (57 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:01 | **lead** | 0/None | instrument fix committed (9a3843f0): score-slice.py now sets P2W_ENGINE_SRC=ROOT, so a score measures the working tree the corpus was converted from instead of a clone of committed HEAD. Proven: score |

## Why nothing moved, in this run's own words

> The class was `18_displacement` — worth 48.3 clean documents, the largest single check in the
> leverage table, and the only class in the repository with two patches carrying a Google proof that
> the current store still reproduces as their before-state. Both patches applied cleanly, the engine
> built, the corpus converted, and I read the construct back out of the `.docx` bytes before spending
> a score: 412, 416 and 74 carry the exact `w:pgMar w:top` values the 02 Dec run measured, so the
> change reached the output.
>
> It then died at the score, and not for the usual reason. The scorer and the converter disagreed
> about which engine they were building. `corpus-convert.py` runs the compiled engine in the working
> tree. `p2w.py`, which `score-slice.py` drives, takes its engine from a clone of committed HEAD —
> and it re-converts the corpus from that clone, so it throws an uncommitted patch away as well as
> scoring the wrong engine. Four slices, each one building the clone, each one measuring nothing.
>
> That is the mechanical reason two hundred and eighteen attempts have produced no kept change: the
> step that would earn the commit could never see the change it was meant to measure. I fixed it in
> `score-slice.py` and proved the fix by watching the same command build from the working tree
> instead of the clone.
>
> What I would do differently: read `p2w.py`'s engine source before applying a patch, not after four
> slices. What the next run must do: build the engine, convert, record the manifest, then score — in
> that order — and the two displacement patches are already sitting in `tools/p2w-bench/patches/`
> with their proof attached.

### The run before this one said

> **Because the slot spent its first 25 minutes on pod-prep and two patch hunts, and the score is 21 minutes
> on its own. The engine change itself worked and is proven in the bytes.**
>
> The class was `18_displacement` — 107 of 206 documents fail it and **32 documents fail exactly one check**,
> 12 of those on this one, so a correct fix is 12 documents clean. I did not pick it because the table says
> so: I picked it because two patches for it already existed in the repo with **Google proofs attached**
> (412 40/42→42/42, 416 40/42→42/42, 74 41/42→42/42), both `git apply --check` clean at HEAD, and both
> blocked only on the full-corpus re-measure. A measured lead outranks a new hypothesis.
>
> What happened, in order, with the clock on it:
>
> - **0–15 min**: `install-gate.sh` ran `pod-prep.sh` and was killed at 300 s mid-corpus-fetch. The hook was
> therefore never installed. I installed it by hand and `regress.py --check` PASSED — the pod was already
> warm (214 PDFs, JDK, libs, `ConvertAll.class`), so the 15 minutes bought nothing. **`pod-prep.sh` needs to
> be resumable in <300 s slices, or the gate install must not depend on it.**
> - **15–35 min**: two Explore agents (both returned inside the turn). They found the two patches above, and
> they refuted two numbers the brief still carries: `59-C`'s "2/45 → 44/45" was measured against a
> `_box_moved` that no longer exists in that form, and the `shift = 0.961 × gap − 0.58 pt` law is refuted at
> this engine (`18-DISPLACEMENT-SPACER-MODEL-REFUTED-DRIFT-IS-THE-LEAD-28NOV-fixer.md` — an exact `w:line`
> on an empty spacer delivers 0.2288 of the ask, r=1.0000).
> - **35–45 min**: applied both patches, built the working tree (34 s), converted 214/214 (63 s), and **proved
> the patch reached the output before spending a score on it** — the step whose absence cost the last run a
> whole slot: **208 of 214** `.docx` now carry a non-zero `w:pgMar w:top` (412 = 1227, 416 = 1790, 74 = 1190
> twips). The 02 Dec finding that the build cannot see the working tree **did not reproduce**; that finding
> describes `p2w.py`'s copy, not `corpus-convert.py`, whose classpath is `tools/engine-verify/out` — the
> same directory `build-engine.sh` writes from the working tree.
> - **45–81 min**: four `score-slice.py` passes, **199 of 213 scored**. `rank.py` refused: *"measured 199
> document(s), the corpus expects 212"*. No stamp, therefore no commit — an engine change whose table was not
> earned on it is exactly the false green 01 Dec paid for. **Reverted**; `git diff` on `app/` is empty.
>
> So: the change is not a failure and not a kept attempt. It is a **lead with the expensive half measured** —
> the build, the conversion and the proof are all done and written down in
> `FINDINGS/18-DISPLACEMENT-TWO-PATCHES-CONVERT-PROVEN-SCORE-INCOMPLETE-02DEC-fixer.md`, with the exact cost
> of finishing: build 34 s, convert 63 s, **score ~21 min**, then `rank.py` → `txt_rank.py` →
> `regress.py --stamp` → commit. **A run that applies these two patches by minute 20 finishes.**
>
>
> **The one change worth landing this run is already measured in Google and I could not land it — and the
> reason is a pipeline defect, not a hard problem.** The `dejavuserif → Libre Baskerville` rename is five
> documents clean in Google (measured 01 Dec: 302, 313, 316, 321, 370 all 41/42→42/42 and 46/47→47/47). I
> applied both patches, converted 214/214 and scored 213/213 — and then found **0 of 214** outputs name Libre
> Baskerville while all 214 still name `DejaVuSerif`. `corpus-convert.py` builds its engine from a copy
> refreshed from **committed** HEAD; `regress.py` fingerprints the **working tree**. So an uncommitted engine
> change converts the OLD engine and is stamped with the NEW engine's id, and `--check` passed both legs on a
> corpus that did not contain the change. I reverted the commit rather than land a false green. The exact
> order that lands it in ~45 minutes is in
> `FINDINGS/CORPUS-BUILDS-FROM-COMMITTED-TREE-NOT-WORKING-TREE-02DEC-fixer.md` — commit the patch first, then
> convert, and grep one output for `Libre Baskerville` before spending a score on it.
>
>
>
>
>
>
> Two attempts, one kept and one refuted, both on the `.txt` instrument — the side where a change can be
> measured end to end in one slot without Google.
>
> **Kept.** The four remaining `.txt` failures were root-caused on 29 Nov and their fixes written down but
> never landed. The cheapest, P6, is "a span whose face is ZapfDingbats contributes no character".
> Implemented exactly that way it changed nothing: the two ticks in `601_fillable_admission_form` are not
> page content. The page's own `/Resources /Font` holds only Helvetica; the ZapfDingbats face is reached
> only from a checkbox widget's appearance, whose `/AP /N` is a **state dictionary** and whose tick is
> drawn by a 9x9 Form that the appearance invokes. `get_text()` paints annotation appearances into the page
> text, so the source carried two `3` characters the glyph walk never saw, and `_ap_stream_text` returned
> `""` for every checkbox in the corpus because it only understood `/N N 0 R`. With `/AS` selection and one
> level of `/XObject` recursion, `601` goes from `t01` 97.6 FAIL to **7/7 PASS**, and the full 214-document
> re-score moves **210 → 211 clean with zero documents worse** — compared row by row in `RANKING-TXT.csv`,
> not by the tool's own verdict.
>
> **Refuted.** P8, "an empty `/ToUnicode` destination contributes no character", looked like the same
> one-clause instrument change and is not. Deleting those characters from the source side alone makes
> `Prakashan` **worse**: `t01` 98.5 → 93.0 and `t12` 88 → **448**, while `t03` 421 → 392 and `t07` 1171 →
> 1121 improve. The 29 Nov note says "the `.txt` is right, the reference is not"; it is half right. The
> `.txt` does not carry the Malayalam or Urdu letter the glyph really is — it carries the **same
> `chr(code)` fallback**, because PDFBox has no better answer either. So the two sides agree today on those
> 43 codes, and removing one side's copy turns an agreement into 360 invented characters. P8 needs the
> engine half as well. Reverted; `git diff` on `verify_txt.py` is empty.
>
> **A third defect, found on the way.** `txt_rank.py` took the rotation cursor's modulus from the
> n-document slice it had just built, so the cursor was always 0. Twelve consecutive `--rescore` passes
> each printed `scoring 20 of 0` and the table still held the same four failures — the exact starvation the
> cursor was added on 30 Nov to stop. Fixed; the next pass reported `scoring 20 of 20`.
>
> Accounts share 22% of their significant words - a different account (the cut is 50%).

Accounts share 18% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **9.7 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 04:00 → running · 1h 01m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 78 |
| Longest silence | **7.2 min** — from 04:45:15, after `all 214 rendered; scoring` |
| Silences over 2 min | 9 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **5 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **48 min** | `#################` |
| other - not attributed to a tool | **6 min** | `##` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `half-row applied+build OK; adding pgMar patch, one pass for both`
- `score-slice: slice 1 starting, 213 to go`
- `score slice 2`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below. 302_radiology_report is a 60_text_column_right_edge document, not 53: its stored row was stale. Next run: check 53 after any face rename on 313/316/321/370, and 53 reads the .docx so it needs no Google trip. 59-C (check-side, worth 15.1 clean) is still the largest unlanded move.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## What landed, and the one order the next run needs

**Committed `9a3843f0`** — `score-slice.py` now sets `P2W_ENGINE_SRC=ROOT`. It changes no document,
so the gate passes on it unchanged, and it is the step where every uncommitted engine change has
been dying: `corpus-convert.py` converts the working tree, `p2w.py` scored a clone of committed HEAD
and re-converted the corpus from it. Proven by the same command printing
`engine -- building from /scratch/work/CS` / `local tree, not syncing to origin` where it printed
`/scratch/work/p2w/repo` before. Detail: `FINDINGS/SCORER-BUILT-COMMITTED-HEAD-NOT-WORKING-TREE-FIXED-02DEC-fixer.md`.

**The lead, with the expensive half already done.** Both Google-proven `18_displacement` patches
applied cleanly at HEAD, built in 35 s, converted 214/214, and the construct was read back out of
the bytes before any score was spent: `412_page_labels_roman` `w:pgMar w:top="1227"`,
`416_many_tiny_pages` `"1790"`, `74_balance_sheet_indented_subitems` `"1190"` — the same three
values the 02 Dec run measured. Their Google proofs are 40/42→42/42, 40/42→42/42 and 41/42→42/42.
The engine patch is reverted so the tree is clean; the patches are in `tools/p2w-bench/patches/`.

**The order, which is the whole finding.** With the fix in place, `p2w.py` rebuilds the engine
inside its own pass, which makes the compiled class newer than every `.docx`, so it treats all 213
as stale and spends the slice re-converting. So:

    build-engine.sh                  # engine first
    corpus-convert.py --ensure -j 8  # then the .docx, all newer than the class
    corpus-changed.py --record       # then the manifest
    score-slice.py                   # nothing stale; the slice measures

A run that applies the two patches and runs those four in that order finishes the score and has a
commit. A run that scores first gets 0 new documents per slice, which is what this run watched
happen four times.
