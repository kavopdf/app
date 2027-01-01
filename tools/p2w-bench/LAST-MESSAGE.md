# P2W Fixer - Run Report

**01 Jan 2027 · slot 18:55 → running IST · 46 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **47** |
| **Clean - every check offered, derived by truthnow.py** | **47** of 244 |
| Engine the count describes | 84eaae32edcc7944 |
| Age of that measurement | 508 min |
| Clean across **all** engines | **47** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **81** on the engine in the tree, **81** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9924** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **715** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **47** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **47** of those 47 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 7.4 h ago vs nothing re-measures it on a schedule |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (123 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.41%** — mean 6.71 → 14.26 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **47** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:24 | **reverted** | None/None | attempt 120 (1 Jan): THE BODY-FLOW SCOPE ON THE EXACT-LINE-BOX PASS. tools/p2w-bench/linebox.py gains a third switch P2W_LINEBOX_NOTABLE=1 + _in_table_cell() (counts <w:tc> open/close before the paragraph's offset) so the pass skips any paragraph inside a w:tc. Construct: attempt 118 (P2W_LINEBOX_FA |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> This run made **one attempt** on 18_displacement (attempt 119) and reverted it, because it moved
> three documents the wrong way and none the right way.
>
> **Attempt 119 - the auto spacer line for a hairline-shape document.** Attempt 114 landed the spacer
> auto line (`before = spacerTw - 27`, `line = 27 auto`) on documents with no `w:drawing` at all
> (16 of 244). The fold arm already runs on 29 more documents whose shapes are all hairlines, and it
> pays Google's exact-line floor: `before = spacerTw - 1` plus an exact hairline charged
> `max(2.65 pt, 2.29 x declared)` = `spacerTw + 1.65 pt`, where the auto form lays `spacerTw - 1.05 pt`
> and is LO-neutral by construction. Change: `spacerAutoOk` drops the `!contains(w:drawing) &&
> !contains(w:pict)` clause. Built (engine `00ffaae32d26f2cc`), 244/244 reconverted, **28 of 244
> `word/document.xml` moved**, all 28 measured in Google (release
> `p2w-att119-spacerauto-hairline-01jan`, suffix `att119`, 28/28 scored, 0 refused): **0 checks gained,
> 3 documents lost a check** - `boq-tender-bill-of-quantities` 59_shape_anchor,
> `bus-timetable-station-left-times-right` 46_text_crossing_rule, `two-tables-stacked-with-no-gap`
> 59_shape_anchor. Google clean 47 -> 47. Reverted; engine, corpus and both stores back on HEAD
> (84eaae32edcc7944), `regress.py --check` PASS.
>
> What it refuted: the 2.65 pt exact-line floor is **not** what those 28 documents were failing. The
> pre-table spacer construct is real (it predicts the block shift) but removing its floor clears
> nothing and costs 59_shape_anchor on two documents.
>
> Two sub-agent readings were taken before the attempt and closed two leads with numbers:
>
> 1. **The handoff's lead - "make Google honour the page-top w:before" - cannot clear any of the 45
> solo-18 documents.** The page's first paragraph carries **w:before = 0 in 42 of 45**; the three
> non-zero ones (417 61.35 pt, balance-sheet-and-profit-loss 38.85 pt, landscape page 2 44.0 pt)
> have med_dy of +2.3 / -11.9 / +6.3, nowhere near their gap. The first block is always a w:p
> direct child of w:body, never a table. 11 of the 45 are block-shifted, 15 drift, 19 other.
> 2. **The block shift is the pre-table spacer paragraph written `w:lineRule="exact"`** (Google lays
> it at max(2.65 pt, 2.29 x declared)): predicted +11.1 pt against med_dy +13.0 on
> balance-sheet-two-columns-of-figures; 342_packing_list first row +11.28 predicted +10.1. On
> annual-review-2col-uneven-columns (no spacer above the table, med_dy -4.2) the term is the
> writer's baseline-in-line-box assumption: predicted -4.16 against -4.2 measured.
>
> No document became clean this run. Google clean 47 of 244, LibreOffice clean 81 of 244, refused
> 0 and 0 on both renderers, Stage B snapshot CLEAR.

## The txt

| | |
|:--|:--|
| Measured | **2027-01-01 12:21** - 7.4 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-shapeanchor-01` | why does 59_shape_anchor flip when only text moves | 19:38 | 19:38 | not recorded |
| `18_dB-lineboxscope-01` | can a paragraph-level docx predicate separate the pa | 19:40 | 19:40 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 18:55 → running · 46 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 44 |
| Longest silence | **22.1 min** — from 19:02:23, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **38 min of 44 = 86%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **31 min** | `#################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 108 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. Stage C, 18_displacement. 115 and 116 refuted the break/heading side. The lead now: Google drops the w:before of a paragraph that starts a page AND is a direct child of w:body. Corpus-wide (244 docs): 20 documents have a body-level page-start paragraph with w:before>0 and ALL 20 fail 18_displacement in Google; 7 of the 20 pass in LO (so Google-only); 2 of the 20 fail ONLY 18_displacement (417_rotate180_and_mirrored, balance-sheet-and-profit-loss). 168 other docs fail 18 for other reasons. Next attempt: make Google honour the top-of-page offset - carry it in a zero-text spacer paragraph (w:line=before, exact) with the page-start paragraph's w:before=0, or a borderless 1-cell table - then measure the 20 in Google.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

---

# What this run did

**Stage C. Google clean 47 of 244, LibreOffice clean 81 of 244, refused 0 and 0, Stage B snapshot
CLEAR.** One attempt on `18_displacement`, reverted. Two sub-agents, both landed a finding. One
pipeline fix landed.

## The attempt - 120, `18_displacement`, reverted

A **body-flow scope** on the exact-line-box pass (`tools/p2w-bench/linebox.py`): a third switch
`P2W_LINEBOX_NOTABLE=1` with `_in_table_cell()` skips any paragraph inside a `w:tc`. The reason:
attempt 118 (per-face floor) moved 108 documents, gained 13 checks and lost 8, and six of the losses
are table-cell documents - a `w:tc` paragraph's box decides the **row** height, and the row is what
`59_shape_anchor` compares.

Measured before and after on the HEAD corpus build (244/244, engine 84eaae32edcc7944):

| arm | `word/document.xml` moved |
|---|---:|
| per-face floor, every paragraph (attempt 118) | **108 of 244** |
| per-face floor + body-flow scope (this attempt) | **20 of 244** |

**Refuted locally, no Google render taken.** The scope deletes 88 of the 108 moved documents; 10 of
attempt 117's 18 gainers stop moving; and 5 of the 9 named losers still move. The engine emits most
of the corpus's body text inside `w:tc`, so "not in a table cell" is not a body-flow scope, it is a
corpus-wide off switch. `linebox.py` reverted to HEAD, 0 of 244 docxml differ, `regress.py --check`
PASS.

## Two sub-agents

1. **`59_shape_anchor` passes by silence on a page it never judged.** At HEAD the render's enclosing
   rectangle is not the source's, so every anchored run takes the `unjudged` branch and
   `verify_google.py:2765` reads pass on **0 judged runs**. The linebox pass makes the boxes
   coincide, the same 30 runs become judgeable, and they are convicted of a residual `dy` that is
   *smaller* than the error the check skipped at HEAD (404: +39.58 -> +19.53 pt). The four
   `59_shape_anchor` losses of attempt 117 are a **check artefact, not a fidelity regression**. Not
   fixed this run: 37 of the 47 clean documents carry `wp:anchor`, so flipping the verdict
   re-baselines the check and needs a full-corpus Google measurement first.
2. **No docx-visible scope separates the pass's gainers from its losers.** 20 single predicates, 15
   conjunctions and three threshold sweeps over the 108 moved documents. The only zero-loss scopes
   are surplus ceilings that keep 3 of the 14 gainers, and three documents are in both sets. The
   closest property (surplus `F - w:line` against a ceiling) is broken by
   `balance-sheet-and-profit-loss` (LOSE) and `form16-part-b` (GAIN), both at a maximum surplus of
   exactly 151 twips.

## Stage D

- `selfcheck.py` early: **223 tools, 0 broken**. `selfcheck.py --save` after the commits: exit **0**.
- **Landed: `skip.py --attempt` records the arm's per-document result.** `--gained a,b,c` and
  `--lost x,y` write `gained` / `lost` lists onto the attempt's history line. Attempt 118's record
  says "13 gain, 8 lose" and names five of the eight; the other three and all thirteen gainers exist
  nowhere in the repo, so sub-agent 2 had to score against attempt 117's 18-name list and report an
  upper bound. Optional flags - every existing caller is byte-identical.

## What remains

45 documents fail `18_displacement` and nothing else. The exact-line-box pass is the only lever
measured to move that class at corpus scale (18 gain / 10 lose, 13 gain / 8 lose) and it is refused
on losses now shown to be check artefacts on four of them. The open work is the `59_shape_anchor`
unjudged-page verdict. 197 documents still fail at least one check in Google; the .txt half is at
its goal (243 of 244 clean).
