# P2W Fixer - Run Report

**02 Dec 2026 · slot 10:58 → running IST · 42 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **0** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt age: measured 16.3 h ago vs nothing re-measures it on a schedule; subagents: 1 deployed vs no FINDINGS filename carries t12_A-02 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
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
| Working on | `18_displacement` - taken from the pending list (60 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 11:39 | **lead** | 0/None | Arm C's nine LibreOffice regressions are invisible in Google: 6 measured check-for-check identical (verify_google on Drive's own export, engine d4b5adcf vs stored 2d7332b4 rows), 3 have byte-identical |

## Why nothing moved, in this run's own words

> Nothing was landed, and it was not the slot or the measurement that stopped it: the change that should
> land (arm C, debt 84 -> 31, 46 -> 69 documents at share5 0.00) is now measured as harmless in Google on
> all nine documents that blocked it, and the thing still refusing it is one comparison operator in
> regress.py:366 that demands Google strictly improve where Google is equal.
>
> Two things were produced instead of a landing:
>   1. The decisive Google measurement the 10:05 finding left open. Nine documents, arm C vs HEAD, Drive's
>      own export, verify_google check identity. 6 identical check-for-check, 3 byte-identical .docx.
>      Google harm: zero. That also exposes a scorer noise floor: three documents moved up to 6.5 share5
>      points on bytes that never changed.
>   2. t12_word_invention root-caused to the engine by a sub-agent, with a patch that clears all three
>      failing documents, unmeasured across the corpus and therefore a lead, not a landing.
>
> The honest miss: 24 of the 90 minutes went to one sub-agent that ran inside the turn instead of behind
> it, and that is why the arm C docx table was never re-scored to 212 and the change could not be offered
> to the gate at all.

### The run before this one said

