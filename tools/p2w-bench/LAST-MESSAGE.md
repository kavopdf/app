<<<<<<< HEAD
# P2W Fixer - Run Report

**29 Nov 2026 · slot 09:00 → running IST · 1h 01m**

> No change was kept this run. The numbers below say what was tried.

## Progress

=======
# Fixer report - 2026-11-29 09:16

```
# P2W Fixer - Run Report

**29 Nov 2026 · slot 09:16 → running IST · 1h 30m**

> No change was kept this run. The numbers below say what was tried.

## Progress

>>>>>>> aa470b1 (relay 29nov: unruled 15-twip snap measured across the full corpus on d5915508; regress.py --check now exceeds one 270s call, so nothing could be committed)
| Check-instances passing | **5289** of 5595 (94.5%) on 129 documents |
| Check-instances still failing | **306** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
<<<<<<< HEAD
| **Self-check** | **2 disagreement(s)** - kept change: 1 code commit(s) in this window, first: seed-dist: rebuild the docx measurement cache fr vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; charter: FIXER-BRIEF says: today       50 clean of 206 scored in Google;  209 clean of 214 in txt vs the stores say: ['today       48 clean of 206 scored in Google;  209 clean of 214 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
=======
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt age: measured 10.8 h ago vs nothing re-measures it on a schedule; subagents: 2 deployed vs no FINDINGS filename carries 18_d-02, 60 a-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
>>>>>>> aa470b1 (relay 29nov: unruled 15-twip snap measured across the full corpus on d5915508; regress.py --check now exceeds one 270s call, so nothing could be committed)
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **34** of the **129** re-measured on this engine - **77** of the 206 scored are still on an older engine, and **14** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **2** run(s) for the 77 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
<<<<<<< HEAD
| Working on | `-` - taken from the pending list (69 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |
=======
| Working on | `18_displacement` - taken from the pending list (71 still open), not a new class |
| Findings vs landing | **79** finding(s) on this class and **0** documents moved - writing is cheaper than landing, and nothing else says so |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 10:45 | **lead** | 0/None | unruled 15-twip snap measured across the full corpus on d5915508: 214 docx rebuilt, 213 scored; regress.py --check exceeds one 270s call once a .docx out dir exists, so nothing could be committed |
>>>>>>> aa470b1 (relay 29nov: unruled 15-twip snap measured across the full corpus on d5915508; regress.py --check now exceeds one 270s call, so nothing could be committed)

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

<<<<<<< HEAD
### The run before this one said

>
>
> **The mono face rename trades `47_margins` for `53_embedded_faces`. Measured in Google, with `--docx`.**
>
> The ledger carried a kept-looking claim from the 03:57 run: `DejaVuSansMono -> Courier New` took
> `380_runbook_terminal_output` and `392_statistical_console_output` from 41/42 to 42/42 in Google, and
> clean documents 50 -> 52. I rebuilt that change on the current tree, added the hyphenated spelling it
> missed (`IKCJUC+DejaVu-Sans-Mono`, 75 runs on `Prakashan_Print_Fidelity_Handbook`), and measured both
> documents in Google Docs with the full instrument - `gverify.py --collect` passes `--docx` to
> `verify_google.py`, so `53_embedded_faces` is scored instead of skipped.
>
> `380_runbook_terminal_output`: 41/42 (`47_margins`) -> **41/42 (`53_embedded_faces`)**.
> `392_statistical_console_output`: 41/42 (`47_margins`) -> **41/42 (`53_embedded_faces`)**.
>
> `47_margins` does pass now - the monospace grid holds, which is what the rename was for. And
> `53_embedded_faces` fails, because the `.docx` now names a face whose embedded metrics do not match the
> face the page drew. The instrument scores both, so both documents are exactly as far from clean as they
> were. **50 -> 50, not 50 -> 52.** `VERIFY-GOOGLE.md` had already written this rule down - "without
> `--docx`, `53_embedded_faces` passes unmeasured, and a face change then reads as 42 of 42 when the full
> instrument says 41/42" - and it names this lead.
>
> The hyphen half is real and unpayable. Folding the face-name key (`base14Key`: letters and digits, lower
> case) and looking the whole name up before the `indexOf('-')` split does fix the defect: Prakashan went
> from 75 runs `DejaVu-Sans-Mono` to **75 runs `Courier New`**, byte-verified. But Prakashan's store row is
> `page_count_refused` (11 rendered pages against a 10-page source), so it has no Google verdict and cannot
> get one until the page count is right. Of the 15 documents a mono rename can touch, **not one becomes
> clean**: two trade a failure for a failure, one is unmeasurable, the rest fail on checks a face name
> cannot reach.
>
> So the engine change is **reverted, not committed** - `git checkout` on `DocxWriter.java`, and the two
> store rows it wrote (stamped `3b282c31`, an engine that no longer exists in the tree) reverted with it,
> because a row stamped to an absent engine is corruption and not a record. Committing it would have put a
> number in a report without putting a document in a renderer. FINDINGS/
> `29NOV-MONO-TO-COURIER-TRADES-47-FOR-53-IN-GOOGLE-0715-fixer.md`.
>
> **The first hour was the pipeline, not the engine.** `round.py --phase` answered `measure` - not the
> fixer's turn - while both gates were READY (`measure_gate.py` 213/213, `classify_gate.py` 213 of 213).
> Git showed why: the phase was legitimately `fix` at 23:34 UTC, and the release commit `9fe855eb` at
> 00:10 UTC rewrote `ROUND.json` out of a conflict resolution - `phase: fix -> measure`, `history` wiped,
> `round` left at 1, and the committed file still carried `<<<<<<< HEAD` markers. A fixer would have stood
> aside on a finished phase forever. I advanced through both gates (`--advance` twice, each gate passing
> on the current tree, so no measurement was skipped) and committed the restored state before claiming.
>
> **The Google store's zero is a real zero, and the report was not saying so.** Every one of the 206
> scored rows is stamped `a05b20eb05fe0fc8` - the engine at `f6814b7^` - while the tree is
> `f4ce54f257d15f1c` after `f6814b7` changed the cell-before rule. So nothing has been measured on this
> engine yet: not a failed read. `report.py` printed both cases as "could not be read". It now prints
> which one it is, verified by running it, and the line reads: 0 of the 206 re-measured on this engine,
> 206 of 214 measured on `a05b20eb05fe0fc8`, **50** of them clean on the engine they were measured with.
>
> **What the next run starts from.** The font-rename road to `47_margins` is closed unless a rename is
> also scored by `53_embedded_faces` in Google. `page_count_refused` is a wall in front of Prakashan and 7
> other documents and must be fixed before any fix aimed at them can be measured at all. The pending queue
> is 62, of which 34 a fixer can close, in `pending.py`'s order - that is where a first hour should go. And
> `18_d-01` is a stale agent row from 70 minutes before this run with no finding committed; nobody has
> checked whether it died with its run.
>
> **Two fixers shared this slot, and that is why the window above reads 06:13 -> 06:50.** I claimed at
> 06:05; a second fixer claimed at 06:13 and released at 06:50, and `RUN.json` on `main` is that run's
> record. My work continued in parallel and is in this report's tables and in FINDINGS/. Its `gverify`
> pass measured 51 documents, so the Google store now reads 9 of 50 re-measured on this engine and 156
> still on an older one - which is a real improvement on the "0 of 214" this run found, and it does not
> change any number below: the refutation is two per-document measurements on the patched engine
> (`3b282c31`), and those rows were reverted with the patch because a row stamped to an engine that no
> longer exists in the tree is corruption, not a record.

=======
>>>>>>> aa470b1 (relay 29nov: unruled 15-twip snap measured across the full corpus on d5915508; regress.py --check now exceeds one 270s call, so nothing could be committed)
## The txt

| | |
|:--|:--|
<<<<<<< HEAD
| Measured | **35 min ago** |
=======
| Measured | **10.8 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
>>>>>>> aa470b1 (relay 29nov: unruled 15-twip snap measured across the full corpus on d5915508; regress.py --check now exceeds one 270s call, so nothing could be committed)
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

<<<<<<< HEAD
*None deployed this run.*
=======
| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_d-02` | 18_displacement census: 111 failers, 9 mechanisms, o | 10:46 | - | - |
| `60 a-01` | 60 and font-metric family: only 2 of 5 solo-60 docum | 10:46 | - | - |
>>>>>>> aa470b1 (relay 29nov: unruled 15-twip snap measured across the full corpus on d5915508; regress.py --check now exceeds one 270s call, so nothing could be committed)

