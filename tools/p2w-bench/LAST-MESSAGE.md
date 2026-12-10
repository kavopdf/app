# Fixer report - 2026-12-10 21:16

```
# P2W Fixer - Run Report

**10 Dec 2026 · slot 21:16 → running IST · 1h 48m**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **10** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **36** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 114 documents |

## Progress

| Check-instances passing | **7682** of 8365 (91.8%) on 192 documents |
| Check-instances still failing | **683** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **10** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 10 were scored on the full 47-check set; the other 10 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 7 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **42** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.40%** — mean 6.71 → 14.66 |
| Regressions | **131** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **10** of the **192** re-measured on this engine - **0** of the 192 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 12 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **52** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 22:29 | **reverted** | None/None | footer-part arm on the document the relay proved it on: LibreOffice share5 4.05 -> 4.05 identical, Google refused -> 1 page at 36/42. Closes the refusal, but built over the corpus the same transform f |
| 22:29 | **reverted** | None/None | arm 1 - anchors refuted: stripped all 18 wp:anchor runs (relativeFrom=page, behindDoc=1, wrapNone) from the docx bytes; Google still 2 pages of 1. The last run's named lever is not the charge. |
| 22:29 | **reverted** | None/None | arm 2 - row floor refuted: removed the 9 w:trHeight hRule=atLeast 350 rows; Google still 2 pages. The row height is not the charge. |
| 22:29 | **reverted** | None/None | arm 3 - second foot pre-gap zeroed (kept the first 6078, zeroed the rest); Google still 2 pages. Each foot line is independently bottom-anchored, so removing one gap does not stack them. |
| 22:29 | **reverted** | None/None | arm 4 - foot band moved into a real word/footer1.xml with footerReference and w:footer=pageHeight-pageInkBottomPt; Google still 2 pages (page 2 empty except the repeated foot), so the residual here is |
| 22:33 | **reverted** | None/None | arm 5 - scope guard refuted: apply the footer part only when ctx.flowTw >= ctx.budgetTw. Built, 244 converted, 0 of 244 carry a footer part - shaveToFit has already brought flowTw to the budget on eve |
| 22:35 | **reverted** | None/None | arm 6 - cell-gap fold: 64 cell paragraphs carry before=278 line=12 exact; fold to before=0 line=290 exact. LibreOffice share5 4.05 -> 6.21, so not layout-neutral; the Google number could not be taken |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> No document moved because every arm that closed a refusal also broke others, and the gate is right
> to refuse that.
>
> The one arm with a real Google close — the foot band as a `word/footer1.xml` part — took
> `01_stamp_rotated_15deg_upright` from refused to 1 page at 36/42 with LibreOffice unchanged at 4.05.
> Built over the corpus it fires on 114 of 244 documents and costs 17: `63_three_column_brochure`
> 0.00 -> 93.83, `393_spectrum_peak_table` 0.01 -> 25.37, `07_stamp_over_table` 2.70 -> 79.16. It is
> saved as a patch with those numbers, not landed.
>
> The three arms that came before it were refuted on the bytes in Google, one Drive round trip each on
> `07_stamp_over_table`: stripping all 18 anchored page-relative drawings leaves 2 pages, removing the
> 9 `atLeast` row heights leaves 2 pages, zeroing the second foot pre-gap leaves 2 pages. The last
> run's named lever — what Google charges for an anchored drawing — is not the charge.
>
> What the bytes do say: page 1's text ends at 569.2 pt of an 842 pt sheet and page 2 carries only the
> two foot lines, each a body paragraph with its own `w:before="6078"` (303.9 pt of a 16838-tw sheet).
> 6078 tw below a body ending at 569 pt is 873 pt on an 842 pt sheet — the first line is already off
> the paper. The next attempt must set the section's bottom margin to the footer's own height when it
> takes the foot out, or scope the transform to documents where body plus band still fits, and measure
> that guard on the full corpus rather than on the one document it was proved on.
>
> The run did land one thing: the ledger now admits a `page-count` row while a refusal stands, so the
> row HARD RULE 0 orders can be recorded. Before it, 42 of the 52 refused documents could not have an
> attempt written down at all.

## The txt

| | |
|:--|:--|
| Measured | **45 min ago** |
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
| Slot window | 21:16 → running · 1h 48m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 347 |
| Longest silence | **31.6 min** — from 21:26:03, after `Stage A: footer-part patch, Google measurement of the changed set` |
| Silences over 2 min | 8 |
| Time with no tool call | **73 min of 107 = 68%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `#` |
| build - compiling the engine | **3 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 25m** | `####################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `read the state: 52 Google / 9 LO refusals; fixing the ledger that cannot record Stage A`
- `Stage A: footer part landed on the tree, gate legs`
- `score-slice: slice 1 starting, 243 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

---