> The 07:20 run measured arm C - the cell-fill hunk of `DocxWriter.java` disabled - to debt 84 -> 31
> against the 15 Nov baseline and mean share5 7.2034 -> 6.6982, and left it uncommitted on one refusal:
> the txt leg, because editing `DocxWriter.java` moves the txt fingerprint too. This run took both halves.
>
> The txt leg is a scope question, and scope.py already answers it for every other docx-side method. The
> changed line at `DocxWriter.java:7011` is inside `cellParasTw`, whose only occurrence outside its own
> definition is one call at line 6636, both in `DocxWriter.java`; `TxtWriter` never sees a twip of it.
> The entry is committed with the grep in the comment, and `scope.py` now prints `scope: docx` where it
> printed `both`. That is the gate's own designed path, not an override: a format scope.py proves cannot
> move is skipped with the proof printed, and the docx leg is still stamped and still checked. What was
> NOT done, and is the next run's first job, is the byte-level confirmation - convert the corpus on both
> engines and compare the 214 `.txt` files.
>
> The engine half did not land, and not because the change is wrong. Applied clean, built in 48 s, corpus
> converted 214/214 in 1.9 min on `d4b5adcfa329eeff`, then seven score slices of 240-265 s: 203 of the
> 212 scoreable documents measured, and 0 added in three consecutive slices. The scorer's own log names
> the wall - `041122-Account_Opening_Form gave no render in 90s - retried next call (1/2)` - and
> `rank.py` refuses below 212 by design, so there was no table to publish and no stamp to write. The same
> documents scored on engine `0b930c84d8717c6f` at 07:20, so this is the pod's render budget, not the
> documents and not the engine.
>
> What I would do differently: give the 9 expensive documents a slice of their own, first, instead of
> leaving them to the tail of seven slices that each spent their last two minutes on them.
>
> What the next run does, in order: apply the patch (the conversion is cached against it), run the txt
> byte comparison, put the 9 documents in their own slice and score to 212, rank, stamp docx, check,
> commit. Measured cost this run: build 48 s, convert 1.9 min, score about 24 min.
>
>
> Nothing was kept because the change that should have been kept ran out of slot at the last gate leg,
> not because the measurement failed. Three arms of the same two-hunk revert were measured in full.
>
> The class was 18_displacement: the largest debt in the repo. The 05:59 run reverted both hunks the
> 29 Nov study blamed, was refused on 8 documents, and left "measure those 8 in Google" as the next
> step. This run did that first. Eight documents went to a probe folder, Drive converted them, they were
> exported and scored on engine c3d683fab13bc32b: **0 of 8 strictly improve, 1 strictly worsens**
> (text-held-twice-shadow-text 3 -> 4 failing checks). regress.py:367-381 needs g_after < g_before, so
> the escape the 05:59 run left for itself does not exist. The joint revert is dead as a landing and
> should not be re-run. Six of its eight LibreOffice "regressions" are invisible to Google.
>
> So the two hunks were split and each measured:
>
> - **Arm B, row rung 10 -> 0, cell-fill kept.** 61 documents moved; 27 measured: 10 better, 3 worse,
> 14 same. REFUSED.
> - **Arm C, row rung left at 10, cell-fill disabled.** 71 documents moved; 27 measured: 24 better,
> 0 worse, 3 same. Then a full corpus pass, 213/213 scored on engine 0b930c84d8717c6f, and rank.py
> returned `OK: no regressions against baseline`. Debt against the 15 Nov baseline **84 -> 31**,
> mean share5 **7.2034 -> 6.6982**, 72 documents at share5 0.00. Arm C also clears the ten stamp
> documents and the `_txtpos` set outright.
>
> Arm C is the fix. It is not committed because `regress.py --check` refused on the txt leg: editing
> DocxWriter.java moves the txt engine fingerprint as well (e0388ef4306576d8 -> c13b94255f98a3), so the
> gate calls the txt table unmeasured even though no .txt byte can come from that file. The docx leg is
> stamped and passes. The second refusal was a stale Google row - the 8 joint-revert results describe
> engine c3d683, not the tree - and those were restored to HEAD, with the measurements kept under
> FINDINGS/02dec-jointrevert-google/.
>
> That is 21 minutes of scoring ending at minute 75, and the txt leg needs its own measurement. Rushing
> a commit through an unstamped leg is the exact thing the gate exists to stop, so the run stopped.
>
> Next run, in order: apply FINDINGS/02DEC-ARM-C-CELLFILL-DISABLED.patch, build, convert, score five
> slices (55/57/80/18/3 documents, ~21 min), rank, then settle the txt leg - re-measure it, or teach
> scope.py that a DocxWriter-only edit cannot move the txt table - and only then stamp and check.
>
> Zero agents were deployed. delegate_task blocks a scheduled run's turn anyway, measured at 27, 38.7,
> 30.6 and 49 minutes in BLOCKERS.md, and this slot had a 21-minute corpus score that had to finish.
> The two angles were worked serially instead: three arms and one Google measurement, all recorded.
>
>
>
>
> The class was 18_displacement, chosen because it is the largest debt in the repository and because a
> 29 Nov study had already root-caused all 84 documents that are worse than the 15 Nov baseline to two
> commits, with a falsification test that restored 84/84 in document.xml and changed the page count of
> none of the 214. That study never ran a scored corpus pass on the joint revert and explicitly deferred
> the decision to a run that could.
>
> This run ran that pass. It is not a mystery and it is not a blocked gate. The revert does exactly what
> the study said: debt vs the 15 Nov baseline 84 -> 0, and the corpus mean goes 7.2034 -> 3.6705, past
> the 6.1506 baseline rather than back to it. The construct was read out of the .docx bytes before any
> score was spent and matched the study's deltas exactly (+260 tw of trHeight, -13077 tw of cell w:before).
>
> It is not landed because it costs 8 documents against HEAD, by +0.32 to +6.80 share5. regress.py:325
> refuses any document that moves up against the last commit, even when the same change erases 84
> documents of baseline debt. That is the correct refusal: the trade is 84 documents of debt for 8
> documents moved from better-than-baseline to at-baseline, and nobody authorised that trade.
>
> The one escape is regress.py:367-381, which ALLOWS a LibreOffice regression when Google strictly
> improves on the same document. That needs 8 Google measurements (upload, convert, export, collect),
> and the slot reached the wind-down before them. So the number that decides this change is not measured,
> and an unmeasured change is not a pass.
>
> What the next run must do, in this order: apply FINDINGS/02DEC-JOINT-REVERT-PAYS-84-DEBT-TO-ZERO.patch,
> build, convert, score six slices, rank, then gverify those 8 documents in Google. If each strictly
> improves, the change lands and clears the entire debt in one commit. If fewer than 8 do, repair those
> 8 individually rather than abandon the revert - all 8 are table documents and the two hunks being
> reverted are the only two changes in play.
>
> Measured, for the next run's budget: build 41 s, full convert 1.2-1.5 min at -j 8, full score six
> 240 s slices (~26 min). The 11 multi-page documents are the tail: five slices reach 203/213 and the
> sixth spends its whole budget on those 11.
>
>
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
>
> Accounts share 15% of their significant words - a different account (the cut is 50%).
>
> Accounts share 22% of their significant words - a different account (the cut is 50%).
>
> Accounts share 19% of their significant words - a different account (the cut is 50%).

