# P2W Fixer - Run Report

**25 Dec 2026 · slot 09:57 → running IST · 47 min**
## Stage, and what this run did

**STAGE B.** Google refused **0 of 244** and LibreOffice refused **0 of 244** (`gverify.py --report`),
so no page-count row is the work. The gate is the frozen snapshot: **68 frozen, 17 still open, 0
undecided** at the start; `classpick.py` refused with PENDING FIRST. Google clean **28 of 244**,
LibreOffice clean **74 of 244** - read from the tools, not carried forward.

**1. `defect-group-big:ledger`, attempt 9 of 10 - LANDED (`63f8e24f8`).**
`skip.py --status` printed a row id the recorder refuses. The gate's open ids are the re-keyed
spellings (`defect-group-big:margin`, `defect-group-big:header-footer`); the ledger keys are the old
ones (`defect-group:margin`, `defect-group:header-footer`); and `cmd_attempt` refuses any id not in
`open_ids` (PENDING FIRST). So the one tool a run reads to find the id for `--attempt` named an id
that could not be recorded, and never printed the id that could. A two-key row was also printed
twice, the stale key under the small tier's limit. Patch: `gate_id()` / `gate_open_ids()` resolve a
group-kind key to the gate's spelling (ledger siblings first, then the two tier spellings - the
margin id is in the gate and not in the ledger at all); `cmd_status` prints one line per row.
Measured: 160 tracked, **86 -> 85 OPEN lines** (the phantom `defect-group:header-footer 4/6` gone),
`defect-group:margin 1/6` -> `defect-group-big:margin 1/10`, the other 83 lines byte-identical. The
first version called `snapshot.status()` per key and timed out at 120 s; `gate_open_ids()` is
computed once (8 s). Gate unchanged: snapshot 68 frozen / 17 open / 0 undecided.

**2. `defect-group-big:measurement`, attempt 4 of 10 - measurement, no engine change.**
The 25 Dec attempt-3 claim that a fresh `variant-convert.py` build is not the product does **not**
reproduce. A fresh full run into an empty directory (244 of 244, 3m50s, carriers 1381, baselines 358,
page_fit 6579) compared `word/document.xml` sha256 with the committed gverify store `docxml`: **244
of 244 identical, 0 differ**. `/scratch/work/p2w/out` vs the store: 244 of 244 identical. The real
defect underneath, from the sub-agent read: `_fit_costs` (`corpus-convert.py:632-658`) decides the
page-fit restore on a **live render** - `_share5` returns `None` on a 280 s timeout and the
`if a is None or b is None: return False` branch then keeps the fit. That document's store `docxml`
has flipped `52181ee5` <-> `dab66ccb` five times in two days with no commit touching the pass.

**3. `defect-group-big:measurement`, attempt 5 of 10 - LANDED (`57899fbb0`).**
`variant-convert.py` ran its five post-passes over **every** `.docx` in the output directory, not
over the files the JVM had just written, and `_page_fit` is not a fixed point when its gate renders.
Measured: a re-run into a populated directory (todo 0, "carriers 0, baselines 0, page_fit 0") changed
**2 of 244** documents - `041122-Account_Opening_Form` `c96e09a7` -> `4592bd80` and
`Account_Opening_Form_Fillable_filled` `81418e8f` -> `fe2836f0`. Patch: the post-pass loop is scoped
to `todo`, and the tool prints a store comparison. After: the same re-run is a no-op; deleting those
two and re-converting (todo 2, carriers 360, page_fit 4192) gives **identical 244, differ 0**.

**4. `defect-group:audit`, attempt 3 of 6 - LANDED (`551c544eb`).**
The charter every run reads first carried a stale scored count. `report.py`'s Self-check row read "1
disagreement(s) - FIXER-BRIEF scored count 211 against the stores' own count". `charter.py --write` corrects the line; after it the Self-check row reads "every field agrees
with its second source" and `charter.py --check` exits 0 ("244 PDFs, 28 clean of the stores' scored count in Google, 240 clean of 244 in txt").