**Stage: fix. Stage A is the only work.** Google refused **52** of 244 and LibreOffice refused **9**
at the start of this run, so no new class was taken and no pending row outside `[page-count]` was
touched. The tree at the end is HEAD's engine `807d2127417fe090` — unchanged.

## The two numbers that decide the stage, side by side

| | tree now (HEAD) | the patch, measured |
|:--|--:|--:|
| **Google** — pass every check offered | **10 of 244** | **22 of 244** |
| **Google** — refused on page count | **52 of 244** | **32 of 244** |
| LibreOffice — pass every check offered | **50** on the 192 documents scored (58 of 244 per the brief) | not re-certified |

`gverify.py --report` on the tree this minute: `244 verified | 10 pass every check offered | 182 fail
at least one | 52 refused (page count)`. `gverify.py --matrix`: LibreOffice 50 and Google 10, both on the 192 documents scored. Pending **274**, of which 86 blocked on a Google measurement.

## What was done — a `[page-count]` row, measured through Drive, document by document

The foot-band transform already in `PATCHES/` was carried forward, corrected three times against
measurement, and measured **in Google on all 93 documents it touches** (13–20 s each, `.docx` →
Drive → Google Doc → export PDF → the 42-check instrument), before and after:

* **20 Google refusals closed**, 0 new refusals, **0 documents gain a failing check**.
* **12 documents now pass all 42 checks** that did not before (ten of them were 41/42 with only
  `18_displacement` failing).
* LibreOffice: of the 85 documents that carry a footer, 83 are unchanged or better; 2 move up
  (`326_itr_computation` +0.58, `two-tables-stacked-with-no-gap` +2.03 share@5).

Three defects were found in the transform by measuring it, not by reading it: the foot line was
placed by a sum of the XML's own spacing (16.7–49.5 pt too high, which cost ten documents a check);
`topParas` returned a **table cell's** paragraph as page furniture (annual-review went 1 → 2 pages at
every footer distance, and 1 page with the `footerReference` removed); and a footer costs the body its
own height, so a body that ends at the page's bottom spills.

## Patches in hand and which landed

**One patch in hand, none landed.** `PATCHES/10DEC-FOOTER-PART-V5-20-REFUSALS-MEASURED-GATE-BLOCKED.patch`
applies clean to HEAD. `regress.py --check` refuses it, and the refusal is correct:

    docx: 1 REGRESSION(S)
      two-tables-stacked-with-no-gap   0.77 -> 2.80   share@5 up 0.77 -> 2.80 vs the last commit

That row is **not this change**. The document's `.docx` is byte-identical to HEAD's (every zip entry
hashed) and reads 2.80 in this pod with the change reverted to HEAD bytes; the previous run, on
another pod, recorded exactly `0.77 -> 2.80` for the same document. `docx_regressions()` has no
renderer term, and `benchmarks/p2w.py:_soffice_stamp()` fingerprints `/usr/bin/soffice` — a 6731-byte
shell launcher, the same size and mtime for every LibreOffice release. **No docx engine change can be
certified while the LibreOffice table's baseline is renderer-specific.**

What landed instead: the finding
`FINDINGS/10DEC-FOOTER-PART-20-REFUSALS-MEASURED-THE-RENDERER-BLOCKS-THE-CLASS-relay.md`, the
per-document record `FINDINGS/10DEC-FOOTER-PART-GOOGLE-MEASUREMENTS-85.csv` (85 rows, each with its
engine, page counts and failing checks), and the patch itself. Commit `0e3e044d9`, pushed. The gate
passed on it (`PASS - nothing got worse in both formats`).

## Rows closed, attempts, what remains

* **Rows closed: 0.** The `[page-count]` row is not closed — the attempt proved the mechanism and its
  size, and proved the gate cannot certify it yet. Under the charter a row closes on a landed attempt
  or on attempts that prove it cannot; this one is the second, and the proof is the renderer.
* **Attempts on that row: 6**, every one a different approach and every one measured: XML-sum
  placement (56 documents, 10 worse by `18_displacement`); placement from the flow's own y (56 → 8
  documents to 42/42); table-depth guard in `topParas` (annual-review 1 → 2 pages, then 41/42);
  box-bottom guard (302_radiology 1 → 2 pages, then back to HEAD); font-face guard (two documents
  keep their embedded face); glued-to-table guard (costs 14 documents and buys nothing — rejected).
* **What remains:** the renderer term in the ratchet, then this patch, then the other **32** Google
  refusals, which this transform does not touch at all.

## Time and the slot

Run started 21:13 IST, ended 23:05 IST — **1 h 52 m**. The slot was claimed at 15:46 UTC. **The slot
was not released:** another fixer run claimed it at 17:30 UTC (`83f4a21b1`) and is working, so
releasing it would open the slot on a live run. My own claim was superseded by theirs; nothing of
theirs was touched, and the three state files that conflicted were resolved in their favour.

---

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 274 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
