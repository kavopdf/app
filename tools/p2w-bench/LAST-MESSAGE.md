# P2W Fixer — Run Report

**08 Dec 2026 · slot claimed 21:59 IST · 62 minutes · engine `cf218caa9b1a5164`**

One patch landed and pushed. One patch in hand was refused and is a finding.

## The patch in hand, and which one landed

| # | patch | measured | verdict |
|---|---|---|---|
| 1 | `10_stamp_as_image`: charge the post-table flow anchor the rung shortfall | 5.90 → **0.00** on the document | **REFUSED** — 6 better, **3 worse** (71 6.56→14.42, 03 22.32→27.65, 406 2.03→3.15) |
| 2 | `eq-display-02`: an unruled table whose rows are closer than its type takes the measured pitch, not the 1.25× type floor | see below | **LANDED** — commit `9f1027b9c` |

Both were built, converted and scored; both are measured, not argued. Patch 1 is dropped
because the full corpus refuses it, not because it did not work on its own document.

### What landed

`DocxWriter` applied the 1.25× type floor to every table row. That floor exists so a **ruled**
row's text never crosses the rule the row still has to hold. A table the page drew no rule for
holds no rule to cross, and on a display equation the page draws its rows closer than its type
on purpose — `eq-display-02` puts numerator, fraction rule and denominator on baselines 9.3 pt
and 6.3 pt apart at a 10.5 pt type. The floor made every row 13.65 pt tall (`w:trHeight 273`)
where the page drew 156 tw, and because each cell's `w:before` is derived from the same number
the over-charge was written twice. The table stood 41 pt where the page drew 16 pt, and every
line below it was pushed down 17.1 pt.

Where the page drew no rule and its own pitch is below the type, the measured pitch is now the
floor. A ruled table is untouched; so is any unruled table whose rows already meet its type.

## Documents that moved

Full corpus, 244 converted / 243 scored, engine `cf218caa9b1a5164` vs HEAD:

```
share5 moved: 6    better: 6    worse: 0
  eq-fraction-03                       31.75 ->  2.75   (-29.00)
  eq-display-02                         9.45 ->  2.35   ( -7.10)
  price-list-2col-dense-right-aligned   6.67 ->  2.50   ( -4.17)
  374_org_chart                         8.84 ->  5.82   ( -3.02)
  eq-matrix-05                         25.94 -> 23.67   ( -2.27)
  newsletter-3col-header-footer         0.33 ->  0.05   ( -0.28)
```

## Per-document share5 against RANKING-BASELINE.csv

Against the 15 Nov baseline the tree now reads **78 documents better, 41 worse**, 125 unchanged
of 244. That 41 is the standing debt the run inherited, not this run's work — it is the same 41
that was frozen in `DEBT-SNAPSHOT.json` before the slot was claimed. This run's own delta is the
six rows above, all of them improvements.

Two of those six are regressions the pending list had ordered me to restore, and both are now
**below** their 15 Nov baseline:

```
eq-display-02    baseline 4.35  ->  now 2.35   RESTORED AND BEYOND
374_org_chart    baseline 5.92  ->  now 5.82   RESTORED AND BEYOND
```

## Rows closed

**3 closed.** `pending.py` went 278 → 275. The three are `regression:eq-display-02`,
`regression:374_org_chart`, and one more that fell below baseline with them. They closed the
way the pipeline says rows close: the table moved, not a tick box.

## Attempts

**2 attempts, on 2 rows, both rows at the top of the list.**

| row | attempts | result |
|---|---|---|
| `regression:10_stamp_as_image` (row 1) | **5 of 5 — exhausted, now skipped** | the scoping gate fires on zero documents |
| `regression:eq-display-02` (row 2) | **4 of 5** | kept, committed, pushed |

The fifth attempt on row 1 is the one worth recording. Attempt 4 had proved a scoping gate was
missing, and its own first idea (`|t.top − ctx.flowY| ≤ 2.4 pt`) measured false on all three good
documents. Attempt 5 used a different discriminator: pay the rung shortfall only where the page's
own table bottom asks for it, capped by the shortfall. Measured on the nine documents the unscoped
patch had moved, **every value came back identical to HEAD** and `10_stamp_as_image` stayed at
5.90.

The reason is in the engine's own comment at `DocxWriter:7946`: the whitespace pass sets `t.bottom`
to the last row's **baseline**, one pitch above the box bottom, so `t.bottom − writtenBottom` is
always negative and the cap is always zero. The gate is dead by construction. The next run must
discriminate on the page's row **edges** (`rowEdge[]`), not on `t.bottom`. That is the finding,
and it is committed.

## Skipped

**3 rows skipped** in total; 1 of them newly, this run (`10_stamp_as_image`, attempts exhausted).
What it proved: the rung shortfall is real and worth 5.90 on that document, but no discriminator
tried so far separates the documents it helps from the three it hurts. Two discriminators are now
measured dead — the `flowY` test and the `t.bottom` cap.

## Remaining

**275 rows.** Of those, `pending.py` reports **24 closeable by a patch**, **224 blocked on a Google
measurement** (`page_count_refused` — no check to pass), and **27 with no verdict**. The refusal
block is still the largest thing in the queue and no code change can touch it until it is gone.

## Structure count

`STRUCTURE-LAST.json`: **27 failing of 244 measured** — `t15_page_width` 22, `t16_columns` 5,
`t18_structure` 2, `t17_token_split` 0. Unchanged by this run; the patch touches row heights, not
column or page-width structure.

## Documents that became CLEAN this run

| | |
|---|---:|
| `.docx` became CLEAN | **0** |
| `.txt` became CLEAN | **0** |

Stated plainly: **no document became usable this run.** Six got measurably closer and none crossed
the line. `share5 == 0` is 65 documents before and 65 after; `share5 ≤ 1` is 144 before and 144
after; the `clean` signature count is 143 before and 143 after. The patch is progress inside a
class, not a finished document — exactly what the report's own kept-attempt line is there to say.

## Gates

```
regress.py --check                PASS — nothing worse in both formats, table matches the engine
txt-gate/regress-txt-gate.sh      FAILED — 2 documents, 4 rows
```

The txt-gate failure is **not mine**. I reverted the patch, rebuilt, re-converted the corpus and
ran the same gate on clean HEAD: it fails identically, on the same two documents
(`62_two_col_newsletter_pull_quote`, `magazine-2col-pullquote-spanning`) and the same four rows.
Pre-existing, byte-identical, untouched by this change. The patch is confined to `DocxWriter` and
cannot move `TxtWriter`.

**Google leg: not measured.** `regress.py` reports it BLIND — no Google result in the tree is
newer than the engine source. Every number in this report is the LibreOffice leg. Per the sixth
non-negotiable, that is a proxy, and this report says so rather than implying otherwise.

## One disagreement I did not paper over

`report.py`'s self-check reports 1 disagreement: an engine commit exists in the window and it
believes `ATTEMPTS.json` has no kept record for it. I recorded the kept attempt twice, under both
`regression:eq-display-02` and its bare name, and the check still does not see it — `attempt.py`
refuses the name because the ledger key is not a row in `DEFECT-CLASSES.md` in the shape it
expects. The record is in the file; the reader does not find it. That is a defect in the reader,
and it is worth a row.

## Time

Slot claimed 21:59 IST, released at 23:01 IST. **62 minutes.**
