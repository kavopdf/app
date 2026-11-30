# The five documents that newly fail `01_page_count` under ROW-BORDER-PAIR-GUARDED-30NOV.patch

**Verdict: NOT RECORDED IN THE REPO.** No file in `kavopdf/app` names them, and the repo says so
itself. The 515 -> 545 / `01_page_count` 0 -> 5 / `55_orientation_mix` 0 -> 5 result was measured, but
the per-document identities were never captured, so neither the page counts (expected vs produced) nor
the responsible element (table / paragraph / image / anchored text box) exists anywhere in the tree.

Clone: `https://github.com/kavopdf/app` at HEAD `d5112c2` (4463 commits fetched), read-only; nothing pushed.

---

## 1. Where the patch actually lives

| item | path |
|:--|:--|
| the patch | `tools/p2w-bench/PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch` |
| stats | `git apply --stat` -> `DocxWriter.java`, 80 insertions, 2 deletions |
| the prompt's path `tools/p2w-bench/patches/` | exists but is a **different, older** directory (lowercase `patches`, `18-*` / `D22-A-*` files); it does not contain this patch |

The correction itself: hunk `@@ -6598,7 +6627,56 @@`, where
`borderPairTw = (szAbove + szBelow) * TWIPS_PER_PT / 8` is removed from the declared `w:trHeight` and the
declaration is re-snapped to Google's 15-twip ladder (`tools/p2w-bench/PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch`,
added lines `if (pitchBinds && !ctx.tableFollows && borderPairTw > 0 && borderPairTw <= 15 ...)` /
`int declTw = Math.max(15, 15 * Math.round((rowHeightTw - borderPairTw) / 15f));`).

## 2. The measurement that is recorded — and it names no documents

`FINDINGS/RESTAMP-IS-15-MINUTES-AND-THE-PATCH-ADDS-FAILURES-30NOV-fixer.md`

| line(s) | content |
|:--|:--|
| `:3-4` | engine measured `072b500a4f61de28` = HEAD + `ROW-BORDER-PAIR-GUARDED-30NOV.patch` |
| `:28-32` | clean 48 -> 50; failing check-instances **515 -> 545** |
| `:36-37` | the two documents that became clean: `303_discharge_summary`, `342_packing_list` |
| `:39-45` | per-check deltas; **`01_page_count` 0 -> 5**, **`55_orientation_mix` 0 -> 5**, `32_stroke_lines` 4 -> 9, ... |
| `:55-61` | interpretation: "adds five pages to five documents and flips five documents' orientation mix" |
| `:94-97` | engine change **reverted**, verdict store restored to `f4ce54f257d15f1c` |

That file names **only the two winners**, never the five losers.

## 3. The repo states outright that the five were never named

* `FINDINGS/ROW-PITCH-NARROWED-GUARD-BLAST-RADIUS-30NOV-relay.md:86-89` —
  "**A second, cheaper check before that:** the five documents that newly fail `01_page_count` were
  never named. Naming them costs one Google page-count pass over the 31 ... Do that first."
* `tools/p2w-bench/LAST-MESSAGE.md:71-73` — "**Before that, name the five `01_page_count` documents** —
  nobody has, and page count is read off the exported PDF, so it is one Drive round trip over the 31,
  about two minutes."
* `FINDINGS/RESTAMP-IS-15-MINUTES-AND-THE-PATCH-ADDS-FAILURES-30NOV-fixer.md:99-101` — the *next run* is
  told to go find out what the patch does to those five; i.e. the work is queued, not done.

The restatements of the number, all document-free:
`FINDINGS/ROW-PITCH-NARROWED-GUARD-BLAST-RADIUS-30NOV-relay.md:32`, `:35-37`, `:76-77`;
`tools/p2w-bench/LAST-MESSAGE.md:39-45`; `tools/p2w-bench/REPORT.md`.

## 4. The per-document data was measured and then thrown away (store audit)

The Google verdict store was checked directly:

* `benchmarks/gverify/` — 214 JSON files. Engine field: `f4ce54f257d15f1c` x213, `a4d8fca469bba636` x1.
  **No file carries `072b500a4f61de28`.**
* Documents with `01_page_count` in their `failed` list at HEAD: **0** (consistent with the "before = 0"
  column at `RESTAMP-...md:44`).
* The only page-count anomalies in the store are the 8 pre-existing `"status": "page_count_refused"`
  entries (`041122-Account_Opening_Form` 11 vs 9; `Account_Opening_Form_Fillable_filled` 11 vs 9;
  `Prakashan_Print_Fidelity_Handbook` 11 vs 10; `05_round_company_seal_curved_text`, `350_question_paper`,
  `401_trifold_brochure`, `60_page_border`, `itr-computation-with-slab-table` 2 vs 1) — a different
  population from the five, which are scored documents that newly *fail* the check.
* `git log --all --oneline -S"072b500a" -- benchmarks/gverify` -> **no commits**. The patched-engine store
  was never committed (it was reverted, `RESTAMP-...md:94-97`).

## 5. The only document-level artifact that exists: a 31-document superset

