# P2W Fixer - Run Report

**19 Dec 2026 · slot 20:05 → running IST · 20 min**

## Which stage, and the two numbers that decide it

**Stage A is closed on evidence, for the first time. Stage B — the pending list — is now the work.**

| | |
|---|---|
| **Stage** | **A closed → B** (pending list is now the work) |
| **Google refused (page count)** | **0 of 244** — 244 of 244 carry both numbers, measured |
| **LibreOffice refused (page count)** | **0 of 244** — 244 of 244 carry both numbers, measured |

Until this run `gverify.py --report` could only say `0 of 244 row(s) carry a page number at all`. That is not a refusal count, and the tool said so itself: *"GOOGLE PAGE COUNT IS NOT ZERO, IT IS UNKNOWN."* The zero was real but unproven, so Stage B was being worked on top of a gate nobody had opened. Read from the tool after the work, not from memory:

    refused (page count), both gates: google 0 of 244, libreoffice 0 of 244
    google: 244 of 244 row(s) carry a page number at all - the other 0 are page-count UNMEASURED
    page count: 244 of 244 record(s) carry both numbers

## Clean counts, side by side

| Renderer | Pass every check offered | Refused (page count) |
|---|---:|---:|
| **Google (primary)** | **13 of 244** | **0 of 244** |
| LibreOffice (secondary) | 62 of 244 | 0 of 244 |

Google is the number that matters and it is the low one. 49 documents are one check from clean and 45 are two checks from clean, so the remaining work is concentrated, not diffuse.

## Patches in hand, and what landed

One patch, and it landed: `c13b99baa`.

| # | What was wrong | What changed | Landed |
|---|---|---|---|
| 1 | A Google **pass** stored no page number — only a refusal did, so a pass could never be counted page-count clean | `gverify.py` records `want`/`pages` on the ok-record: the two numbers it already compared, no verdict touched | **yes** |
| 2 | Nothing carried a measured page count forward, so every engine commit blinded the store | `gpagecarry.py` (new) carries the 17 Dec measurement onto rows whose `.docx` entry content is byte-identical, on a `content_sha256` proof; refuses a null hash and refuses to carry a refusal onto a row the store calls ok | **yes** |
| 3 | Nothing consumed a `gpage-all` leg — the leg measured and the store never heard | `gpage-record.py` (new) writes the measurement in, on a provenance check that the release asset's bytes hash equal to the tree's `.docx` | **yes** |
| 4 | Multi-page running foot stays body text (pending row 1) | diagnosed, measured, **not landed** | no |

The measurement itself, this run, release `p2w-19dec-fixer-pc33`, engine `76ea28c21e01ef34`, 165 s:

    33 documents measured, 0 unmeasured, 0 failed
    page-count clean 33 of 33, REFUSED 0

**The seven documents GOOGLE-PAGES.json refused on 17 Dec are all clean on this engine**: 041122 (9→12), Account_Opening_Form_Fillable_filled (9→12), Prakashan (10→12), 330_cad_drawing_sheet (1→2), eq-matrix-05 (1→2), itr-computation-with-slab-table (1→2), script-devanagari-heavy-08 (1→2). They were fixed by engine changes between 17 and 19 Dec and **were never recorded as fixed, because no tool wrote a Google page count into the store** — the same defect from the other end. A fix nobody can see is a fix the next run pays for again.

## Rows closed, and attempts

| | |
|---|---|
| Page-count rows closed | **1** — `00_page_count`: 244 unknown → 244 measured, 0 refused |
| Pending rows closed | **0** |
| Attempts made | **3** — `00_page_count` (landed), plus pending rows 1, 2 and 3 each measured in Google and written up |
| Rows still pending | **196** |

### Rows 1, 2 and 3, each measured in Google, none patched

Three pending rows were taken in `pending.py`'s order and each was measured against a real Google render before anything was changed. All three stay open; the numbers are recorded so the next run starts from a measurement.

