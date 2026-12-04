# carrA-02 lands ZERO clean documents - decided, do not land

**04 Dec 2026 · research agent, deployed by the 12:0x fixer run · read-only, no build**

> **DECISION, 04 Dec:** the carrier-merge patch is **refused**. It moves no document in Google (row 1 of
> `ANCHORED-TEXT-BOX-TEXT-IS-INVISIBLE-TO-GOOGLE-04DEC-fixer.md`: 25 carriers -> 1, 35/42 before and
> 35/42 after, "identical set"), and landing it makes every one of the 244 cache keys and the corpus stamp
> stale by design - a full 244-document reconversion for a guard. It is a guard against a future
> false-clean, not progress on the goal. This file is the evidence; `pending.py` item 2 is closed by it.

# carrA-02 carrier-merge — landing plan and the Google-clean answer

**Bottom line: zero documents become CLEAN in Google Docs if this lands.** The patch is a cache-key
repair, and the merge it exposes is already measured in Google as a non-mover.

## 1. What the patch changes

`FINDINGS/carrA-02-carrier-merge-key-v2-04DEC.patch` — 10 hunks, every one in
`tools/p2w-bench/corpus-convert.py`. It adds `_merge_fingerprint()` (SHA-256 over
`tools/p2w-bench/merge-anchor-carriers.py` plus `MERGE_HELPER_VERSION`) and threads that value through
the cache: `write_key()` records `"merge"`, `doc_fresh()` returns False when `k.get("merge")` differs,
`adopt_legacy()` calls `_merge_carriers(docx)` **before** issuing a key, both `except` branches of
`convert_shard()` call a new `_merge_written()`, and `write_stamp()` / `ensure()` / `status()` refuse
WARM when the stamp's `merge` differs. No Java, no renderer, no new dependency. The construct being
made visible is the existing post-processor: `_merge_carriers()` at `corpus-convert.py:287`
(`convert_one`) and `:539` (`convert_shard`), which folds consecutive `anchorShape()` carrier `<w:p>`
elements (one per anchored box, billed ~0.83 pt each by Google) into one.

## 2. The population it should affect

RANKING.csv carries no per-check columns, so check sets below come from `benchmarks/gverify/<stem>.json`
(engine `e2e92d44fae74de4`); displacement figures come from `benchmarks/RANKING.csv`.

**A. Content actually changes — 2 documents.** `BLOCKERS.md`: "`merge_page()` on the whole corpus finds
only **2** documents that still fold - 65 (24) and 69 (35)".

| document | RANKING.csv | checks failed |
|---|---|---|
| `65_two_col_full_width_figure_caption` | rank 111, `displacement` / `content-present-partly-displaced`, median_pt 0.96, max_pt 8.64, text_recall 100.0, chars_missing 0, pages 1 | 35/42 — `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `69_two_col_legal_numbered_clauses` | rank 98, `content-loss` / `content-missing-nothing-in-its-place`, median_pt 7.2, max_pt 12.48, text_recall 100.0, chars_missing 0, pages 1 | 34/42 — `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `38_list_markers`, `44_header_footer`, `45_char_accuracy`, `60_text_column_right_edge` |

**B. Carriers present but not consecutive — merge no-ops.** `041122-Account_Opening_Form` (rank 1,
`content-loss`/`content-missing-partly-replaced`, median 477.6, max 937.92), `Account_Opening_Form_Fillable_filled`
(rank 3, median 138.72, max 358.08), `Prakashan_Print_Fidelity_Handbook` (rank 2, median 429.6, max 731.52) —
12, 12 and 15 carriers. `BLOCKERS.md`: "the other 14 carry non-consecutive carriers, which the tool
deliberately does not merge across."

**C. Whole corpus, no content change.** All 244 keys and the stamp go stale by design; the run pays a
full 244-document reconversion (stated in `carrA-02-CARRIER-MERGE-LANDING-PLAN-04DEC.md` §7).

## 3. Which become CLEAN — none

- **65:** measured. Merged 25→1 carriers, 9101→8876 bytes, 1305 chars, **35/42 before, 35/42 after,
  "identical set — the merge has no Google effect"** (`FINDINGS/ANCHORED-TEXT-BOX-TEXT-IS-INVISIBLE-TO-GOOGLE-04DEC-fixer.md`, row 1).
