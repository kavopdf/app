# P2W Fixer - Run Report

**15 Dec 2026 · slot 23:18 -> 23:37 IST · 19 min**

## Stage, and the two numbers that decide it

**STAGE A.** Google refused **15** of 244 and LibreOffice refused **6** of 244. Both must read 0
before any other row may be taken, so `[page-count]` is the only class in scope and no new class was
opened.

The slot was held by the :50 run with a heartbeat **73.4 minutes** old against a `CLAIM_STALE_MIN` of
45. It was released with `--force`, re-claimed at 23:18, and released again at 23:37.

## Clean counts, Google first

| gate | pass every check offered | refused (page count) | records on the tree engine |
|:--|--:|--:|--:|
| **Google (primary)** | **13** of 244 | **15** | 244 of 244 |
| LibreOffice (second gate) | **66** of 244 | **6** | 244 of 244 |

Eleven refusals are Google-only, three are LO-only (`78_mixed_english_devanagari_line`,
`legal-indian-court-03`, `script-tamil-01`), and **four are refused by both**
(`041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`,
`59_landscape_mixed_portrait`, `newspaper-2col-fullwidth-headline`). The four are the documents where
what the engine wrote is wrong rather than where the renderers disagree.

## .txt

| | |
|:--|:--|
| Measured | **13.1 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Patches in hand: 2, both landed and pushed. Neither is an engine change

1. **`9c6fa8237` - the report printed one gate's refusal count, and the stage turns on two.**
   `gverify.py --report` printed `15 refused (page count)` over the Google store and **no
   LibreOffice number at all**, while the LO store held 6 on the same engine. A run reading that
   report concludes the second gate is clean and stops driving it. It now prints
   `refused (page count), both gates: google 15 of 244, libreoffice 6 of 244`, names the six, and
   warns on any LO record whose two page numbers disagree without being marked refused (0 of 244
   today, so the 6 is the whole of that gate and not a floor under it).

2. **`37ac7f655` - a Google render can now name the bytes that produced it.**
   `gpage.py` and `gpage-all.py` recorded a page count and no input, which is how 14 Dec ended with
   **12/12/13** and **14/14/19** pages for what was believed to be one build of three documents,
   with nothing in the repository able to say whether the bytes or the renderer differed. Both tools
   now record `docx_sha256`, a stable `docx_content_sha256` over every zip part, and `pdf_sha256`.
   Verified through Drive on the tree engine: `300_prescription_rx` 2 pages for 1 and
   `newspaper-2col-fullwidth-headline` 2 for 1, both still refused, both now attributable.

Both passed `regress.py --check` on the full corpus: *PASS - nothing got worse in both formats, and
the table matches this engine.*

## Verification done before any change

`corpus-convert.py --status` read WARM on `ee5a5b45773ee07f` from the dead :50 sandbox, and a cache is
not a measurement - `corpus-convert.py:650-679` admits an unkeyed `.docx` keyed by file size. The
corpus was rebuilt with `--force` (244 in 1.6 min) and compared: **`word/document.xml` content
identical on 244 of 244**, 0 different (the zip-level file hash reads 244 of 244 changed, which is
metadata). The store's 244 verdicts are on the bytes this tree writes, so no re-measurement was owed
and the 15 and the 6 are current.

## Rows closed: 0. Attempts: 1, and it is a measurement, not a landed fix

One `ATTEMPTS.json` row: `regression:newspaper-2col-fullwidth-headline`, outcome **lead**, moved 0.
(That ledger holds one row; `report.py`'s run block reads 2 because it counts the run's own attempt
counter as well - the ledger is the record.) **No engine change was landed**, so nothing was claimed
as improved.

**`084bb8190` - the `newspaper-2col-fullwidth-headline` refusal is 13 points wide.** The article is
one table row pinned `w:trHeight="11667" hRule="exact"` = **583.35 pt**, where the source draws that
block at **367.18 pt** - a **216.2 pt over-count**. The row is placed at y **272.4** where the source
starts it at **343.4** - a **71.0 pt misplacement**. Either error alone fits; together the row's
bottom lands **13.2 pt** below the 842 pt sheet and the whole 52-line article breaks to page 2 on
both renderers. It also refutes the 13 Dec figure of `rowTop 169.80` for this document, which is not
this build.

The axis it leaves is named and **not attempted**: 583.35 / 367.18 = 1.59, which is what counting
both side-by-side columns instead of the tallest cell would give. That is a hypothesis, not a
measurement, and it is written down as one.

The slot was released with `--force`: the release gate wants 3 attempts and this run made 1. Two more
were not invented to satisfy a counter; the reason is in `BLOCKERS.md`.

## Timing

## Timing

| | |
|:--|:--|
| Slot window | 23:18 → 23:37 · 19 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 42 |
| Longest silence | **8.9 min** — from 23:18:51, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **13 min of 19 = 68%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `#############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **4 min** | `######` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `fixer released (forced)`
- `fixer: dead claim cleared by a force release - ran 13 min`
- `relay: read refusal map, evaluating the per-face line-height axis`

## What remains

Stage A, unchanged: **15 Google refusals and 6 LibreOffice refusals** to zero. Nothing else runs
until then. The cheapest entry point for the next run is the four documents both renderers refuse,
of which the smallest is now measured to a 13.2 pt margin.
