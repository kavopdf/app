# The txt table has been publishing zero abstentions for 154 documents

**01 Dec 2026 · fixer run · `tools/p2w-bench/restamp_txt.py` and the two tables it publishes**

## What was wrong

`restamp_txt.py --apply` computes a row's `abstained` as **`total - applicable`**, and it carries a
comment dated 23 Nov explaining exactly why:

> `applicable - passed` was a second copy of the failure count wearing another name, and it read 0
> whenever a document passed everything, however many checks had not run at all.

The fallback in that same expression is `r.get("total") or (applicable + abstained)`. **The producer never
wrote `total`** - the record it appends to `RESTAMP-TXT.jsonl` carried `applicable`, `passed`, `failed`,
`failed_ids`, `txt_size`, `txt_mtime` and nothing else. So the fallback fired on every document, and the fix
of 23 Nov was silently undone by the producer a day later.

## Measured

A restamp of all 214 documents on the current corpus (engine `e0388ef4`), before and after the one-line
producer fix:

| | before the fix | after |
|:--|--:|--:|
| rows with `abstained = 0` | **154** of 214 | 0 of 214 |
| `01_stamp_rotated_15deg_upright` | `10,10,0,0` | `10,10,0,2` |
| `334_patent_document` | `7,7,0,0` | `7,7,0,5` |
| `340_bill_of_lading` | `7,7,0,0` | `7,7,0,5` |
| `RANKING-TXT-BASELINE.csv`, every row | `abstained = 0` | its real value |

A document published as `7,7,0,0` reads as *seven of seven checks passed*. It is really *seven of the seven
that ran, out of twelve* - five checks were never offered. That is the exact confusion the charter warns
about ("A document called 'passes all 42' may never have been offered checks 43-47, which is a pass it did
not earn"), published in the table the next run plans against.

`RANKING-TXT-BASELINE.csv` was wrong for **all 214** rows, so the baseline the regression check compares
against had no abstention column either.

## The second defect, in the same function

The producer wrote `failed_ids = ""` for a document that fails nothing, while the published table writes
`"-"`. `_ids()` reads both as the empty set, so nothing was wrong with the *meaning* - but re-stamping 214
documents rewrote all 210 clean rows, which buries the one row that really moved. The producer now writes
`"-"`, and the diff of this commit is one row plus the abstention column.

## What the corrected table says

**210 of 214 clean (98.1%)**, 4 failing - and `600_reviewed_invoice_with_annotations` is one of the two
documents that moved:

| document | before | after |
|:--|:--|:--|
| `600_reviewed_invoice_with_annotations` | `8,7,1,0,t12_word_invention` | `8,8,0,0,-` |

That is the annotation allow-list + appearance-dedupe change (already in the engine at `2d7332b4`,
`PdfToWord.java:958` and `:2484`) doing what `FINDINGS/T12-ANNOTATION-NARROWED-MEASURED-01DEC.md` predicted:
83 invented characters to 0, 7/8 to 8/8, PASS. The table simply had not been re-measured since, so the corpus
read 209 clean when it was 210.

## Blast radius

No document gets worse: 1 newly clean, 0 newly failing, 213 unchanged on pass/fail. The abstention and
`failed_ids` changes are reporting only - `verify_txt.py` was not touched, and no `.docx` byte is affected
(`restamp_txt.py` reads `out/*.txt` and the corpus PDFs).

## Falsifier

If a document's `abstained` is still 0 after this change and a live `verify_txt.py` run on the same pair
prints a non-zero abstention count, the producer is not the only writer of that column and this fix is
incomplete.
