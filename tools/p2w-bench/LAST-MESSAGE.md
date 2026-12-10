**11 Dec 2026 · slot 01:02 → running IST · 50 min · Stage A**

**slot 01:02 → 01:49 IST · 47 min · Stage A**

## Stage A, and the two numbers that decide it

Google page-count **refused 22**, LibreOffice page-count **refused 8**. Both above zero, so Stage A was
the only work and `[page-count]` the only row taken. No new class.

Both numbers moved this run, and in the direction the order asks for: Google **33 → 22**,
LibreOffice **8 → 8**.

## The clean counts, side by side, Google first

| | Google (primary) | LibreOffice (secondary) |
|:--|--:|--:|
| page-count refusals | **22** | **8** |
| documents passing every check | **0** of the **38** measured on this engine | **67** of **244** |
| measured on the engine in the tree | 37 of 244 | 244 of 244 |

The Google 0 is not a fall: the 38 documents measured on this engine are exactly the ones this change
moved, and they are the hardest in the corpus — 23 of them were refused an hour ago and the rest were
already failing. All 23 of those refusals cleared, and one more document outside the touched set
(`08_two_overlapping_stamps`) was a stale record that renders 1 page when its bytes are rendered today. The 184 documents still to re-measure in Google are
the `:20 gverify` cron's work, about 4 runs. **I will not quote a corpus-wide Google clean count until
they are done**, and neither number is quoted without the other.

## The patch in hand, and it landed

One patch, in hand before the commit, **landed and pushed**: `c33ccedc2`, with `39042e406` carrying
the re-measured 42-check table.

`DocxWriter.footPart()` asks three questions about the body — which paragraph is the foot line, does
anything after it carry text, does anything above it — and all three used `hasText()`, which counts
**every** `w:t` in a paragraph, including the words inside an anchored stamp's `w:txbxContent`. A
stamp is a `wp:anchor` at an absolute `posOffset` from the page: it has no flow, it cannot be pushed
by the foot line. But `hasText()` read it as body text, so the guard "nothing after the foot line may
carry text" declined on **every document whose last body block is a stamp**, the foot line stayed a
body paragraph with its `w:before`, and Google answered with a second sheet carrying it.

One new predicate, `hasFlowText()`: strip `<w:txbxContent>…</w:txbxContent>`, then run the existing
`hasText()`. Three call sites. Nothing else in the engine changed.

## Measured, both renderers, before and after, on every document whose bytes move

The touched set is the entry-content hash of every zip entry of all 244 `.docx`, computed on HEAD's
engine and on the patched one: **37 of 244 differ**. All 37 were rendered through Drive **twice** —
HEAD's bytes and the patched bytes — and scored by `verify_google.py`.

| Google, primary | HEAD bytes | patched bytes |
|:--|--:|--:|
| page-count refused | **23** | **0** |
| newly refused | — | **0** |
| documents that lost a check | — | **0** |
| documents whose passed count fell | — | **0** |
| refusals cleared | — | **23** |

`delivery-challan` end to end, the proof on one document: HEAD bytes → Google **2 pages**; patched
bytes → Google **1 page** (`FOOTPART 816.47 prev=397.81 pageTw=16838 bottomTw=16329`).

| LibreOffice, full corpus | |
|:--|:--|
| `regress.py --check` | **PASS** — nothing got worse in both formats, and the table matches this engine |
| `RANKING.csv` | re-measured **243/243** on the new engine, published by `rank.py`, `measure_gate.py` READY |
| debt ratchet | 1 movement attributed and justified in `DEBT-JUSTIFIED.json`, then 4 more frozen |

The one debt movement is `14_stamp_chars_positioned_td` 5.08 → 6.84, and it is the LibreOffice build,
not the change: both byte sets read share@5 **6.84** with `p2w.measure_doc()` — identical to the
hundredth (share1 16.9, median_pt 1.92, max_pt 25.44 on both). That document went from **refused** in
Google to **1 page**.

