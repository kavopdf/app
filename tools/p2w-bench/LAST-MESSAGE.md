# P2W Fixer - Run Report

**24 Dec 2026 · slot 09:02 → running IST · 44 min**

## This run: the stage, the row, the measurement

**STAGE B.** Google refused **0** of 243 and LibreOffice refused **0** of 244 on the page count, so
Stage A is closed. `snapshot.py` reads **68 frozen, 21 still open, 3 undecided** before this run -
NOT CLEAR - so `classpick.py` refuses `PENDING FIRST` and Stage C is closed. Google clean **28**
of 244 and LibreOffice clean **74** of 244, both on the engine in the tree `f909929be1cbc03c`.

**Row worked: `defect-group:colour`, attempt 1 of 6.** The change is a property-gated flow-text
arm (`-Dp2w.flowBox`): `DocxWriter.anchorBox()` calls `flowFromBox()` instead of `anchor()`, because
Google's importer does not export the text of an anchored `wps:wsp` text box at all. Built (7 s),
corpus converted (244, engine `e033a520680c87ca`), `word/document.xml` sha256 against HEAD: **5 of
244 moved**, 239 byte-identical. Measured before and after in Google and LibreOffice on all five:

| | Google before | Google after | LibreOffice before | LibreOffice after |
|---|---:|---:|---:|---:|
| 20_numbered_list_separate_column_txtpos | 36/42 | **42/42 CLEAN** | 42/42 | 42/42 |
| admit-card | 42/47 | 43/47 | 46/47 | **45/47** |
| 041122-Account_Opening_Form | 26/47 | 26/47 | 29/47 | 29/47 |
| Account_Opening_Form_Fillable_filled | 24/47 | 24/47 | 28/47 | 28/47 |
| table-across-page-break-repeated-header | 44/47 | 44/47 | 45/47 | 45/47 |

**Refuted and reverted**: admit-card loses `59_shape_anchor` in LibreOffice - a document got worse,
so the arm is not landed. Source restored, engine rebuilt `f909929be1cbc03c`, corpus build restored,
both stores restored from HEAD. The same measurement refutes the arm as the colour row's mechanism:
only 1 of the 34 Google-only `13_text_colours` failures is written through `anchorBox`.

**Patches in hand: 1. Landed: 1 (a pipeline fix, below). Frozen rows closed: 0. Attempts recorded:
1** (`defect-group:colour`, 1 of 6). Undecided frozen rows: **3 → 2** (`defect-group:audit`,
`defect-group:header-footer` still carry no attempt record).

**Stage D - one pipeline tool fixed and landed.** `selfcheck.py` runs every `.py` in
`tools/p2w-bench/` with `--help`; `test_claim_needs_a_beat.py` ignores argv and calls
`round.claim()`, which ends in `_write_own_claim()` and rewrites `/tmp/p2w-own-claim-fixer.json` -
the one witness `owned_slot()` reads. Measured in this run: claimed 09:02, selfcheck ran 09:35-09:39,
the marker was restamped 09:08's clock, and every `--heartbeat` after that printed "no fixer claim
held by this sandbox - beacon written, slot untouched" - the beacon stopped landing and a live run
read as dead. Fixed by stubbing `_write_own_claim` and `_own_claim_first` in the test (commit
`e0eeb777d`). Verified: `P2W_OWN_CLAIM_DIR=tmp python3 test_claim_needs_a_beat.py` writes no marker
(before: 1 file); the test still passes 4 of 8 cases, as it did before - the other 4 are a
pre-existing stub defect (`mod.sh` returns `""`, not a `(rc, out)` tuple) and are reported, not hidden.
`selfcheck.py --save`: 0 tools raise.

**Two sub-agents deployed** (both read-only, both ran inside the turn): one on the
`13_text_colours` mechanism (33 of 34 carry `w:txbxContent`, 26 carry a colour that occurs only
inside the box; no landable one-edit change - every candidate named a file:line and a refutation),
one on `defect-group:audit` (a keyword bucket: 15 findings, six unrelated subjects, every candidate
either landed or refuted; its one unlanded item is six engine debug prints that lie).

**Remaining**: 21 frozen rows open, 2 undecided; 44 documents fail `18_displacement` and nothing
else; Google clean 28 of 244, LibreOffice clean 74 of 244.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 11 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **74** on the engine in the tree, **74** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9815** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **824** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 28 were scored on the full 47-check set; the other 28 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries defeB-05, deferead-02 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       0 clean of 14 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       28 clean of 212 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | oldest Google verdict 2026-12-23T01:03:17 (27 h ago); gate watermark: 21 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 09:38 | **reverted** | None/None | ATTEMPT 1 of 6 (24 Dec) - THE FLOW-TEXT ARM. Change: DocxWriter.anchorBox() gains a property gate -Dp2w.flowBox: every anchored box is written by flowFromBox() instead of anchor(), because Google's importer does not export the text of an anchored wps:wsp text box (FINDINGS/21DEC-GOOGLE-DOES-NOT-EXPO |

## Why nothing moved, in this run's own words

> Nothing moved because the one arm that DID move something was refused by the second gate.
> The flow-text arm (-Dp2w.flowBox, DocxWriter.anchorBox -> flowFromBox) made
> 20_numbered_list_separate_column_txtpos clean in Google AND LibreOffice (36/42 -> 42/42) and
> lifted admit-card 42/47 -> 43/47, with no Google regression on any of the 5 documents it touched.
> It also cost admit-card one LibreOffice check (46/47 -> 45/47, 59_shape_anchor newly failing), and
> a document that gets worse is not landed. The same measurement refuted the arm as the colour
> row's fix at all: only 1 of the 34 Google-only 13_text_colours failures is written through
> anchorBox; the coloured stamp text goes out through anchorAt()/frameOf().

### The run before this one said

>

Accounts share 6% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-24 09:35** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeB-05` | does a flow-text arm clear the 34 Google-only 13_tex | 09:45 | 09:45 | not recorded |
| `deferead-02` | is there any landable change left in the audit findi | 09:45 | 09:46 | 1 min |

## Timing

| | |
|:--|:--|
| Slot window | 09:02 → running · 43 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 13 |
| Longest silence | **32.2 min** — from 09:13:20, after `corpus-fetch: preparing the gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **32 min of 36 = 89%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **22 min** | `##################` |
| other - not attributed to a tool | **1 min** | `##` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `stage B: found selfcheck rewrites the own-claim marker`
- `corpus-fetch: preparing the gate`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 156. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 156 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
