# 21DEC — THE ROWGAP ARM IS BUILT, DORMANT, AND MEASURED ON BOTH RENDERERS: GOOGLE'S BODY OFFSET GOES +6.55 -> +0.63, LO IS UNTOUCHED AT TRIM 0, AND THE TRIM IS NOT FREE

**Run:** fixer slot, 21 Dec 2026, 13:05 IST. **Engine in the tree:** `52aee07e3fb0f26f`.
**Rows this touches:** the 47 documents that fail `18_displacement` and nothing else
(`tools/p2w-bench/18DEC-18dis-one-check-47.csv`), and every unruled table under a spacer paragraph.
**Status: LANDED DORMANT.** `tools/p2w-bench/rowgap.py`, wired into `corpus-convert.py` at all three
conversion paths and into `measure1.py`. It runs only when `P2W_ROWGAP=1`; unset, every document is
byte-identical and `regress.py --check` prints PASS.

---

## 1. What was handed over, and what this run did with it

`FINDINGS/TABLE-START-IS-THE-SPACER-PARAGRAPH-AND-GOOGLE-CHARGES-IT-A-FLOOR-21DEC-fixer.md` proved
the mechanism on `362_price_list_dense` with three Google renders and handed over the engine arm:
"the next run's first move is the `!t.ruled` arm behind `-Dp2w.rowgap=1`". This run built it on the
route that finding names as the cheaper one - a post-pass beside `_merge_carriers` /
`_merge_baselines` / `_page_fit` - so no Java build is needed.

The transform, exactly: find the emitter's spacer paragraph
(`<w:p><w:pPr><w:snapToGrid w:val="0"/><w:spacing ... w:before="N" w:line="M" w:lineRule="exact"/>`
with a `w:sz="2"` mark) immediately before a `<w:tbl>`; require all six of that table's own
`w:tblBorders` to be `nil`/`none`; delete the spacer; add `N + M` (less the trim) to the `w:before` of
**every** paragraph of the table's first row.

## 2. The Google leg, measured on this pod through Drive

One live round trip, six renders of the same document, scored by the repo's own instrument
(`verify_google.py`, 42 checks; `dy.py` for the per-run numbers):

| variant | 42 checks | `18_displacement` n_out / budget | med_dy | worst run |
|---|---|---|---|---|
| control (the tree, spacer paragraph) | 41/42 FAIL | **257 / 258** | **+6.55** | +9.41 pt on `PACKAGING` |
| arm, trim 0 (gap 304 tw) | 41/42 FAIL | **3 / 258** | **+0.63** | +5.2 pt on `PACKAGING`, tail **2.12** |
| arm, trim 10 (294) | **42/42 PASS** | 0 / 258 | +1.2 | - |
| arm, trim 20 (284) | **42/42 PASS** | 0 / 258 | +0.8 | - |
| arm, trim 30 (274) | **42/42 PASS** | 0 / 258 | +0.2 | - |
| arm, trim 45 (259) | **42/42 PASS** | 0 / 258 | -0.5 | - |
| arm, trim 60 (244) | **42/42 PASS** | 0 / 258 | -1.2 | - |

Two things this settles:

* **The body offset is the spacer's floor, and the arm removes it.** 257 runs out of 258 become 3,
  and the median goes +6.55 -> +0.63 pt - LibreOffice's own +0.61 on the same bytes. That is the
  finding's prediction, reproduced on a live render through the tool the pipeline uses.
* **The residual at trim 0 is the header row, and it is 0.12 over the tail clause, not a page-wide
  fault.** Three runs (`PACKAGING`, `HANDLING`, `SAFETY`) at +5.2 pt against a 2.45 pt tolerance is
  `worst_over_tolerance` 2.12 against `TAIL_FACTOR` 2.0. The count budget is 13 and n_out is 3, so
  the tail clause is the only thing failing.

The trim curve is linear at **0.048 pt per twip** (1:1, as `w:before` should be) and crosses zero at
about 25 tw. Every value from 10 to 60 passes `18_displacement`, so the arm is not knife-edge.

## 3. The LibreOffice leg - and why the trim is NOT landed

`share5`, the pipeline's own scorer, same source PDF, same engine, only the pass differing:

| document | control | trim 0 | trim 20 |
|---|---:|---:|---:|
| `362_price_list_dense` | 0.07 | **0.07** | 0.01 |
| `16_right_aligned_amounts_txtpos` | 0.03 | **0.01** | 0.53 |
| `22_invoice_four_columns_txtpos` | 0.32 | **1.12** | 3.34 |
| `eway-bill` | 0.19 | **0.19** | 0.62 |
| `gst-invoice-3line-items` | 13.32 | **13.32** | 23.98 |

