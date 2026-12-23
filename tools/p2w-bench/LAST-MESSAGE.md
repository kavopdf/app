# Fixer report - 2026-12-23 22:58

```
# P2W Fixer - Run Report

**23 Dec 2026 · slot 22:58 → running IST · 56 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **0** of 244 |
| Engine the count describes | ded5e02b6021dfbd |
| Age of that measurement | 1 min |
| STALE | 28 row(s) carry a different engine |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **74** on the engine in the tree, **74** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9815** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **824** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries defeA-01, defeB-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       0 clean of 14 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       0 clean of 32 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | gate watermark: 20 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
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
| 23:47 | **reverted** | None/None | ATTEMPT 1 (23 Dec, this run) - THE ROW-MATE ATTACHMENT LEVER IS INERT ON ALL 244 DOCUMENTS, MEASURED, AND THE MECHANISM THE LAST FINDING NAMED DOES NOT OCCUR. Change A (the exact one-liner the 23 Dec finding proposed): addRowMates guard 'group.size() != 1' -> 'line.rowMates == null // !isRow(group)' |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> Nothing moved a document to clean because the two arms this run could land were both measured and
> both were refused by their own numbers.
>
> The first, on `defect-group-big:annotation`, hoisted a sticky note's `/Contents` into the .docx body
> so that check `50_annotation_text` would pass. It did pass - and the document went 38/44 to 37/44 in
> Google and 38/44 to 37/44 in LibreOffice, because `05_chars_extra` and `45_char_accuracy` then
> failed. Two checks of the same 42-check set demand opposite things about the same 39 characters, and
> no engine change can satisfy both. The resolution is not an engine change: it is scoping check 50 to
> the annotation types a page paints, which is what `verify_txt.py`'s source truth already does with
> `if _ty not in (2, 13)`. That is committed (`3bac01c60`) and takes 600 to 39/44 on both renderers
> without losing a check - but it does not make 600 clean, because 600 still fails five other checks.
>
> The second, on `defect-group-big:font`, was today's own finding's "cheapest landable arm": the 22DEC
> drawn-size patch, 40 added lines in one file, applying cleanly. Built and measured, it renders
> `041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled` at 12 pages where the source
> has 9. HEAD refuses neither. So the arm does not move two documents from failing to passing; it moves
> them into the refused state, which is worse than any score, and it was reverted.
>
> The reason neither could become a clean document is not effort. `report.py` says 44 documents are one
> check from clean, and none of them is one of the two rows this run worked. The rows the snapshot
> still owes are not the rows that are one check from clean, and that gap is the finding.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-23 23:09** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-01` | which group of chars-missing/column/encoding/ledger  | 23:54 | 23:54 | not recorded |
| `defeB-01` | does the Google render leg run from this pod, and wh | 23:54 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 22:58 → running · 56 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 135 |
| Longest silence | **24.3 min** — from 23:10:17, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Time with no tool call | **34 min of 56 = 61%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **14 min** | `######` |
| build - compiling the engine | **15 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **24 min** | `##########` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 159. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 159 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.


---

## What this run did, in its own words

**Stage B.** Stage A is clear and measured on the full corpus, both renderers: Google refused **0 of
244**, LibreOffice refused **0 of 244**. Stage B's gate is the frozen snapshot: **68 frozen, 23 still
open, 8 of them carrying no attempt record**.

| measurement | clean | of |
|---|---:|---:|
| **Google (primary)** | **28** | 244 |
| **LibreOffice (secondary)** | **74** | 244 |
| **.txt (its own checks)** | **240** | 244 |

### Rows closed: 8, all by measurement

The eight `page-count:*` rows frozen on 07 Dec are **not refused any more on either renderer**. Each was
read from its own store, not from an aggregate: Google `status=ok` with pages equal to the source
(9/9, 9/9, 1/1, 1/1, 1/1, 10/10, 1/1, 1/1) and LibreOffice `01_page_count ok=true` on this engine.
Recorded with `skip.py --skip` and the measured reason.

### Attempts: 1 on `defect-group-big:chars-missing` (now 1 of 10) - and it is a refutation

The previous run left one lever: rewrite the `addRowMates` guard. Measured, it moves nothing.

| change | built | corpus converted | `word/document.xml` changed |
|---|---|---|---|
| A: guard `group.size()!=1` -> `!isRow(group)` | engine `20097051ab5cba90` | 244/244 | **0 of 244** |
| B: A + `addRowMates(group,line)` in the `sameRow` branch | same build | 244/244 | **0 of 244** |

A is a no-op by construction: `addRowMates()` has two call sites and both sit where a new group starts,
so the group is always `size()==1` when the guard runs. B is inert by measurement, and
`-Dp2w.debugMate` on `eq-inline-01` says why: all four claims fire, all four mates are skipped, and no
claimer ever reaches an attachment site - they join a **prose** paragraph through `sameParagraph()`,
where attaching a field is refused by design. The text is lost at the claim/prose boundary, not the row
boundary. Written up in
`FINDINGS/23DEC-THE-ROW-MATE-ARM-IS-INERT-THE-TEXT-IS-LOST-AT-THE-PROSE-BOUNDARY-23DEC-fixer.md` so no
third run spends a slot on it. Tree reverted to HEAD; `regress.py --check` **PASS**. No patch landed:
the one in hand was measured inert, and landing it would have been noise.

### The measurement itself was repaired

`gverify.py --report` read **241 of 244** at the start of this run: three documents
(`305_vaccination_certificate`, `script-gujarati-04`, `gst-invoice-horizontal-rules-only`) carry a
`word/document.xml` this build does not reproduce byte-identically, so their verdicts had dropped out of
the denominator. Published from this build and re-measured through the real Google path (`gcheck.py`,
release `fixer-23dec-pod3`): **3 of 3 scored**, denominator back to **244 of 244**, refusals still 0/0.

### What remains

- **Stage B:** 23 frozen rows open, 8 with no attempt record (`defect-group-big:chars-missing`, `column`,
  `encoding`, `ledger`, four `defect-group:*`), 15 open inside their limit. `classpick.py` still refuses
  Stage C with PENDING FIRST - the gate working, not a fault.
- The live question this run leaves behind, and the highest-value one in the repo: when a claimed line is
  released because its claimer became prose, `DocxWriter` lays it through `anchorBox(...)` - a
  `wps:txbx` Google drops. That blocks the only text-restoring arm on this group, and `eq-inline-01` is
  one of the four documents the .txt half still fails.

### Sub-agents: 2, both with a named question

1. **Group-lever audit** over `chars-missing` / `column` / `encoding` / `ledger`: every `column`
   construct is already refuted and `ledger` owns no Google check, so it ranked `chars-missing` first
   and named the `addRowMates` guard - the arm this run then measured inert.
2. **Google-leg feasibility:** proved the primary leg runs from this pod, `gcheck.py` at 5 Drive calls
   and ~15 s per document (~6.5 s/doc at `--jobs 4` for one-page documents), no blocker. That is what
   made the three-document denominator repair possible in this slot and it removes the "244 renders is
   more than one slot" assumption the last three runs reasoned from.
