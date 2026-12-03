# 18_displacement: the cell-raise→`w:after` move clears the displacement and BREAKS 46_text_crossing_rule on the document it was designed for

**03 Dec 2026, fixer run 18:24 → 19:5x. Engine `14a068c5d68e6ea3` (patch applied), reverted to `e2e92d44fae74de4` at the end.**

## What I believed

The patch `FINDINGS/patches/18disp-cell-raise-before-to-after-03DEC.patch` (written by the 16:51 run,
never applied) carries a single-line table cell's shortfall in `w:after` instead of `w:before`. Its claim:
`w:before` is a MOVE (it adds to the baseline's distance from the row's top edge), `w:after` adds to the
same content height without moving the baseline, so the row still fills at Google's cell-content height and
the text stays on the page's own baseline.

The 16:51 run measured it on three documents in Google and reported bus-timetable 165 → 0, 74_balance_sheet
clean, price-list 239 → 1. None of those three results was in the committed store — bus-timetable's
committed record still read 41/42 on the PRE-patch engine. So this run landed the patch on a fully measured
corpus and re-measured the Google side itself.

## What I measured

### 1. The construct lands, exactly as the patch comment says (docx level, independent of any renderer)

`bus-timetable-station-left-times-right`, pre-patch vs post-patch `word/document.xml`:

| | `w:before` | `w:after` | cells |
|---|---|---|---|
| before | 317 | 0 | 33 |
| after | 254 | 63 | 33 |

132 cells carry `w:after=63`, 33 carry `64` — i.e. the raise moved from `before` to `after` and the
baseline came back to the page's own 254 tw. The patch does what it says.

### 2. In Google it does clear `18_displacement` — and unblocks a second failure

`gverify.py --collect`, same folder, same export path, engine stamped in the record:

| document | before (engine e2e92d44) | after (engine 14a068c5) |
|---|---|---|
| bus-timetable-station-left-times-right | 41/42, fail `18_displacement`, med_dy **4.2**, worst 5.9 | 41/42, fail `46_text_crossing_rule`, med_dy **1.1**, worst 3.0 |

The displacement metric improves by 3.1 pt and `18_displacement` passes. But the document is still 41/42:
`46_text_crossing_rule` now fails where it passed. **It did not become clean. It swapped one defect for
another.** This is the first time the patch's positive claim has been checked against the committed store,
and the claim in the patch comment ("the same document comes back 42/42") does not reproduce.

### 3. In LibreOffice it regresses 7 documents, and Google says those 7 do not improve either

`regress.py --check` on the patched engine refused with 8 docx regressions on `share@5px`:

| document | share@5 before → after | cells carrying the patch |
|---|---|---|
| salary-slip-corporate | 2.45 → 4.04 | 36 |
| eq-matrix-05 | 33.92 → 35.21 | 34 |
| purchase-order | 14.34 → 15.14 | 2 |
| 600_reviewed_invoice_with_annotations | 51.25 → 52.49 | 38 |
| 68_journal_wide_table_spanning | 5.29 → **9.60** | 49 |
| marksheet-subject-left-marks-right | 2.15 → 4.75 | 20 |
| itr-computation-with-slab-table | 38.49 → 38.76 | 14 |
| 416_many_tiny_pages | MISSING from the table | 0 — not the patch, a table artefact |

One of them checked in Google (`68_journal_wide_table_spanning`): 40/42 → 40/42, same two checks fail
(`18_displacement`, `59_shape_anchor`), and its displacement metric got **worse**: med_dy −32.6 → −36.3,
worst 35.5 → 36.3. So the LibreOffice regression is not a proxy artefact here — Google agrees with its
direction, if not its size.

That is the counter-example to the patch's premise. "The page's own baseline is already in `before`" holds
on bus-timetable and does not hold on 68_journal: there, the row-foot position the raise used to write was
CLOSER to the page than the computed baseline, by 3.7 pt. The patch is not one rule that is true of every
document; it is a rule that is true of documents whose single-line cells sit at the top of a tall row.

## What is now true

- **The patch clears `18_displacement` on bus-timetable in Google** (med_dy 4.2 → 1.1) — the mechanism is
  real and the `w:after` construct is honoured by Google. That is new, measured, and worth keeping.
- **It is not landable as written.** It regresses 7 documents on the gate's LibreOffice leg, and on the two
  documents checked in Google it either trades one failing check for another (bus-timetable) or moves the
  displacement the wrong way (68_journal). **Documents that become CLEAN if this works: zero.**
- The 16:51 run's "42/42" for bus-timetable is not reproducible on this tree; the store says 41/42.

## What would prove this wrong

A document whose single-line cells sit at the top of a tall row (bus-timetable is one) that is 42/42 before
the patch — there is none in the corpus, which is why the patch cannot buy a clean document by itself. Or a
`w:after` variant that leaves `46_text_crossing_rule` passing on bus-timetable: that would make the patch a
strict improvement and it should be landed.

## The next attempt this suggests

`46_text_crossing_rule` failing right after the text moved 3.1 pt up says the crossing is with the row's
own horizontal rule, and the raise was, incidentally, holding the text off it. The fix is not to put the
move back: it is to find why the cell's content box is 3 pt taller than the row it must live in — the same
question `18_displacement` keeps asking, from the other side.

## Cost of this run, honestly

The engine change could not be committed: the gate refuses an engine that regresses the corpus, and it was
right to. Everything measured above is in `benchmarks/gverify/` (two new Google records, stamped with the
engine they were measured on) and in this file. The tree is back on `e2e92d44fae74de4` and
`regress.py --check` PASSES. Both probe Google Docs were trashed by exact id.
