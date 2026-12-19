# Fixer run — 19 Dec 2026, slot 05:55 -> running IST

**STAGE A.** The two counts that decide it, read from the tools in this run:

    python3 tools/p2w-bench/gverify.py --report | head -4
      244 verified | 13 pass every check offered | 228 fail at least one | 3 refused (page count)
      refused (page count), both gates: google 3 of 244, libreoffice 0 of 244

Google **3 refused**, LibreOffice **0 refused**. Stage A holds, so `[page-count]` was the only row
taken and nothing else was touched.

| | Google | LibreOffice |
|:--|--:|--:|
| pass every check offered | **13 of 244** | **68 of 244** pairs (`gverify.py --matrix`: 241 of 244 documents carry a pair) |
| refused (page count) | **3 of 244** | **0 of 244** |
| measured on the engine in the tree (`4c4ab5349244b4f2`) | 244 of 244 | 244 of 244 |

The three Google refusals: `041122-Account_Opening_Form` (12 for 9),
`Account_Opening_Form_Fillable_filled` (12 for 9), `Prakashan_Print_Fidelity_Handbook` (11 for 10).

## What the run did

Attempt 199 on `00_page_count`. Five arms, each measured through Google's own export and through
this pod's LibreOffice, on the corpus bytes:

| arm | change | Google | LibreOffice |
|:--|:--|--:|--:|
| A | none (control) | 12 | 9 |
| B | the 37 duplicated 1 pt right-margin paragraphs removed (7 cells) | 12 | 9 |
| C | B + every `w:trHeight` declared on Google's 15-tw lattice, error diffused down the table | 11 | 9 |
| D | C + the Annexure table (24 rows) shaved 63 pt over its slack rows | 10 | 9 |
| E | D + the Instruction table (33 rows) shaved 25 pt over its slack rows | **9** | 9 |

**`041122-Account_Opening_Form` renders 9 pages in Google — the source's own count — for the first
time in 199 attempts on this row**, with LibreOffice unchanged at 9. The same recipe run
automatically on the twin takes it 12 → 10 (its two dense text segments are over-counted by the
paragraph model and their tables carry no slack, so the fit stops there).

Mechanism, measured from the PDF's own vector rules: an 842 pt sheet has **820 pt of usable body in
Google**; the table on page 7 ends at 819.5; every surplus page is either the 0.75 pt-per-row
staircase, the duplicated 2.2 pt margin lines, or a page break landing where there is no room for its
14 pt box.

## Patches in hand, and which landed

**One patch in hand, not landed: the engine implementation of B+C+E.** Built, it fires and shaves,
but it does not reach the goal — its paragraph model over-counts two text pages to 939 pt against an
820 pt sheet, and its shave never reaches the 24-row and 33-row tables that carry the overflow.
Landing it would change the bytes of every document with a table on an unmeasured store
(`OWNERSHIP.md` §4b) and buy nothing, so it is kept as
`tools/p2w-bench/PATCHES/19DEC-page-fit-WIP-does-not-reach-the-goal.patch` and the engine is
**reverted to HEAD** (`git status` on `app/` is clean).

**Landed and committed:** the finding
`FINDINGS/19DEC-041122-REACHES-NINE-PAGES-THE-FIVE-ARMS-19DEC-fixer.md` with all five measured
numbers and the exact next order, and the three arm scripts `19DEC-margindrop.py`,
`19DEC-rowdiffuse.py`, `19DEC-pagefit.py` that produced them. Commit `09442f3f2`; the commit gate ran
and printed **PASS — nothing got worse in both formats**.

## Rows and attempts

* 1 attempt recorded (`ATTEMPTS.json` 00_page_count → 199, reverted, 0 of 244 moved) — a reverted
  attempt is the honest label: no engine change landed, so no document in the corpus moved.
* 0 rows closed. Refusal counts unchanged at Google 3 / LibreOffice 0. Pending 201, down from 202.
* `Prakashan_Print_Fidelity_Handbook` was **not** armed on: a sub-agent measured that Google's import
  of its `.docx` keeps 9,093 of 19,345 non-space characters (47 %) because 10,207 of them sit inside
  349 anchored text boxes, which Google rasterises. 52 of 244 documents carry boxed text, 49 of them
  fail `04_chars_missing`, and the other 3 are exactly these page-count refusals. Its page count is a
  symptom; the finding is `19DEC-PRAKASHAN-TEXT-LOSS-MECHANISM-...-agent.md`.

## What remains

The engine fit needs its segment-height model corrected against the §2 measurement (usable body =
page − 22 pt, break box 14 pt, table = `sum(laidTw)`, paragraph = `before + line` only outside a
table), then arms B, C, E land as one change and are measured on both forms. That is written down as
the next run's first three steps in the finding.

## Run length

Cloned 05:52, claimed 05:55, report 07:35 — **about 100 minutes**, 5 Google renders through Drive,
engine built and reverted, no slot left held.

## The txt half (from `report.py`, copied)

| | |
|:--|:--|
| Measured | **2026-12-18 15:22** - 15.1 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing (from `report.py`, copied)

| | |
|:--|:--|
| Slot window | 05:55 → running · 31 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 16 |
| Longest silence | **28.0 min** — from 05:56:11, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **30 min of 31 = 98%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| fix - diagnose and change the engine | **28 min** | `###################` |
| record - attempt, handoff, class rows | **2 min** | `##` |

The timing table is the run clock's own reading and it is short: this run worked from 05:55 to 07:35
against the wall clock, and the two long stretches were the engine build/convert/probe cycles and the
five Drive renders, which are tool calls that `round.py` does not stamp as beats.
