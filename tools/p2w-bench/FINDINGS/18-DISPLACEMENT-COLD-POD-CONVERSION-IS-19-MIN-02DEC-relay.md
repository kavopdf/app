# A cold pod converts the corpus in ~19 minutes, not 2 — and that is the whole reason a patch cannot be A/B'd in one slot

**02 Dec 2026, relay/fixer slot 20:23.** HEAD `2e6698f5` (engine `2d7332b40254490c`);
cellbox patch `patches/18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC.patch`, patched engine `ffff788a45e8e14f`.

## Why this was measured

`FINDINGS/18-DISPLACEMENT-CELLBOX-MOVES-67-DOCUMENTS-NOT-A-HANDFUL-02DEC-fixer.md` (18:56) says the
revert/apply cycle is affordable: "Both directions were converted to completion (214/214, `-j 4`,
1.2-2.0 min each)". Every plan since then - the handoff's "build HEAD, corpus-convert --ensure, score only
the twelve" - rests on that number. It is a **warm-pod** number. On a pod that has just cloned the repo
and built the engine, it is wrong by an order of magnitude, and the difference is the slot.

## The measurement

| step | command | result |
|:--|:--|:--|
| applies | `git apply .../18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC.patch` | clean on today's HEAD |
| builds | `tools/p2w-bench/build-engine.sh` | `engine built - ConvertAll ready (39s)` |
| converts | `corpus-convert.py --ensure -j 4`, one 290 s call | **54 of 214** on `ffff788a` — `resuming` |
| converts | same call again, 280 s | still resuming; 54 of 214 done in the first call |

54 documents in ~280 s is **5.2 s/document** at `-j 4`, so the full 214 is **~19 minutes of conversion
alone**, before a single document is scored. The 18:56 finding's 1.2-2.0 min was measured against a cache
that already held every `.docx`; the pod it was measured on had been converting all day.

The engine is not the slow part: it builds in **39 s**. The cost is `soffice`-free but I/O- and
JVM-startup-bound at four workers on this pod's CPU share, and it is paid **twice** for an A/B
(HEAD, then patched).

## The arithmetic this changes

| step | cost |
|:--|--:|
| build | 0.7 min |
| convert, 214 docs, cold, `-j 4` | **19 min** |
| score, 213 docs at 13.8 s/doc | **49 min** |
| **one side of an A/B** | **68.8 min** |
| **an A/B with both sides** | **137.6 min** |
| the same A/B on the 20 solo documents (both sides) | **14.1 min** |

One side plus a 10-minute report is 78.8 min and *does* fit in a 90-minute slot - but one side is not an
A/B: the baseline table in the repo was scored on another pod, and comparing a patched score to it
conflates the patch with the pod. **Both sides is 137.6 min, and that is what does not fit.** That is the
mechanical reason the cellbox patch - gate-clean on its content legs, applying to today's tree, worth up to
20 solo `18_displacement` documents - has not landed in four slots. It is not a shortage of evidence, and
it is not the score pass: it is that the conversion was scoped to 214 documents when the question is about
20. (Arithmetic re-checked independently in this run; conversion 5.37 s/doc, scoring 13.8 s/doc.)

## What is left in place for the next run

The patched engine was built and **19 of the 20 solo-`18_displacement` documents were converted on it**
before the slot ran out (`303_discharge_summary`, `306_clinical_protocol_synopsis`,
`320_balance_sheet_statutory`, `325_demat_holdings_statement`, `341_shipping_manifest`, `342_packing_list`,
`403_crossword_puzzle`, `70_magazine_drop_cap_photo_caption`, `71_invoice_space_aligned_no_rules`,
`72_bank_statement_no_rules_right_amounts`, `74_balance_sheet_indented_subitems`,
`bus-timetable-station-left-times-right`, `eway-bill`, `gst-invoice-3line-items`,
`landscape-page-inside-portrait-document`, `marksheet-university-consolidated`,
`price-list-2col-dense-right-aligned`, `table-with-no-header-row`, `two-tables-stacked-with-no-gap`).
`table-inside-two-column-page` did not convert inside the call.

**Those 19 `.docx` are pod-local and will be gone.** What survives is the instruction: convert the 20
solo documents **only**, not the corpus. The engine's ConvertAll takes a file list, and 20 documents at
5.2 s each is **~2 minutes**, not 19. The 18:56 finding converted all 214 to answer a question
("which documents does the patch move?") that the 20 solo documents already scope.

## What would prove this wrong

- A cold pod where `corpus-convert.py --ensure -j 4` finishes 214 documents inside one 290 s call.
  Measure `corpus-convert.py --status` before and after one call; it prints the count.
- The same 20-document Google A/B done in one slot, which requires converting 20 and not 214.
