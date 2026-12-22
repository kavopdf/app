# P2W Fixer — 22 Dec 2026 — slot 09:54 -> running IST

**Stage B. Both refusal counts are zero, so the pending list is the work — and the pending list is
where this run worked.**

| | |
|---|---|
| Google refused (page count) | **0** of 243 |
| LibreOffice refused (page count) | **0** of 244 |
| Google clean, every check | **21** of 243 |
| LibreOffice clean, every check | **70** of 244 |
| Pending rows | **185** |

## What this run found and landed

`18_displacement` fails 217 of 244 documents and is the only failing check on 47 of them, so it is
the largest lever in the corpus. Two commits landed:

**1. `linebox.py`'s tier 2 was dead code.** `debt` was assigned `0` *after* the loop that would
have accumulated it, so the `if debt > 0` block was unreachable and the top-margin payment the
module docstring and `corpus-convert._linebox` both describe did not exist. The pass therefore did
nothing to the first text paragraph of every document and to every paragraph with `before="0"` —
7345 paragraphs in 112 of 244 documents carry a box below Google's floor, and tier 1 alone reached
1 paragraph of `415_inline_images`'s 2.

**2. Measured in Google, same run, same instrument, with a base control that reproduces the stored
verdict exactly:** `415_inline_images` **41/42 FAIL (`18_displacement`) → 42/42 PASS.** Nine probe
files went through `upload → GOOGLEDRIVE_CREATE_FILE → GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` in the `KavoPDF-Verify` folder and all nine were deleted
afterwards. Six more solo-18 documents were measured and the arm **lowers the magnitude but clears
none**: `purchase-order` med_dy 32.0→24.4, `two-tables-stacked-with-no-gap` worst 50.5→14.0,
`gst-invoice-3line-items` n_out 101→92. No document lost a check and none gained one.

**3. Then this run tried to prove itself wrong, and did.** Implementing tier 2 needed a top-margin
ceiling — 8 single-page documents owed more than their `w:pgMar/@w:top` (`eq-matrix-05`:
10451 tw against 1649; three have `w:top="0"`). With the ceiling, 0 documents carry a debt above their
margin and **page count changed on 0** of those 118 single-page documents the pass fires on. But the whole corpus in
LibreOffice, 244 documents rendered twice and scored: **29 documents lose a check, 7 gain one, net
−29.** `table-with-rotated-header` 47→45, `23_timetable_grid_txtpos` 47→45,
`318_court_summons_form` 47→45, `legal-lineno-table-04` 44→42, `08_two_overlapping_stamps` 40→38.

That is the trade `regress.py` exists to refuse, so tier 2 is **landed behind its own switch,
`P2W_LINEBOX_TIER2`, off even when `P2W_LINEBOX` is on.** `P2W_LINEBOX=1` alone is now byte-for-byte
HEAD's behaviour, so a dormant tool is never more dangerous than the one it replaces.

**4. The class is 19 documents, not 47 — the last handoff was wrong and would have cost a corpus
pass.** Of the 47 solo-18 documents, 19 carry the construct. The other 28: **15 have essentially no
exact line box** (8 have zero; the rest 1–4), and **13 have boxes already at or above Google's
floor** (`341_shipping_manifest` 300 of its 301, `table-with-no-header-row` 208 of its 209, `bus-timetable`
165 of its 166). Diagnosed paragraph by paragraph on `table-with-no-header-row`: 0 paragraphs of its 209 are
the defect. Their displacement is the table-row family, not the line box.

## Rows and attempts

| | |
|---|---|
| Attempts recorded | **2** on `18_displacement` (attempts 41 kept, 42 reverted) |
| Patches in hand | 2, both landed and pushed |
| Rows closed | **0** — the one document the arm cleans is not in the corpus yet, because the pass is dormant |
| Sub-agents deployed | **0** — the question this run had (does the arm hold at corpus scale?) is a measurement, not a reading, and one run could take it |
| Run duration | **~45 min** at the time of writing |

## Progress

| Check-instances passing | **9741** of 10590 (92.0%) on 243 documents |
| Check-instances still failing | **849** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       0 clean of 28 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       0 clean of 29 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Restamp proof | 154 restamped row(s): 154 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-18T08:55:19 (92 h ago); gate watermark: 24 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **7** — 2 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |

## The txt

| | |
|:--|:--|
| Measured | **2026-12-22 10:28** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 09:54 → running · 40 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 43 |
| Longest silence | **13.8 min** — from 10:13:23, after `classrow.py: refreshing the class file` |
| Silences over 2 min | 4 |
| Time with no tool call | **32 min of 39 = 82%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `###` |
| build - compiling the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **25 min** | `###############` |
| record - attempt, handoff, class rows | **2 min** | `#` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `18_displacement -> kept`
- `heartbeat from a run that does not hold fixer: gverify: whole remaining corpus through Google`
- `18_displacement -> reverted`

## What remains

Stage B. `pending.py` still prints 185 rows and `classpick.py` still refuses a new class until they
are empty. The next run's shortest path on `18_displacement` is **not** the line box: 28 of the 47
solo-18 documents do not carry it, and the 19 that do cost 29 LibreOffice checks to repair. The
measured near-miss for the table-row family is in `ATTEMPTS.json` at 22 Dec 01:19 — the two-part
`insideH -> w:pBdr` + spacer arm took `table-with-no-header-row` from `n_out 196` to `n_out 4` against a budget of 11
and then hit a 211 pt run that is the page footer emitted as the last BODY paragraph.

## Files

* `tools/p2w-bench/linebox.py` — tier 2 implemented and reachable behind `P2W_LINEBOX_TIER2`, with
  the top-margin ceiling
* `FINDINGS/22DEC-LINEBOX-TIER2-WAS-DEAD-CODE-ONE-DOC-CLEAN-IN-GOOGLE-AND-THE-CLASS-IS-19-NOT-47-22DEC-fixer.md`
* `FINDINGS/22DEC-WHY-NOTHING-MOVED-THE-ARM-IS-ONE-DOCUMENT-WIDE-22DEC-fixer.md`
* `benchmarks/gverify/very-long-single-column-table.json` and its `gverify-lo` leg — re-measured on
  this build (45/47, `18_displacement`, `44_header_footer`), the one document the gate named as
  having no measurement of the bytes this change produces
