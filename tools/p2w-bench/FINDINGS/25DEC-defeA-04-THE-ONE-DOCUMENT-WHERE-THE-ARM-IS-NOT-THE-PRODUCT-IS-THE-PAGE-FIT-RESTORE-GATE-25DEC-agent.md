# 25 DEC — defeA-04: the one document where the arm build is not the product is the `_page_fit` restore gate / a stale cache key

Agent A (read-only, no edits). Question: why does a fresh `variant-convert.py` build differ from
the product build on exactly one of the 244 documents, `table-across-page-break-repeated-header`?

## Answer

The 8-twip delta is `page-fit.py`'s arithmetic and nothing else in the five-pass chain can write it:

* `page-fit.py:306` — `new = max(1, max(1, int(round(target/15.0))) * 15 - 8)`; `round(360/15)*15 - 8 = 352`,
  the product's `w:trHeight` to the twip (`BUCKET = 15`, `page-fit.py:62`).
* `page-fit.py:265-290` `shrink_cell(tc, delta)` pays the row's delta out of the cell's first
  paragraph's `w:before`: `187 -> 179`, `w:line="9"` untouched; three cells in that row ⇒ the three
  paragraphs at 179.

The serialization signature agrees: `page-fit.py:488` writes with
`etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)` — the product's
`<?xml version='1.0' …?>` and self-closed `<a:srgbClr val="…"/>`. The variant build carries the
raw engine bytes (double-quoted declaration, open/close pairs), i.e. the fit was **undone** by the
restore gate at `corpus-convert.py:598-601` (`_fit_costs`, `:632-658`) which returns "keep the
pre-fit copy" when the measurement is unavailable, when the fit does not improve share5 by > 0.05,
or when the document is listed in `page-fit-restore-cost.json`.

`page-fit-restore-cost.json` is `"documents": {}` and its whole `_history` is this one document
(added 19 Dec "keeps the fit", removed 20 Dec on a re-measurement) — it is the only document whose
fit decision has ever flipped.

## The mechanism that makes it stale

The cache key is `engine + pdf signature + docx hash/size` only (`corpus-convert.py:932`,
`doc_fresh` `:945-983`): the post-pass code and `page-fit-restore-cost.json` are not part of it, so
a cached `.docx` stays "fresh" while `_page_fit`'s decision for it has changed underneath. The arm
build always runs today's passes into an empty directory, so it re-derives the decision.

Corroboration: the committed copy at
`benchmarks/gverify-stage/table-across-page-break-repeated-header.docx` has `trHeight 360`,
`before 187` and the raw declaration (hash `d677f6a8`, RESTAMP-PROOF.json:304) — the state the
fresh arm produced, not the 352/179 the product build now shows.

## Is the arm therefore not the product on this document?

The arm is what the current code produces from scratch; the **product cache** is the one carrying a
kept `_page_fit` fit the current code no longer authorises. The next attempt should re-derive the
product copy for that document (`corpus-convert.py --force` or drop its key) before calling the two
different.

## The experiment that confirms it

Run `fit_docx(docx, dry_run=True)` on the raw build and print `_fit_costs(keep, docx)`; and read
`/scratch/work/p2w/.keys/table-across-page-break-repeated-header.json` — if its docx hash/size
matches the 352/179 file while `documents` in `page-fit-restore-cost.json` is empty, the cause is
proven without touching a file.
