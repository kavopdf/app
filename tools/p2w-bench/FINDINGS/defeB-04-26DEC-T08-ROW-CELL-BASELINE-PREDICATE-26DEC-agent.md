# t08_line_order: a narrow rule for admitting a table row's cells

Design only. Nothing in the clone was modified.

## The rule (one sentence)

A .txt line that carries several cells may contribute its cells to t08's sequence **only when every
cell of that line that resolves to exactly one source line sits on ONE baseline** (max by - min by
<= 0.25 * size); otherwise the line stays a whole line, exactly as at HEAD.

## Why this is the right predicate

TxtWriter welds cells onto one output line when

    Math.abs(ly - rowY) <= ROW_TOL * Math.max(rowSize, lsize)   TxtWriter.java:1518-1520
    ROW_TOL = 0.5f                                              TxtWriter.java:83

and `rowY` is the baseline of the row's FIRST cell (`rowY = ly`, TxtWriter.java:1530). So the .txt
line's position in the file is the y of its first cell only. A later cell welded into that row can
be up to half a line-height away in baseline and has NO positional warrant in the file. The naive
pieces reader treats every cell as if the line's file position were that cell's own y, and that is
where an inversion can be invented: the per-bucket LCS (verify_txt.py:3126-3133) then compares a
cell's y against the file position of a different cell's y.

The rule admits a cell only where the whole row shares one baseline - the case where the row line's
position IS every cell's position, i.e. the same warrant a whole line already has. The 0.25 bound is
half of the writer's own weld allowance, so any cell the writer could have welded in from another
row (0.25-0.5 of the size away) is excluded, while the superscript case TxtWriter.java:76-83 cites
("1." and its sentence 1.06 pt apart at 10.5 pt = 0.1 of the size) stays inside.

Measured on 37 documents, 0.25 and 0.5 give identical populations, so the constant is not
load-bearing.

## Where it goes

tools/p2w-bench/verify_txt.py, in the t08 block (starts at 3037).

Replace the second `txt_seq` assignment, verify_txt.py:3074 (the first, at :3064, is dead - the
later assignment overwrites it), with a narrowed sequence:

    src_by_text = {}
    for ln in src_seq:                       # src_seq built at 3054-3062
        src_by_text.setdefault(ln["text"], []).append(ln)

    txt_seq = []
    for ln in lines:
        cells = _cells_of(ln)                # the split _txt_pieces_by_page does (2568-2600)
        if len(cells) >= 2 and _row_on_one_baseline(cells, src_by_text):
            txt_seq.extend((text, col) for col, text in cells)
        else:
            txt_seq.append((ln.strip(), _column(ln)))

    def _row_on_one_baseline(cells, src_by_text):
        by, sz = [], []
        for _col, text in cells:
            hits = src_by_text.get(text) or []
            if len(hits) != 1:               # same identity rule t08 already applies (3112)
                continue
            by.append(hits[0].get("by", hits[0]["y"]))
            sz.append(hits[0].get("size") or 0.0)
        if not by:
            return False
        return (max(by) - min(by)) <= 0.25 * max(sz)

Nothing else changes. txt_occ (:3093), txt_by_col (:3106-3108), the bucket search (:3114-3122) and
the LCS (:3126-3133) all read the narrowed sequence, so a rejected cell can neither add a pair nor
destroy the uniqueness of a genuine whole-line partner.

## What it admits

Cells of a row whose resolvable cells share one baseline - table rows, two-column straddle rows
whose two halves really are on one baseline, running-head/folio rows that are on one baseline.
It rejects the row when it is a weld of two baselines.

## Effect on the 3 documents (measured)

Sources are LibreOffice renders of the same .docx, not the engine's PDFs (no PDF for any of the 3
exists in the repo; see below). HEAD and naive counts reproduce the recorded ones:

| document | HEAD partners | naive pieces | narrow rule |
|---|---|---|---|
| 315_gazette_notification | 26 | 34 (recorded 26->34) | 29 |
| magazine-2col-pullquote-spanning | 39 (recorded 38) | 39 (recorded 38->39) | 41 |
| report-2col-table-spanning-both-columns | 34 | 73 (recorded 34->73) | 74 |

Rows the rule rejects in the 315 .txt, with the baselines it sees:

- line 5 `(1)  (2)  (3)` - baselines 91.4 / 91.4 / 95.9 (4.5 pt spread)
- line 22 `further to amend the Warehousing   months", the words "one month" shall be`
  - 168.3 vs 171.6 (3.3 pt spread)

In magazine the rule rejects line 63 `38 ... WANDER . NOVEMBER 2026`, whose two cells are 764 pt
apart (folio y=813.5, running head y=49.4) - the clearest possible case of a row line whose file
position is not its second cell's y.

## Effect on Prakashan and the 268 -> 263 drop (measured, exact)

The re-told block (Prakashan_Print_Fidelity_Handbook.txt lines 727-734: DATE OF ISSUE,
27 November 2026, TIME, IST, 11:42, CLASSIFICATION, Confidential - specimen, REVIEW DUE,
26 November 2027) deleted from the .txt, against the corpus-extra PDF:

| | partners | in order |
|---|---|---|
| HEAD txt, HEAD reader | 268 | 268 |
| HEAD txt, naive pieces | 679 | 679 |
| HEAD txt, narrow rule | 667 | 667 |
| dropped txt, HEAD reader | 263 | 263 |
| dropped txt, naive pieces | 684 | 684 |
| dropped txt, narrow rule | 672 | 672 |

The 268 -> 263 fall reproduces the recorded gate failure exactly. Under the narrow rule the
population RISES (667 -> 672) because the labels the drop removed survive as the right-hand cell of
the kept grid rows (lines 718-725), which are table rows on one baseline and are therefore
admitted. The gate's "fewer partners can be judged" objection (gate_compare.py:121) disappears and
t08 still passes 672/672.

## Other axes, measured and rejected

- carrier line is itself a partner (verify_txt.py:3112 on the whole-line reader): Prakashan 262,
  i.e. WORSE than HEAD's 268 - the axis is both nearly vacuous (a row line's whole text is not a
  source cell) and harmful. Refuted.
- the cell's bucket already has a whole-line partner: Prakashan 450, report-2col 45 (of 74), 315 32.
  It throws away the table columns, which are the whole point, and it does not address 315 because
  the bucket it would invert in (7) does have partners.
- leading cell only: Prakashan 404, 315 30, report-2col 43. It cannot recover the Prakashan labels,
  which are the RIGHT cell of the kept grid rows, so the 268 -> 263 fall survives it.

## Measurements over 37 documents

34 corpus-extra PDFs with their committed .txt + the 3 losers.

- naive pieces: population FELL on 4 (602_bookmarked_annual_report 23->18, script-bengali-02
  10->9, script-kannada-05 4->3, script-telugu-03 6->5) - the gate would refuse those on population
  too, and none of them was in the recorded 3.
- narrow rule: population never fell; grew on 24, equal on 13; no verdict worse than HEAD.
- totals: 699 (HEAD) / 1423 (naive pieces) / 1420 (narrow).
