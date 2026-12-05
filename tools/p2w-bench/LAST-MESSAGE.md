# P2W Fixer - Run Report

**05 Dec 2026 · slot 19:21 → running IST · 14 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **9671** of 10283 (94.0%) on 236 documents |
| Check-instances still failing | **612** |
| Kept attempts vs documents clean | **1** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - .txt age: measured 7.2 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  219 clean of 236 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  221 clean of 236 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (57 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

The queue item was the `.txt` position defect: `MASTER-HANDOFF` item 7 and the findings written on 05 Dec say the
page advances 6.88 pt per character while the writer's cell is 3.60, so words inside a line drift left,
and the fix is to place each word at `round((wordX - lineX) / charW)`. Five attempts have gone into it.

I asked the brief's question first - **if this works, which documents become CLEAN?** - and answered it
by measuring the whole `.txt` leg in one pass: 244 documents through `verify_txt.py`, 8 workers, the
corpus already converted on this engine.

**`t02_position` - the check that measures a line's x as its leading spaces - fails on ZERO documents**,
and on the three I looked at it reports 100 % of its pairs inside tolerance under a ruler it FITS from
the `.txt` itself. The `.txt` line starts are exactly `round(x / R)` for one R per document.

So the displacement those findings describe is real but it is **inside** the line, and no check pairs a
word inside a line with the x the page drew it at. A word-placement patch would change no verdict on
any of the 244 documents. That is why five attempts in a row produced "nothing moved", and it is why I
did not spend a sixth.

The one instrument that does compare word columns is `tools/p2w-bench/txt-position.py`, and its own
header says its 212-of-213 FAIL is measuring its own ruler. Two of its defects were real and are now
fixed: it took a **mode** instead of the writer's **weighted median** (half-point buckets, weighted by
trimmed line length), and it read a word's **bbox height** as its font size. It also carried a
`left_edge` origin correction that was computed, never used, and asserted something false about
`TxtWriter.column`. Repaired, it still fails 19 of 20 documents - which is the honest answer: both
instruments are right about different quantities.

**The real work list.** The failing documents are two clusters and nothing else: the **Indic-script**
documents (`script-*`, t07 on all seven, t01 on five) and the **equation** documents (`eq-*`, t07 on all
four, t12 on all four), plus the two account-opening forms (t06 + t09) and `legal-pleading-us-02` (t08).
The smallest miss in the corpus is `script-tamil-01`: **t07 source=758, txt=756 - two symbols short**.
Two causes would take most of the fifteen, and t07_symbol_counts is the check that pays.

**What I now know that I did not know before.** The `.txt` leg is not a position problem, it is an
Indic-and-equation symbol problem. And a defect with no check is not work, it is a finding: writing the
check (t14, pairing each word inside a line with `round(x / R)` using the R that t02 already fits) is
what makes the placement patch landable.

**State left behind.** Engine untouched at `ef0f3dc7`, corpus untouched, `regress.py --check` PASS.
Committed: `FINDINGS/TXT-POSITION-IS-UNCHARGED-AND-THE-RULER-LEAD-CANNOT-MOVE-A-CHECK-05DEC-relay.md`
and `tools/p2w-bench/txt-position.py` (ruler repaired, header corrected). Not landed: the
word-placement patch - unmeasurable until a check charges it.

## The txt

| | |
|:--|:--|
| Measured | **7.2 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **221** (93.6%) |
| Failing at least one check | **15** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 12 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 19:21 → running · 14 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 25 |
| Longest silence | **4.4 min** — from 19:30:24, after `full-corpus verify_txt sweep, 8 workers` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `######` |
| build - compiling the engine | **4 min** | `##############` |
| other - not attributed to a tool | **0 min** | `##` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `relay: gate check`
- `baseline verify_txt on 6 docs`
- `full-corpus verify_txt sweep, 8 workers`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 109 item(s) you can close - run pending.py and take them in its order before the class below. gate: give GOOGLE-SAFE-MARK.json per-document carrier counts, then attribute the +51 w:drawing / +44 w:before-any / +9 w:spacing-letter that three PdfToWord commits (5f025c38, f4fc9555, 2f2def0e) added after the 04 Dec mark - no commit can pass until it is attributed or fixed

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