## Timing

| | |
|:--|:--|
<<<<<<< HEAD
| Slot window | 09:00 → running · 1h 01m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 59 |
| Longest silence | **27.9 min** — from 09:00:15, after `pending.py: reading the pending gate` |
| Silences over 2 min | 8 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |
=======
| Slot window | 09:16 → running · 1h 30m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 133 |
| Longest silence | **17.3 min** — from 09:24:35, after `pending.py: reading the pending gate` |
| Silences over 2 min | 11 |
| Obstacles | 0 cleared · 1 parked, with the evidence to re-open them |
| Still a wall | `regress.py --check` refused: `docx: 5 document(s) fail MORE of Google's 42 checks than the committed results` |
>>>>>>> aa470b1 (relay 29nov: unruled 15-twip snap measured across the full corpus on d5915508; regress.py --check now exceeds one 270s call, so nothing could be committed)


### Where the time went

| Phase | Time | |
|:--|--:|:--|
<<<<<<< HEAD
| build - compiling the engine | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **54 min** | `###################` |
| report - the report and the chain | **1 min** | `#` |
| other - not attributed to a tool | **5 min** | `##` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `timing the docx scorer to size the restamp`
- `running both gates on the clean tree`
- `finishing conversion and recording the changed list`
=======
| build - compiling the engine | **3 min** | `#` |
| fix - diagnose and change the engine | **11 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 05m** | `##################` |
| report - the report and the chain | **0 min** | `#` |
>>>>>>> aa470b1 (relay 29nov: unruled 15-twip snap measured across the full corpus on d5915508; regress.py --check now exceeds one 270s call, so nothing could be committed)
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 41 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
<<<<<<< HEAD
## What this run did that the tables above cannot show

