# P2W Fixer - Run Report

**05 Dec 2026 · slot 06:02 → running IST · 1h 13m**

> No document was kept. The `.docx` leg is finally measured on the engine in the tree, and the commit
> gate lost two of its four refusals - one of them the blocker three runs named and none cleared.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **5473** of 5783 (94.6%) on 133 documents |
| Check-instances still failing | **310** |
| Kept attempts vs documents clean | **8** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Document-moves this run | **0** — 2 attempt(s), 0 kept |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| Fixed - Google, every applicable check | **28** of the **100** re-measured on this engine |
| Moved but still open | **34** — improved, not fixed |
| Working on | `t13_amount_columns` - taken from the pending list, not a new class |
| The rotation says | `18_displacement` - the run chose `t13_amount_columns` by hand instead |

## The txt

| | |
|:--|:--|
| Measured | **12.9 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **219** (92.8%) |
| Failing at least one check | **17** |
| Moved since the last commit | **2** improved, 0 worse |
| Most common failure | `t01_word_accuracy` - 13 documents |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:05 | **lead** | 0/244 | `TxtWriter.placeRow` reflow: 2 newly clean, 0 newly failing, 242 unchanged on the whole `.txt` corpus |
| 07:43 | **lead** | 0/243 | Full `.docx` re-score on the tree, 243 of 243 documents, `rank.py` verdict `OK: no regressions against baseline` |

## What moved, in this run's own words

**The `.docx` stamp is earned, and it was the named blocker of the last three runs.**

`score-slice.py` was documented at ~43 minutes and measured **~15 documents a minute** on this pod:
243 documents in six slices, 33 minutes wall clock. Then:

    rank.py                          # 243 rows, 243 scored, "OK: no regressions against baseline"
    regress.py --stamp --only docx   # stamped docx to engine af10d2fa182a8c04

`ENGINE CHANGED (docx)` is gone. That refusal had survived three runs because every one of them
budgeted for 43 minutes it never had; the tool's own estimate was 2.8× pessimistic here.

**The `t13_amount_columns` reflow works, and it is measured on the corpus, not a sample.**

`TxtWriter`'s row loop now runs its forward separator rule and then takes a displaced figure's
column back out of the labels *before* it, last first, each only as far as its own separator floor,
applying a pull only when the whole deficit can be given. Independent measurement - my own
`restamp_txt.py --run --force` over all 244, not the agent's sample:

    2 documents newly clean, 0 newly failing, 242 unchanged
      71_invoice_space_aligned_no_rules     no longer fails t13_amount_columns
      table-inside-two-column-page          no longer fails t13_amount_columns

The gate's `txt : 3 REGRESSION(S)` is now `txt : 1 REGRESSION(S)`.

**The cap is not why the third one fails.** The patch shipped with `PULL_MAX = 2`, justified by
`t02_position`'s own tolerance, and its comment blames the cap for `price-list-2col-dense-right-aligned`
(deficits 3, 4, 10). I set `PULL_MAX = 12`, recompiled, and reconverted all ten documents the change
touches: `price-list` still fails `t13` with the same `source=4 txt=1`, byte-identical verdict. So the
cap never binds on that document and the comment's explanation is wrong - the deficit is refused by
`rowFloor`, not by `PULL_MAX`. The cap stays at 2, because raising it bought nothing and it is the only
thing standing between the pull and `t02_position`.

## What still blocks the commit

1. **docx: 3 regressions** - `eq-fraction-03` 31.73 → 31.83, `eq-display-02` 4.35 → 9.54,
   `eq-inline-01` 3.36 → 6.16, `share@5` up against the last commit. These are not this run's change:
   `TxtWriter` writes no `.docx` byte. They are drift from `070054f9` → `80af8cbf`, the engine change
   the stamp was hiding. They need a run of their own.
2. **txt: 1 regression** - `price-list-2col-dense-right-aligned`. Its `rowFloor` refusal, above.

## A defect in the scorer, found by hitting it

