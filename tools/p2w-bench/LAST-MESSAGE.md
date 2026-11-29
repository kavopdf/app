# Fixer report - 2026-11-29 06:13

```
# P2W Fixer - Run Report

**29 Nov 2026 · slot 06:13 → 06:50 IST · 37 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **0** of 0 (0.0%) on 0 documents |
| Check-instances still failing | **0** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **58** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - attempts: RUN.json counter 4 vs ATTEMPTS.json history 3; kept change: 2 code commit(s) in this window, first: fixer 29nov: 5 .txt failures root-caused by two  vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; .txt age: measured 6.8 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **could not be read** - 0 of 206 scored were read as current, which is a failed read and not a measurement. No count is stated rather than a zero |
| Who re-measures them | the **:20 gverify** cron, once the read works |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `t01_word_accuracy` - taken from the pending list (62 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `t01_word_accuracy` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 06:48 | **lead** | 0/1 | sub-agent root-caused all 5 remaining .txt failures with per-document mechanism and measured patch effect (FINDINGS/29NOV-TXT-FIVE-FAILURES-ROOT-CAUSE.md); three patches need the glyph path that is in |
| 06:48 | **lead** | 0/4 | built P6 (ZapfDingbats no-character) and P8 (empty /ToUnicode destination) in verify_txt.glyph_truth; measured inert on all four target docs - zero spans reach the new branches because base resolves ' |
| 06:49 | **lead** | 0/1 | third attempt: added the subset-stripped key to glyph_truth's font lookup (facts is keyed on /BaseFont 'Noto-Nastaliq-Urdu' while the trace reports 'QXPZAC+Noto-Nastaliq-Urdu', so base resolved '' on |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>

## The txt

| | |
|:--|:--|
| Measured | **6.8 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `t12_A-01` | root-cause the 5 failing .txt documents and propose  | 06:23 | 06:48 | 25 min |
| `t09_B-01` | complete or falsify the open t09 LEAD and say which  | 06:23 | 06:48 | 25 min |

## Timing

| | |
|:--|:--|
| Slot window | 06:13 → 06:50 · 37 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 54 |
| Longest silence | **20.5 min** — from 06:23:11, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **0 min** | `#` |
| fix - diagnose and change the engine | **3 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **20 min** | `############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **8 min** | `#####` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `relay: classpick`
- `relay: landing txt instrument fixes`
- `relay: recording attempts and report`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 34 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

## What this run did

Two sub-agents, both returned. Agent A root-caused **all five** remaining `.txt` failures with a
per-document mechanism and a measured patch effect: 600's duplicate annotation sentence (83 of its
83 invented characters), 601's two ZapfDingbats ticks the reference decodes as `3`, Prakashan's
duplicate `RECORD OF ISSUE` grid (88) plus 43 empty-`/ToUnicode` CIDs that make the reference invent
64 characters, and the two bank forms' three independent causes. Eight patches are specified, three
of them one-clause edits to the instrument. Agent B took the Prakashan duplicate table: page 10 is
detected twice by two different whitespace detectors, and the only guard between them compares
half-rectangles, so a table whose ink stops at 406 but whose rectangle runs to 555 scores 0.22 and is
admitted. Its predicate - "a table that owns no line another kept table does not already own is a
second reading" - is 12 lines at the call site and names no document.

I built three instrument-side changes - `P6`, `P8`, then the font lookup on its own - in `verify_txt.glyph_truth`
and measured them on the four documents they were written for, against unchanged `.txt` output.
**Every number was identical before and after.** `stats` says why: `undeclared_face` empty,
`empty_dest` and `dingbat_dropped` never incremented - not one span reached the new branches. The
cause is measured: `facts` is keyed on `/BaseFont` as the dictionary reports it (`Noto-Nastaliq-Urdu`)
while the trace reports the subset-prefixed name (`QXPZAC+Noto-Nastaliq-Urdu`), so `base` resolves to
`""` for every subset span and `_annex_d()` is never asked. Adding the subset-stripped key moved
nothing either, so a second cause remains unidentified and is written up as the next step.

The third attempt was the lookup fix alone, measured separately: built, re-scored, identical,
reverted. **All three patches were reverted. Nothing was committed but the findings.** An instrument change
that moves no number on the document it was written for is not a fix, and committing it would have
restamped 214 `.txt` rows to an instrument that differs from the last one in no measured way.

`regress.py --check` **PASSES**: no document worse in docx or txt, google-safe clean, table matches
engine `94a1bbbf417eb7d0`.

## What I did not do

- **P1+P2 (600)** - engine-side, moves the `.docx`, needs a docx corpus pass; not attempted.
- **P4 (t09 body-exclusion)** - independent of the glyph path and not built; one clause at
  `verify_txt.py:1421`, and it clears no document on its own.
- **P7 (Prakashan duplicate table)** - the predicate is designed and the risk evidence for two of
  three hazards is in `FINDINGS/29NOV-PRAKASHAN-DUP-TABLE.md`; the third (adjacent tables elsewhere
  in the corpus) is argued geometrically, not measured, so it is not landable yet.
- **No Google measurement.** The `gverify` stage has produced no result since 28 Nov 18:24 and this
  run has no cron tool to move it; the watchdog row is already in `BLOCKERS.md`.

## What the next run should do

1. Locate 601's two `3`s: enumerate `pg.get_texttrace()` and `pg.get_text()` for that page and diff
   the character multisets. They are not in the trace, which is why no per-glyph rule can reach them.
2. Build `P4` - it is independent, one clause, and a prerequisite for both bank forms.
3. Then `P1+P2` for 600, which needs a docx corpus pass and is the only one of the eight that clears
   a document without the glyph path.
