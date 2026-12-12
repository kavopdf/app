**12 Dec 2026 · fixer slot 14:54 → running IST**

> Nothing was made clean and nothing was kept. One arm was built, measured in Google on four of the
> twenty refusals, and refuted as a trade: it cleared one refusal and raised twelve clean documents'
> pixel score, three of them from 0.00-0.01 to 28-44. Reverted. **Google 20 refused, LibreOffice 7
> refused — both unchanged.** This run's own window was 16:13 → 16:57 IST; the slot row below is the
> shared record, which another run is also writing into.

## Progress

| | |
|:--|:--|
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.01%** — mean 6.71 → 14.64 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **224** re-measured on this engine - **0** of the 224 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **20** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:price-list-right-aligned-amounts` by hand instead |

## The stage, and the two numbers that decide it

STAGE A. Both refusal counts are above zero, so nothing else was permitted:

| | pass every check | fail at least one | refused (page count) |
|:--|--:|--:|--:|
| **Google** (primary) | **13** of 244 | 211 | **20** |
| LibreOffice (secondary) | **66** of 244 | 171 | **7** |

Both halves are on the engine in the tree, `30b5fab92ee3657c`: google 244 of 244, libreoffice 244 of
244. Nothing moved them: 20 and 7 at the start, 20 and 7 at the end.

## The attempt — `page-count:price-list-right-aligned-amounts`, attempt 2, reverted

Built the 14:54 finding's own recommendation: on a page the squeeze ladder has already rewritten,
charge the pinned table growth no gap paid (`cellUnpaidTw`) into the budget the ladder works to, so
the ladder runs at all. Verified on the tree engine before writing it — `320_balance_sheet_statutory`
lands at 15809 against a 16836 paper, so the ladder had never fired on it.

Measured through Drive, one round trip each, four of the twenty:

| document | unpaid tw | Google before | Google after |
|:--|--:|--:|--:|
| `price-list-right-aligned-amounts` | 6128 | 2 | **1 — CLEARED** |
| `bus-timetable-station-left-times-right` | 4224 | 2 | 2 |
| `price-list-2col-dense-right-aligned` | 5561 | 2 | 2 |
| `itr-computation-with-slab-table` | 1657 | 2 | 2 — page 1 moved 38 → 43 of the source's 46 lines |

Then the full-corpus pixel measurement, **82 of 243 documents**, engine `0ea782fb08588fb4` against
HEAD: **17 documents rose and 12 of them are not refused in Google** — `29_dot_leaders_txtpos` 0.00 →
43.80, `36_embedded_subset_font` 0.01 → 30.11, `13_stamp_non_english` 0.01 → 27.90,
`302_radiology_report` 1.75 → 26.81. One refusal cleared for twelve clean documents damaged is the
trade the rules forbid. Reverted: tree HEAD, corpus reconverted on `30b5fab92ee3657c`,
`regress.py --check` **PASS**.

**Why no narrower version exists, measured:** the change fires on **42 of 244** documents and **22 of
those are not refused**, and no threshold on unpaid growth separates them from the refusals — the clean
`29_dot_leaders` (0 → 43.80) and the refusal `320` sit in the same 1000-2000 twip band. Height
compensation cannot land in this class; only an arm whose effect on a document that already fits is
zero by construction can.

`320` also refutes the arm's premise: Google breaks that page with **314 pt of the 842 pt sheet still
free**, because the signature block is placed by a fixed ~347 pt gap from the table, and Google's
130 pt taller table pushes it past the bottom edge. That is gap placement, not total height. The next
lead is the free one: **a trailing element with no ink** — an empty paragraph or empty row at a page
end that Google counts as content and LibreOffice does not.

## The txt

| | |
|:--|:--|
| Measured | **4.6 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 14:54 → running · 1h 59m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 76 |
| Longest silence | **46.9 min** — from 15:13:12, after `classrow.py: refreshing the class file` |
| Silences over 2 min | 7 |
| Time with no tool call | **108 min of 119 = 91%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `#` |
| build - compiling the engine | **11 min** | `##` |
| fix - diagnose and change the engine | **30 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 10m** | `#############` |

## The slot, and the collision worth fixing

The :50 run claimed at 15:56 IST and wrote no heartbeat after it — `fixer_started` 997 s old,
`fixer_last_beat` 4000 s old (66.6 min, from the previous run at 15:06). CLAIM_STALE_MIN is 45, so by
the brief's own test that run was dead. Released with `--force`, reason in `BLOCKERS.md`, slot claimed
at 16:17.

**A second run then committed to main without the slot** — four commits between 16:23 and 16:37 while
this relay held the claim, one of them a `gate:` fix and one a FINDING on the same class. The push had
to be re-based onto its work, and the shared state files (ROUND.json, RUN.json, TIMING, the tables
above) now carry both runs' numbers. That is the same defect
`FINDINGS/FORTY-THREE-PERCENT-OF-CLAIMS-DIE-WITHOUT-RELEASING-11DEC-agent.md` records, seen from the
other side: a claim that is a commit with no beat behind it reads as dead to the relay, and the work
that then starts has no claim of its own. Recorded in `BLOCKERS.md` with what would overturn it.

## What remains

`pending.py`: **243 rows** — 212 closeable by a patch, 30 blocked on a Google page-count measurement,
24 with no verdict. `classpick.py` still refuses a new class: **56** items are closeable first. Stage A
needs Google 20 → 0 and LibreOffice 7 → 0.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
