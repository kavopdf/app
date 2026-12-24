# The mate-attach fix recovers all 19 lost tokens on `eq-inline-01` and exposes the `t04` line ceiling

**24 Dec 2026 · fixer slot 06:22 IST · frozen row `txt:eq-inline-01` · attempt 2 of 3 · outcome
`reverted` · engine before and after `f909929be1cbc03c` (the arm built `5fdbdeaf9adc3561`)**

## The change that was built

`PdfToWord.toParagraphs()` skips every line whose `mate` flag is set. `mate` is set when a row is
**claimed** (the same-baseline, other-column scan at `PdfToWord.java:5714`), but a mate is only ever
**attached** by `addRowMates()` (`:5878`), which runs only when its owner starts a paragraph
(`if (group.size() != 1 || line.rowMates == null) return;`). An owner that was joined to the
paragraph above as a continuation never starts one, so its mates were skipped and their text was
written nowhere — the diagnosis in
`FINDINGS/23DEC-EQ-INLINE-01-LOSES-ELEVEN-WORDS-IN-THE-MODEL-23DEC-fixer.md`.

The arm, three edits in one file (`app/src/main/java/com/kavopdf/app/engine/PdfToWord.java`):

1. new `Line.mateAttached` boolean;
2. `addRowMates()` sets `m.mateAttached = true` when it adds the mate to the group;
3. the grouping loop skips `if (line.mate && line.mateAttached) continue;` instead of `if (line.mate) continue;`.

A claimed mate that was never attached is therefore treated as an ordinary line.

## Measured, before and after

Built (`build-engine.sh`, 7 s), corpus converted 244/244 (`corpus-convert.py --ensure`, 4.0 min).
37 of 244 `.docx` changed; `word/document.xml` moved on **3**: `041122-Account_Opening_Form`,
`Account_Opening_Form_Fillable_filled`, `eq-inline-01`.

### `.txt` (verify_txt.py on the same source PDF and the `.txt` this engine writes)

| check | HEAD | arm |
|:--|:--|:--|
| `t01_word_accuracy` | 92.3 **FAIL** | **100.0 PASS** |
| `t04_structure` | 33 lines, PASS | **36 lines, FAIL** (source 16 rows) |
| `t03_symbols` / `t07_symbol_counts` / `t12_word_invention` | pass | pass |

So the 19 lost tokens and all 27 missing characters are recovered — the finding predicted ~96.8 and
the arm reaches 100.0 — and the document **still fails exactly one check**, `t04_structure`
instead of `t01_word_accuracy`, because the three recovered lines push the `.txt` from 33 to 36
against the drawn-segment ceiling (`verify_txt.py:2440`: `len(lines) <= src_segs * MAX_LINE_DRIFT`).
`.txt` clean stays **240 of 244**.

### Google (gcheck.py, release `p2w-mate-5fdbdeaf-24dec`, suffix `m24mate`, all 3 moved documents)

| document | Google HEAD | Google arm | LO HEAD | LO arm |
|:--|:--|:--|:--|:--|
| `eq-inline-01` | 32/42 | 32/42 | 31/42 | 31/42 |
| `041122-Account_Opening_Form` | 26/47 | 26/47 | 29/47 | 29/47 |
| `Account_Opening_Form_Fillable_filled` | 24/47 | 24/47 | 28/47 | 28/47 |

No check gained and none lost on either renderer, in either direction.

## Why it was reverted

`regress.py --check` refused on exactly one clause after the three Google renders:

    google-safe : eq-inline-01: w:drawing 16 now, the mark has 15 for this document
                  eq-inline-01: wp:anchor 16 now, the mark has 15 for this document

The recovered line carries one drawing. The mark may only be raised with a reason that the old
number was a measurement of another engine, and here the rise is this change — so the ratchet is
right and the arm does not land. With the `.txt` still failing a check and no Google check moved,
the change buys fidelity and no clean document.

Reverted: source restored, engine rebuilt (`f909929be1cbc03c`), corpus re-converted, the 3 documents
re-measured in Google (suffix `m24rev`, results identical to HEAD), `regress.py --check` **PASS**.

## What the next run should take

`t04` is the ceiling now, and its cause is upstream: `toLines` cuts one drawn baseline at
`outlier = Math.max(6f, median * 0.85f)` (`PdfToWord.java:4444`), so every inline-equation gap
(6.1–13.0 pt on this page, 19 cuts) becomes its own line. That arm belongs with this one: the
fragmentation fix is what turns the 36 lines back into the page's rows, and only then does
`eq-inline-01` pass both `t01` and `t04`.