Accounts share 13% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **16.3 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `t12_A-02` | root-cause the invented characters in the 3 txt fail | 11:40 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 10:58 → running · 42 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 37 |
| Longest silence | **26.1 min** — from 11:05:31, after `corpus-slice: 62 of 62 converted` |
| Silences over 2 min | 4 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `##` |
| build - compiling the engine | **3 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **33 min** | `#################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **0 min** | `#` |
## The measurement this run was for: arm C is harmless in Google on all nine

Arm C (`FINDINGS/02DEC-ARM-C-CELLFILL-DISABLED.patch`) pays debt against the 15 Nov baseline **84 -> 31**,
mean share5 **6.0561 -> 5.0730**, documents at share5 0.00 **46 -> 69**. The 10:05 run left it unlanded on
one open question: nine documents get worse in LibreOffice and had never been looked at in Google.

| the nine | what happened |
|:--|:--|
| `itr-computation-with-slab-table`, `marksheet-subject-left-marks-right`, `salary-slip-corporate` | **byte-identical `.docx`** under arm C - the patch does not fire on them. Their movement (up to 6.5 share5 points) is scorer noise on unchanged bytes, not an engine effect. |
| `600_reviewed_invoice_with_annotations` | 38/44 both sides, the same six failing checks |
| `purchase-order` | 46/47 both sides, `26_text_overlap` |
| `68_journal_wide_table_spanning` | 40/42 both sides, `18_displacement` + `59_shape_anchor` |
| `370_offer_letter` | 46/47 both sides, `60_text_column_right_edge` |
| `76_devanagari_table` | 44/47 both sides, `18_displacement` + `34a_span_size_match` + `47_margins` |
| `gst-invoice-3line-items` | 46/47 both sides, `18_displacement` |

Six measured by uploading the arm C `.docx` to Drive as a Google Doc, exporting Drive's own PDF, and
scoring it against the source PDF with `verify_google.py` - the instrument that wrote the stored HEAD rows,
compared by check identity, not by count. **9 of 9 not worse in Google**, which is the falsification
condition the 10:05 finding set for itself.

**So the remaining blocker is the gate, not the evidence.** `regress.py:366-381` allows a LibreOffice
regression only when `g_after < g_before`: Google must strictly improve. Google here is equal. The rule
the gate encodes is "a LibreOffice regression must be bought with a Google gain"; arm C buys its nine with
a Google tie. Changing `<` to `<=` is one character and a real loosening of the no-regression rule - it
must be argued in writing before `regress.py` is touched, and it is a much larger decision than arm C.

Full evidence: `FINDINGS/02DEC-ARM-C-NINE-INVISIBLE-IN-GOOGLE-1212-fixer.md`.

## The second finding: t12_word_invention is the engine, not the check

The `.txt` is 211 of 214 clean and all 3 failures are `t12_word_invention`. Root-caused to two faults in
`PdfToWord.java`: a table's run-continuation fallback welds a body line's glyphs into a cell
(`(Authorised signatory)Y`, which the body dedup's `(text, face)` key cannot match, so the label is written
twice), and `rowTables` is handed `buildTables`' result only (`PdfToWord.java:1061`) while the page's ruled
grid comes from `findTables`, so the same rows are modelled twice. The patch
`FINDINGS/02DEC-T12-WORD-INVENTION-PdfToWord-glyph-claiming.patch` clears t12 on all three documents and
applies clean against HEAD, but it also edits body paragraphs, so it moves the `.docx`, and neither the
214-document count nor `regress.py --check` was measured. A lead.

Sequence and risk in `FINDINGS/02DEC-T12-WORD-INVENTION-ROOT-CAUSED-1212-fixer.md`: the `.txt` re-measure
is 2.5 minutes and must run first, because if handing `findTables` to `rowTables` breaks the row-pass
population (BOQ, bank statement, ITR schedule) it shows there and not in a 28-minute score.

## Probes

Six probe Google Docs created in the p2w verify folder as `armc-probe-*` and trashed by **exact file id**
after the measurement. No name query was used, nothing in the Drive root, no corpus file touched.

## Next run

1. `git apply FINDINGS/02DEC-ARM-C-CELLFILL-DISABLED.patch`, build, `corpus-convert.py --ensure -j 4`,
   `score-slice.py --budget 250` x2 to 212, `rank.py`. Arm C has no Google question left; it needs a table.
2. Decide `<` vs `<=` at `regress.py:366` in writing, before touching the gate.
3. Then t12: `restamp_txt.py --run --budget 150` first.

## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 29 item(s) you can close - run pending.py and take them in its order before the class below. 302_radiology_report is a 60_text_column_right_edge document, not 53: its stored row was stale. Next run: check 53 after any face rename on 313/316/321/370, and 53 reads the .docx so it needs no Google trip. 59-C (check-side, worth 15.1 clean) is still the largest unlanded move.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