**5. `defect-group-big:measurement`, attempt 6 of 10 - LANDED (`697cd21c3`).**
The branch that silently decides a document's bytes. `_share5` returns `None` on a 280 s render
timeout and `_fit_costs` then keeps the fit. Patch: retry `measure_doc` once when `share5` comes back
`None`, and write a stderr line naming the document when the fit is kept because a render could not
be measured. Measured: the warning fires on a docx with no source PDF; a full corpus conversion with
the change (244 of 244, 3m43s, carriers 1381, baselines 358, page_fit 6579) is **store docxml
identical 244, differ 0** and the warning fired on no document - a no-op on today's corpus.

Patches in hand: 4. Landed: 4. Snapshot open **17 -> 17** (no frozen row closed this run). Attempts
this run: 5 recorded, on 3 rows. No engine change; corpus untouched; `regress.py --check` PASS after
each commit; `selfcheck.py --save` exit 0 (219 parse, 5 start, 0 broken).

**Subagents: 2 deployed, both returned inside this run, neither edited a file.**

* `5JWQJX63` (`defect-group-big:measurement`) - independently verified variant-convert against the
  store and named the mechanism: the two paths are equivalent (`variant-convert.py:98,108,113-115` =
  `corpus-convert.py:1078-1082`), the 8-twip difference is `_page_fit`, and the product's own store
  record for that document flips between `52181ee5` and `dab66ccb`. Also: a stale output directory is
  permanent because the tool skips existing `.docx`, and the committed
  `tools/engine-verify/--help/` is 55 of 244 stale against the store.
* `6PP21GSX` (`defect-group-big:ledger`) - audited the gate's accounting of the 17 open frozen rows.
  Found the `skip.py --status` id defect this run landed, and two more: `defect-group-big:field`
  carries 2 attempts with **zero** history entries under either tier key, and `defect-group-big:encoding`
  has no `state` field at all (it reads open by absence). Also that `defect-group-big:field` and
  `defect-group:txt-structure` own no Google check.

## What remains

17 frozen rows still open. The next run should take `defect-group-big:text-position` (8/10) or
`defect-group-big:ledger` (9/10) - both are one or two attempts from their limit - and the
`_fit_costs` determinism arm named above (a render that times out keeps the fit) is the untried
mechanism on `defect-group-big:measurement` (5/10).




## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 70 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **74** on the engine in the tree, **74** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **40** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 103 documents |

## Progress

