# t13 is fixed on the document that blocked the gate, and scope.py was inventing the docx demand

**05 Dec 2026 · relay run · every number below was measured on this pod**

The gate has refused every commit on `txt : 1 REGRESSION(S) — price-list-2col-dense-right-aligned
new failing: t13_amount_columns`. This run found the cause, wrote the fix, and measured it on the
document itself. The gate is still shut, and §4 says exactly which measurement opens it.

---

## 1. The cause, measured — not argued

`t13_amount_columns` (`tools/p2w-bench/verify_txt.py`) groups the source's amounts by their source
end column and requires every row of a column to end at ONE .txt column. The row-format rewrite
`b8447c4a` put a whole row on one line, and the separator guard (`TxtWriter.forwardRow`: `if (col <=
end && k > 0) col = end + 1;`) then moves a figure right by the amount the label in front of it
overruns its column — a property of the ROW, not of the column.

Measured end columns for the left `TRADE PRICE` column (40 rows):

| .txt from | columns the amounts end at |
|---|---|
| engine `5af1da34` (before the rewrite) | {62} |
| engine at HEAD | {62, **66, 72**} |
| engine at HEAD + the patch in §2 | **{62}** |

## 2. The fix — a figure that cannot keep its column starts a new line

One block inside `TxtWriter.appendTable`, `TxtWriter.java` only, +28/−8: instead of one grid per
row, the row is emitted in segments, and a **numeric** cell whose `start > want` (the guard moved it)
begins a new segment at its own `want` column. Every cell after it follows at the column it already
had. A figure is not a word: it may not be welded to the label before it, and it may not leave its
column.

Not a pull: `placeRow` already pulls labels left, capped at `PULL_MAX = 2` because that is `t02`'s
tolerance. The deficits on this page are 4 and 10, and on the worst row the label has 0 columns of
room (`start[1] - rowFloor(1) == 0`), so no pull large enough to fix t13 is small enough to leave t02
alone. The patch pulls nothing.

## 3. What it measures

**Independent reproduction by this run** (own conversion, own score — not the analysis that proposed
it): `ConvertAll` on the patched engine, then `verify_txt.py` on
`price-list-2col-dense-right-aligned`:

    applicable 10 | passed 10 | failed 0 | failed_ids -        (HEAD: 9/10, failed t13_amount_columns)

**Whole-corpus measurement, 244 documents, all 12 .txt checks** (produced by the analysis pass on
this pod, HEAD vs patched):

* verdict changes: **exactly 1** — this document, `t13_amount_columns` fail → pass. No other
  document moves any verdict, in either direction.
* `t02_position` share: **0 documents moved** (pair counts rise on a few, e.g. 115 → 128 here).
* `.txt` changed on 12 of 244, +43 lines; the known cost is `360_restaurant_menu` 17 → 37 lines (its
  dot-leader prices are displaced ~28 columns, so every row splits; it loses no check and its t02
  coverage improves 8 → 20 pairs).
* `.docx`: **0 of 244** members differ.

Falsifier that would kill it: any document other than this one changing a verdict, or any left
`TRADE PRICE` amount not ending at column 62.

## 4. Why the gate is still shut, and the one measurement that opens it

`regress.py --check` now says, in this order:

    scope of the change: txt   (scope.py: scope: txt)          <- §5, this run's fix
    docx: out of scope - scope.py proved this change cannot move it
    ENGINE CHANGED (txt): table measured on 6d0837dafa7d83c0, the tree is f6dc0e8e60f2b41a
    txt : 1 REGRESSION(S) — price-list-2col-dense-right-aligned new failing: t13_amount_columns

The regression row is not the patched engine's verdict — it is the row in the **stale** txt table.
The store has never been re-scored on this engine, so the gate is reading HEAD's numbers.

    python3 tools/p2w-bench/txt_gate.py --score 300     # scores 0 today: the rotation cursor is past the end
    python3 tools/p2w-bench/regress.py --stamp --only txt

`txt_gate.py --score N` rotates a window and, run today, scored **0 documents** and left
`STATE-TXT.json` on engine `6d0837dafa7d83c0` while the tree is `f6dc0e8e60f2b41a`. The ratchet also
refuses to compare at all: `RATCHET-TXT.json` marks were stamped under instrument `6e5ba198cf36`,
the live instrument is `ca051a054916` (12 checks) — the 4 checks added by `8abb1bcc`. So the tool
cannot say WHICH document got worse, only that it will not compare.

The next run opens the gate with: `corpus-convert.py --ensure` (244 docs, patched engine),
`txt_rank.py --limit 300` until all 236 carry the new engine, `txt_rank.py --all` to re-mark under
`ca051a054916` **with the reset recorded as a re-baseline, not a pass**, then `regress.py --stamp
--only txt` and `regress.py --check`.

## 5. scope.py was demanding a 43-minute docx pass for a .txt-only edit

`scope.py` already maps `TxtWriter.appendTable -> txt`, and `txt_gate.py`'s own docstring proves the
isolation. It still answered **BOTH** for this patch: `method_at()` scanned backwards for the first
line matching a signature, and the first such line above the change was the CALL
`String line = rtrim(new String(grid));` — name `rtrim`, not in `METHOD_FORMAT` → "change in an
unrecognised method -> both (cannot scope)".

Fixed: a strict first pass accepts only a line that begins with a modifier keyword (a declaration
never begins with anything else; a call always does), and the old loose pass is kept as a fallback so
a file with modifier-less declarations behaves exactly as before.

    before: scope: BOTH formats - TxtWriter.java: change in an unrecognised method -> both
    after : scope: txt         - TxtWriter.appendTable -> txt

This is not a gate being talked out of a check: the docx leg is out of scope because the change
cannot reach a docx byte (`TxtWriter.write()` is the only caller of that class; `PdfToWord.convert()`
is untouched), and the 244-document byte comparison in §3 says 0 of 244 `.docx` differ.
