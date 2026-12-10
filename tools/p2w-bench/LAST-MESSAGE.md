# P2W Fixer — 10 Dec 2026 · slot 13:00 -> 13:16 IST

Hard rule 0 held the whole run: `gverify.py --report` read **57 refused** at the end and never reached
zero, so no regression row, no defect-group, no txt class and no new class was touched. Every minute
went to `[page-count]`.

## Clean count — Google, the only number that counts

| | |
|---|---:|
| Documents clean in Google, engine `6e8d25367905235e` | **0** of 60 verified |
| **Refused (page count)** | **57** |
| Scored, failing at least one check | 3 |

Start of run: 59 refused. End: **57**. Both read off `gverify.py --report`.

## Patches in hand, and what landed

**Nothing was in hand at 13:00.** Two commits landed, both record and measurement, **no engine change**:

- `84af73d0f` — 59 refused documents re-measured in Google, a real Drive round trip each
  (upload → Google Doc → PDF export → `--collect`), 118 MCP calls.
- `8e90da1dc` — the FINDINGS file, the attempt ledger, and a `ROUND.json` marker kept from a stash pop,
  resolved and valid.

## Documents that moved

| document | before | after |
|:--|:--|:--|
| `13_stamp_non_english` | REFUSED | **34/42** — left the class |
| `text-held-twice-shadow-text` | REFUSED | **42/47** — left the class |
| 57 others | REFUSED | REFUSED, unchanged |

**docx became clean this run: 0** — `gverify.py --report` reads 0 pass every check offered, **57
refused**. **txt became clean this run: 0** — no `TxtWriter` byte changed. **2 documents left the
refused class**, which is the movement hard rule 0 asks for.

## Attempts

| row | attempts | what it was | outcome |
|:--|--:|:--|:--|
| `07_stamp_over_table` (`[page-count]`, 1 of 5) | 1 | add `ctx.cellGrowTw` to the page-rewrite trigger — accumulated by `table()`, never read by the break test | **reverted**, measured |

Built (`build-engine.sh`, 7 s), ran `ConvertOne -Dp2w.debugFlow=1 320_balance_sheet_statutory`: **no
`FOOTERGAP`/`AUTOSCOPE` line printed**, so the trigger still did not fire and cell growth is not what
puts that page over. Reverted; tree rebuilt; fingerprint verified back to `6e8d25367905235e`.
**Skipped: 0.**

## What the 57 actually are — the reading this run changes

Summing the **emitted** page (`w:before` + `w:line` + `w:trHeight`, exactly what `spacingTw()` sums)
against the page's own budget (`pgSz w:h` minus `pgMar w:top`):

| document | emitted | budget | over |
|:--|--:|--:|--:|
| `07_stamp_over_table` | 50147 | 15923 | +34224 (1711 pt) |
| `360_restaurant_menu` | 38101 | 15648 | +22453 (1123 pt) |
| `325_demat_holdings_statement` | 29268 | 16488 | +12780 (639 pt) |
| `363_warranty_card` | 28844 | 15934 | +12910 (646 pt) |
| `320_balance_sheet_statutory` | 27792 | 16288 | +11504 (575 pt) |

The writer knows these pages are over — `writtenTw > pageBudgetTw` by 575 to 1711 pt — and emits them
anyway; the squeeze ladder leaves the residue and Google answers with a second sheet carrying 1
drawing and 0–47 words. The footer shave cannot close this class: it removes at most the last
paragraph's gap (6078–8831 twips here) against an overrun of 11504–34224. The 07:51 run's reading —
"a trailing footer line" — is right about the shape and wrong about the size.

## Rows, and the regression check

Rows closed this run: **0**. Attempts recorded: **1** (reverted). Pending: **230** (129 closeable by a
patch, 93 blocked on a measurement, 26 with no verdict; 7 skipped by the skip rule). Structure count
(txt): **28 failing of 244 measured** (`STRUCTURE-LAST.json`).

`regress.py --check`: **PASS, both formats, nothing got worse, and the table matches this engine**, on
every commit of this run. `txt-gate` untouched; no `.txt` byte can move from this run and none did.

## Per-document share5 against `RANKING-BASELINE.csv`

244 compared, **173 differ by more than 0.05 — 131 worse, 42 better** — worst
`legal-indian-court-03` 0.01 → 94.04 and `newsletter-3col-header-footer` 3.45 → 90.37. **This is not
this run:** no engine byte changed, the gate's own `--check` passes on the tree, and it is the stale
published table the 06:15 relay already documented (136 differ / 55 crossing the frozen level on the
same tree). It is here because the report is checked against tools, not because a document moved.

## Run length

Started 12:59 IST, report written 14:05 IST — **66 minutes**.

## What the next `[page-count]` run should test

Not a gap shave. The question is **why the squeeze ladder stops**: on `07_stamp_over_table` the page is
3.1× its budget, so a uniform scale of 0.32 is needed and the floor forbids it. Whether a page that far
over is a squeeze problem or a *content-placement* problem — 88 paragraphs whose gaps sum to 19557
twips on an 842 pt sheet means the writer draws the page's content in far larger gaps than the PDF did
— is the measurement to take next.

## The txt

| | |
|:--|:--|
| Measured | **12 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 13:00 → 13:16 · 16 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 51 |
| Longest silence | **4.7 min** — from 13:02:38, after `corpus-slice: 16 of 16 converted` |
| Silences over 2 min | 3 |
| Time with no tool call | **11 min of 16 = 69%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `###` |
| build - compiling the engine | **6 min** | `########` |
| fix - diagnose and change the engine | **2 min** | `####` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **4 min** | `######` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `page-count: re-measuring 59 refused docs in Google on engine 6e8d253`
- `07_stamp_over_table -> reverted`
- `fixer released (forced)`