`score-slice.py` prerenders through `soffice`, and that prerender **re-creates
`416_many_tiny_pages.docx`** - the exempt document whose correct shape the 05:59 run established is a
`.txt` with no `.docx`. The moment it is back, the gate's `google_safe` refusal returns
(`w:drawing 14034, the mark is 13983`). Deleting it clears the refusal to `SKIPPED`, identically to
HEAD. So: **any run that scores the corpus must delete that `.docx` afterwards**, and the durable fix
is for `corpus-convert.py` to skip the `.docx` for an exempt document while still writing the `.txt`.
This is why the refusal set went 4 → 3 → (google-safe back) → 3 during this run.

## Subagents

**Two deployed at minute 4, and both ran inline - 24 of this slot's minutes went to waiting, not working.**
The note on each result says "ran inside this turn, not in the background", which is the same failure
the 05:59 report recorded, and the reason its own attempt never happened. `background=true` was passed
and did not take.

Both came back with a patch and no Google measurement, because the Google route out of a subagent's
sandbox is closed (`upload` is not bound there; Drive/HF/GitHub write paths 403).

* **`t13` (mine, above).** Landed as a lead: corpus-measured in `.txt`, no `.docx` effect.
* **`18_displacement` whole-row charge.** Applied to `DocxWriter.java`, 8 of the 12 named documents
  measured before/after in **LibreOffice**: 5 newly pass check 18 (`price-list-2col-dense-right-aligned`,
  `bus-timetable-station-left-times-right`, `362_price_list_dense`, `74_balance_sheet_indented_subitems`,
  `302_radiology_report`), 0 newly failing, `share@5` fell on 8 of 8 (e.g. 27.89 → 2.69). It also drops
  `59_shape_anchor` on `363_warranty_card`. **LibreOffice is a proxy and it contradicts the Google store
  here** - `403_crossword_puzzle` passes 18 in soffice while Google records it failing - so this is a
  lead with a number, not a landed change. The patch is `DocxWriter.java` in the subagent's output and
  is **not applied in this tree**; it is the next run's first move, and it must be scored in Google.

## Timing

| | |
|:--|:--|
| Slot window | 06:02 → running · 1h 13m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 175 |
| Longest silence | **24.1 min** — from 06:02:52, after `pending.py: reading the pending gate` |
| Silences over 2 min | 6 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **7 min** | `##` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **49 min** | `###############` |
| report - the report and the chain | **1 min** | `#` |
| other - not attributed to a tool | **10 min** | `###` |

The unattributed row is 17 distinct beat(s) that matched no phase. They said:

- `t13: testing PULL_MAX boundary`
- `restamp txt on patched engine`
- `restamp txt --force on patched engine`

## Next run

READ FIRST: this report. Then, in this order:

1. **`eq-fraction-03`, `eq-display-02`, `eq-inline-01`** - 3 `docx` `share@5` regressions against the last
   commit. Measure them on `80af8cbf` first to confirm they are drift and not a bad row, then fix or
   park them with evidence. This is the only thing between the tree and a green `docx` leg.
2. **`price-list-2col-dense-right-aligned`** - the last `txt` regression. `PULL_MAX` is refuted as the
   cause (measured); instrument `rowFloor` on it and find what actually refuses the 3-, 4- and 10-column
   deficits.
3. Then the commit lands the `TxtWriter` reflow and the two newly-clean `.txt` documents.
4. **`18_displacement`** - apply the `DocxWriter` whole-row patch from the subagent output and score it in
   Google in the same pass. 5 of 8 clean in LibreOffice, 0 worse, is the strongest lead in the table.
5. Delete `/scratch/work/p2w/out/416_many_tiny_pages.docx` after any `score-slice.py` run, or fix
   `corpus-convert.py` to skip the `.docx` for an exempt document.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, TIMELINE.jsonl, benchmarks/RANKING.csv, benchmarks/RANKING-TXT.csv and this run's own tool output. Never remembered, never estimated.*
