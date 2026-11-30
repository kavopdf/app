# The row-pitch correction has no structural guard that keeps 303 and 342: three narrowings measured, all of them lose the two Google-proven documents

**30 Nov 2026 · relay fixer run, slot 23:19 · engine HEAD `f4ce54f257d15f1c`, patch measured at `072b500a4f61de28`, `cce2e943ae23afdf`, `8d789496f2844af6`, `db8140ebd9a8b4aa`**

The last run left one instruction: land `PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch`. This run did not
land it, and the reason is measured, not cautious. **The patch cannot be landed under rule 3 as it stands**,
and the guard that was supposed to make it safe does not exist in the form the class needs. What follows is
the measurement that shows that, so the next run does not spend a slot looking for the same guard.

## 1. First, the blast radius, measured independently

The 13:01 run measured the patch as changing **31 of 214** documents by a hash of the `.docx` *content*
(zip entries, not the file, so the zip wall clock is excluded). This run measured the same number from a
different pod, a different conversion and a different hashing script:

| | |
|:--|:--|
| HEAD converted on `f4ce54f257d15f1c` | 214 of 214, 2.5 min |
| patched (`072b500a4f61de28`) converted | 214 of 214, 1.5 min |
| documents whose **content** changed | **31** |

The list is committed as `benchmarks/DOCX-CHANGED-31.json`. The 129 in `benchmarks/DOCX-CHANGED.json` is the
byte-changed set and is not this number. **31 is confirmed by a second independent measurement and should be
quoted from now on.**

## 2. Why the patch cannot land, stated as one number

Two measurements already in the repository, both on the whole corpus, both against the same patch:

| renderer | what it says |
|:--|:--|
| **Google** (`FINDINGS/RESTAMP-IS-15-MINUTES-AND-THE-PATCH-ADDS-FAILURES-30NOV-fixer.md`) | clean 48 → **50**, but failing check-instances 515 → **545**; `01_page_count` 0 → **5**, `55_orientation_mix` 0 → **5** |
| **LibreOffice** (`FINDINGS/ROW-PITCH-GUARDED-COSTS-15-OF-31-30NOV-fixer.md`) | **15 of the 31** changed documents worse by more than the ±0.5 pt noise floor; worst `370_offer_letter` 7.63 → 20.26 |

Rule 3 is "no document gets worse", and five documents newly failing `01_page_count` is five documents getting
worse in the renderer the user opens. **A patch that buys two clean documents with five page-count regressions
is not landable, and the last run's "land it, and do nothing else" was written from the four-document A/B
without the 31-document population.** The 22:18 run's own arithmetic about the gate is correct — the Google
leg of landing really is cheap — but cheap to *measure* is not the same as safe to *keep*.

## 3. The guard the class needs does not exist in a structural form. Three were built and measured.

The correction moves the page's FLOW and not its DRAWING. So the safe population is "wherever a flow change
cannot reach anything a check reads". Three structural readings of that were implemented on top of the wide
patch, built, and the whole corpus reconverted to get the exact blast radius of each. The blast radius is a
content hash, so it is exact and it costs 4 minutes, not 43.

| variant | guard | documents it changes | contains `303`? | contains `342`? |
|:--|:--|--:|:--:|:--:|
| **wide** (the patch on the shelf) | no **table** follows on the page | **31** | yes | yes |
| **A** | no flowing block follows **and it is the last page** | **2** | **no** | **no** |
| **B** | no flowing block follows on the page (any page) | **4** | **no** | **no** |
| **C** | as B, but a *pinned* paragraph (drawn beside a table, charges the flow nothing) or a stamp does not count | **4** | **no** | **no** |

`A` changes `306_clinical_protocol_synopsis` and `383_api_docs_page`. `B` and `C` change those two plus
`041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled`. `C` is committed as
`PATCHES/ROW-BORDER-PAIR-NARROWED-NOTHING-FLOWS-AFTER-30NOV.patch` — not to land it, but so the next run
inherits the diff instead of the idea.

**The result is the finding: every structural guard that removes the flow change also removes 303 and 342.**
In both of the documents the patch is Google-proven CLEAN on, a *flowing* paragraph follows the corrected
table. So the correction's benefit and its cost are produced by the same condition — something follows the
table — and no test of *what* follows can separate them.

That refutes the narrowing the 13:01 finding proposed ("narrow the guard by page position of the corrected
table — last block of the last page") **before anyone spends a run on it**: variant A is that narrowing, and
it lands nothing.

## 4. What the separating variable must therefore be

Not structure — **magnitude**. The flow change is `rowsCorrected × 15 twips`, and what decides whether it is
harmful is whether the page has room to absorb it:

* on a page with slack, a shortened table moves the runs below it by a few points and nothing crosses a page
  boundary — `303` and `342` are that case, and both came out CLEAN;
* on a page that is full, the same shortening pulls the next page's content up, and `01_page_count` and
  `55_orientation_mix` fail — the five documents the Google restamp named.

The engine already measures both numbers per page: `ctx.flowTw` against `ctx.budgetTw` (`pageFits`, the
budget guard). **The guard to try next is a magnitude one: fire the correction only where the page's flow
plus the table's total height change still fits `budgetTw`.** That is falsifiable on the 31 committed names
in nine minutes with `score-slice.py`'s changed-only path, and its prediction is sharp — it should keep
`303` and `342` and drop `370_offer_letter` and `23_timetable_grid_txtpos`, the two documents the 13:01 run
showed have no following table and still lose 10+ points.

**A second, cheaper check before that:** the five documents that newly fail `01_page_count` were never named.
Naming them costs one Google page-count pass over the 31 (page count is read off the exported PDF, so it is
the Drive round trip only, ~2 min for 31 documents). Do that first — a magnitude guard can be validated
against those five directly.

## 5. Disclosures

* No engine change was committed. `DocxWriter.java` is at HEAD; the engine was rebuilt to `f4ce54f257d15f1c`
  and all 214 documents reconverted on it, and `regress.py --check` **PASSES** on the tree that was committed.
* Four engine builds were made in this run (`072b500a4f61de28`, `cce2e943ae23afdf`, `8d789496f2844af6`,
  `db8140ebd9a8b4aa`); every one was reverted. Nothing was deleted.
* **No Drive call, no upload, no probe document, nothing in the user's Drive root.** The Google evidence cited
  above is the two earlier findings, not a measurement made in this slot — this slot's measurement is the
  blast radius, which is local and exact.
* `benchmarks/RANKING.csv` and the verdict store were never written by this run.
* Two sub-agents were not deployed. The recorded reason is measured and still true: `delegate_task` blocks the
  turn on a scheduled run (the 30 Nov 22:18 run lost 27 and 38.7 minutes to two of them), and this slot's
  critical path was four engine builds and four corpus conversions. The decision is recorded rather than
  silently taken.
