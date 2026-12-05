# The `.txt` leg can earn its stamp on its own, and the gate's `.txt` refusal is now gone

05 Dec 2026 · relay · measured on the 244-document corpus

## What the last report said, and what the tool actually does

`LAST-MESSAGE.md` (05 Dec, 04:00 slot) closed with:

> `restamp_txt.py --apply` writes `STATE-TXT.json` but not `txt/ENGINE-STAMP.json`, the file
> `regress.py` reads ... The stamp is earned only by `regress.py --stamp`, which refuses while any
> format in scope is unmeasured, so a both-scope change can never stamp its `.txt` half without
> also re-measuring the `.docx` half.

The first sentence is right. The conclusion is wrong, and it is the reason two runs in a row
left the gate refusing on `ENGINE CHANGED (txt)`.

`regress.py --stamp` takes `--only`, and `--only txt` refuses only on the `.txt` half being
unmeasured. It is not gated on the `.docx` half.

## The measurement, in order

    python3 tools/p2w-bench/restamp_txt.py --run --budget 250    # 244 scored in 33 s
    python3 tools/p2w-bench/restamp_txt.py --report              # 0 newly clean, 0 newly failing, 244 unchanged
    python3 tools/p2w-bench/restamp_txt.py --apply               # wrote RANKING-TXT.csv (244 rows), kept the baseline
    python3 tools/p2w-bench/regress.py --stamp --only txt        # stamped txt to engine d9851b5a9c18b3a3

Before: `txt/ENGINE-STAMP.json` = `{"txt": "6a6b1c4d50da1e4a", "docx": "070054f9fae91c57"}`.
After: the `txt` key reads `d9851b5a9c18b3a3`, the engine in the tree.

`regress.py --check` before and after, same tree, same engine:

| line | before | after |
|:--|:--|:--|
| `ENGINE CHANGED (docx)` | present (070054f9 vs 80af8cbf) | **present, unchanged** |
| `ENGINE CHANGED (txt)` | present (6a6b1c4d vs d9851b5a) | **gone** |
| `txt : 3 REGRESSION(S)` | the same three, `t13_amount_columns` | **the same three, unchanged** |
| `google-safe` | SKIPPED | SKIPPED |

So the `.txt` leg is now measured on the engine in the tree and says so. Nothing was re-based:
`RANKING-TXT-BASELINE.csv` was kept, and the 3 regressions are still counted against it.

## The 3 regressions are not stale

The reason the `.txt` stamp could not be taken was that the table was from `6a6b1c4d`. It was
worth asking whether the three `t13_amount_columns` failures were an artifact of that older
engine. They are not: on `d9851b5a`, `restamp_txt.py --report` prints **0 newly clean, 0 newly
failing, 244 unchanged**. All three fail on the current tree. That is a measured refutation of
"the regressions are stale", and it is why the gate's `txt : 3 REGRESSION(S)` line survived the
re-measure.

## `416_many_tiny_pages`: the `.txt` was missing, and converting it has a side effect

`restamp_txt.py --apply` refused with `416_many_tiny_pages errored (missing pdf or txt)`. The
document is exempt from the `.docx` measure by design (`EXEMPT.json`), and `corpus-convert.py`
therefore never wrote it, so it had no `.txt` either - while `RANKING-TXT.csv` carried a row for
it reading 9/9 passed. That row was a pass the document never earned.

Converting it writes both halves. `ConvertOne` on the 300-page PDF takes seconds, not the three
290-second calls `EXEMPT.json` describes (that budget is for `p2w.py`'s score, not for the
conversion):

    java -Xmx700m -cp out:libs/... ConvertOne 416_many_tiny_pages.pdf out
    416_many_tiny_pages  pages=300  paragraphs=900

**The side effect, measured.** With `416_many_tiny_pages.docx` present, the next
`regress.py --check` added a refusal that was not there before:

    REFUSED - a construct Google ignores has spread:
    w:spacing-letter: 27 documents carry it, the mark is 26
    w:drawing: 14034 instances, the mark is 13983
    wp:anchor: 14034 instances, the mark is 13983
    w:before-any: 22641 instances, the mark is 22595
    w:spacing-letter: 406 instances, the mark is 397

The deltas are the document itself: +51 drawings, +51 anchors, +46 `w:before`, +9
`w:spacing-letter` on one more document. The `.docx` population the marks were re-based on is
243, and 416 is exempt from it.

**So the correct shape is a `.txt` without the `.docx`.** Removing the `.docx` this run had just
created (a file of my own, minutes old - nothing pre-existing was deleted) returned the marks to
`google-safe : SKIPPED`, identical to HEAD, and kept the `.txt` that the `.txt` leg needs. Both
legs are then in the state they are designed for: 244 `.txt` scored, 243 `.docx` measured with
416 exempt.

Anyone who runs `corpus-convert.py` on a cold pod will re-create that `.docx` and inherit the
spread refusal. That is the one thing to fix next in `corpus-convert.py`: it should skip the
`.docx` for an exempt document and still emit the `.txt`.

## What is still blocking the gate

1. `ENGINE CHANGED (docx)`: `RANKING.csv` is on `070054f9`, the tree is `80af8cbf`. This needs
   the full 43-minute `score-slice.py` loop on this pod - 243 documents to go, 0 scored here.
2. `txt : 3 REGRESSION(S)`, `t13_amount_columns`, unchanged and now measured on the current
   engine. The previous run's agent built a reflow that clears 2 of 3 without paying
   `t02_position` (`FINDINGS/T13-AMOUNT-COLUMNS-05DEC-agent.md`), but it shipped no patch file -
   only a description - so it has to be written from the description.

Neither of these is caused by this run's change, and the change adds no refusal of its own.
