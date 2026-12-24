# P2W Fixer — Run Report

**25 Dec 2026 · slot 03:54 → running IST · 13 min** (report.py's header, from ROUND.json - a second claim rewrote ROUND.json at 03:55 IST; this run claimed at 03:19 IST and worked 64 min)

## Stage, and the two refusal counts that decide it

**STAGE B.** `gverify.py --report`: `refused (page count), both gates: google 0 of 244, libreoffice
0 of 244`. `snapshot.py`: `68 frozen, 18 still open, 138 deferred (added since)`; `classpick.py`
refuses with `PENDING FIRST: 18 frozen row(s) still open`. So no [page-count] row is work, and the
work is the frozen snapshot.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (primary)** | **28** of 244 |
| Documents clean in LibreOffice (secondary) | **74** of 244 |
| Google refused (page count) | **0** of 244 |
| LibreOffice refused (page count) | **0** of 244 |
| `truthnow.py` | clean 28 of 244, engine f909929be1cbc03c |
| frozen rows still owed | **18** of 68 |

## Attempts — 2, both on `defect-group-big:gate` (5 → 7 of 10)

**Attempt 6 — the first-line ink ascent. REFUTED, reverted.**
`firstLineTopGap(baselineY, size, linePt) = baselineY - ASCENT*size` at the five first-line sites
(DocxWriter 6195/6246/6803/7215/7292). Built 7 s; 234 of 244 `word/document.xml` moved (415
`w:top` 5230 → 5038 tw). Google (`gone.py`, release `p2w-topgap-ascent-25dec`): 415 **41/42 →
41/42**, med_dy 15.8 → 6.2, worst 21.82 → 12.22 — the first line goes into tolerance, the second
stays out (the hairline exact box is still charged 1.149 em). LibreOffice 415 **42/42 → 41/42**.
Reverted; corpus reconverted at HEAD (0 of 244 differ), `regress.py --check` PASS.

**Attempt 7 — the flow-only auto box on the 44 hairline-exact documents. MEASURED IN GOOGLE,
NOT LANDED.**
`-Dp2w.lineRule=autoflow` (property only, no source edit), 181 of 244 docxml moved; measured all
44 documents whose first paragraph is a hairline-exact flow line (`gcheck.py --tag
p2w-autoflow44-25dec --stems-from exact44.txt --jobs 4 --build-from ...`, 44 of 44 measured):

| over the 44 | before | after |
|---|---:|---:|
| Google clean | 0 | **8** |
| documents that gained a check | — | 24 |
| documents that lost a check | — | **12** |
| failing check-instances | 248 | 206 |
| LibreOffice clean | 18 | 17 |

`18_displacement` cleared on 413, 414, 415, 410, 411, 65, 66, 601, 20_numbered. **Not landed**:
12 documents lost a Google check (26_text_overlap ×3, 59_shape_anchor ×2, 47_margins ×2,
23_line_pitch, 25_invisible_text, 44_header_footer, 34a_span_size_match), and OWNERSHIP 4d
forbids any regression of any type. Store restored to HEAD; the next arm is the same construct
scoped to the 44 (the flag moved 181).

## Patches in hand / landed

No source patch was in hand. Two changes were built and measured; neither landed (both refuted by
measurement). Committed: the finding `FINDINGS/25DEC-AUTOFLOW-ON-THE-44-CLEARS-8-IN-GOOGLE-AND-
LOSES-12-25DEC-fixer.md`, both attempt records, and the 3 repaired Google records.

## A measurement leak found and repaired

The arm conversion rewrote 4 `benchmarks/gverify/*.json` records at 22:01 UTC with the ARM build's
`docxml` stamped `engine f909929be1cbc03c`; `truthnow.py` then read **29 clean** where the truth was
28, and the truth-watch cron committed that state. The 3 that differed from the HEAD build
(`305_vaccination_certificate`, `script-gujarati-04`, `gst-invoice-horizontal-rules-only`) were
re-measured on HEAD bytes (`gone.py --tag p2w-head-restore-25dec --suffix headrestore25dec`) and
the store is back to 28 clean on engine f909929be1cbc03c. Who wrote them was not found.

## Rows closed: 0. What remains

- `snapshot.py`: **18 frozen rows still open**, unchanged. `defect-group-big:gate` is now 7 of 10.
- Attempt budgets stand at 1–8 of 10 (big groups) and 1–3 of 6 (`defect-group`).
- A git rebase started by another process mid-run (`interactive rebase in progress ... 11
  commands remaining`) left the tree conflicted; it was aborted and the work re-committed on
  origin/main (`baa5956a4`).

## Sub-agents: 2, and what each found

1. **Gate row: next pitch mechanism** — read `spacing()`/`LINE_MODE` and the 24 Dec findings.
   Found that `-Dp2w.lineRule=autoflow` alone reproduces probe B on 415 (`before2` 147 tw exactly,
   `w:top` 4990 vs 5004, 0.7 pt residue), that the class docstring inverts the LINE_MODE mapping,
   and that the flow-only auto construct was already refuted on the LO leg
   (`THE-FLOW-ONLY-AUTO-BOX-COSTS-41-DOCUMENTS-ON-THE-LO-LEG-14DEC-fixer.md`). Proposed the
   44-document Google measurement — which this run then ran.
2. **Audit: split-ledger attempt counts** — confirmed nothing sums the two keys of a group;
   `snapshot.py` only does a presence test. Two frozen rows are under-counted by 1 each:
   `defect-group-big:header-footer` (1/10, real 2) and `defect-group-big:margin` (0/10, real 1,
   and its only record sits under the limit-6 key). `defect-group-big:stamp` is NOT split (the
   24 Dec finding's 1+1 is not in the committed ledger). Proposed the fix in `skip.py`
   (`canonical_key` + `attempts_for` summed over the defect-group family) with matching edits in
   `attempt.py` and `pending.py`. Not applied this run.

## Measurement currency

`gverify.py --report`: google 244 of 244 current against engine f909929be1cbc03c, libreoffice 244
of 244, 0 refused on both. `selfcheck.py`: 219 tools, 196 start, **0 raise**. `regress.py --check`
PASS.

---

# The tool-generated tables (report.py, run in this slot)


**25 Dec 2026 · slot 03:54 → running IST · 12 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 35 min |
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
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       28 clean of 212 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       28 clean of 212 scored in Google;  238 clean of 242 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | oldest Google verdict 2026-12-23T01:03:17 (46 h ago); gate watermark: 18 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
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
| 04:04 | **reverted** | 24/None | ATTEMPT 7/10 (25 Dec) - THE FLOW-ONLY AUTO BOX (-Dp2w.lineRule=autoflow, no source edit) ON THE 44 HAIRLINE-EXACT DOCUMENTS, MEASURED IN GOOGLE: CLEAN 0 -> 8, BUT 12 DOCUMENTS LOST A CHECK. Arm: variant-convert P2W_PROPS=-Dp2w.lineRule=autoflow (LINE_MODE 1, flow lines only, autoEm default 1.15) ->  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>

## The txt

| | |
|:--|:--|
| Measured | **2026-12-25 02:29** |
| Scored | **242** of 244 |
| Clean - every applicable check passes | **238** (98.3%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 03:54 → running · 12 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 3 |
| Longest silence | **11.6 min** — from 03:54:42, after `corpus-slice: 16 of 16 converted` |
| Silences over 2 min | 1 |
| Time with no tool call | **11 min of 11 = 97%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| measure or build - a conversion, screen or compile writes no beacon | **11 min** | `######################` |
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
