# P2W Fixer — Run Report

**26 Dec 2026 · slot 21:59 → running IST · 2h 38m**

## Stage

**STAGE B.** Both refusal counts read 0, so no `[page-count]` row is the work.
`classpick.py` answers `PENDING FIRST: 13 frozen row(s) still open` and the gate is
`snapshot.py`: 68 frozen, 13 still open, 134 deferred. The row this run took is
`defect-group-big:margin`.

## The attempt — margin 4/10, reverted

The one untried arm the 25 Dec sub-agent audit named: extend the landed `w:sz >= 8` border-inset
subtraction to `w:sz` 1-7 **with a no-rewrap guard** (the guard asks `wrapLinesOf` the same 0.5-em
arithmetic `clampWrapInset` asks, and leaves a cell alone when the reduced measure would add a line).

Built (`2594a7176c06eea0`), corpus converted 244/244 in 1.7 min: **79 of 244 `word/document.xml`
moved**. All 79 measured in Google (release `p2w-margininset-sz4-25dec`, suffix `msz4a`, 79 of 79
measured, 0 refused) and in LibreOffice. Every one of the 79 HEAD store rows carried HEAD's own
`docxml`, so this is a clean A/B:

| | Google | LibreOffice |
|---|---:|---:|
| checks gained | **0** | 1 (`76_devanagari_table` 47_margins) |
| checks lost | **0** | 0 |
| documents became clean | **0** | 0 |

Google flat, so per OWNERSHIP 4t the arm is **reverted**. Engine back at `108b18688a15b3fc`, corpus
reconverted 244/244, store restored to HEAD, `regress.py --check` PASS.

## The clean count, caught up

Before this run `truthnow.py` read `clean 0 of 244 ... STALE 28 row(s) carry a different engine`
while `gverify.py --report` read `0 measured on THIS engine + 28 carried from older engines = 28`.
`grestamp.py --stamp` refused because `RESTAMP-PROOF.json` described `a252139c6eb989ca`.

Re-proved by building and converting each old engine and comparing bytes entry by entry:

| from engine | commit | unchanged | changed | stamped |
|---|---|---:|---:|---:|
| `f909929be1cbc03c` | `7e51a9136` | 226 | 18 | 196 rows |
| `1d44b3a95c7de533` | `0aec4aac0` | 235 | 9 | 9 rows |

After: `truthnow.py` **clean 28 of 244**, engine `108b18688a15b3fc`, no STALE line;
`gverify.py --report`: CLEAN google **28** (28 measured on THIS engine + 0 carried),
CLEAN libreoffice **75** (75 measured on THIS engine + 0 carried); 243 of 244 Google rows carry the
engine stamp itself. `regress.py --check` PASS — no verdict changed, only the stamp.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 108b18688a15b3fc |
| Age of that measurement | 126 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9818** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **821** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 205 restamped row(s): 205 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-23T20:42:18 (46 h ago); gate watermark: 13 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.70%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## The txt

| | |
|:--|:--|
| Measured | **2026-12-25 21:25** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeT-25` |  | - | - | not recorded |
| `gateC-25` |  | - | - | not recorded |
| `defeA-25` |  | - | - | not recorded |
| `txtA-25` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 21:59 → running · 2h 36m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 85 |
| Longest silence | **73.8 min** — from 22:49:28, after `pending.py: reading the pending gate` |
| Silences over 2 min | 9 |
| Time with no tool call | **141 min of 154 = 91%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **22 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **2h 01m** | `###################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 1 distinct beat(s) that matched no phase. They said:

- `closing out: report committed, 13 frozen rows still owed so the slot stays held`

## What remains

- 13 frozen rows still open: annotation, chars-missing, column, encoding, field, font, table, audit,
  colour, header-footer, image, margin (now 4/10), stamp.
- The margin border-inset family is exhausted: `sz >= 8` landed (the only lever that ever gained a
  check), `sz 1-7` with the guard measured inert in Google.
- One row (`two-tables-stacked-with-no-gap`) is still off the tree engine — its bytes changed
  between the two builds and it needs a real Google render.
- Rows closed this run: none. Patches in hand: 1 (the sz 1-7 guarded subtraction), landed 0.
- Sub-agents deployed: 2 (truthnow-vs-byte-rule audit; margin group Google-failing documents).

## Sub-agents, and what each found

1. **truthnow vs the byte rule** — `truthnow.derive()` counts a row clean only when its engine stamp
   equals the tree's; the 28 clean rows all carry a `docxml` equal to the hash this build emits and
   `gverify._record_current()` returns True for all 28. OWNERSHIP 4b/4s makes those verdicts true of
   this engine; the cure is the byte proof, which this run then ran.
2. **margin group Google-failing documents** — 44 of 244 records fail `47_margins` and/or
   `42_justification_edges`; 17 of those carry left cell borders of `w:sz` 1-7 on the repo copies. That
   prediction was then tested: the sz 1-7 arm moved 79 documents and cleared nothing in Google.