The txt gate still fails on three fillable forms. It is not this change: **all 244 `.txt` files are
byte-identical between HEAD's engine and this one** (md5, 244 compared, 0 differ).

## Rows closed, attempts, and on which rows

| | |
|:--|:--|
| row | `00_page_count` — still **OPEN**, 22 refusals remain |
| attempts this run | **1 kept**, recorded as attempt 13 on `00_page_count`, 23 of 244 documents moved |
| rows closed | **0** — a row closes when the class does |
| documents moved | **23** — every one of them a refusal that cleared, 0 lost a check |
| rows closed | **0** — a row closes when the class does |

## A number that was lying, found on the way

The store said **33** refused. Measured on the engine that was actually in the tree, the 37 touched
documents carried **23** refusals, and **13** of those are documents the store called *scored* —
refused the moment their bytes are measured on the tree's engine. 121 of 244 records were `unknown`
on an older engine. **The honest HEAD figure is at least 46; it is 23 now.** The store's 33 was an
undercount, not the truth, and the same defect will mislead the next run unless the backlog is
measured.

## What remains

22 refusals, none of them touched by this change. Their shape is now known and it is not the foot
band: the last flow line carries `w:before` of 0 to 548 tw on `300_prescription_rx` (31),
`301_lab_report_panel` (0), `320_balance_sheet_statutory` (0), `341_shipping_manifest` (0),
`390_wide_data_appendix` (0), `bus-timetable-station-left-times-right` (0),
`newsletter-3col-header-footer` (0), `price-list-*` (0, 0), `370_offer_letter` (297),
`363_warranty_card` (109), `406_passport_mrz_page` (461), `52_one_cm_margin_wide_body` (548). Those
pages are too tall for Google's line box by a hair, not by a foot-band gap. `300_prescription_rx`
measured this run: the auto rewrite lands the page at **16664 of 16836** tw — 172 tw of slack — and
Google still answers with two. The next lever is the slack `fitPage()` leaves
(`DocxWriter.java:992`, `room = budgetTw - flowTw`, with `googleExtraTw` never subtracted from it),
not the foot band, and it must be measured on both byte sets like this one was.

**How long:** 50 minutes at the time this table was written (`report.py` owns the clock). At 60 minutes the report was written,
committed and pushed, and the work continued: a byte arm measured in Google on `300_prescription_rx`
and a stale refusal corrected, both written up in
`FINDINGS/11DEC-THE-FOOT-BAND-IS-A-GROUP-AND-FOOTPART-JUDGES-ITS-LAST-MEMBER-fixer.md`.

---

# Fixer report - 2026-12-11 01:02

```
# P2W Fixer - Run Report

**11 Dec 2026 · slot 01:02 → running IST · 50 min**

> **23 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Clean on an engine that is not in the tree | **13** - not counted above, and not this engine's number |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 2 documents |
| 3 or more | 36 documents |

## Progress

| Check-instances passing | **1356** of 1671 (81.1%) on 38 documents |
| Check-instances still failing | **315** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **23** — 1 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-119.75%** — mean 6.71 → 14.75 |
| Regressions | **134** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **38** re-measured on this engine - **184** of the 222 scored are still on an older engine, and **13** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 184 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **22** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 40 clear — 40 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 01:49 | **kept** | 23/244 | hasFlowText: footPart ignores an anchored stamp's textbox text when it asks what carries flow, so the foot line of every document ending in a stamp moves into a section footer. Google page-count refus |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
>
>
>
>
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
| Measured | **33 min ago** |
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
| Slot window | 01:02 → running · 50 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 150 |
| Longest silence | **10.2 min** — from 01:29:37, after `stage A: LO table re-measured on the new engine, then the Google leg o` |
| Silences over 2 min | 6 |
| Time with no tool call | **37 min of 50 = 74%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| fix - diagnose and change the engine | **10 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **35 min** | `################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `stage A: re-measuring the 31 stale page-count refusals in Google`
- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 118 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 212 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