| Check-instances passing | **9815** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **824** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries verify variant-c, audit the gate a - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | oldest Google verdict 2026-12-23T01:03:17 (52 h ago); gate watermark: 17 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 5 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 10:24 | **reverted** | None/None | ATTEMPT 9/10 (25 Dec) - skip.py --status PRINTED A ROW ID THE RECORDER REFUSES. Change: skip.py gains gate_id()/gate_open_ids() - a group-kind key resolves to the id the snapshot's open_ids carry (checking the ledger's sibling keys AND the two tier spellings, because defect-group-big:margin is in th |
| 10:25 | **reverted** | None/None | ATTEMPT 4/10 (25 Dec) - THE 25 DEC ATTEMPT-3 CLAIM THAT variant-convert IS NOT THE PRODUCT DOES NOT REPRODUCE. Measured: a fresh full variant-convert.py with NO props into /scratch/work/variant/headcheck2 (244 of 244 converted, 3m50s, carriers 1381, baselines 358, page_fit 6579) compared word/docume |
| 10:25 | **reverted** | None/None | ATTEMPT 3/6 (25 Dec) - THE CHARTER EVERY RUN READS FIRST CARRIED A STALE SCORED COUNT, AND report.py's OWN SELF-CHECK WAS THE DETECTOR THAT SAID SO. Change: charter.py --write, one line - FIXER-BRIEF.md 'today 28 clean of 211 scored in Google' -> '212 scored'. Measured before: report.py Self-check r |
| 10:36 | **reverted** | None/None | ATTEMPT 5/10 (25 Dec) - THE ARM CONVERTER RE-APPLIED ALL FIVE PASSES TO A DIRECTORY IT HAD NOT CONVERTED, AND THAT IS WHAT MADE AN ARM BUILD 'NOT THE PRODUCT'. Change: variant-convert.py's post-pass loop is scoped to the files this run converted (todo), and the tool now compares its output with the  |
| 10:45 | **reverted** | None/None | ATTEMPT 6/10 (25 Dec) - THE BRANCH THAT SILENTLY DECIDES A DOCUMENT'S BYTES. Change: corpus-convert.py _share5 retries measure_doc once when share5 comes back None (a 280 s LibreOffice render timeout), and _fit_costs writes a stderr line naming the document when it keeps the fit because a render cou |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> Two attempts this run, one landed.
>
> 1. defect-group-big:gate, attempt 10 of 10 (reverted). The pitch-scoped autoflow arm attempt 9's
> finding left as its lead. The scope cannot fire: a paragraph whose pitch (before + line) is a
> hairline has b = pitch - boxTw < 0 by construction, so the tight guard writes the exact spacing -
> measured 0 lineRule="auto" paragraphs over 244 of 244 documents. And the eq-matrix-05 split that
> attempt 9 measured as a 1 -> 2 Google page-count refusal is still in the bytes (109,569 -> 120,739
> chars, 2 x w:ind w:right="6004"). The second reading (scope on w:line <= 13) is byte-identical to
> attempt 9's arm, already refused. The row reached its kind's limit of 10 attempts with nothing
> landed, so it is now SKIPPED and the gate's frozen open count fell 18 -> 17.
>
> 2. defect-group:audit, attempt 2 of 6 (LANDED). selfcheck.py ran every tool's main: 125 of the 195
> tools do not answer --help, and step.py --help claimed the slot (TIMELINE 09:07:56, commit
> 6d9f48c09) in the middle of this run's own gate read. It now asks a tool only when its source names
> --help. Measured: one selfcheck run added 12+ TIMELINE lines and a claim before, 0 after; 219 files
> parse clean, 5 started, 0 broken.
>
> No document became clean this run: Google clean 28, LibreOffice clean 74, refused 0 on each.
>
> 3. defect-group-big:measurement, attempt 3 of 10 (measurement, no engine change). A fresh
> variant-convert build with no props is NOT the product on 1 of 244: table-across-page-break-repeated-header
> differs in a layout number (w:trHeight 352 vs 360, w:before 179 vs 187) plus the DOM re-serialization
> signature, so attempt 9's "matches the corpus build on 244 of 244" is 243 of 244. The
> re-serialization is written by _merge_baselines (merge-baseline-paragraphs.merge_docx), measured
> pass by pass on 01_stamp_rotated_15deg_upright: raw 58553 -> carriers 58553 -> baselines 56679.
>
>
> Two attempts this run, one landed.
>
> 1. defect-group-big:gate, attempt 10 of 10 (reverted). The pitch-scoped autoflow arm attempt 9's
> finding left as its lead. The scope cannot fire: a paragraph whose pitch (before + line) is a
> hairline has b = pitch - boxTw < 0 by construction, so the tight guard writes the exact spacing -
> measured 0 lineRule="auto" paragraphs over 244 of 244 documents. And the eq-matrix-05 split that
> attempt 9 measured as a 1 -> 2 Google page-count refusal is still in the bytes (109,569 -> 120,739
> chars, 2 x w:ind w:right="6004"). The second reading (scope on w:line <= 13) is byte-identical to
> attempt 9's arm, already refused. The row reached its kind's limit of 10 attempts with nothing
> landed, so it is now SKIPPED and the gate's frozen open count fell 18 -> 17.
>
> 2. defect-group:audit, attempt 2 of 6 (LANDED). selfcheck.py ran every tool's main: 125 of the 195
> tools do not answer --help, and step.py --help claimed the slot (TIMELINE 09:07:56, commit
> 6d9f48c09) in the middle of this run's own gate read. It now asks a tool only when its source names
> --help. Measured: one selfcheck run added 12+ TIMELINE lines and a claim before, 0 after; 219 files
> parse clean, 5 started, 0 broken.
>
> No document became clean this run: Google clean 28, LibreOffice clean 74, refused 0 on each.
>
> 3. defect-group-big:measurement, attempt 3 of 10 (measurement, no engine change). A fresh
> variant-convert build with no props is NOT the product on 1 of 244: table-across-page-break-repeated-header
> differs in a layout number (w:trHeight 352 vs 360, w:before 179 vs 187) plus the DOM re-serialization
> signature, so attempt 9's "matches the corpus build on 244 of 244" is 243 of 244. The
> re-serialization is written by _merge_baselines (merge-baseline-paragraphs.merge_docx), measured
> pass by pass on 01_stamp_rotated_15deg_upright: raw 58553 -> carriers 58553 -> baselines 56679.
>
>
> Two attempts this run, one landed.
>
> 1. defect-group-big:gate, attempt 10 of 10 (reverted). The pitch-scoped autoflow arm attempt 9's
> finding left as its lead. The scope cannot fire: a paragraph whose pitch (before + line) is a
> hairline has b = pitch - boxTw < 0 by construction, so the tight guard writes the exact spacing -
> measured 0 lineRule="auto" paragraphs over 244 of 244 documents. And the eq-matrix-05 split that
> attempt 9 measured as a 1 -> 2 Google page-count refusal is still in the bytes (109,569 -> 120,739
> chars, 2 x w:ind w:right="6004"). The second reading (scope on w:line <= 13) is byte-identical to
> attempt 9's arm, already refused. The row reached its kind's limit of 10 attempts with nothing
> landed, so it is now SKIPPED and the gate's frozen open count fell 18 -> 17.
>
> 2. defect-group:audit, attempt 2 of 6 (LANDED). selfcheck.py ran every tool's main: 125 of the 195
> tools do not answer --help, and step.py --help claimed the slot (TIMELINE 09:07:56, commit
> 6d9f48c09) in the middle of this run's own gate read. It now asks a tool only when its source names
> --help. Measured: one selfcheck run added 12+ TIMELINE lines and a claim before, 0 after; 219 files
> parse clean, 5 started, 0 broken.
>
> No document became clean this run: Google clean 28, LibreOffice clean 74, refused 0 on each.
>
>
> The frozen row taken was defect-group-big:gate, attempt 10 of 10 — the pitch-scoped autoflow arm
> attempt 9's finding left as its lead.
>
> The scope cannot fire. A paragraph whose pitch (before + line) is a hairline has
> b = pitch - boxTw < 0 by construction, so the tight guard writes the exact spacing: measured
> 0 lineRule="auto" paragraphs over 244 of 244 documents. And the eq-matrix-05 split that attempt 9
> measured as a 1 -> 2 Google page-count refusal is still in the bytes (109,569 -> 120,739 chars,
> 2 x w:ind w:right="6004"). The second reading of the lead (scope on w:line <= 13) is byte-identical
> to attempt 9's arm, already refused.
>
> The row reached its kind's limit of 10 attempts with nothing landed, so it is now SKIPPED and the
> gate's frozen open count fell 18 -> 17. No document became clean this run.
>
>
> # Why nothing moved in Google this run
>
> The frozen row taken was defect-group-big:gate (attempt 9 of 10). The arm under test was the
> tight-guard autoflow construct, re-measured on the corrected product build path. It cleared 8 of
> the 44 hairline-exact documents in Google, gained a check on 21, lost a check on 5, and turned
> eq-matrix-05 into a Google page-count refusal (1 -> 2 pages). A new refusal is worse than a check
> loss, so the arm was reverted and no document became clean.
>
> What did land is a pipeline fix: variant-convert.py now runs the same five post-passes and the OCR
> sidecar as corpus-convert, so an arm build is the product on 244 of 244 instead of 210 of 244.
>
> The next attempt (10 of 10) has a measured lead: a pitch-scoped arm - apply the auto rewrite only
> to paragraphs whose pitch is hairline (<=13 tw) - avoids the eq-matrix-05 refusal and keeps the 8.
>
> Accounts share 33% of their significant words - a different account (the cut is 50%).
>
> Accounts share 49% of their significant words - a different account (the cut is 50%).
>
> Accounts share 59% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 77% of their significant words - **the same blocker, named twice** (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-25 09:35** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `verify variant-convert equals the product on 244 of 244` | Explore | 10:40 | - | not recorded |
| `audit the gate accounting of the 17 open frozen rows` | Explore | 10:40 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 09:57 → running · 47 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 77 |
| Longest silence | **14.6 min** — from 10:02:06, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **33 min of 47 = 71%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **18 min** | `#########` |
| build - compiling the engine | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **26 min** | `#############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 152. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 152 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