- **69:** no merged-Google measurement anywhere in the tree — **not stated**. It keeps its 8 failures.
- Both sit on engine `e2e92d44fae74de4`, which `benchmarks/DOCS-RANKING-GOOGLE.md` lists under "On
  another engine — do not read as this engine's" (store engine named there: `ffc0602ac3221d26`). Neither
  is page-count refused.

The merge's real effect is page count, not checks: 5 of the 8 `page_count_refused` documents now draw the
source page count in LibreOffice — `05_round_company_seal_curved_text`, `350_question_paper`,
`401_trifold_brochure`, `60_page_border`, `itr-computation-with-slab-table` — and every one of those
verdicts predates the merge, so they need a gverify re-measure. Whether any of the five would then be
clean: **not stated**. `FINDINGS/PAGE-COUNT-REFUSED-VERDICTS-PREDATE-THE-MERGE-03DEC-fixer.md` closes the
lead: "Carrier folding is finished as a lead: it has done what it can (5 of 8) and the rest is a different construct."

## 4. Landing and verification sequence

1. `git apply FINDINGS/carrA-02-carrier-merge-key-v2-04DEC.patch`; `python3 -m py_compile tools/p2w-bench/corpus-convert.py`.
2. **Close the stamp gap first:** `benchmarks/p2w.py:2085-2092` writes `.stamp` as `{"engine","documents","at"}` — no `merge`. Without adding it there, every `rank()` run strips the field and the next `--ensure` re-converts all 244 again.
3. `corpus-convert.py --status` must read COLD with the named reason "the merge post-processor is df148dfd4f218eaf, the cache is unstamped".
4. `corpus-convert.py --ensure -j <n>` — full 244-document rebuild (~2-3 min sharded per the plan).
5. Carrier census on `out/<stem>.docx`: **65 must go 25→1, 69 must go 36→1**, and `.keys/<stem>.json` must contain `"merge": "df148dfd4f218eaf"`. "A key that says `merge=…` while the file still carries 25 carriers is the defect, not the fix."
6. Re-measure (`score-slice.py` / `p2w.py --force`) — required, because the .docx for 65 and 69 changed and `regress.py` compares `share5`.
7. `python3 tools/p2w-bench/measure_gate.py` → must be READY (last known: 243/244 scored, 1 exempt, 0 blocking).
8. `python3 tools/p2w-bench/regress.py --check` → exit 0. `.git/hooks/pre-commit` runs the same command and "There is no override flag."
9. `python3 tools/p2w-bench/pending.py` → exit 0 before a new class is taken.

**Smallest refutation (minutes):** `python3 tools/p2w-bench/merge-anchor-carriers.py <out> --dry-run --only 65_two_col_full_width_figure_caption`, then `python3 tools/p2w-bench/verify_google.py <65 source.pdf> <google-export.pdf> --docx <65.docx>`. If the carrier count is already 1 and the check set is still 35/42, the patch cannot buy a clean document — it has already been run and says so.

## 5. Refutation and revert evidence, quoted

- "Row 1 — the carrier merge is not a document mover … the Google verdict did not move by one check."
  Same file: the patch "**moves no document**, and landing it makes every key and the corpus stamp stale
  by design, paying a full 244-document reconversion for a guard. It is a guard against a future
  false-clean, not progress on the goal."
- `LAST-MESSAGE.md`: "patch applies cleanly (10 hunks), re-conversion proven on the key, the stamp and
  `adopt_legacy`; **full-corpus regression not measured**, so no-go on committing under the gate".
- `PAGE-COUNT-REFUSED…`: the aggressive non-consecutive fold "**destroys every paragraph in between**:
  `041122-Account_Opening_Form` went from 9 source pages to **1**"; the correct version "leaves the
  LibreOffice page count **unchanged** at 10, 11 and 11."
- `tools/p2w-bench/BLOCKERS.md`: a *different* carrier change was tried and reverted — commit title
  "`page-top carrier swept - 159 LO regressions, reverted`" (that is `18_displacement`, not this merge).
- The clone is `--depth 1`, so commit history cannot be inspected; the above is what the ledgers record.

**Documented inconsistency:** `DEFECT-CLASSES-GOOGLE.md` says its results were "measured on engine
`e2e92d44fae74de4`, the engine in the tree", while `DOCS-RANKING-GOOGLE.md` names `ffc0602ac3221d26` as
the store engine and files 89 documents (including 65 and 69) as another engine's. `BLOCKERS.md` records
the store count moving "244 -> 192 on an unchanged tree" and the table left at HEAD.
