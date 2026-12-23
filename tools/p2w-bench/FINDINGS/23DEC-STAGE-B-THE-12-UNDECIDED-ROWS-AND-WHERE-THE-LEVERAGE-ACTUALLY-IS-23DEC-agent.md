# Stage B work order — the 12 frozen rows that carry no attempt record

Repo: kavopdf/app @ 40d81e548 (23 Dec). Read-only: nothing modified, nothing committed.

## How the 12 were obtained

- `python3 tools/p2w-bench/snapshot.py` → `snapshot taken 2026-12-07 17:06: 68 frozen, 23 still open, 130 deferred (added since)`.
- `snapshot.status()` → `undecided = 12` (field `undecided_ids`), `open = 23`, `nonwork = 5`.
- `python3 tools/p2w-bench/skip.py --status` lists no row for any of the 12, and
  `tools/p2w-bench/ATTEMPTS.json` (141 keys) has no entry for any of them under `name` or `kind:name`
  — so all 12 are genuinely attempt-free, not renamed.
- Limits (`LIMITS` in skip.py): `defect-group-big` 10, `defect-group` 6, `defect-group-closed` 1.
  Every one of the 12 is at 0 attempts, so none is near a skip; each needs an attempt or a decision.

## The table

`docs named` = distinct `NNN_name` tokens the group's own files contain, uncounted cap
(`findings-group.py` truncates to 12 in `--list`; these are the untruncated numbers). The figure in
brackets is how many of those resolve to a file in `benchmarks/gverify/`.

