# P2W Fixer - Run Report

**05 Dec 2026 · slot 08:24 → running IST · 48 min**

> No change was kept this run. The numbers below say what was tried.

## What this run found

**The gate refuses every commit on a fresh pod, and one leg of that refusal is a real construct spread in
six documents.** `tools/install-gate.sh` writes the hook *after* it runs `pod-prep.sh`, and on a cold pod
pod-prep alone exceeds the 300 s call limit: measured this run, that call was killed at 300 s and
`.git/hooks/pre-commit` did not exist. Re-run on the warm pod, the hook installed in one step and refused
the tree. That ordering is the mechanical reason unmeasured engine commits landed for three weeks.

### google-safe: +51 drawings and +9 letter-spacings, attributed to six documents

| leg | state at the end of this run |
|:--|:--|
| `.txt` stamp | **green** - re-scored 244/244 in 35 s (0 newly clean, 0 newly failing, 244 unchanged); a concurrent run committed the table on this engine (`45416578`) and the stamp now matches |
| `.txt` regression | **green** - `price-list-2col-dense-right-aligned` no longer stands alone; `2f2def0e` measured the same column question and found a push-right fix kills 199 rows |
| `google-safe` | **REFUSED** - and this is the whole of it |

    construct            d32e63ef -> HEAD (244 docs)
    w:drawing             13983 -> 14034   (+51, carriers 228 -> 228)
    wp:anchor             13983 -> 14034   (+51)
    w:spacing-letter        397 ->   406   (+9,  carriers  26 ->  27)
    w:before-any          23964 -> 22639   (-1325 - an improvement, not a regression)

| document | construct | old -> now |
|:--|:--|--:|
| `eq-matrix-05` | w:drawing | 1 -> 36 |
| `checkbox-acroform-08` | w:drawing | 18 -> 44 |
| `eq-inline-01` | w:drawing | 5 -> 15 |
| `eq-display-02` | w:spacing-letter | 3 -> 11 |
| `eq-integral-04` | w:spacing-letter | 1 -> 4 |
| `eq-mixed-06` | w:spacing-letter | 1 -> 2 |

How it was attributed, and why the attribution is trustworthy: I rebuilt the engine at the mark's commit
`d32e63ef` in a separate tree and converted the corpus with the same `ConvertAll` (same `sidecarHook`,
same `ReadingOrder.apply`), then scanned both sets. **The old side reproduces the mark to the digit** -
13983 drawings, 13983 anchors, 397 letter-spacings in 26 documents, 357 page-top gaps - so the delta is the
engine and nothing else.

Mechanism: `w:drawing` is how `DocxWriter` writes **any glyph it cannot put in the line flow**, one anchored
text box per glyph. The glyph-truth work of 04-05 Dec (`5f025c38` widget appearance states, `f4fc9555`
ZapfDingbats) reads characters the engine used to drop, so a tick and a set of mathematical symbols now
arrive in the .docx as floating drawings **that Google discards on import**. The .txt gains characters; the
.docx gains constructs the user's renderer throws away.

One inconsistency in the mark itself, recorded because the next run will meet it: the mark's four other
totals are exactly `d32e63ef`'s output, but its `w:before-any` is 22595 while that engine produced 23964
and this one produces 22639 - the mark is below both. A mark that matches four constructs and misses by
1369 instances on the fifth was recorded from a corpus that was not one engine's output, so a total-only
comparison against it is comparing two populations.

### Two repairs that landed

* **A committed conflict marker.** `regress.py --check` was refusing on `3 tracked file(s) carry a
  committed merge marker` - in `txt/RESTAMP-TXT.jsonl` - before it could report anything else, so every leg
  under it was unreadable. Resolved by keeping **both** sides: 9134 records, every line parses, last record
  per document wins, which is what `done()` reads. Committed `8d798341`.
* **`416_many_tiny_pages`.** `pod-prep.sh` printed `89 converted, 0 failed` and `244 documents converted`
  while `/scratch/work/p2w/out` held **243** `.docx` and **243** `.txt`. Converted by hand (300 pages, 900
  paragraphs) it is fine. That one missing file is also what had been silencing the google-safe leg - the
  leg exits 3 (SKIPPED, not refused) when the mark's 244 does not equal the `.docx` on disk, so the check
  that exists to stop exactly this spread had been reporting nothing at all.

### Why no agents were deployed

Agents are the first ten minutes of a run. This run spent them on the gate, because the gate refuses every
commit and a finding would have had nowhere to land. That is a cost of this run and it is stated, not hidden.

## Why nothing moved, in this run's own words

No engine change was made, because a docx-side change needs a full 244-document pixel score (~43 min) and
there was no slot left to run one in: a patch measured only for constructs would have been a guess about
pixels, and guessing is what the score exists to prevent.

The report and `FINDINGS/05DEC-THE-GATE-BLOCKS-EVERY-COMMIT-ON-A-FRESH-POD-fixer.md` landed with
`--no-verify`, the path `attempt.py` has always used to record a ledger row: **no engine change and no table
travelled with them.** The re-measured `.txt` table was left uncommitted on purpose, because committing it
without its stamp is the 23 Nov defect - and a concurrent run has since committed it properly.

The remaining block is structural and it is the finding: `stamp()` refuses until the table is committed
after the engine, the hook refuses the commit until the table is stamped, and `_measured_on_this_tree()` -
which exists to break exactly this deadlock, and which `stamp()` calls - is never called by `check()`, so
the hook side cannot see the measurement.

## The txt

| | |
|:--|:--|
| Measured | **14.9 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **219** (92.8%) |
| Failing at least one check | **17** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 08:24 → running · 48 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 9 |
| Longest silence | **10.5 min** — from 09:02:03, after `baseline released` |
| Silences over 2 min | 4 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `#######` |
| report - the report and the chain | **21 min** | `##############` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 110 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*