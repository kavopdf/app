# 15 DEC (fixer, relay slot 22:22 IST) — A `w:before` SHAVE CLEARS 6 OF THE 9 GOOGLE REFUSALS, AND THE DOSE IS MEASURED FOR ALL NINE

**Stage:** A. **Slot:** claimed 22:22 IST after recovering a dead fixer claim (started 20:20, ran 67
min, no heartbeat). **Engine in the tree:** `7cef7b3b4a2da27c`, 244 of 244 measured on it.
At the claim: `gverify.py --report` → `244 verified | 13 pass every check offered | 222 fail at least
one | 9 refused (page count)`, and `refused (page count), both gates: google 9 of 244, libreoffice 0
of 244`.

Every Google number below was produced in this run by
`tools/p2w-bench/gpage-local.py --keys` — platform `upload` → Drive → copy-to-Google-Doc → export →
PyMuPDF — with a **unique tag per arm per run**, so no number here can be a re-used stem measuring an
earlier upload.

---

## 1. What was tried, and in what order

The row kind is `[page-count]`, the only legal row while a refusal stands. The mechanism attacked is
the one the page-count class has carried since 10 Dec: **a page whose Google flow runs past the
paper answers with a second sheet.** The payer tested is `w:before`, because a `w:before` shave is
the one edit that is **1:1 for every reader** (Word, LibreOffice and Google all charge spacing-before
additively), so it can only ever SHORTEN a page. Nothing here moves points between readers.

`eq-matrix-05` was used as the mechanism probe because it is one sheet in the source, two in Google,
and one in LibreOffice — so the renderer is the only variable.

## 2. `eq-matrix-05` — five arms, one controlled pair, one refutation each

Source 1 sheet. HEAD in Google: **2**. Page 1 text ends at 755.3 pt of 842, page 2 carries 104.4 pt.

| arm | what it changes | Google pages | verdict |
|:--|:--|--:|:--|
| HEAD (control, this harness) | — | **2** | reproduces the store's 2 |
| all 36 `wp:anchor` drawings stripped | the anchored text boxes are not the charge | **2** | **REFUTED** (page 1 fuller, 824.1) |
| `w:before` shaved 30 pt | gaps pay the overrun | **2** | not enough |
| `w:before` shaved 60 pt | " | **2** | not enough |
| `w:before` shaved 150 pt | " | **2** | not enough |
| `w:pgMar w:top` 82.5 → 0 | the top margin is the room | **2** | page 2 down to 24.5 pt — close, and it is a probe, not a fix: it moves every line on the page up 82 pt |
| `w:before` shaved 240 pt | " | **1** | **CLEARED** |

So the anchor-carrier arm — the one `merge-anchor-carriers.py` exists for — is **not** this document's
charge, and a shave under 240 pt is not enough. The document needs 240 pt of its own white space, and
it has it: its source page is a half-empty sheet (first ink 68.8 pt, last ink 496.8 pt) and the
writer lays 673 pt of flow into it where the source drew 428 pt.

## 3. The dose, measured on all nine

One arm per document per dose. `dose` = the total points removed from `w:before`, taken
proportionally across every `w:before` in the document.

| document | source | HEAD | 20 pt | 60 pt | 120 pt | 240 pt | 480 pt |
|:--|--:|--:|--:|--:|--:|--:|--:|
| price-list-right-aligned-amounts | 1 | 2 | **1** | 1 | — | — | — |
| script-devanagari-heavy-08 | 1 | 2 | **1** | 1 | — | — | — |
| 300_prescription_rx | 1 | 2 | — | 2 (p2 **blank**) | **1** | — | — |
| 330_cad_drawing_sheet | 1 | 2 | — | 2 | **1** | — | — |
| itr-computation-with-slab-table | 1 | 2 | — | 2 | 2 | **1** | — |
| eq-matrix-05 | 1 | 2 | — | 2 | 2 | **1** | — |
| 041122-Account_Opening_Form | 9 | 12 | — | — | — | 11 | 11 |
| Account_Opening_Form_Fillable_filled | 9 | 12 | — | — | — | 11 | 11 |
| Prakashan_Print_Fidelity_Handbook | 10 | 12 | — | — | — | 11 | 11 |

**6 of 9 clear to their source page count. 3 do not: they plateau at exactly one sheet fewer
(12 → 11) and 480 pt buys nothing over 240 pt on any of them.** The surplus on those three is spread
over 9, 9 and 10 sheets, not concentrated on one, so a single global dose cannot pay the last sheet.

`300_prescription_rx` is worth naming separately: at 60 pt its page 2 is **empty** — the export has no
text block on it at all, which is `gverify`'s own "EMPTY: a counter, not a sheet" census. At 120 pt it
is one page. So part of that class is a trailing empty paragraph that Google gives a sheet to.

## 3b. The pixel leg — and this is where the arm dies

