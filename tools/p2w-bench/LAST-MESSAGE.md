# P2W Fixer - Run Report

**08 Dec 2026 · slot 01:18 → 01:50 IST · 31 min**

> The gate was shut at HEAD for every commit in this tree, and that was the first job. It is open now, on
> proof, and committed. Row 1 of `pending.py` then took three measured attempts and none of them landed -
> but the third moves eight documents and fails on exactly two, which is a sharper place to start than
> where the last run left it.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **4** documents - one class fix finishes each outright |
| 2 checks from clean | 3 documents |
| 3 or more | 46 documents |

## Progress

| Check-instances passing | **2021** of 2275 (88.8%) on 53 documents |
| Check-instances still failing | **254** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - subagents: 1 deployed vs no FINDINGS filename carries regrA-02 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       18 clean of 128 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       0 clean of 53 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **67** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+14.13%** — mean 6.71 → 5.77 |
| Regressions | **61** — price-list-2col-dense-right-aligned, salary-slip-factory-wages, 360_restaurant_menu |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **53** re-measured on this engine - **0** of the 53 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **191** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **42** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:price-list-2col-dense-right-aligned` by hand instead |

## The patch that landed, and the three that did not

**Landed - `0c53a524`, the google-safe construct census.** At HEAD, before any change of mine,
`regress.py --check` refused on the whole tree: `041122-Account_Opening_Form: w:before-any 1451 now, the
mark has 1272 for this document`. No run since 18:16 UTC could commit anything - engine change, finding or
report. The docx engine fingerprint is `08755fe5a1d35dd9` at `d8b3f356`, at `8778134f`, at `eb1e652d` and at
HEAD, and one engine cannot emit two carrier counts, so one of the marks was taken over `.docx` files
another engine wrote. `d8b3f356` recorded 1451 for that document and 139/172/34/57/74 for the five others
that moved; the later re-bases recorded 1272/189/204/38/80/76; the corpus rebuilt from the PDFs matches
`d8b3f356` on all six and the re-bases on none; 041122 converted twice more from its PDF gives 1451 both
times. Re-marked with that proof as the `--reason`, `w:before-any` 22625 -> 23124, `regress.py --check` PASS.

**In hand, all three on row 1** (`regression:price-list-2col-dense-right-aligned`, 2.69 on 15 Nov -> 27.89),
each measured by patching, building (37-39 s), converting the ten decisive documents from their PDFs (11 s)
and scoring them with `p2w.measure_doc` against `RANKING.csv`:

| attempt | change | price-list | 68_journal | 370 | verdict |
|--:|:--|--:|--:|--:|:--|
| 2 | `deficitTw <= 84` - the bound the last run costed | 27.89 -> 27.89 | 5.29 -> 5.29 | 7.63 -> 7.63 | buys 2.95 on 360 only; refuted |
| 3 | `deficitTw <= 78` | 27.89 -> 27.89 | 5.29 -> 5.29 | 7.63 -> **8.58** | strictly worse than 84; refuted |
| 4 | `deficitTw * 8 <= rowHeightTw` | 27.89 -> **6.67** | 5.29 -> **12.09** | 7.63 -> **8.58** | 8 of 10 improve, refused on two |

Attempt 4 also fixes `75_merged_header_cell_three_columns` (-19.15), `bus-timetable` (-11.13),
`marksheet` (-7.54), `79_inr` (-7.03), `35_four_typefaces` (-6.91), `360_restaurant_menu` (-6.40) and
`payslip` (-4.88). It cannot land: `68_journal_wide_table_spanning` needs that raise (+6.80 without it) and
`370_offer_letter` loses 0.95 whenever the raise is off at all. **The "78-89 tw separates them" argument is
dead** - 84 keeps both firing, 78 keeps both firing and adds 370, and the share that does fix price-list is
inside 68's band. No absolute bound separates them; the next attempt is a discriminator between 68 (7 rows x
7 cells, uniform `w:trHeight` 380) and the eight.

**Documents that became CLEAN this run: 0 `.docx` and 0 `.txt`.** The mark restoration unblocks every future
commit and changes no document's output; all three row-1 attempts were reverted. Three attempts, recorded
in `skip.py`'s ledger (4/5 against that row's id) and in the two findings below.

### The run before this one said

> The patch was in hand and it was measured: bounding `33863086`'s single-line-cell fill by an absolute
> shortfall instead of a quarter of the row makes 24 documents better and 2 worse on the full corpus. It was
> refused by `regress.py --check` on `68_journal_wide_table_spanning` (5.29 -> 12.09) and
> `370_offer_letter` (7.63 -> 8.58), so it was reverted and the measurement was committed instead.
>
> The reason 60 tw was the wrong bound is measured, not guessed: 68's triggered cells are 77 tw short, so a
> 60-tw bound switches off a raise that is load-bearing there, while 360's twenty cells are 90-98 tw short.
> The bound that separates them is 78-89 tw, and that is the next attempt.
>
> The other reason nothing landed is time: the corpus on the pod was rebuilt twice — once on the patched
> engine to measure the attempt, once back on the tree's engine so the gate could pass on the finding — and
> that is about forty minutes of a two-hour slot spent on conversion rather than on code.
>
> Before any of that, the gate was shut at HEAD for every commit in this tree, including reports: the
> construct census was recorded on engine `7937e17c` while the tree is `08755fe5`. That was reopened on
> proof, not on assertion — both rising documents rebuilt twice on this engine and byte-identical to the
> corpus output — and committed as `d8b3f356`.

## The txt

| | |
|:--|:--|
| Measured | **2.8 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `regrA-02` | bisect which commit moved share5 34.43->50.18 and 41 | 22:53 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 01:18 → 01:50 · 31 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 4 |
| Silences over 2 min | 0 |
| Time with no tool call | **0 min of 0 = 0%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| fix - diagnose and change the engine | **24 min** | `######################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `itr-computation-with-slab-table` | 68.82 | 17.16 | -51.66 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |
| `two-tables-stacked-with-no-gap` | 17.20 | 0.77 | -16.43 | page count did not match |

## Next run

FINDINGS this run: `FINDINGS/GATE-SHUT-BY-A-MIXED-MARK-SIX-DOCUMENTS-08DEC-relay.md` and `FINDINGS/ROW1-THREE-ATTEMPTS-ABSOLUTE-BOUND-REFUTED-SHARE-IS-THE-LEVER-08DEC-relay.md`. Do not re-run an absolute bound in the 60-90 tw range - 60, 78 and 84 are all measured now. Row 1 has 3 of its 5 attempts spent.


READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 281 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
