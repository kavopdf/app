# P2W Fixer — Run Report

**26 Dec 2026 · slot 21:59 → 22:33 IST · 33 min**

(this is `report.py`'s header for the slot record it reads; THIS run began at 00:10 IST, claimed
the fixer slot at 00:14 IST, and was superseded at 01:02 IST when a concurrent fixer run
force-released the slot and a new claim was taken - see "Pipeline note" below)

## Stage

**STAGE B.** Google refused **0** of 244 and LibreOffice refused **0** of 244 on the page count
(`gverify.py --report`), so Stage A is closed and the gate is the frozen snapshot:
`snapshot.py` reads **68 frozen, 13 still open, 134 deferred**. `classpick.py` answers exit 3
`PENDING FIRST: 13 frozen row(s) still open`. No row closed this run.

## Two attempts, both measured and reverted

**1. `defect-group-big:margin` attempt 4/10** — the sz<8 border-inset with a no-rewrap guard (the
arm the 25 Dec frozen-row audit ranked first). Engine `2f28c16f675650e8`, corpus converted
244/244, `word/document.xml` moved on **80 of 244** (the unguarded form moved 82).

| Google, all 80 changed | HEAD | arm |
|---|---:|---:|
| table-with-rotated-header | 42/47 | **43/47** (+`47_margins`) |
| table-with-merged-cells | 46/47 | **45/47** (lost `23_line_pitch`) |
| the other 78 | same | same |

    gained 1 check, lost 1, refused 0 -> 0.  REVERTED — a document got worse.

**2. `defect-group-big:table` attempt 5/10** — the v2 pre-table spacer (`w:line` = 1 twip,
`w:before` untouched) with the anchored-picture gate the 21 Dec finding named. Engine
`608635dfa8502275`, corpus converted 244/244, `word/document.xml` moved on **127 of 244**
(ungated: 138). All 127 measured in Google: **gained 11 checks, lost 13 checks, and 3 documents
newly page-count REFUSED** (`330_cad_drawing_sheet`, `344_customs_declaration`,
`406_passport_mrz_page`, 2 pages against 1).

    gained 11, lost 13, refused 0 -> 3.  REVERTED — refusals 0 -> 3 is forbidden outright.

Both reverted: source at HEAD `108b18688a15b3fc`, corpus reconverted 244/244 (0 documents differ
from HEAD's bytes), both stores restored to HEAD, `regress.py --check` PASS.

**Rows closed: 0. Patches in hand: 0. Landed: 0. Attempts: 2 (margin, table), 0 kept.**

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 108b18688a15b3fc |
| Age of that measurement | 156 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| **1 check from clean** | **45** documents |
| 2 checks from clean | 47 documents |
| 3 or more | 124 documents |

## Subagents — two deployed, both read-only, both returned

1. **23_line_pitch bucket-flip proof** — REFUTED the explanation this run had written into the
   margin finding: `pitch_pairs(src, gd)` pairs from the SOURCE side, the render-side bucket key is
   only the `bestn < 2` gate (verify_google.py:6641-6646), and with one paragraph per cell a 0.5 pt
   shift can drop at most ~1 of ~78 pairs. The finding was corrected in the same run: the loss
   mechanism is recorded as UNESTABLISHED, not guessed.
2. **Attempt-counter audit** — `ATTEMPTS.json` `defect-group-big:margin` is internally consistent
   (attempts 4, history 4) and under-counts by one; the `attempt 5/10` skip.py printed is a
   cross-tier total (skip.py:232-251, 474-481) summing `defect-group-big:margin` 4 +
   `defect-group:margin` 1. No counter malfunction.

## What the two attempts proved for the next run

* **margin**: the sz<8 extension is closed for this lever. The loss is NOT a re-wrap — 77
  paragraphs differ by 10 twips of `w:ind` and nothing else, in a 980-tw cell whose measure
  therefore GREW. What caused `23_line_pitch` to fall is not established.
* **table**: the anchored-picture gate is NOT the discriminator — 9 of the 13 losses are
  `59_shape_anchor` on pages the gate let through. The v2 spacer lever is closed.

## Pipeline note

A concurrent fixer run in the same hour built the same sz<8 margin idea (recorded 00:25 as its own
"ATTEMPT 4/10", 79 docs moved, Google 0 gained / 0 lost), force-released this slot, and a new fixer
claim was taken at 01:02 IST. This run's two records were rebased onto that history and pushed
(`2ff2943e5`, `bf40c5a0c`); this run did not release the slot because it no longer holds it.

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
| `bucket-flip proof` | is the 23_line_pitch column-bucket a check defect | yes | read-only | 87 s |
| `counter audit` | does the ATTEMPTS counter over/under-count | yes | read-only | 52 s |

## Timing

| | |
|:--|:--|
| Slot window | 21:59 → 22:33 · 33 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 68 |
| Longest silence | **10.9 min** — from 22:04:18, after `Stage B: reading the row-height code for the 247-tw below-bucket arm o` |
| Silences over 2 min | 4 |
| Time with no tool call | **22 min of 33 = 66%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

## Artifacts

    release   p2w-marginsz4-25dec (80 .docx)     release   p2w-tablespacer-v2gate-25dec (127 .docx)
    Google    gcheck --suffix msz4a - 80 measured, 0 unmeasured   gcheck --suffix tsv2a - 127 measured, 0 unmeasured
    ledger    defect-group-big:margin 4/10 reverted    ledger  defect-group-big:table 5/10 reverted
    findings  26DEC-MARGIN-SZ-LT-8-...-26DEC-fixer.md, 26DEC-TABLE-V2-SPACER-...-26DEC-fixer.md

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **16 min** | `#############` |
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `#########` |
