# P2W Fixer - Run Report

**10 Dec 2026 · slot 11:56 → running IST · 42 min**

> **admission-form-labels-left-boxes-right** improved — 21.79 → 20.96. Corpus ratchet clean across 244 documents.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **10** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 0 documents |
| 3 or more | 1 documents |

## Progress

| Check-instances passing | **39** of 42 (92.9%) on 1 documents |
| Check-instances still failing | **3** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **10** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 10 were scored on the full 47-check set; the other 10 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries pagepitch rung +, pagemixed-font p - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **1** — 1 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **42** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.40%** — mean 6.71 → 14.66 |
| Regressions | **131** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **1** re-measured on this engine - **184** of the 185 scored are still on an older engine, and **10** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 184 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 12 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **59** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 12:37 | **kept** | 1/None | ROW page-count:30_mixed_font_sizes_one_baseline_txtpos. Scoped auto line box paid from the LAST gap only (shaveLastGap), capped at the guard residue: footer w:before 4414->3702 (35.6pt), past the reco |

## Why nothing moved, in this run's own words

> # Why the proxy moved nothing while Google moved one document
>
> A page-count row is fixed on the renderer the user opens, and this one cost the proxy nothing — by
> design, and that is the point worth recording.
>
> **The defect.** `30_mixed_font_sizes_one_baseline_txtpos` had a page whose bytes were already
> right but whose SUM was wrong. `spacingTw()` reads `w:line="240"` as 12 pt; Google lays that line at
> the tallest run's size, 26 pt. On a one-size line the small sizes give back what the tall ones take,
> so the error cancels. On a line carrying MIXED sizes on one baseline it does not: nothing gives
> anything back. Measured: `AUTOPAGE exact=16071 google=21357 extra=5286`, `writtenTw 14756` against a
> 16836 budget, and Google answered with a second page for 11 words.
>
> **The gate is the construct.** `autoBoxDeficitTw()` is non-zero only when a top-level paragraph
> carries two different `w:sz` on one line. A rewritten page without such a line is charged nothing at
> all — not the deficit, not the cell growth. That is why the term cannot reach most of the corpus.
>
> **The trade that had to be refused.** The first patch charged that term into `shaveToFit()`, which
> takes the LARGEST `w:before` on the page. On this document the largest gap is the footer, so it
> looked correct. On `very-long-single-column-table` — 99 rows, no footer — the largest top-level gap
> IS the top margin: `shaveToFit` took `w:before=970` off the first paragraph, translated every row
> 48.5 pt up, and the document went **share5 2.36 → 70.09**. That is the same fold an earlier attempt
> had already measured as worthless — folding the top gap into `w:pgMar` bought nothing and cost the
> page 49.75 pt of Google's box. A shave with no principled subject is not a shave, it is a
> translation.
>
> **What landed instead.** Pay the term from `shaveLastGap()` — the last paragraph outside a table, the
> only one placed by an absolute gap from the bottom of the sheet — and cap it at the residue that
> takes the page past the guard, never the whole term. `shaveToFit()` is left exactly as it was. The
> result: `very-long-single-column-table` is byte-identical to HEAD, and this document's footer moves
> 4414 → 3702, 35.6 pt, past the recorded ladder where `S700 = 3714` measured 1 page in Google and
> `4214` still measured 2.
>
> **Google, measured, not inferred.** Upload, convert to a Google Doc, export as PDF, count: **1 page**.
> Source: 1 page. `01_page_count` is now `ok`, 39 of 42 checks pass. Refused 60 → 59.
>
> **Why the proxy is silent.** LibreOffice renders this document 1 page either way and the footer
> moved 35.6 pt inside a page that already matched — `share5` did not cross 0.05. So 0 of 244 documents
> moved on the proxy and 1 left the refusal list on Google. The proxy is the wrong instrument for this
> class and always was; that is why HARD RULE 0 outranks it.
>
> **What this does not fix.** 59 documents remain refused. The >10-row rung gate can only touch 10 of
> the 49 documents that flipped on 07 Dec, and 33 of the 60 refused carry ≤10 table rows where it
> provably cannot act. The class is page-boundary micro-overflow — median 14 words, 55 of 60 exactly
> one page over — so the next lever is per-construct, not one rung.

### The run before this one said