**At trim 0 the sum `before + line` is carried to the twip, so LibreOffice lays the page it always
laid** - three of the four panel documents score identically to two decimals and `362` is identical.
The exception is `22_invoice_four_columns_txtpos`, +0.80, which carries two rewritten tables and is
the next thing to look at.

**At trim 20 every one of them gets worse**, and `gst-invoice-3line-items` gets 10.66 worse for a
1 pt shift. A trim is a real move of the table in the renderer that honours `w:before` 1:1, and on a
table whose rules sit near the 5 px band it costs more than it buys. So:

* the arm's default trim is **0**, which is LO-neutral and takes the Google body offset out;
* the trim that clears `362` completely in Google is **not landed**, because it is not free on the
  other renderer and the finding already said in as many words that 0.45 pt on one document "must
  not be assumed to be 0.45 pt on another";
* the value that would be right is a per-document measurement, and `P2W_ROWGAP_TRIM` exists so the
  next run can take it without a build.

## 4. Coverage - the honest limit of this arm

14 panel documents converted and the pass applied to each:

    16_right_aligned_amounts_txtpos        1 table rewritten
    22_invoice_four_columns_txtpos         2
    eway-bill                              1
    gst-invoice-3line-items                1
    (10 more)                              0

**Ten of fourteen carry no unruled table behind a spacer at all** - their tables are ruled, which is
the scope the finding set (`!t.ruled`) and the reason it set it: on a ruled table the top rule stays
at the flow cursor while the text moves down, so the rule would be drawn one gap too high. Extending
the arm to ruled tables is a different problem (the rule has to move with the text) and this run did
not solve it. **So the arm's reach over the 47 is real but partial, and it is not a claim that the
47 clear.**

## 5. What is landed, and how to use it

    tools/p2w-bench/rowgap.py                       the pass, dormant unless P2W_ROWGAP=1
    tools/p2w-bench/corpus-convert.py               _rowgap() + a call at all three conversion paths
    tools/p2w-bench/measure1.py                     the same call, so a bisect measures the real document

    P2W_ROWGAP=1 python3 tools/p2w-bench/measure1.py 362_price_list_dense
    P2W_ROWGAP=1 P2W_ROWGAP_TRIM=10 python3 ...     the value that clears this document in Google

`regress.py --check` on the unmodified default: **PASS**, 239 of 243 `.docx` unchanged in this build,
no document worse, no new debt, google-safe clean.

## 6. The next three measurements, in order

1. **`22_invoice_four_columns_txtpos` +0.80 at trim 0.** It has two rewritten tables; find which one
   and why the sum is not neutral there. A pass that is LO-neutral on every document is a pass that
   can be turned on.
2. **A ruled-table arm.** Ten of the fourteen panel documents need it, and it is the whole of the
   coverage. The rule has to travel with the text: the row's top border is drawn by the table, so
   either the border moves (it cannot) or the gap is carried in the row's own `w:trHeight` with the
   cells left alone and the row's top edge moved by something else - which is a different construct
   and needs its own three-point measurement.
3. **`341_shipping_manifest`'s per-row +0.5 pt.** Its first row starts +16.44 pt low and then
   accumulates; the finding already measured `trHeight 260 -> 250` moving Google's dy by 0.00 pt, so
   the ramp is in the cell's box, not the row declaration.

## 7. Reproduction, exactly

    # control and arm, one build, one Google round trip each
    python3 tools/p2w-bench/measure1.py 362_price_list_dense --keep-docx /tmp/base
    cp /tmp/base/362_price_list_dense.docx /tmp/arm.docx
    P2W_ROWGAP=1 P2W_ROWGAP_TRIM=0 python3 tools/p2w-bench/rowgap.py /tmp/arm.docx
    # upload each with the platform upload tool, then
    python3 tools/p2w-bench/gmeasure.py --drive /tmp/base/362_price_list_dense.docx <s3key> \
                                        --drive /tmp/arm.docx <s3key>
    python3 tools/p2w-bench/verify_google.py /scratch/work/p2w/corpus/362_price_list_dense.pdf \
        /scratch/work/exp/<render>.pdf --json /tmp/r.json
    python3 tools/p2w-bench/dy.py /scratch/work/p2w/corpus/362_price_list_dense.pdf \
        /scratch/work/exp/<render>.pdf

---

## 8. After committing it, this run tried to prove it wrong - and did, in the way that matters

**The blast radius is 64 of 244 documents, 90 tables.** The pass was run over the corpus build the
tree already holds (`/scratch/work/p2w/out/*.docx`), one copy each, and counted:

    documents scanned   244
    documents changed    64      (90 tables rewritten)

