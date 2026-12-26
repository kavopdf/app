# encodingA — the Prakashan p10 RECORD OF ISSUE duplicate: is `rows` false, is there a .txt that passes all three, where is the fix?

Read-only analysis of `kavopdf/app` at HEAD (clone at `/scratch/work/CS`, nothing modified).
No corpus in this pod, no conversion run: everything below is read off the gate/checker code and
the measured findings the fixer left in `tools/p2w-bench/FINDINGS/` and `FINDINGS/`.

---

## 1. Is the `rows` refusal FALSE? — **No. The source page really draws the two labels on one baseline.**

The metric, as coded:

* `txt-gate/gate_metrics.py:93-125` `_rows()` — every PyMuPDF line is keyed by
  `round(spans[0]["origin"][1], 1)` (the BASELINE, `gate_metrics.py:114`) and the texts sharing a
  key are joined in x order (`:118-121`), so the row string is `DOCUMENT TITLE DATE OF ISSUE`.
* `txt-gate/gate_metrics.py:128-135` `_row_integrity()` — the row is intact when that string is a
  substring of the normalised .txt blob, which is the .txt lines joined with `"\n"` (`:132`), i.e.
  the row must arrive inside ONE .txt line. Definition taken verbatim from `txt-rows.py`
  (`txt-rows.py:23-29`: "cells drawn across one baseline are ONE row … appear contiguously inside a
  single .txt line").

What the page actually draws (probe of the real PDF, `FINDINGS/29NOV-PRAKASHAN-DUP-TABLE.md:14-29`):

```
y=162.0  DOCUMENT TITLE @39.7-102.0      DATE OF ISSUE @306.1-358.2
y=171.9  Print Fidelity Handbook @39.7-136.2   27 November 2026 @306.1-380.8
y=190.1  DOCUMENT IDENTIFIER @39.7-123.0  TIME, IST @306.1-338.9
y=201.1  PFS-2026-ED1 @39.7-100.4        (11:42 same band; the 8 right-column lines are named
                                          at 29NOV-…:36-38)
```

Same y on both sides, four times. And the cells are drawn ONCE, not twice: "`get_text()`,
`get_text("rawdict")` and `get_texttrace()` each return exactly one span for `DATE OF ISSUE`, at bbox
`[306.1, 162.0, 358.2, 170.7]`" (`FINDINGS/22DEC-PAGE-10-EMITS-ONE-RECORD-BLOCK-AS-TWO-TABLES-22DEC-fixer.md:69-72`).
The engine's own model also holds them as one 2-column row — block 6,
`colX=[39.69, 306.14, 380.84], rows=4` (`FINDINGS/29NOV-TXT-FIVE-FAILURES-ROOT-CAUSE.md:296-299`), and the
.docx has them as `table 9: 8 rows x 2 cols DOCUMENT TITLE | DATE OF ISSUE` (`22DEC-…:77`).

The metric is also discriminating rather than sloppy: it reported exactly FOUR broken rows
(`26DEC-…-ATTEMPT-6-…:60-68`) and there are exactly four pairs whose baselines round equal. The other
four right-column lines (`CLASSIFICATION` y=218.2 vs `ISSUED TO` y=218.5, `Confidential — specimen`
228.1 vs `Central Registry, Mumbai` 228.4, `REVIEW DUE` 246.3 vs `NUMBER OF COPIES` 246.6,
`26 November 2027` 256.2 vs `250 — numbered 001 to 250` 256.5) are 0.3 pt apart and are **not**
merged. So the row-building is not welding two columns the page keeps apart; it merges exactly where
the page shares a baseline.

One honest caveat: the grid has **no drawn rules** (`29NOV-PRAKASHAN-DUP-TABLE.md:34-36`), so "row"
is a baseline group, not a ruled box. But it is a baseline group the page really draws and that the
model already treats as one 2-column row.

So the `rows` refusal is a **true** refusal: attempt 6 really did destroy four rows the page drew.
What is true at the same time is a **conflict between two of the gate's own quantities**: t08 is
column-scoped and explicitly blesses reading a form's right column separately
(`verify_txt.py:3096-3099`: "two columns can legitimately be read in either order - a form's
right-hand column before returning to the left … is a fair reading of the page"), while `rows`
demands the two columns of one baseline on one line. Attempt 6 chose the reading t08 blesses and
`rows` forbids.

---

## 2. Is there ANY .txt that satisfies all three? — **Yes, arithmetically; neither built arm is it, and it is not measured here.**

The three constraints, in code:

* **rows**: `rows_intact` may not fall (`gate_compare.py:98`) → the four merged rows
  `DOCUMENT TITLE DATE OF ISSUE`, `Print Fidelity Handbook 27 November 2026`,
  `DOCUMENT IDENTIFIER TIME, IST`, `PFS-2026-ED1 11:42` must each stay inside one .txt line.
* **t12**: `surplus = txt_c - src_c; invented_chars = sum(surplus.values())` over non-space
  characters (`verify_txt.py:3373-3376`) → every character may appear at most as often as the source
  draws it. The source draws the 8 right-column lines **once**, so the right column may appear
  **once** in the whole .txt.
* **t08 partners**: a source line is a partner only when a whole stripped .txt line is *equal* to
  its text and sits at its column — `txt_occ.get(ln["text"],0) != 1` skips it otherwise
  (`verify_txt.py:3112-3116`), partners counted at `:3127`. So `DATE OF ISSUE` counts only if some
  .txt line IS `DATE OF ISSUE`.

The arithmetic from the two measured arms:

| arm | right column in the .txt | rows | t12 | t08 partners |
|---|---|---|---|---|
| HEAD | twice (row lines + 8 standalone) | 381/471 | 89 | 268 |
| attempt 4 (drop the later table) | once, inside the 8 row lines | 381/471 | 0 | 263 (= 268 − 5) |
| attempt 6 (drop all 8 right cells) | once, as 8 standalone lines | 377/471 | 0 | 275 (= 268 + 7) |

The 5 partners the standalone list supplies are named at
`tools/p2w-bench/FINDINGS/26DEC-ENCODING-ATTEMPT-5-…:12-14`: `DATE OF ISSUE`, `TIME, IST`, `11:42`,
`REVIEW DUE`, `26 November 2027`. **Three of those five (DATE OF ISSUE, TIME, IST, 11:42) are the
right cells of the four merged rows** — they cannot be partners while the row is intact. The other
two (`REVIEW DUE`, `26 November 2027`) sit in the 0.3-pt-off pairs that the `rows` metric does not
merge, so they can be standalone with the rows untouched. The +7 in attempt 6 is the eight LEFT
cells becoming their own lines (7 of 8 are partners).

So the third arm — **keep the four merged rows intact, drop only the four right cells whose baseline
is NOT shared, and drop the four standalone lines that would duplicate a kept cell** — gives:

    partners = 263 + 2 (REVIEW DUE, 26 November 2027) + L4 (left cells of the four split pairs)
    L4 >= 7 - 4 = 3        -> partners >= 268  (268 if L4 = 3, 269 if L4 = 4)

and t12 = 0 (each of the 96 right-column characters once), rows = 381/471 intact. **No arithmetic
conflict: the three constraints are simultaneously satisfiable.** The text is:

```
        DOCUMENT TITLE                                          DATE OF ISSUE
        Print Fidelity Handbook                                 27 November 2026
        DOCUMENT IDENTIFIER                                      TIME, IST
        PFS-2026-ED1                                             11:42
        ISSUED TO
        Central Registry, Mumbai
        NUMBER OF COPIES
        250 — numbered 001 to 250
                                                                CLASSIFICATION
                                                                Confidential — specimen
                                                                REVIEW DUE
                                                                26 November 2027
```

Caveats, stated plainly: this is derived from the measured arm numbers, **not measured** — this pod
has no corpus and the task forbids running conversions. Whether `in_order == partners`, the t02
share, `pushed_bad` and t13 also hold for this .txt is **not determinable** from the repo. And a
writer change that produces it must decide "which right cell may I drop" by the gate's exact-baseline
rule (`gate_metrics.py:114,118`) while the writer's own row tolerance is `ROW_TOL = 0.5`
(`gate_metrics.py:81-83`) — i.e. it is tuned to the metric, and a global row-tolerance change would
move the whole corpus.

---

## 3. Q3 is therefore moot for the three metrics — but the honest fix is the model, plus one gate rule.

The duplicate is **not a TxtWriter fault**: page 10 emits one RECORD OF ISSUE block as two tables
because two whitespace detectors read the same rule-less band and the rectangular-overlap dedupe
cannot see that the second reading owns no ink of its own (`FINDINGS/29NOV-PRAKASHAN-DUP-TABLE.md:42-100`),
and the .docx carries it twice as well (`22DEC-…:74-84`). The .txt writer only retells that.

The clean fix — the model dropping block 8 (predicate in `29NOV-PRAKASHAN-DUP-TABLE.md:102-110`) —
produces exactly attempt 4's .txt: rows intact, t12 0, partners **263** — and would still be refused
by `gate_compare.py:121-127` ("population 268 -> 263 (fewer partners can be judged)"). Attempt 3
tried the model route and died on Google `13_text_colours` (`26DEC-…-ATTEMPT-4-…:8-11`), so the model
fix also needs the docx leg.

The gate change I would argue for is **the t08 partner-population rule at `gate_compare.py:121`**,
not the `rows` metric:

* t08 itself says a line the .txt does not carry as a line is **not** its finding
  (`verify_txt.py:3048-3050`: "a lost line is t01's"); the gate then charges the same line as a
  regression through the population clause (`gate_compare.py:57-61`). That double-charges one
  change, and t01 is unchanged by it (Prakashan's t01 98.6 stays 98.6).
* The rule should be: **a source line whose text is still present in the .txt — as a cell of a row
  line, at the column t02 already reads through `_txt_pieces_by_page` — is not a lost partner.** Only
  a text absent from the .txt shrinks the population. This keeps t08's ordering judgement
  whole-line-only, which matters: widening t08's *reader* to cells was measured and refuted (3
  documents lose their t08 pass, `26DEC-…-ATTEMPT-5-…:29-53`).
* Do **not** relax `rows` to accept a column-major arrival: `txt-rows.py:1-21` exists precisely
  because "a writer that puts each cell on its own line" passes t02 and t08 and loses the row; and
  `gate_metrics.py:33-37` records that 88.4 % is the ruler the other agents' patches are judged
  against.
* The alternative is to re-record this document's baseline from the corrected .txt
  (`regress-txt-gate.sh:13-14` `--baseline-from-txt`), which is the same thing done by hand and is
  not this row's to do (`26DEC-…-ATTEMPT-6-…:86-87`).

Ownership note: `OWNERSHIP.md:222-240` (rule 4d) forbids any regression on any check, so a gate
amendment of this kind is a decision for the gate's owner, not for the encoding row.

---

### Confidence

* Q1 — **high**. Two independent sources agree the page draws both labels on one baseline and draws
  each cell once; the metric merges only the four pairs whose baselines round equal.
* Q2 — **yes is arithmetic, not a measurement** (high on the arithmetic: 263 + 2 + L4, L4 >= 3 from
  the measured 275 − 268 − 5 = 7 left partners over 8 left lines). The exact text is a construction;
  its t02/t13/pushed/t08-in-order standing is **not determinable** here.
* Q3 — **medium-high** on the diagnosis (model defect, proven in two findings), **medium** on the
  gate rule being the right amendment rather than the baseline re-record.

### Open questions (only the user/gate owner can settle)

1. Does the constructed third arm actually clear the whole gate (t02 share, t13, `pushed_bad`,
   `in_order == partners`)? Needs the corpus and a conversion run, which this task forbids.
2. Which one of the eight left-hand lines is not a t08 partner (it fixes L4 at 3 or 4, i.e. partners
   at 268 or 269)? Not determinable without the PDF.
3. Does the gate owner accept "a partner whose text survives inside a row line is not lost" as the
   t08 population rule, or prefer re-recording the Prakashan baseline from the corrected .txt?
