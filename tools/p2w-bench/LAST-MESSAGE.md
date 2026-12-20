# P2W Fixer - Run Report

**20 Dec 2026 · slot 05:55 → running IST · 1h 26m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 46 documents |
| 3 or more | 136 documents |

## Progress

| Check-instances passing | **9759** of 10638 (91.7%) on 244 documents |
| Check-instances still failing | **879** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 211 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-18T08:55:19 (41 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 39 clear — 39 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> Nothing moved a document this run, and the reason is deliberate, not idle.
>
> Both refusal counts are already zero, so the work is Stage B — the 195-row pending list. A sub-agent
> digest of the top 25 rows found that rows 1–14 and 24–25 are `regression` rows whose `share5` is a
> **LibreOffice** measurement, and that a 20 Dec provenance analysis sorted all 86 regression rows by
> whether `word/document.xml` actually changed: only 10 are real damage, 46 are instrument artifacts
> that can only be closed by **re-measuring**, not by changing the engine. Eleven of the top 25
> therefore have no build to do at all.
>
> So the highest-leverage thing available was not a document fix, it was the instrument. And the
> instrument was broken in a way that destroys measurements: `p2w.py`'s isolated retry was handed as
> little as 12 s while `_never_ran()` judged that launch against a 10 s floor, so a document needing
> 24.6 s was charged as a document failure, and two charges retire it permanently with no score. That
> is the starvation that has blocked `patches/18-displacement-PGMAR-TOP-ONE-PAGE-GUARD-07DEC.patch`
> — screened 8 measured / 8 same / 0 worse — and it is why the 07 Dec `CHUNK 12 -> 3` workaround threw
> its own pass away.
>
> That fix landed as `fffc0fd77` with both full-corpus gates passing, and the scoring pass it unblocks
> is running: 56 of 243 scored at the checkpoint, remaining slices are the next run's first job.
>
> The cost is stated plainly: this run closed **0 pending rows** and made **0 documents clean**. It
> fixed the thing that was preventing rows from closing. A run that reports a clean count it did not
> move is the failure mode; a run that says so and fixes the instrument is the work.

### The run before this one said

> # Why nothing moved, in this run's own words
>
> **Stage B, row 1, attempt 2 — and the attempt was a probe that came back refuted.**
>
> The two refusal counts are zero on both renderers (`google 0 of 244, libreoffice 0 of 244`), so this
> run is in STAGE B: `pending.py` is the work, and its row 1 is
> `regression:payslip-label-left-amount-right`. Nothing else was touched.
>
> Row 1 is a document that was better on 15 Nov (`share5 5.59`) than it is now (`9.27`), and the whole
> Google-side movement is one check: `47_margins` arrived at engine `574f5e4b` (commit `21aa6c2e2`,
> 15 Dec), which is also the only document in the 244 that commit made worse.
>
> I read the arm that arrived with it — `DocxWriter.java:10352-10361`, "a row Google would grow gets
> the box Google itself lays" — and the mechanism is arithmetic, not opinion: the arm's identity is
> `before + 0.8 * box = const`, and when its `roomTw` clamp binds, the identity stops holding and the
> baseline rises by exactly `0.2 * (googleBox - cellBox)`. On payslip's YTD table that is 36 twips =
> 1.8 pt per row over six rows, and the document's own measured LibreOffice `med_dy` is −2.4 pt.
>
> So the attempt was to keep the box Google's and let `w:before` keep the baseline: drop the clamp.
> It looked safe because a row is written `hRule="atLeast"`, so a row that cannot hold `before + box`
> grows instead of clipping, and both renderers would then lay the same `before + 1.18 em`.
>
> **It is wrong, and 243 measured documents say so.** The engine's page-height model charges a table by
> `w:trHeight` alone (`spacingTw()`, `DocxWriter.java:654-662`). Letting `before + box` pass
> `w:trHeight` grows the row *in the renderer* while the model still believes the page is the height it
> declared — so every row below the table moves down, cumulatively.
>
> full corpus, 243 of 243, engine e453f33a vs HEAD 76ea28c2
> share5 up on 16 documents, down on 2
> 302_radiology_report                    0.00 -> 33.46
> table-across-page-break-repeated-header 2.01 -> 32.40
> balance-sheet-two-columns-of-figures    2.10 -> 32.32
> 363_warranty_card                       7.63 -> 35.47
> payslip-label-left-amount-right         9.27 -> 34.58   (the document it was written for)
>
> Reverted in this run, `regress.py --check` PASS on the reverted tree, and the corpus cache restored
> from a byte copy taken before the patch. Nothing was published from the patched engine.
>
> **What the run now knows that it did not before.** The clamp is not a defensive bound on a
> theoretical overflow; it is what keeps `w:trHeight` an honest declaration of the page the engine laid
> out. Any future arm that wants that 1.8 pt back has to pay for it *inside* `w:trHeight` — a taller
> row, charged to the page — and must be measured against the page count, because a taller row is page
> height. The arm-off variant is ruled out without a run: it restores `23_line_pitch` (the hairline box
> is a lie about the pitch) in exchange for `47_margins`, which is a swap of one failing check for
> another and a regression against the current verdict.
>
> The next angle for this row is the row's own declared height, or the foot band the run before this
> one measured (a 157.65 pt charge where the page needs 82 pt, with the page staying one page at
> +82 pt). It is not `w:before`.
>
> A probe that refutes a patch is measurement, not progress: the clean count did not move, and this
> report does not claim it did.
>
>
> # Why nothing moved, in this run's own words
>
> **Stage B, row 1, attempt 2 — and the attempt was a probe that came back refuted.**
>
> The two refusal counts are zero on both renderers (`google 0 of 244, libreoffice 0 of 244`), so this
> run is in STAGE B: `pending.py` is the work, and its row 1 is
> `regression:payslip-label-left-amount-right`. Nothing else was touched.
>
> Row 1 is a document that was better on 15 Nov (`share5 5.59`) than it is now (`9.27`), and the whole
> Google-side movement is one check: `47_margins` arrived at engine `574f5e4b` (commit `21aa6c2e2`,
> 15 Dec), which is also the only document in the 244 that commit made worse.
>
> I read the arm that arrived with it — `DocxWriter.java:10352-10361`, "a row Google would grow gets
> the box Google itself lays" — and the mechanism is arithmetic, not opinion: the arm's identity is
> `before + 0.8 * box = const`, and when its `roomTw` clamp binds, the identity stops holding and the
> baseline rises by exactly `0.2 * (googleBox - cellBox)`. On payslip's YTD table that is 36 twips =
> 1.8 pt per row over six rows, and the document's own measured LibreOffice `med_dy` is −2.4 pt.
>
> So the attempt was to keep the box Google's and let `w:before` keep the baseline: drop the clamp.
> It looked safe because a row is written `hRule="atLeast"`, so a row that cannot hold `before + box`
> grows instead of clipping, and both renderers would then lay the same `before + 1.18 em`.
>
> **It is wrong, and 243 measured documents say so.** The engine's page-height model charges a table by
> `w:trHeight` alone (`spacingTw()`, `DocxWriter.java:654-662`). Letting `before + box` pass
> `w:trHeight` grows the row *in the renderer* while the model still believes the page is the height it
> declared — so every row below the table moves down, cumulatively.
>
> full corpus, 243 of 243, engine e453f33a vs HEAD 76ea28c2
> share5 up on 16 documents, down on 2
> 302_radiology_report                    0.00 -> 33.46
> table-across-page-break-repeated-header 2.01 -> 32.40
> balance-sheet-two-columns-of-figures    2.10 -> 32.32
> 363_warranty_card                       7.63 -> 35.47
> payslip-label-left-amount-right         9.27 -> 34.58   (the document it was written for)
>
> Reverted in this run, `regress.py --check` PASS on the reverted tree, and the corpus cache restored
> from a byte copy taken before the patch. Nothing was published from the patched engine.
>
> **What the run now knows that it did not before.** The clamp is not a defensive bound on a
> theoretical overflow; it is what keeps `w:trHeight` an honest declaration of the page the engine laid
> out. Any future arm that wants that 1.8 pt back has to pay for it *inside* `w:trHeight` — a taller
> row, charged to the page — and must be measured against the page count, because a taller row is page
> height. The arm-off variant is ruled out without a run: it restores `23_line_pitch` (the hairline box
> is a lie about the pitch) in exchange for `47_margins`, which is a swap of one failing check for
> another and a regression against the current verdict.
>
> The next angle for this row is the row's own declared height, or the foot band the run before this
> one measured (a 157.65 pt charge where the page needs 82 pt, with the page staying one page at
> +82 pt). It is not `w:before`.
>
> A probe that refutes a patch is measurement, not progress: the clean count did not move, and this
> report does not claim it did.
>
>
> Nothing moved on the clean count, and the reason is a number rather than a shortage of arms.
>
> Row 1 is `regression:payslip-label-left-amount-right`. Its whole Google defect is one rigid vertical
> offset, and it is not the table: the foot band (two runs, `This is a system generated pay slip and `
> and `NPI/PAY/2026/09/0447`) sits 84.06 pt above where the source drew it in Google and 107.08 pt
> above it in LibreOffice, while every table run is within 19.01 pt. The emitted `.docx` writes that
> paragraph with `w:before="0"`, so its gap is zero and it is placed by the flow directly under the
> table. `-Dp2w.debugFlow=1` says the page carries `cellGrowPinnedTw = 3153` and the shave paid 0.
>
> I measured what the band actually needs, as bytes, in Google: adding 50 pt moves it down exactly
> 50 pt (predicted -34.06, measured -34.10); adding 82 pt - 1640 twips - brings it inside tolerance and
> the page stays ONE page. So the gap the page needs is 82 pt and the engine charges 157.65 pt.
>
> That ratio is why no arm lands. Paying the charge in full puts the band 75 pt too LOW; paying it
> nothing puts it 82 pt too HIGH. `-Dp2w.autoEm=1.10` was measured on the Google leg for the first time
> this run and is a Google no-op (38/42, same four failures, med_dy 6.5 -> 7.1) while it is a large
> LibreOffice-proxy win (share5 9.27 -> 5.52) - and Google is primary, so the 185-document page-count
> pass that arm would need buys nothing on the renderer the user opens. `-Dp2w.pinnedrewrite=0` is the
> best LO number any arm has produced on this row (share5 4.44) and it takes Google from 1 page to 2
> and 38/42 to 33/42 - a Stage A refusal, refused on the spot.
>
> What the two together say is the actual finding: the model's own flow sum places the table's bottom
> 82 pt above where the source drew it, and the renderer draws the table at the source's height. The
> engine's growth charge is compensating for the wrong quantity. The arm is therefore not a charge at
> all - it is to place the band at the source's own y, which the converter already holds for every text
> run. I wrote a slack-bounded version of that first and an independent check killed it: the model's
> own slack is 148 twips, so the bound would have refused the fix that is measured to work.
>
> I did not build the anchor arm, because it changes the bytes of every table page and the proof it
> needs is a corpus pass I could not start and finish honestly in this slot. What I could do was make
> the next run's first move a single probe instead of a fifth guess, and fix the tool that told me the
> wrong size of the queue.
>
> Accounts share 20% of their significant words - a different account (the cut is 50%).
>
> Accounts share 63% of their significant words - **the same blocker, named twice** (the cut is 50%).

Accounts share 10% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-20 05:43** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 05:55 → running · 1h 26m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 157 |
| Longest silence | **33.7 min** — from 05:58:47, after `corpus-slice: 40 of 159 converted` |
| Silences over 2 min | 3 |
| Time with no tool call | **42 min of 84 = 50%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `#` |
| build - compiling the engine | **6 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 05m** | `#################` |
| other - not attributed to a tool | **5 min** | `##` |

The unattributed row is 9 distinct beat(s) that matched no phase. They said:

- `stage B: pending 194, checking build state`
- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 211 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 195. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 195 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
# What this run changed — in numbers

## The patch: one, and it landed

**`fffc0fd77` — `benchmarks/p2w.py`: judge a launch by the window it was given, not by the 10 s
launch floor.** One file, 26 insertions, 4 deletions, engine source untouched.

`_never_ran()` decided whether a silent conversion was evidence about the document using
`SOFFICE_MIN_LAUNCH_S` (10 s), while `prerender()` hands the isolated retry
`min(end, t_one + PER_DOC)` seconds — as little as 12 s. Its own docstring says a document is only
charged when it was "granted **its full window**", and the full window is `PER_DOC` (90 s).

Measured on this pod, one soffice launch each:

| document | render time | pages | 10 s floor verdict |
|---|---:|---:|---|
| `041122-Account_Opening_Form.docx` | **24.6 s** | 9 | charged as a document failure |
| `Account_Opening_Form_Fillable_filled.docx` | **24.8 s** | 9 | charged as a document failure |
| `Prakashan_Print_Fidelity_Handbook.docx` | 3.6 s | 10 | not charged |

Two charges reach `SOFFICE_FAIL_LIMIT` (2), after which `prerender()` skips the document on every
later call and it never gets a score at all.

Proof by unit case, not argument:

    granted=90 ran=90   -> CHARGED       (a real failure is still detected)
    granted=90 ran=0.2  -> not charged   (wedged launch)
    granted=12 ran=12   -> not charged   (the measured starvation)
    granted=24 ran=24   -> not charged   (under a 24.6 s render)

**No detector was silenced**: a document given its full 90 s window that still writes no PDF is
still charged and still retires at two.

Gates, both full corpus: `regress.py --check` **PASS** (244 docs, debt ratchet 169 frozen, none
joined or deepened) and `txt-gate` **PASS** (244 compared against 244).

## The fix proved itself end to end

`score-slice.py` ran to completion for the first time on engine `76ea28c21e01ef34`:
**243 of 243 scored, 1 exempt, `PRE/.soffice-fail` empty — no document retired.** The two documents
above now carry scores (`041122-Account_Opening_Form.json`,
`Account_Opening_Form_Fillable_filled.json`). That was the test the fix set for itself.

## One regression revealed, and the table was not published

`rank.py` then reported one document above the 15 Nov baseline:
`table-across-page-break-repeated-header` share5 **9.41 → 32.40**, not in `DEBT-SNAPSHOT.json`.
`regress.py --check` refuses that table, so `RANKING.csv`, `STATE.json` and `CENSUS.csv` were
generated and then **reverted**; the gate is back to PASS.

It is not this run's: `fffc0fd77` touched only `benchmarks/p2w.py`, the engine fingerprint
`f592aad2b9dadb2c` was unchanged, and the `.docx` bytes are HEAD's own — the stamp hash
`20c504340336277b…` matches the scored document. The finding records that this contradicts the
previous run, which attributed the same `2.01 → 32.40` signature to a patch it reverted.

## Rows closed: 0

Stated plainly. No pending row was closed and no document became clean this run. The change is an
instrument fix; what it buys is a scorer that can finish, which is the prerequisite for the 46
instrument rows a sub-agent digest found can only close by re-measuring.

## Attempts: 1

| row | before → after | outcome | why |
|---|---|---|---|
| `INSTRUMENT_score_starvation` | 0 → 1 | **kept** | measured defect, fixed, gated, committed `fffc0fd77` |

Recorded in `ATTEMPTS.json` and written up in two findings under `FINDINGS/`.

## What remains

- **Pending 195 rows** (168 closeable by a patch, 27 with no verdict).
- The score store is outside the repo (`git ls-files | grep -c dist2` is 0), so a complete pass is
  thrown away unless `RANKING.csv` is committed — and the gate refuses that table while any document
  sits above the five-week-old baseline. Making the store durable is the next run's first job.
- `patches/18-displacement-PGMAR-TOP-ONE-PAGE-GUARD-07DEC.patch` (screened 8 measured / 8 same /
  0 worse) is unblocked by this fix and needs a publishable score slice to land.

## What would prove this run wrong

A scoring pass that reaches its tail with `PER_DOC` left, gives a document its full 90 s, and charges
it anyway. The line to watch is whether `041122-Account_Opening_Form` and
`Account_Opening_Form_Fillable_filled` reappear in `PRE/.soffice-fail`.
