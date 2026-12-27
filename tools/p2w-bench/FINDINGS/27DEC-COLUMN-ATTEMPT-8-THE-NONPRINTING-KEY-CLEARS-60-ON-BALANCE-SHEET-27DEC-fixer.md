# 27 DEC — `defect-group-big:column` attempt 8/10: the line-text key ignores non-printing
# glyphs — clears `60_text_column_right_edge` on 1 document, 0 lost

**Run:** fixer, 27 Dec 12:xx IST slot · **Row:** `defect-group-big:column` (7/10 -> 8/10) ·
**Outcome: KEPT** · engine unchanged `dc5072e4a11656a6` (check-side change, no .docx byte moved) ·
`regress.py --check` PASS · txt gate PASS.

## What attempt 7 left

42 of 244 Google records failed `60_text_column_right_edge`. A sub-agent read of the remaining
refusal buckets (FINDINGS/27DEC-COLUMN-NEXT-ARM-AFTER-ATTEMPT-7-27DEC-agent.md) named the one
untried, defensible arm: the check-60 line-text key `_key` (verify_google.py, inside the check-60
block) strips six zero-width characters but not the other non-printing ones.

**The false positive, on a named line.** `balance-sheet-two-columns-of-figures` was charged `over`
on its left figures column (col 3, left 257.28, rs 287.63, rg 345.96, threshold 317.48). The line
that set rg is the centred header `(  in crore unless otherwise stated)` — not a figure, and it
belongs to no source column. The source's twin is `(\u0000 in crore unless otherwise stated)`: the
PDF text layer carries a U+0000 where the page draws a zero-width separator, so
`all_text.get(_key(t))` missed, the line fell to the nearest-left-edge fallback, and was filed into
the figures column. The check's own docstring: "a line that is not in a source column cannot
overrun one". The render centres that header on 297.64 and the source on 297.63 — the column did
not move.

## The change

`tools/p2w-bench/verify_google.py`, `_key` inside the check-60 block, one expression:

    BEFORE  return " ".join(t.translate(ZW).split())
    AFTER   return " ".join("".join(" " if unicodedata.category(ch) in ("Cc", "Cf") else ch
                                    for ch in t.translate(ZW)).split())

Cc/Cf become a space, not nothing, so `Total\n5` cannot weld into `Total5`. Everything else is
untouched: `len(gcol) >= 3`, `sub >= 0.8*len(gcol)`, `len(pairs) >= 3`, the per-face median and the
two-pair agreement test, `med < SUBST_RATIO`, `|r0 - med| <= SUBST_SPREAD`, the predicted edge,
`RIGHT_OVERRUN 6.0` / `RIGHT_UNDERRUN 8.0` / `SLACK_CAP 40.0` and the `far` net.

## Measured — both renderers, all 244 documents

* **Control first.** HEAD's `verify_google.py` re-scored over the same Google exports of the tree's
  .docx reproduces the committed verdicts exactly on the three probed documents:
  `balance-sheet-two-columns-of-figures` 40/42 (fails 18, 60), `301_lab_report_panel` 46/47,
  `326_itr_computation` 45/47.
* **After**, all 244 Google records re-measured on the new check code (gcheck, release
  `p2w-restamp7-27dec`, suffix `keynp27a`, 244 of 244 scored, 0 refused), compared name-set to the
  committed store:

    | document | Google before -> after | gained |
    |---|---:|---|
    | balance-sheet-two-columns-of-figures | 40/42 -> **41/42** | 60_text_column_right_edge |

  0 documents lost a check, 0 documents newly failed anything (244 of 244 compared by check NAME,
  not by count).
* `60_text_column_right_edge` failures in Google: **42 -> 41** of 244.
* LibreOffice: `balance-sheet-two-columns-of-figures` 40/42 -> 41/42 (same gain), 0 lost.
* Google clean **28 of 244** (unchanged — the document still fails 18_displacement), LibreOffice
  clean 75 of 244, refusals 0 / 0.
* `regress.py --check` PASS; txt gate PASS (244 documents, 0 worse).

## What this does not do

`defect-group-big:column` is still open (8 of 10 attempts). No document becomes clean. The other
41 `60` failures are unchanged; the sub-agent's read of them is that the remaining buckets
(`gcol < 3`, `hit-fallback kg_n=0`, `med >= SUBST_RATIO`, the `over` leg, `far`) hold no further
defensible check-side lever and no untried engine lever.

## The restamp this owes

`verify_google.py` is hashed into `checks_stamp`, so all 244 Google records were re-measured in
this run on the new check code (sha1:772f4b9e208e6c9c); 244 of 244 carry it, 0 stale by check.