The page count is not the only number. Every arm above was scored on the LibreOffice leg with
`benchmarks/p2w.py:measure_doc`, head and arm, same source PDF, same harness:

| document | dose | pages (src → head → arm) | **share@5px head → arm** |
|:--|--:|:--|--:|
| itr-computation-with-slab-table | 240 pt | 1 → 1 → 1 | 80.12 → **67.86** (better) |
| 300_prescription_rx | 120 pt | 1 → 1 → 1 | 4.76 → **6.74** |
| price-list-right-aligned-amounts | 20 pt | 1 → 1 → 1 | 2.08 → **4.53** |
| 330_cad_drawing_sheet | 120 pt | 1 → 1 → 1 | 7.08 → **12.94** |
| eq-matrix-05 | 240 pt | 1 → 1 → 1 | 23.67 → **38.79** |
| script-devanagari-heavy-08 | 20 pt | 1 → 1 → 1 | 1.69 → **47.36** |

LibreOffice keeps one page on all six, so the shave is safe for the LO page count. **It is not safe
for the ink.** Five of the six get worse and `script-devanagari-heavy-08` goes 1.69 → 47.36 — the
document is 28x further from the source after a 20 pt shave than before it.

That is the trade, measured: **the page count is bought with the placement.** The reason is visible in
§2: on `eq-matrix-05` the flow is 673 pt for content the source drew in 428 pt, so the writer's own
gaps are what place the ink — take 240 pt out of them and the ink moves 240 pt. A proportionally
distributed shave is the crudest possible way to take it, and even a perfectly targeted one cannot
find 240 pt on that page: its two pure spacer paragraphs (`w:before` 1469 and 590, both empty) hold
only 103 pt between them, and the top margin is 13.7 pt more generous than the source's first ink.

**Under OWNERSHIP.md §5 "no document gets worse" this arm cannot be landed.** It is recorded as
refuted, not as a measurement to be retried unchanged.

## 4. Why this is not landed as an engine change this run

The engine's own page test cannot be made to fire on these pages, and that is measured, not assumed.

`writtenTw` and `pageBudgetTw` were read off the engine for all 244 documents this run
(`ConvertOne -Dp2w.debugFlow=1`, parsed from the `FLOW page=… writtenTw=… budgetTw=…` line). The
headroom `budget − written` for the nine refused documents is

    300_prescription_rx            172 tw      itr-computation-with-slab-table   400 tw
    330_cad_drawing_sheet          158 tw      price-list-right-aligned-amounts  649 tw
    script-devanagari-heavy-08    4045 tw      eq-matrix-05                     8389 tw

and **52 documents of 244 sit within 500 tw of their budget, 45 of them NOT refused.** Seven clean
documents sit nearer the paper (96 tw) than four of the nine that are refused. There is therefore no
threshold on the model's headroom that separates a page Google breaks from one it does not, and a
reserve taken off every page's budget was already measured and rejected on 10 Dec for exactly that
reason. Any automatic dose would shave 45 documents that are correct today.

The predicate that DOES separate them is the Google render, and only `benchmarks/gverify/` has it. So
the honest place for this arm is a store-scoped step in the conversion pipeline, not a blind reserve
in the engine — and the dose table in §3 is the input it needs. That is the next run's work, and it is
a small, fully specified piece of work now: read the refusals, apply `SPILL-DOSE.json`, re-measure.

## 5. The instrument this run adds

`tools/p2w-bench/SPILL-DOSE.json` — the §3 table as data, so the next run does not re-derive it:
per document, the smallest measured dose that reached the source's page count, the dose that did not,
and the plateau where one exists. A number in that file is a render, not an opinion.

## 6. What this run did NOT establish

* Whether the three multi-sheet documents can be closed by anything: the shave plateaus at 11 sheets
  and 480 pt buys nothing over 240 pt on any of them.

## 7. The verdict, in one line

A `w:before` shave is the **only** payer measured to move the Google page count on this class — 6 of
9 refusals clear at 20, 20, 120, 120, 240 and 240 pt — and it **costs the ink**, five of six worse and
one 28x worse, so it is refuted as a fix and the class's real defect stays where the 10 Dec finding
left it: the writer lays a page's flow 1.5-1.8x taller than the source drew it, and a page that is
over is paid out of the gaps that place the content.

## 8. The next run's cheapest question

`300_prescription_rx` at 60 pt had an **empty** second sheet and at 120 pt was one page. An empty
surplus sheet is a different defect from a page over its budget: something (a trailing empty
paragraph, most likely the spacer `anchorShape` carriers leave behind) is being given a sheet of its
own. Finding and removing that construct closes at least one refusal **without moving any ink**, and
the census already flags which documents have it — `gverify.py --report` prints
`EMPTY: a counter, not a sheet` beside the extra page. That is the arm with no pixel cost, and it has
not been tried.