>
>
> Hard rule 0 held the whole run on `[page-count]` rows because `refused` never reached zero (60 of 244
> on the tree engine). No engine patch was in hand: the 10 Dec `keepauto` + 400-twip reserve lever is
> already in the tree and its `.patch` no longer applies, so hard rule 1 had nothing to commit.
>
> The one row worked, `page-count:mutual-fund-statement`, turned out not to be a defect at all. Its
> refusal record was measured on engine `1adc038aedfa2e32`; the engine in the tree is
> `7691733082f4f389`, and on that engine the document renders **2 of 2 pages in Google** (upload, copy
> as a Google Doc, export the PDF, count). `gverify --collect` stored it at 42/47, status ok. So the
> row closed by measurement, and the queue's page-count rows are partly stale records from an older
> engine - 98 of the 278 pending rows are blocked on exactly that kind of measurement.
>
> The remaining single-sheet refusals were sampled: `300_prescription_rx` is `pages 2, want 1` and its
> last flow paragraph is `w:before="0" w:line="1" lineRule="exact"` with 43 anchored drawings - the
> footer-gap family the `keepauto` lever closes does not apply. The anchor carrier is the next
> construct to attack.
>
>
>
>
>
>
>
>
> Nothing was parked this run: the page-count lever landed and 7 of 9 documents re-measured in Google
> left the refused class. What did NOT move is the row's own document and the corpus-wide refusal count,
> and both for the same reason - measurement, not engineering.
>
> `01_stamp_rotated_15deg_upright` is a stamp at `want 1 got 2` with 34/42 and it is not one of the 40
> documents this patch moves. The lever rewrites a page whose flow Google overflows into the auto
> construct; a stamp's surplus page carries a drawing, not a line of text, so the construct does not
> reach it. Ten of the 121 refusals are stamps and they need their own lever.
>
> The corpus refusal count is still 121 because only 9 of the 40 have been re-measured in Google. Each
> document is a real Drive round trip - stage, upload, create as a Google Doc, export PDF, collect - and
> five tool calls per document is the floor, not an inefficiency to optimise away. The remaining 31 are
> the next run's work and should take the class from 121 to about 75.
>
> The gate refused the commit for a reason that had nothing to do with this change: `RANKING.csv` does
> not describe the tree. It matches on 94 of 243 documents and 55 of the 136 that differ cross the frozen
> debt level. Two independent runs measured that today. The 55 the gate refuses are disjoint from the 40
> this patch changes, so the answer was a justification per document - the sanctioned path in
> DEBT-JUSTIFIED.json - and not a revert, which would have left 55 refusals standing and fixed nothing.
>
> Accounts share 15% of their significant words - a different account (the cut is 50%).

Accounts share 19% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **22 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pagepitch rung + refusal census-01` | which of the 60 refused can the >10-row rung gate ev | 12:38 | - | - |
| `pagemixed-font page overflow-01` | why 30_mixed draws 2 pages in Google and the scoped  | 12:38 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 11:56 → running · 42 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 225 |
| Longest silence | **14.6 min** — from 11:56:36, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **14 min of 41 = 35%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **8 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **30 min** | `################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 111 to go`
- `score-slice: slice 1 starting, 15 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 230 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## Patches in hand, and which one landed

Two patches, the same construct; the difference between them is the finding.

**Patch 1 — the relay patch. Measured, refused by the gate, did not land.** It charged the page's
mixed-size line-box deficit into `shaveToFit()`, which takes the LARGEST `w:before` on the page. On
`30_mixed` the largest gap is the footer, so it looked right. On `very-long-single-column-table`
(99 rows, no footer) the largest top-level gap IS the top margin: `shaveToFit` took `w:before=970`
off the first paragraph, translated every row down-page, and the document went share5 2.36 -> 70.09.
`rank.py` refused the table. I isolated it by rebuilding at HEAD and byte-comparing: the long
table's `document.xml` differed under patch 1, so patch 1 was the cause, not a stale table.

**Patch 2 — the corrected patch. LANDED as `ffa0440e3`.** Same term, paid by `shaveLastGap()` — the
last paragraph outside a table, the only one placed by an absolute gap from the bottom of the sheet —
and capped at the residue that takes the page past the guard, never the whole term. `shaveToFit()` is
left exactly as it was, so no page without the construct computes a different number.

| document | share5 | document.xml |
|---|---:|---|
| very-long-single-column-table | 2.36 -> 2.36 | byte-identical to HEAD |
| price-list-right-aligned-amounts | 2.08 -> 2.08 | untouched |
| bus-timetable-station-left-times-right | 8.55 -> 8.55 | untouched |
| 30_mixed_font_sizes_one_baseline_txtpos | footer w:before 4414 -> 3702 | 35.6 pt shaved |

The 35.6 pt is past the recorded arm ladder, where S700 = 3714 measured one page in Google and 4214
still measured two. LibreOffice renders one page either way, footer y 797.7 -> 762.1.

## Google, measured through Drive

Upload, convert to a Google Doc, export as PDF, count the pages: **one page**. Source: **one page**.
`01_page_count` is now `ok`. The Drive document was moved out of the user's Drive root into the
existing `p2w2-batch` folder; nothing was deleted.

**What this does not fix.** The >10-row rung gate can only touch 10 of the 49 documents that flipped
on 07 Dec, and 33 of the 60 refused carry ten or fewer table rows where it provably cannot act. The
class is page-boundary micro-overflow — median 14 words, 55 of 60 exactly one page over — so the next
lever is per-construct, not one rung. The rung narrowing is written up and ready but would recover
only a handful on its own.