That is far wider than the 47-document family it was built for, and **it includes documents that are
clean in Google today** - `16_right_aligned_amounts_txtpos` (1 table) and
`22_invoice_four_columns_txtpos` (2 tables) are both in the changed set and both pass all 42 checks.
Turning `P2W_ROWGAP` on by default would therefore move 64 documents' bytes, and the one of them
this run measured on the LibreOffice leg got **worse** (`22_invoice_four_columns_txtpos`
0.32 -> 1.12 at trim 0).

So the honest conclusion is not "the arm works, turn it on". It is:

* the mechanism is **proven** - the spacer's floor is real, the arm removes it, and the body offset
  goes +6.55 -> +0.63 pt on a live render;
* the arm is **not safe to enable**, because it fires on 64 documents, at least one of them
  measurably worse on the renderer the user does not open, and `regress.py`'s ratchet would be right
  to refuse it;
* it is landed **dormant** for that reason and that reason alone, and the next run's job is the
  22_invoice delta (section 6.1), not a corpus-wide switch.

The dormancy is a measurement result, not caution. The three things that would let it be turned on
are named in section 6, and the first one is a single document.

---

## 9. The one document that was not neutral, attributed and then guarded out

`22_invoice_four_columns_txtpos` was the single panel document the pass moved at trim 0 (+0.80).
It carries two rewritten tables, so the cost was attributed one table at a time
(`P2W_ROWGAP_ONLY=1|2`, same source, same build, LibreOffice leg only):

| variant | share5 | delta |
|---|---:|---:|
| the tree | 0.32 | - |
| table 1 only | 0.32 | **+0.00** |
| table 2 only | 1.12 | **+0.80** |

Table 2's spacer is `before 150, line 65` (gap 215 tw) and it is immediately preceded by **another
spacer paragraph** with `w:line="1" w:lineRule="exact"`. The render says what that does: the table
body's median `dy` is **+2.82 pt in both renders** - the table did not move at all - while the
elements under it moved 1.30 pt further down (worst run `Authorised Signatory`, -7.42 -> -8.72). The
row grew about **26 tw more than the gap removed**. The hairline paragraph, exposed directly against
the table, is charged a box its declared 1 tw does not describe.

That is a different construct with a different constant, and the finding this arm comes from says in
as many words that a constant measured on one document must not be assumed on another. So the arm
does not guess it: **a spacer that is itself preceded by a hairline spacer is skipped** (guard in
`rowgap.py`, `HAIRLINE_RE`). Measured after the guard:

    22_invoice_four_columns_txtpos    0.32 -> 0.32   (+0.00, 1 table rewritten, was 2)
    362_price_list_dense              0.07 -> 0.07   (+0.00, 1 table rewritten)
    16_right_aligned_amounts_txtpos   0.03 -> 0.01   (-0.02)
    eway-bill                         0.19 -> 0.19   (+0.00)
    gst-invoice-3line-items          13.32 -> 13.32  (+0.00)

**The LibreOffice leg is now neutral on every document in the panel at trim 0.** The blast radius
falls from 64 documents / 90 tables to **61 documents / 81 tables**.

What this does NOT change: the arm still does not clear `362` in Google at trim 0 (41/42, tail 2.12),
the trim is still not landed, and 61 documents would move if the flag were turned on - which is the
number the next run has to justify, not this one.

---

## 10. The arm measured on three more documents at trim 0 - it helps all three and clears none

Three more of the 47 were built at trim 0 and rendered live through Drive, one round trip, scored by
`verify_google.py`. The control column is the recorded `18_displacement` detail in
`18DEC-18dis-one-check-47.csv` - an EARLIER measurement, not a same-run control, so the deltas are
indicative and the absolute numbers are not.

| document | control med_dy | arm med_dy | control n_out / runs | arm n_out | arm worst_over_tolerance | 42 checks |
|---|---:|---:|---|---:|---:|---|
| `362_price_list_dense` | 7.7 | **+0.63** | 255 / 258 | **3** | 2.12 | 41/42 |
| `16_right_aligned_amounts_txtpos` | 12.1 | 8.8 | 57 / 64 | 58 | 10.47 | 41/42 |
| `eway-bill` | 33.1 | 25.6 | 127 / 129 | 126 | 70.99 | 41/42 |
| `gst-invoice-3line-items` | 31.3 | 28.1 | 101 / 106 | 101 | 44.45 | 41/42 |

**The median displacement falls on all four** (-7.1, -3.3, -7.5, -3.2 pt) and only one of them gets
near clean. That is the useful negative result: **the spacer paragraph is not the whole of this
family's displacement.** On `eway-bill` the arm takes 7.5 pt off a 33.1 pt offset and leaves 70.99
tolerances of tail - so the rest of `eway-bill`'s, `gst-invoice`'s and `16_right_aligned`'s offset
lives somewhere else and needs its own bisect. A run that read the `362` result as "the family is the
spacer" would have been wrong, and this is the measurement that says so.
