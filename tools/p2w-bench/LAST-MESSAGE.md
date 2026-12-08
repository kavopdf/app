# P2W Fixer - Run Report

**08 Dec 2026 · slot 17:48 → running IST · 1 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **6** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **10** documents - one class fix finishes each outright |
| 2 checks from clean | 6 documents |
| 3 or more | 53 documents |

## Progress

| Check-instances passing | **506** of 581 (87.1%) on 13 documents |
| Check-instances still failing | **75** |
| Kept attempts vs documents clean | **8** classes with a kept attempt, **6** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 6 were scored on the full 47-check set; the other 6 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - run window: RUN.json says this run began at 17:48 vs TIMELINE.jsonl records the claim at 17:15, so the window was reset and the duration is short; charter: FIXER-BRIEF says: today       0 clean of 54 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       6 clean of 75 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **63** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+13.97%** — mean 6.71 → 5.78 |
| Regressions | **62** (a rise over 0.05 on share5) — price-list-2col-dense-right-aligned, salary-slip-factory-wages, 360_restaurant_menu |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **13** re-measured on this engine - **62** of the 75 scored are still on an older engine, and **6** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **2** run(s) for the 62 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **169** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 31 clear — 31 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 17:46 | **reverted** | 0/1 | attempt 4 of 5: cell-fill share bound 25%->20% moved no document; the doc's own cells carry deficits 60/74/80 tw - the whole load-bearing range of the construct. The rise is 33863086's fill, and with |
| 17:47 | **reverted** | 1/1 | fill guard forced false, built: 10.73 -> 4.49, its 15 Nov baseline exactly. So 33863086's fill is this row's sole cause. Not a patch: fill-deleted is the known 43-improved/9-worse corpus table, refuse |
| 17:48 | **reverted** | 1/1 | rung off on hRule=atLeast rows: this document 5.90 -> 0.00 (CLEAN) in the whole-corpus build; the corpus was 38 better / 11 worse so the patch was refused and kept on branch fixer/rung-atleast-08dec. |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
>
>
> ## What this run did
>
> **One engine revert landed: `7fe79a039` — *engine: revert the auto-page construct - it cost 92 documents, not zero*.**
>
> `6fc88ecea`, committed this morning at 09:10 UTC, rewrote a page in the auto line construct whenever its geometric test predicted a Google-side overrun. It claimed **"share5 moved: 0 of 243"** and **"regress.py --check: PASS"**. Both are false on the tree it landed in. Measured with every document rebuilt (`--force`, 244 converted / 243 scored): **92 documents worse** than the published table, 14 better, and **34 worse than the 15 Nov baseline**. After the revert: **1 worse** (justified, and not this diff), **2 better**.
>
> Same pod, same source, one document at a time, three engines:
>
> | document | at `df05af71e` | at `6fc88ecea` | now |
> |---|---:|---:|---:|
> | `12_stamp_across_page_break` | 0.04 | 77.34 | **0.04** |
> | `78_mixed_english_devanagari_line` | 1.73 | 77.60 | **1.73** |
> | `70_magazine_drop_cap_photo_caption` | 1.16 | 74.03 | **1.16** |
> | `365_recipe_card` | 13.84 | 14.75 | **13.84** |
>
> A 21.6 pt rigid shift: the auto construct lays every flow line at `LINE_FACTOR` instead of the hairline, so a page rewritten for an overrun LibreOffice never had drops two lines and takes the rest of the document with it.
>
>
> The docx fingerprint does move for a `DocxWriter.java` change, so the fingerprint was not the hole. The hole is the staleness test: `p2w` compares each `.docx` mtime against the **compiled class**, and the class the previous run had already built was newer than the `.docx` it was about to describe. The corpus was never reconverted, so 121 rewritten documents were scored on output written by the engine before them — a `DocxWriter` change measured that way reports zero movement by construction.
>
> The same trap caught this run twice: two corpus runs came back in 50 s claiming `243/243` on a tree that had converted nothing. What works, and is now in the commit message: touch the engine, rebuild, `--force`, then confirm that a document the change *should* move actually moved before believing a zero.
>
>
> | # | Patch | Verdict |
> |---|---|---|
> | A | `rungRepairs()` must test the **declaration** (`rowHeightTw > pitchTw`), not Google's staircase, so the 0.5 pt row rung stops firing where the row already equals the pitch | **Built and measured, refused.** `365_recipe_card` 14.75 → **4.63** on that document alone, but the corpus put **92 documents worse** — measured on top of `6fc88ecea`, which was itself costing 92. Not attributable, not landed, and not disproved: it needs one clean measurement on today's base |
> | B | Revert `6fc88ecea`'s auto-page construct | **LANDED** — `7fe79a039` |
>
>
> | | |
> |---|---|
> | Rows closed on `pending.py` | **0** — 259 still open; this run restored documents to the scores the table already claimed, it did not close a pending row |
> | Attempts | **2** — A on `regression:365_recipe_card`, B on `00_page_count` (kept) |
> | Skipped | **0** new; the 13 already-skipped rows stay skipped |
> | Documents moved | **92** back to their published score, **1** worse, **2** better |
> | `.docx` documents that became CLEAN | **0** |
> | `.txt` documents that became CLEAN | **0** — no `.txt` byte changed; md5-identical between `6fc88ecea` and this tree on two of the documents the txt gate names |
> | Clean (share5 ≤ 1.0) | **127** of 243 — unchanged, because the revert restores what the table already claimed |
> | Structure count | **27 failing** of 244 measured — `t15_page_width` 22, `t16_columns` 5, `t18_structure` 2 |
> | Gaps vs `RANKING-BASELINE.csv` (15 Nov) | **64 worse · 68 better · 111 unchanged** of 243 |
> | `regress-txt-gate.sh` | **FAILS identically at HEAD, before and after this commit** — the `.txt` output is byte-identical, so this commit cannot have caused it |
> | `regress.py --check` | **PASS** — nothing worse in either format, table matches this engine |
>
>
> `Prakashan_Print_Fidelity_Handbook` 85.40 → 100.00. It is not this diff: it measures 100.00 on `6fc88ecea`, on its parent `df05af71e` and on this tree. Every engine this pod builds renders **11 pages for a 10-page source** and the tail cascades. 85.40 was a measurement of output this pod does not reproduce; the document is 98.19 in the 15 Nov baseline already. The reason is written into `DEBT-JUSTIFIED.json` rather than left blank.
>
>
> The construct was right for Google: `19_hanging_indent_txtpos` went 2 pages refused → **42/42**, `41_coloured_headings` 36/42 → **41/42**. Its **discriminator** is wrong — it fires on pages whose predicted Google overrun never turns a page. That is the next attempt: same construct, a test that only rewrites a page that actually spills, measured on today's clean base. Patch A waits on the same base, where `365_recipe_card` has 13.84 to give back.
>
> Accounts share 12% of their significant words - a different account (the cut is 50%).
>
> Accounts share 77% of their significant words - **the same blocker, named twice** (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **30 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 17:48 → running · 1 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 6 |
| Silences over 2 min | 0 |
| Time with no tool call | **0 min of 0 = 0%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `itr-computation-with-slab-table` | 68.82 | 17.08 | -51.74 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |
| `two-tables-stacked-with-no-gap` | 17.20 | 0.77 | -16.43 | page count did not match |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 281 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
# What the 17:15 run actually did


## The patches that were in hand

| # | patch | measured | landed |
|--:|:--|:--|:--|
| 1 | cell fill bound: a quarter of the row -> a fifth (`deficitTw * 5 <= rowHeightTw`) | 5 documents, **not one moved** | no — refuted |
| 2 | pay the row's shortfall with a zero-width spacer paragraph instead of moving the text | 1 document, **2.22** against a 2.19 baseline | no — never built into the engine |
| 3 | **rung off on `hRule="atLeast"` rows** (`DocxWriter:7175`) | **whole corpus: 38 better, 11 worse, 0 page counts changed** | no — gate refused |

Patch 3 is the run's real work and it is on branch **`fixer/rung-atleast-08dec`** with the table it
measured, because the brief is explicit that a measured patch which cannot land must not be lost.

## Why patch 3 is refused, in one line

`regress.py --check` refuses on `script-gujarati-04` 0.05 -> 0.38 (one document moves the debt, not
justified in the commit). Eleven documents rise in total; the two it costs most are
`itr-computation-with-slab-table` 17.08 -> 39.87 and `71_invoice_space_aligned_no_rules` 14.32 -> 25.27.

## What it buys, if the eleven are ever separated

`salary-slip-factory-wages` 35.15 -> 0.73, `marksheet-university-consolidated` 27.14 -> 0.64,
`mobile-bill` 20.22 -> 1.55, `41_coloured_headings_white_bg` 14.14 -> 0.00, `365_recipe_card`
13.84 -> 0.02, `56_table_indented_from_margin` 7.82 -> 0.00, `10_stamp_as_image` 5.90 -> 0.00,
`311_fir_police_form` 5.59 -> 0.00. **38 documents better for 11 worse**, and no page count moved
anywhere in the corpus.

## The Google measurement that made the patch worth building

Three arms of `326_itr_computation` through Drive — upload, convert to a Google Doc, export the PDF —
with every row's `w:trHeight` raised by 0, 10 and 100 twips:

```
arm A  290 / 280 tw   38 baselines   first 19.96   last 711.47
arm B  300 / 290 tw   38 baselines   first 19.96   last 711.47
arm C  390 / 380 tw   38 baselines   first 19.96   last 711.47
```

Identical to the hundredth. A hundred twips is two buckets of the `laidTw` staircase and it moved
nothing: on an `hRule="atLeast"` row Google lays the row at its own content height (20.52 pt) and
ignores the declaration (14.5 pt) entirely. LibreOffice honours it, so the rung is 0.5 pt short per row
and accumulates to the foot of the table — **-4.02 pt measured on that document**. The rung pays for a
renderer behaviour that does not exist.

The three probe Docs were trashed by exact file id; nothing was left in the Drive root.

## The rows this run touched

`pending.py` row 1, `35_four_typefaces_one_page` (9.10 against a 2.19 baseline), and row 2,
`33_sans_nondefault_body` (10.73 against 4.49). Both are the single-line cell fill of `33863086` and
nothing else — with the fill off they land on their baselines to the hundredth, as do
`02_stamp_rotated_15deg_upleft` (3.68 -> 0.00) and `374_org_chart` (8.84 -> 5.92). **3 attempts
recorded; none of the rows closed, and nothing landed.**

Row 1 is not a threshold problem and must not be attempted as one again: its own cells carry deficits
60, 74 and 80 tw, which is the whole load-bearing range of the construct, so any bound that excludes
this document also drops a fill another document needs. That is now three independent refutations
(48 tw, 60–80 tw, share of row).

## Attempts

3 — `35_four_typefaces_one_page` (the share bound, 0 of 1 moved), `33_sans_nondefault_body` (the fill
off, 1 of 1 moved to its baseline) and `10_stamp_as_image` (the rung off, 1 of 1 moved to 0.00 CLEAN).
The third was measured inside the whole-corpus build the gate then refused.

## What the next run should do

1. **Do not tune the cell fill.** It is 43 documents of damage to buy 9, and the 9 are not a row
   defect — they are cumulative page drift the fill cancels by accident (`326_itr_computation` reads
   -4.02 pt at the foot and -0.50 pt at the head with the fill off).
2. **Work the rung instead.** It is 38 documents for 11, it is one line, and the eleven all keep their
   page count — so the discriminator is a placement test, not a page-fit test. `itr-computation-with-slab-table`
   and `71_invoice_space_aligned_no_rules` are the two to read first. The guard the tree already has,
   `rungRepairs`, was tried and does not separate them (measured: 326_itr 2.38, mobile-bill 6.39,
   itr 45.85, 71_invoice 14.32) — do not retry it.
3. `mobile-bill` is the rung's own founding document and removing the rung takes it 20.22 -> 1.55.
   The construct's own evidence argues for its removal.
4. `10_stamp_as_image` (row 3) is **not** the fill — it reads 5.90 with the fill off — but it **is**
   the rung: 5.90 -> **0.00, CLEAN** with the rung off. It is the cheapest document in the corpus to
   finish, and the rung patch already finishes it.