| # | id | kind (limit) | items | patches (applied / unapplied) | docs named (in gverify) | patch already applied or not | verdict |
|---|----|--------------|-------|-------------------------------|-------------------------|------------------------------|---------|
| 1 | `defect-group-big:annotation` | defect-group-big (10) | 23 | 4 (2 applied, 1 half, 1 refuted) | 9 (7) | `annotation-narrowed-01DEC` **applied** (28/29 added lines verbatim, all 19 identifiers in `PdfToWord.java`); `annotation-runs-freetext-guard-27NOV` **applied/superseded** (guard now widened to FreeText+Stamp at `PdfToWord.java:2834-2835`); `annotation-both-doors-28NOV` **half applied** — the FreeText hunk is in, the `drawnByAppearance(apDrawn, ar.text)` hoist hunk is **not** (grep count 0); `annotation-hoist-600-182900` **not applied by design** — header says "DO NOT APPLY. REFUTED 30 Nov", paths deliberately broken | UNDECIDABLE — the only unapplied hunk is the refuted one, and its own finding says doc 600 cannot be made clean by any engine change until a human rules on check `50_annotation_text` (that check fails in exactly 1 of 244 docs, and 600 fails 5 other checks too). Exhaustible, not closable |
| 2 | `defect-group-big:chars-missing` | defect-group-big (10) | 32 | 3 (0 applied, 3 unapplied) | 43 (40) | `04_chars_missing-GAPCAP-PATCH-0225-agent` **not applied** (`SPEND_FOOT_GAP`/`spendWideGap`/`lineTopPt` all absent from `DocxWriter.java`; no refutation in its header); `04_chars_missing-ZGLATCH-ERR-INSTRUMENT-29NOV` **not applied** (`ZERO_GAP_LATCH_PT`, `rowLaidTw`, `rungLaidTw` absent) and self-named an instrument error; `txt_B-01-INSTRUMENT-ASYMMETRY-04DEC` **not applied**, and targets `tools/p2w-bench/verify_txt.py`, not the engine | **LANDABLE** — GAPCAP is a real `DocxWriter` patch against the widest product check (`04_chars_missing` fails in 61 of 244 docs) |
| 3 | `defect-group-big:column` | defect-group-big (10) | 68 | 15 (7 applied, 8 unapplied incl. 2 named refuted) | 57 (52) | **applied:** `TXT-COLUMN-REORDER-FIXED` (108/108 lines), `TXT-GUTTER-PROGRESS` (39/39), `00_page_count-COLUMN-PAGE-MERGE-1615` (36/36), `TXT-COLUMN-FIX-PLUS-LINE-CAP` (94%), `TXT-COLUMN-FIX-GUARDED` (69%), `TXT-COLUMN-PROSE-GUARD` (69%), `TXT-ROW-VERIFIER` (97%, but `verify_txt.py`). **not applied:** `TXT-P2-RAISED`, `TXT-RESIDUAL-FIX`, `TXT-RESIDUAL-REBASED`, `TXT-INDIC-ENGINE`, `INDIC-TXT-TXTWRITER-ONLY-RESOLVED`, plus `TXT-COLUMN-SEPARATOR-REFUTED` and `TXT-T13-PATCH-REFUTED` (refuted by name). `T13-REFLOW-PATCH` is mixed (15/16 identifiers present, `ROW_REFLOW_PASSES` absent) | **LANDABLE** — `TXT-P2-RAISED` / `TXT-RESIDUAL-REBASED` are unapplied `PdfToWord`/`TxtWriter` work against `60_text_column_right_edge` (55 of 244 docs fail it) |
| 4 | `defect-group-big:encoding` | defect-group-big (10) | 46 | 3 (1 applied, 2 unapplied, 1 rejected) | 25 (24) | `02DEC-T12-WORD-INVENTION-PdfToWord-glyph-claiming` **applied** (78/88 lines, 24/26 identifiers); `fffd-cmap-destination-2300-fixer-REJECTED` **not applied** (header says REJECTED / do-not-apply; `recoverUndefinedCids`, `getCharacterCodes` absent); `TXT-DUPLICATE-LINE` **not applied** and targets `verify_txt.py` | **MEASURABLE** — no unapplied engine patch, but 4 named docs fail *exactly* `t12_word_invention` in the .txt gate, the only true one-check-from-clean documents in this set |
| 5 | `defect-group-big:font` | defect-group-big (10) | 27 | 1 (0 applied, 1 unapplied) | 33 (33) | `22DEC-041122-THE-TEXT-IS-WRITTEN-AT-1PT-BECAUSE-Tf-IS-NOT-THE-SIZE` **not applied** — 0/40 added lines present, `drawnPt(` occurs 0 times in `PdfToWord.java` | **LANDABLE** — the single cheapest unapplied engine patch of the twelve (1 file, 40 added lines) |
| 6 | `defect-group-big:ledger` | defect-group-big (10) | 81 | 5 (2 applied, 3 unapplied) | 53 (48) | `03DEC-T12-PART-A-ONLY-PdfToWord-glyph-claiming` **applied** (78/78); `29NOV-PA-FIT-RESERVE` **applied** (`fitReserveTw` present 8× in `DocxWriter.java`, only `squeezeTargetTw` absent); `TXT-WORD-PLACEMENT-ATTEMPT3` **not applied** (`atWordStart`, `documentCharWidth` absent); `TXT-INDIC-CLUSTER-SPLIT-04DEC` and its `ATTEMPT2` **not applied** (`gAdvances` absent) | **UNDECIDABLE** — INFRA group (how the pipeline records itself); it owns no Google check, so no document can go clean from it. Its unapplied patches are engine work filed under the wrong topic |
| 7 | `defect-group-big:measurement` | defect-group-big (10) | 560 | 10 (2 applied, 8 unapplied) | 111 (78) | **applied:** `10DEC-KEEPAUTO-AND-A-400TWIP-RESERVE` (29/29), `09DEC-THE-LADDER-KEEPS-THE-REWRITE` (27/31 identifiers). **not applied:** `09DEC-LINE-BOX-1P18EM` (`boxForPitch`, `placeBoxPt` absent), `TXBX-HOIST-PORTED-07DEC` (`flushHoist`, `hoistNoRow` absent), `16DEC-FLOORUNIT-…-NOT-LANDED` (`floorUnit` absent), `running-foot-spends-the-gap-1855` (`footBand` absent), `refused-spacer-…-REGRESSES-GOOGLE-1458` (named as regressing), `INDIC-TXT-TXTWRITER-ONLY`, `TXT-ROW-PER-LINE-VERIFIER`, `TXT-ROW-UNIT-VERIFIER` (last two are `verify_txt.py` instruments) | **UNDECIDABLE** — INFRA group, 560 items, no owned Google check; the two rows that would move Google page count are `18_displacement`/`00_page_count`, not this group |
| 8 | `defect-group:audit` | defect-group (6) | 15 | 0 | 24 (19) | **no patch** — the group holds zero `.patch` files | **UNDECIDABLE** — nothing in the group can produce a document fix; only an audit write-up could decide it |
| 9 | `defect-group:colour` | defect-group (6) | 12 | 0 | 18 (18) | **no patch** — zero `.patch` files | **MEASURABLE** — `13_text_colours` fails in 34 of 244 docs (2 of the group's named docs); one before/after measurement on one named doc decides whether the group has any live defect |
| 10 | `defect-group:header-footer` | defect-group (6) | 17 | 1 (0 applied, 1 unapplied) | 17 (16) | `TXT-HEADER-REGRESSION-TEST` **not applied**, and it is a JUnit test (`TestTxtTableHeader.java`), not an engine fix — 9/153 lines present, only the `package` line | **MEASURABLE** — `44_header_footer` fails in 30 of 244 docs but only 1 of the group's named docs; the deciding measurement is which docs actually lose furniture, not a patch |
| 11 | `defect-group:image` | defect-group (6) | 14 | 2 (1 applied, 1 unapplied) | 27 (26) | `00_page_count-350-INLINE-PICTURE` **applied** (all 5 added identifiers present, incl. `anchoredPicture`, `wrapNone`); `docx-zip-clock-reproducibility-30NOV` **not applied** (`FIXED_ZIP_TIME`, `entry(`, `setTime` absent from `DocxWriter.java`) | **UNDECIDABLE** — no check in `verify_google.py` owns pictures, so no document can go clean from this group; the only unapplied patch is zip-clock determinism, which changes no check |
| 12 | `defect-group:stamp` | defect-group (6) | 20 | 1 (0 applied, 1 unapplied) | 26 (24) | `carrA-02-carrier-merge-key-v2-04DEC` **not applied** (`MERGE_HELPER_VERSION` absent) and it targets `tools/p2w-bench/corpus-convert.py` — cache-key tooling, not the engine | **MEASURABLE** — `59_shape_anchor` fails in 9 of the group's named docs (75 of 244 corpus-wide); no engine patch exists, so a measurement on one stamp doc is the only thing that can decide it |

## Ranking (highest leverage first)

Leverage as defined: documents whose `failed` list is exactly `['<check>']` for the checks the group
owns, counted in `benchmarks/gverify/*.json` (244 files, all `status: ok` — **no**
`page_count_refused` records in this store).

**Across all 244 Google records the only solo-failing checks are `18_displacement` (44 docs) and
`40_link_targets` (1 doc).** Neither belongs to any of the 12 rows. So on the strict Google
definition every one of the 12 has leverage **0** — none of them, fixed alone, makes a single Google
document clean this cycle. That is the headline, and it is why the order below is settled by the
first tie-break: the only place in this set where a solo-clean document exists is the .txt gate, and
after that by how many failing checks the group's fix would remove on its own named documents.

1. **`defect-group-big:encoding`** — leverage 4. Four of its 24 gverify-resolvable named docs fail
   *exactly* `t12_word_invention` in `tools/p2w-bench/RANKING-TXT.csv` (the .txt store; `t12` is a
   .txt check and appears in no Google record). Cheapest action: re-measure one of those four with
   the applied glyph-claiming patch in place and read why `t12` still fires.
2. **`defect-group-big:chars-missing`** — 0 clean, 30 check-removals on named docs (16 fail
   `04_chars_missing`, 14 fail `45_char_accuracy`; 61 of 244 corpus-wide fail `04_chars_missing`).
   It is also the only row here with an unapplied, unrefuted `DocxWriter` patch. Cheapest action:
   apply `04_chars_missing-GAPCAP-PATCH-0225-agent` and measure one named doc that fails 04.
3. **`defect-group-big:column`** — 0 clean, 20 check-removals (19 fail `60_text_column_right_edge`,
   1 fails `62_table_columns`; 55 corpus-wide). Cheapest action: apply `TXT-P2-RAISED` or
   `TXT-RESIDUAL-REBASED` and re-measure one of the 19.
4. **`defect-group:stamp`** — 0 clean, 9 check-removals (`59_shape_anchor`; 75 corpus-wide). No
   engine patch exists, so cheapest action is a single before/after measurement on one stamp doc to
   establish whether `59_shape_anchor` is a real stamp defect or an anchor-tolerance artefact.
5. **`defect-group:colour`** — 0 clean, 3 check-removals (`13_text_colours` 2, `34b_span_colour_match`
   1; 34 corpus-wide). Zero patches; cheapest action is the same single-document measurement.
6. **`defect-group:header-footer`** — 0 clean, 1 named check-removal, but 30 of 244 docs fail
   `44_header_footer`, so the leverage is hidden by the group naming only 1 of them. Cheapest
   action: list the 30 docs failing `44_header_footer` and check whether the group's findings cover
   any of them — the group may be mis-named rather than empty.
7. **`defect-group-big:annotation`** — 0 clean, 1 named check-removal (`50_annotation_text`, 1 doc in
   the whole corpus). Cheapest action: none that closes it — read `600`'s `50_annotation_text`
   record and take the human ruling the refuted finding asks for.
8. **`defect-group-big:font`** — 0 clean on its named docs (none of the 33 fails `10_font_sizes`,
   `34a` or `53_embedded_faces`), but its one patch targets `041122-Account_Opening_Form`, which
   fails `10_font_sizes` among 21 checks. Leverage is ~0 yet this is the cheapest *attempt* in the
   set: one file, 40 added lines, no refutation on it.
9. **`defect-group:image`** — 0; no Google check owns pictures; the one unapplied patch is zip-clock
   determinism.
10. **`defect-group-big:ledger`** — 0; INFRA, owns no check.
11. **`defect-group-big:measurement`** — 0; INFRA, 560 items, owns no check.
12. **`defect-group:audit`** — 0; zero patches, INFRA.

## What this proves

The gate is blocked by 12 rows that are not 12 pieces of pending engineering. Seven of them
(`annotation`, `chars-missing`, `column`, `encoding`, `font`, `ledger`, `measurement`) are the
largest buckets of a 1,747-file findings tree whose patches have mostly already landed — 15 of the
42 patch files in these 12 groups are applied or superseded, and 6 more are refuted, rejected or
named as regressing in their own headers. Only **three** groups in the whole set hold an unapplied,
unrefuted engine patch: `chars-missing` (GAPCAP), `font` (the 22DEC `Tf` patch) and `column`
(P2-RAISED / RESIDUAL-REBASED). Three groups are pure infrastructure (`ledger`, `measurement`,
`audit`) and by construction can never make a document clean, so their only exit is the skip their
kind's limit earns — 10, 10 and 6 attempts respectively, none yet spent. And the arithmetic that
matters: **44 of the 244 Google documents fail exactly one check, and all 44 fail
`18_displacement`** — a class that is not in this list of 12 at all. So Stage B cannot clear the gate
by landing a document fix; at best it can land three patches that remove checks from documents that
fail several, and spend attempts on the infra rows to earn their skip. The leverage the gate is
actually waiting on sits one row outside the 12, in the class skip.py already parks at 10 attempts.

## Caveats on the numbers

- `docs named` is the tool's own regex (`\b\d{3}_[a-z0-9_]{3,60}\b`) and it cannot see hyphenated
  names: `041122-Account_Opening_Form` and `script-tamil-01` are invisible to it. That is why the
  `font` group shows 0 failing docs although its own patch is named after `041122`.
- "applied" is established mechanically (added lines verbatim in the target file, or all added
  identifiers present). It is strong evidence, not proof: a later patch can carry the same lines.
  "Partly" marks the patches where some added lines are present and some are not.
- The other gverify stores (`benchmarks/gverify-lo`, `gverify-carrier-2008`, `gverify-stage*`) were
  not used; the brief specified `benchmarks/gverify/*.json`.