| Row | Google | Pages | share@5px (worst page) | What the displacement actually is |
|---|---|---:|---|---|
| 1 `gst-invoice-multipage-item-table` | 43/47 | 4 → 4 | 56.80%, median 18.72 pt | page furniture at a **different offset on every page**: letterhead ~40 pt high on all four, running foot 64.4 / 110.4 / 110.4 / 91.0 pt high on pages 1-4 |
| 2 `59_landscape_mixed_portrait` | 40/42 | 2 → 2 | 31.21%, median 3.36 pt | page 1 **clean at 0.07%**; page 2 **stretched** — head 24.79 pt high, the table's header row 7.98 pt low |
| 3 `mutual-fund-statement` | 42/47 | 2 → 2 | 47.49%, median 4.32 pt | **five independent defects**: displacement, invisible text on 4 pages, header/footer 14→10, shape anchors 234→37, table cell width 4→1 |

Row 2 is the closest to landable: a 3.36 pt median against a ~3.0 pt tolerance for 8.5 pt text, on one page, with page 1 already clean. It is not landed because its two ends move in opposite directions — two separate spacings are wrong — so a fix for one moves the number without closing the row.

`59_shape_anchor` reads 234→37 on row 3, 318→17 on row 1 and 30→0 on row 2. Three measured instances of one pattern: the source draws its rules as line shapes, a Word render draws them as table borders, and the check's 1:1 anchor matching cannot see a border. That is worth proving on one document with a pixel comparison of a rule's own row **before** any more rows are worked — if those anchors are painted in the render, the check is measuring the engine's mechanism rather than the page. The proof comes first; touching the check comes after.

### Row 1 in detail, and why the obvious patch is not landable

`gst-invoice-multipage-item-table`, pending row 1:

    pages source=4 google=4        GOOGLE 43/47 FAIL
      18_displacement source=0 render=4    25_invisible_text source=0 render=3
      44_header_footer source=40 render=36   59_shape_anchor source=318 render=17
    share@5px 56.80% (page 4), median 18.72 pt, max 33.60 pt

The engine says why, in its own words:

    DocxWriter.footPart(): "Single-page documents only. On a multi-page document the foot repeats and
    the body copy of it is the only record of where the writer put it on each page; that is not
    measured here, so this returns the document unchanged."
    guarded by: if (xml.contains("<w:br w:type=\"page\"/>")) return xml;

This document is 4 pages, so it has page breaks, so the foot hoist is skipped and the running foot stays a body paragraph with a large `w:before` — which is exactly why its offset differs on every page.

I did not widen it. The single-page version carries four separate guards, each added after a measured regression on a real document, and a one-document measurement cannot regression-check a change across 244. OWNERSHIP 4d reverts any regression in the run that made it, so a patch I cannot regression-check is a finding, not a patch. The next run's plan is in `FINDINGS/19DEC-ROW1-RUNNING-FOOT-ON-A-MULTIPAGE-DOC-IS-BODY-TEXT-agent.md`.

## What remains

1. **196 pending rows**, in `pending.py`'s order. Row 2 is the shortest path: one page, one near miss, page 1 already clean.
2. **13 of 244 clean in Google.** 49 are one check from clean — the shortest route to Stage C's 243 is the one-check set, not the 18_displacement long tail.
3. `classpick.py` still refuses a new class: `PENDING FIRST: 48 item(s) you can close`. The two numbers are different counts, not a disagreement: `pending.py` counts 196 live rows, `classpick.py` counts the 48 not frozen behind the gate's watermark.
4. One self-inflicted error to own: a `git reset --soft` of mine staged the deletion of a finding and a relay's LAST-MESSAGE that another agent had pushed while I worked. It went out in `fae08502f` and is restored byte-for-byte in `02a56571c`.

## How long

Claimed 14:30Z (20:00 IST) and worked the slot through. Of that, ~3 minutes were Google Drive round trips for the 33-document page-count leg, ~12 minutes were two background audits, and the rest was the tool fixes, three row measurements and the report.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 45 documents |
| 3 or more | 137 documents |

## Progress

| Check-instances passing | **9759** of 10639 (91.7%) on 244 documents |
| Check-instances still failing | **880** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **7 disagreement(s)** - .txt age: measured 11.2 h ago vs nothing re-measures it on a schedule; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 215 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 39 clear — 39 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## The txt

| | |
|:--|:--|
| Measured | **2026-12-19 09:16** - 11.2 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 20:05 → running · 20 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 28 |
| Longest silence | **12.5 min** — from 20:06:23, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **15 min of 20 = 75%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **13 min** | `################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 1 distinct beat(s) that matched no phase. They said:

- `row 1 diagnosed and written up; writing the report`
