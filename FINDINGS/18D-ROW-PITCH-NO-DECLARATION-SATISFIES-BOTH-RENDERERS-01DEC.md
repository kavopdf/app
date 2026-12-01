# 18_displacement row pitch: no `w:trHeight` declaration can satisfy both renderers

**01 Dec 2026 · fixer run · two agents, two independent measurements · conclusion is a CLOSED line, not a fix**

Class: `18_displacement`. Largest docx class in the corpus. 23 documents fail only this check;
12 more fail it with `59_shape_anchor` (which is 18 charged a second time), 8 with
`60_text_column_right_edge`, 3 with `27_text_off_page`, 3 with `53_embedded_faces`.

## What was already known

`FINDINGS/18-DISPLACEMENT-GUARDED-PATCH-MEASURED-IN-GOOGLE-30NOV-fixer-2300.md` recorded a patch
(`tools/p2w-bench/PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch`, 5 hunks, 82 lines, `DocxWriter.java`)
that was **measured in Google on 30 Nov and made 2 documents clean in Google**: `303_discharge_summary`
and `342_*`. It was then priced and reverted
(`18-DISPLACEMENT-GUARDED-PATCH-PRICED-AND-REVERTED-30NOV-fixer.md`), whose recorded reason was a
stamp mismatch:

```
ENGINE CHANGED (docx): table measured on f4ce54f257d15f1c, the tree is 072b500a4f61de28
           An unmeasured change is not a pass. Re-measure, then --stamp.
REFUSED. This commit would land a regression or an unmeasured engine.
```

That is a *measurement* refusal, not a *quality* refusal. So the question this run asked was: is the
patch actually good, and the gate merely un-fed?

## Measurement 1 - the revert was hiding a real regression (agent A)

Re-measured with the gate's own scorer (`benchmarks/p2w.py::measure_doc`) on the 6 documents that fail
`18_displacement` alone on the current engine (`a05b20eb05fe0fc8`). Harness validated first: HEAD
reproduces `RANKING.csv` for 303 exactly (1.31 / 0.0 / 1.92).

| doc | share@5px HEAD -> 30NOV patch |
|:--|:--|
| 303_discharge_summary | 0.00 -> **0.62** |
| 320 | 0.00 -> **0.47** |
| 342 | 0.00 -> **2.08** (leaves the clean band) |
| 341 | 0.00 -> **7.55** (max_pt 2.40 -> 23.52) |
| 306 | 1.11 -> **1.64** |
| 325 | 0.00 -> 0.00 |

**5 of 6 worse, 0 better, in LibreOffice.** `regress.py` refuses "share@5px went UP for any document",
so the patch is not gate-passable as written. The revert reason on record was wrong about *why*, but the
outcome was right: the patch trades 2 Google documents for 5 LibreOffice regressions.

Also corrected: the document that got worse in Google, `314_tender_rfp_boq` (44/47 -> 41/47, gaining
`18_displacement` + `25_invisible_text`), belongs to the **unguarded** patch. The guard exists to block
it, and the guarded patch made no Google document worse.

Also corrected: the "23" in the 26 Nov brief is stale. The store today holds **21** solo-18 rows across
mixed engines, of which **6** are on the current engine.

## Measurement 2 - why no declaration can work (agent B)

Mechanism, measured by reading rule positions out of the LibreOffice PDFs' own drawings
(`soffice --headless --convert-to pdf`, PyMuPDF) and comparing against the source PDF:

- **HEAD** (`w:trHeight` 300 tw, cell content 220 tw) on 303: rules at 273.2, 288.2, 303.2, 318.2,
  333.2, 348.2 -> **pitch 15.00 pt**, which is exactly the source's own 15.00 pt. HEAD is already
  exact in LibreOffice on this row.
- **30NOV** (`w:trHeight` 285 tw, content 285 after the patch's +65 tw fill-back): pitch 14.60
  = 285 + 7.5, i.e. the floor plus **half** the 15-tw border pair.
- The `w:trHeight` floor binds at HEAD. LibreOffice charges the half pair **only when the cell content
  is the binding term**; when the floor binds it charges nothing. Google charges the full pair either way
  (the 300 -> 315 the 30 Nov run measured).

With `M = max(trHeight, content)`:

```
LibreOffice lays   M + 1/2 pair   when content binds
                   M             when the floor binds
Google lays        M + pair       always
```

**The two differ by at least half a pair per row, whatever the engine writes.** Since HEAD's floor
binds, HEAD is exact in LibreOffice and any subtraction is a pure loss there. Declaring
`pitch - 1/2 pair` is the minimax answer - each renderer out by half a pair - not an exact one.

## The variant that was built and refuted

`tools/p2w-bench/PATCHES/ROW-BORDER-PAIR-HALFPAIR-01DEC.patch` (104 lines, `DocxWriter.java`, applies
clean to HEAD): the `tableFollows` guard, `rowHeightTw - borderPairTw/2` instead of
`- borderPairTw`, and a `!pairCorrected` guard so the +65 tw fill-back never lands. **Saved, NOT applied.**

One document, 303:

| variant | trHeight | share1 | share3 | share5 | max_pt |
|:--|--:|--:|--:|--:|--:|
| HEAD | 300 | 1.31 | 0.02 | **0.0** | **1.92** |
| 30NOV | 285 | 4.69 | 1.64 | 0.62 | 3.84 |
| HALFPAIR | 293 | 2.10 | 0.03 | 0.0 | 1.92 |

Three times better than 30NOV, and **no better than HEAD**. Six documents: 3 worse, 0 better, 3 unchanged
(324: 0.00 -> 4.81; 341: 0.00 -> 6.92; 306: 1.11 -> 1.74). On the gate's own criterion (share5 up =
worse) the variant fails. `regress.py --check` was **not** run to completion - the full-corpus score was
at 48 of 261 chunks when the run ended - so **no pass is claimed**. Expectation: refused.

## What this closes, and what it opens

**CLOSED: the row-pitch declaration.** No `w:trHeight` value makes Google and LibreOffice agree on a
bordered table row, because the two renderers charge different fractions of the border pair and the
fraction LibreOffice charges depends on which term binds. Every future attempt at this class that
works by adjusting `w:trHeight` will be trading one renderer for the other. **Do not spend another run
on it.**

**OPEN, and this is the lead:** remove the pair from the row's border-box entirely - a **borderless row
plus a drawn rule** - so there is no pair for either renderer to charge. That is a different construct,
not a different constant, and neither agent tested it. It is the only route the measurements above
leave open.

**Unmeasured in this run:** Google itself. Neither agent had a Drive round trip, so every Google number
here is quoted from committed findings, not re-derived. The one Google claim worth re-checking is
whether 303 and 342 are still clean in Google on the **current** engine - the only Google evidence is on
the now-deleted engine `072b500a4f61de28`, and HEAD's `b78ac1bf` reverted the `cellBeforeTw` line the
30NOV patch fed, so 303's cell `w:before` is 274 tw at HEAD+patch against 219 tw on the old base. The
recorded Google result describes a `.docx` HEAD can no longer produce.
