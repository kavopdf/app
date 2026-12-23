# P2W Fixer - Run Report

**23 Dec 2026 · slot 18:01 → 19:08 IST · 1h 06m**

> **08_two_overlapping_stamps** improved — 0.90 → 0.97. Corpus ratchet clean across 244 documents.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **0** of 244 |
| Engine the count describes | ded5e02b6021dfbd |
| Age of that measurement | 37 min |
| STALE | 28 row(s) carry a different engine |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **74** on the engine in the tree, **74** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9814** of 10639 (92.2%) on 244 documents |
| Check-instances still failing | **825** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries row-pitch constr, frozen-row triag - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | gate watermark: 20 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **10** — 3 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `35_rotation` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:40 | **reverted** | 0/None | declaration dither for a uniform trHeight grid Google lays off the page pitch: each row takes the staircase bucket below or above the pitch (laidTw(d)=(round(d/15)+1)*15), whichever keeps the running sum on the page's own. 59 documents carry such a grid and all 59 fail 18_displacement. BUILT (engine |
| 18:57 | **reverted** | None/None | LANDED, first attempt on this row. The group's findings said the tilt is drawn as an a:custGeom parallelogram and DocxWriter.stampBox passes rotDeg=0, so 35_rotation read kept 0 of 2 on 02_stamp_rotated_15deg_upleft. patches/stamp-angle-in-xfrm-rot-22DEC.patch applies to HEAD (offsets 38) and writes |
| 19:08 | **kept** | 10/244 | stamp angle in a:xfrm rot: 10 documents gained 35_rotation in Google, 0 lost, 0 documents became fully clean. Landed as 2449c5171 + 6cfe2fd88, regress.py --check PASS on the full corpus. |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
>

## The txt

| | |
|:--|:--|
| Measured | **2026-12-23 19:05** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **235** (96.3%) |
| Failing at least one check | **9** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `row-pitch constructs: ranked what can lower the laid row hei` |  | - | - | not recorded |
| `frozen-row triage: read GATE-SNAPSHOT + findings-group for t` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 18:01 → 19:08 · 1h 06m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 89 |
| Longest silence | **28.5 min** — from 18:10:59, after `stage B: frozen rows; corpus built 244 on f4e0d0b, refusals 0/0` |
| Silences over 2 min | 6 |
| Time with no tool call | **51 min of 66 = 77%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **16 min** | `######` |
| build - compiling the engine | **5 min** | `##` |
| fix - diagnose and change the engine | **28 min** | `##########` |
| measure or build - a conversion, screen or compile writes no beacon | **7 min** | `###` |
| record - attempt, handoff, class rows | **4 min** | `##` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 162. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 162 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
## What this run did, in its own words

**STAGE B.** Both refusal counts are zero - `google 0 of 244, libreoffice 0 of 244` - so Stage A is
finished and the gate is the frozen snapshot. It is not clear: 68 frozen, 23 still open. Of those,
the rows that carried no attempt record at all fell from **12 to 11**, because one of them was worked
and its fix **landed**.

**The patch in hand, and it landed.** `patches/stamp-angle-in-xfrm-rot-22DEC.patch`: the writer drew
a stamp's tilt as an `a:custGeom` parallelogram and anchored the box at `rotDeg=0`, so the outline
tilted and the words stayed level - `35_rotation` read kept 0 of 2 on `02_stamp_rotated_15deg_upleft`.
The patch writes the frame's own rectangle with `<a:xfrm rot=lineAngle>` and re-expresses each run in
the frame's axes. It had been left opt-in because `15_stamp_on_scanned_page` lost two LibreOffice
checks; **OWNERSHIP 4t settles that the other way**, because on that very document Google improved
33/42 -> 34/42. Default ON now.

    Google, the 10 documents whose bytes moved (gcheck.py, release arm-stamp-rot-23dec):
      01 37->38  02 37->38  06 37->38  07 35->36  08 35->36
      09 38->39  11 37->38  13 35->36  15 33->34  43 38->39
      +10 checks, 0 lost. Every one gained 35_rotation and no other check changed.
    LibreOffice, same engine: 9 of the 10 gain it; 15 loses 43_within_10pt_x + 59_shape_anchor.
    Reach: exactly 11 documents change word/document.xml, 233 byte-identical.
    regress.py --check PASS on the full corpus; txt gate PASS, 1 improved, none worse.