**No document moved. One tool was committed and proved, and it removes the half of the restamp that is not
the patch's fault.**

**The class, and why.** I did not pick a new class. I took the lead the 08:10 run left: the **unruled
15-twip row snap**, proved in Google at 42/42 on `16_right_aligned_amounts_txtpos` and
`22_invoice_four_columns_txtpos` and blocked by the table stamp. The deciding input was that a construct
already measured in the renderer the user opens was sitting uncommittable, and the reason was a property of
the pipeline, not of the construct.

**The restamp cost, measured first-hand rather than quoted.** `p2w.py --budget 200` on this pod ran 287 s
and left **14 measured** and **25 converted** - **14.3 s per document scored**, about **4.3 s per document
converted** (four slices: 53 docs in 234 s, 240 s and 211 s). A cold restamp of 214 is **~51 min of scoring
plus ~15 min of conversion, about 66 minutes.** The 54-minute figure in `p2w.py`'s comment is the scoring
half, and it is close. Both gates were healthy before I touched anything: `regress.py --check` PASS and
`measure_gate.py` READY at 213/213 scored, so the gate was not the obstacle - the cost was.

**The changed set, measured.** I applied the proved patch, converted the corpus on the patched engine
(214/214, four slices) and asked `corpus-changed.py --record`:

```
214 .docx recorded: 129 changed since the last record, 0 never measured, 129 to measure
```

**129 of 213** for a patch whose new branch is guarded by `!ruledTable && pitchBinds && exactRows &&
rowHeightTw > 0`. The split says which side that is: **129 of the 129 changed documents contain a table,
and 0 documents without a table changed** - a table-wide change, not a row-guard change. `corpus-changed.py
--status` reports the manifest was **recorded 2026-11-25T03:37:02**, four days ago, and a table-wide engine
change (`f6814b7`, the cell-before rule) landed since. **The 129 is that drift, not my patch.**

**So the restamp costs what the manifest age says, not what the patch says.** Nothing has run `--record`
since 25 Nov, so every fixer since has been quoted 129 documents for a two-document patch and could afford
none of it. That is the mechanical reason 218 attempts produced 0 kept docx changes.

**What was kept.** `tools/p2w-bench/seed-dist.py`, commit **2c99cebb**. `rank()` reads twenty scalar fields
from a cache entry and every one is a column of `RANKING.csv`; it never reads the per-page array. For a
document whose `word/document.xml` has not moved, the published row **is** the measurement. `--verify`
falsifies that the only way that counts - seed, run the real `rank()`, diff against the committed table:

```
PASS - the cache seeded from the table re-derives the committed table byte for byte
```

It re-states a measured score for unchanged bytes and never invents one; a document whose bytes moved is
dropped by `--drop` and scored from its PDFs. With it, the restamp is the changed set - and the changed set
becomes small the moment `--record` runs after every corpus build.

**Why the patch is still uncommitted.** 129 x 14.3 s is 31 minutes, on top of the ~15 minutes of conversion
needed to even discover the changed set. I reached the changed set at 1h00m with the report unwritten, so I
did not start the scoring pass. The patch remains at
`FINDINGS/18-DISPLACEMENT-UNRULED-15TWIP-SNAP-29NOV.patch`, applies clean against `d59155081f7800a2`, and
is still the two-document fix the 08:10 run proved in Google. **The next run's first command is
`corpus-changed.py --record`, before applying any patch** - that is the difference between 129 documents to
score and the handful a patch actually moves.

**The txt is not the cheap win.** All five txt failures are also among the six worst documents in
`RANKING.csv` (`041122-Account_Opening_Form` rank 1, `Prakashan_Print_Fidelity_Handbook` rank 2,
`Account_Opening_Form_Fillable_filled` rank 3, `600_reviewed_invoice_with_annotations` rank 5,
`601_fillable_admission_form` rank 6), so a txt fix there closes no document - the docx is what is open.