`benchmarks/DOCX-CHANGED-31.json` — `{"of": 214, "engine_patched": "072b500a4f61de28",
"engine_head": "f4ce54f257d15f1c", "note": "content hash of zip entries, wall clock excluded"}` — lists the
31 documents whose `.docx` content the patch changes. It carries **no check results**, so it bounds the
answer without giving it:

* the five must lie inside these 31 (`FINDINGS/ROW-PITCH-NARROWED-GUARD-BLAST-RADIUS-30NOV-relay.md:12-24`
  confirms 31 by a second independent measurement);
* subtract `041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled`, which are already
  `page_count_refused` at HEAD and therefore cannot *newly fail* `01_page_count` -> pool of 29;
* subtract `303_discharge_summary` and `342_packing_list`, which the same run measured as newly **clean**
  (`RESTAMP-...md:36-37`) -> at most 27 candidates remain.

Naming which five of those 27 requires the ~2-minute Drive page-count pass the repo asks for; it is not
derivable from any committed artifact, and this report does not guess.

## 6. Per-document table (as requested)

| # | document | check | expected vs produced pages | element responsible | source |
|:--|:--|:--|:--|:--|:--|
| 1-5 | **not recorded in the repo** | `01_page_count` (+ `55_orientation_mix`, same five) | not recorded | not recorded | see §2-§5 |

Documents that *can* be named from evidence, with their role:

| document | role | source |
|:--|:--|:--|
| `303_discharge_summary` | newly CLEAN 46/47 -> 47/47 — not one of the five | `FINDINGS/RESTAMP-...md:36`; `FINDINGS/18_dExplore-02-ROW-PITCH-GUARD-MEASURED-IN-GOOGLE-30NOV-fixer.md:24` |
| `342_packing_list` | newly CLEAN 46/47 -> 47/47 — not one of the five | `FINDINGS/RESTAMP-...md:37`; same file `:25` |
| `314_tender_rfp_boq` | unchanged 44/47 on the guarded build — not one of the five | `FINDINGS/18_dExplore-02-...-30NOV-fixer.md:26` |
| `041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled` | in the 31, but `page_count_refused` at HEAD, so excluded from "newly fail" | `benchmarks/gverify/*.json` |

## 7. Cause: only the generic mechanism is recorded, per document it is not

`FINDINGS/ROW-PITCH-NARROWED-GUARD-BLAST-RADIUS-30NOV-relay.md:69-77` states the mechanism in the only
form the repo has it: the correction is `rowsCorrected x 15 twips` of shortened row height, which moves the
page's **flow** (not its drawing, since row rules/fills are page-anchored shapes); "on a page that is full,
the same shortening pulls the next page's content up, and `01_page_count` and `55_orientation_mix` fail".
Which *element* on each of the five documents sits at that boundary — a table row, a flowing paragraph, an
image, an anchored text box — is **not stated** anywhere in the tree.

## 8. Files searched (evidence trail)

* `FINDINGS/RESTAMP-IS-15-MINUTES-AND-THE-PATCH-ADDS-FAILURES-30NOV-fixer.md` (whole file read)
* `FINDINGS/ROW-PITCH-NARROWED-GUARD-BLAST-RADIUS-30NOV-relay.md` (whole file read)
* `tools/p2w-bench/LAST-MESSAGE.md`, `tools/p2w-bench/REPORT.md`, `tools/p2w-bench/ATTEMPTS.json`
* `FINDINGS/18_dExplore-02-ROW-PITCH-GUARD-MEASURED-IN-GOOGLE-30NOV-fixer.md`,
  `FINDINGS/18-DISPLACEMENT-GUARDED-PATCH-MEASURED-IN-GOOGLE-30NOV-fixer-2300.md`,
  `FINDINGS/18-DISPLACEMENT-GUARDED-PATCH-PRICED-AND-REVERTED-30NOV-fixer.md`,
  `FINDINGS/ROW-PITCH-GUARDED-COSTS-15-OF-31-30NOV-fixer.md` (LibreOffice leg, `18_displacement` metric only),
  `FINDINGS/ROW-PITCH-IS-A-TWO-RENDERER-CONFLICT-30NOV-fixer.md`,
  `FINDINGS/PAGE-COUNT-REFUSALS-ARE-NOT-STALE-AND-THEY-ARE-THREE-CAUSES-30NOV-fixer.md`,
  `tools/p2w-bench/FINDINGS/ROW-PITCH-LANDABILITY-30NOV.md`,
  `tools/p2w-bench/FINDINGS/UPLOAD-CEILING-IS-PROSE-30NOV.md`
* greps over the whole tree: `ROW-BORDER-PAIR-GUARDED`, `01_page_count`, `55_orientation_mix`,
  `072b500a`, `"545"`, `newly fail`, `five documents`, `extra page`
* `benchmarks/gverify/` (all 214 files parsed), `benchmarks/DOCX-CHANGED-31.json`,
  `benchmarks/RANKING*.csv`
* git: full history fetched; pickaxe over `benchmarks/gverify` for the patched engine -> nothing