Committed as `2449c5171` (engine) and `6cfe2fd88` (measurement and stamped tables), pushed.

**The two clean counts, and the disagreement between the tools.** `gverify.py --report` reads **28**
documents passing every check in Google and **74** in LibreOffice, both current against the engine in
the tree by the `word/document.xml` hash. `truthnow.py` reads **0 of 244** because it demands the
engine *stamp* match and all 28 carry an older one - so the honest line is: 28 pass every check, 0
re-measured on this exact engine, 28 carried on bytes that did not change. LibreOffice has 67 measured
on this engine and 7 carried. Not all of today's movement is mine: `40_link_targets` was taken
41/42 -> 42/42 in Google by another run's engine commit while this one was measuring.

**Debt, stated rather than buried.** Two documents move in the p2w ratchet and both are named in
`DEBT-JUSTIFIED.json` in the same commit: `08_two_overlapping_stamps` 0.90 -> 0.97 and
`11_stamp_with_signature_image` 2.81 -> 2.85 - hundredths of a percent of ink, on two documents that
each gained a whole Google check. `65_two_col_full_width_figure_caption` was flagged on my first build
and is **not** mine: its `word/document.xml` is identical on both builds, so the arm never touched it;
on origin's tree that row did not move at all.

**What remains.** Stage B is 23 frozen rows open, 11 of them still undecided: `defect-group-big:`
annotation, chars-missing, column, encoding, font, ledger, measurement; `defect-group:` audit, colour,
header-footer, image. Stage C opens when every one is decided. Next row: **`defect-group-big:column`**
- it owns `60_text_column_right_edge` on 55 documents, and two unrefuted PdfToWord patches apply to
HEAD. And the biggest lever in the corpus is measured and parked: **44 documents fail exactly one
check and it is `18_displacement`** - see the finding below for the scope that survives the record.

**Two sub-agents, and what each changed.** (1) *18_displacement scope* - read all 43 recorded attempts;
found the two populations **disjoint** (no document Google improved lost a check in LibreOffice), named
the surviving trigger (displacement-only AND one page) and the exact code site. (2) *frozen-row triage*
- tested all 122 patch files with `git apply --check`; only 12 apply, and it found the `stamp` patch
this run landed, plus `column` as the next row. Findings:
`FINDINGS/23DEC-STAMP-ANGLE-LANDED-AND-FROZEN-ROW-TRIAGE-23DEC-fixer.md` and
`FINDINGS/23DEC-18-DISPLACEMENT-SCOPE-AND-ROW-PITCH-CONSTRUCTS-23DEC-fixer.md`.

**The one thing that nearly cost the run.** `origin/main` was reset to a fresh 11-commit history while
this run was measuring. The work was rebased onto it, rebuilt, re-converted and re-measured on the
merged tree rather than pushed onto a stale lineage - which is why the engine here is
`ded5e02b6021dfbd` and not the one the first measurement used. `selfcheck.py --save` after the
commits: **219 tools, 0 broken** - no revert needed.

## One correction to the table above, because a report that contradicts itself is a defect

The row at **18:57 reads "reverted"** and that word is wrong. `skip.py --attempt` hardcodes
`'outcome': 'reverted'` in the history line it writes for *every* recorded attempt, whatever happened,
so the ledger cannot say "this one landed". The true record is the row at **19:08: kept, 10/244**,
written by `attempt.py` with the numbers. The stamp fix **landed** - `2449c5171` and `6cfe2fd88` are
on `main` and `regress.py --check` passes on them. The hardcoded outcome is a defect in the recorder,
not in the work, and the next run should give `skip.py` an `--outcome` flag rather than let a landed
fix read as a refutation.