**A drift experiment I started and did not conclude.** I began reconverting three changed documents with
the patch reverted, to separate patch from drift by measurement rather than by argument. It was killed by
the 300 s call limit when `pod-prep.sh` spent its budget on a corpus slice instead of a bare recompile, and
it is not concluded. The "129 is drift" conclusion above rests on the table/no-table split and the manifest
date, not on that experiment. Writing it down so the next run does not read it as proof.

**What would prove me wrong.** If `--record` run today, twice, with a full conversion between, still
reports ~129 changed, the drift is not from `f6814b7` and the manifest is not the lever. And if scoring a
document whose `document.xml` is byte-identical to a published row returns a different score, the seed is
unsound - `--verify` covers `rank()`'s aggregation, not the scorer.

**Landed this run.** `tools/p2w-bench/seed-dist.py` (committed, proved) and
`FINDINGS/RESTAMP-COST-IS-MANIFEST-AGE-NOT-PATCH-29NOV.md` (the measured rates, the 129-document changed
set, and the ten-command sequence that lands the 15-twip patch).

**Subagents.** One deployed on the restamp question; it ran inside this turn rather than in the background
and returned a partial result at 27 minutes - no docx restamper exists, `P2W_ENGINE_SRC` must be exported
or the scorer measures `origin/main` instead of the patched tree, and `stamp()` accepts a completed
`STATE.json` written by `gate.py`. Those three facts shaped everything above. It produced no gate-passing
transcript and I have not claimed one. A second agent was not deployed: the first consumed 27 minutes of a
90-minute slot and a second would have cost the report.
=======

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

---

## What this run decided, and why

`classpick.py` suggested `60_text_column_right_edge`. I did not take it. Two agents read the
repository first and both returned the same shape: `60`'s main lever is already refuted - Google
normalises `w:jc="distribute"` to `both`, so the column edge cannot be pinned by alignment - and the
one remaining candidate, a +5.8 % `w:sz` size emulation, needs +5.3 % to +9.8 % per document, has no
established sign, and is a trade against reflow rather than a fix.

`18_displacement` is the largest shape in the store: 111 documents fail it, 23 on that check alone.
One mechanism inside it, the unruled row on Google's 15-twip grid, already had a 47-line patch and
two Google verdicts. A measured lead outranks everything, so that is the one I took.

## The measurement this run produced

The patch applies clean at HEAD `1c04bc9`. Applied, the docx engine fingerprint is
`d59155081f7800a2` - byte-identical to the engine the 07:13 run rendered in Google, so its two
42/42 verdicts are evidence about this tree and not another one. The corpus was then rebuilt and
scored end to end on it with `p2w.py --force` in eight slices: all 214 `.docx` rebuilt (all 205
pre-existing were stale against the new build, 9 were missing) and every document scored, 0 remaining.

`16_right_aligned_amounts_txtpos` and `22_invoice_four_columns_txtpos` are 42/42 in Google on this
engine, up from 41/42 each. `362_price_list_dense` is predicted third and is **not measured**.

## Where it stops, and this is the finding

`regress.py --check` on the freshly measured table does not finish inside one 270 s call: exit 124,
no output. On the unpatched tree the same command finished and printed PASS. The difference is that
a `.docx` output directory now exists for all 214 documents, so `google-safe` - which the previous
run reported as `SKIPPED - no .docx output directory` - actually runs.

**The gate is now larger than the largest call the pod allows.** No engine change can land through a
pre-commit hook that cannot finish, and that is true of every patch in `FINDINGS/`, not only this
one. The engine patch and the regenerated table were reverted from the working tree so the next run
does not inherit a table stamped on an engine that is not HEAD; the measured table is kept as data.

## Next run, in order

1. Time `regress.py --check` on the unpatched tree. If it is under 270 s there, the cost is
   `google-safe` over 214 documents - make that incremental, the way `p2w.py --budget` is.
2. Then re-apply the patch, rebuild (eight slices, about 55 min at the rate measured here), commit.
   `16` and `22` are already Google-proven at 42/42 on `d5915508`.

## Two agents, deployed before my own attempt

- **`18_displacement` census** - nine mechanisms, of which only the unruled row has an engine fix
  Google honours; ruled rows are unfixable because `trHeight` is not laid and `exact` is quantised.
  It corrected the leverage figure: 50.8 is a sum of `1/len(failed)`, not a count of documents.
- **`60` and the font-metric family** - 5 documents fail `60` alone and 3 of those were never offered
  checks 43-47, so only 2 are earned; `04`/`45`/`13`/`17` are not one construct. Fourteen refutations
  tabulated so they are not rebuilt.
>>>>>>> aa470b1 (relay 29nov: unruled 15-twip snap measured across the full corpus on d5915508; regress.py --check now exceeds one 270s call, so nothing could be committed)
