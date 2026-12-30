# `45_char_accuracy` — measured cause of 45/244 Google failures (2 in LibreOffice)

Sub-agent, read-only, 30 Dec 2026, clone at HEAD 4c6012f. Nothing built or committed.

## The check (`tools/p2w-bench/verify_google.py`)

- `_glyphs()` at :4530 strips `[\s\u00a0\x00-\x1f\x7f]` only — **U+200B / U+FEFF are NOT stripped**.
- :4565 `_canon(_glyphs(s_runs))` vs `_canon(_glyphs(g_runs))`, :4566 multiset intersection,
  :4594 `ratio = round(100*common/max(1,max(len(s_cs),len(g_cs))))`, :4600 PASS at `ratio >= 97`.
- Sibling checks use `norm_text()` :378, which DOES strip `\u200b\ufeff` and lowercases — the
  divergence is the point below.

## Census of the 45 (`benchmarks/gverify/*.json`, `benchmarks/DEFECT-CLASSES-GOOGLE.md:26`)

- accuracy value is not stored (no `detail` entry for 45 in any record); 41/45 also fail
  `04_chars_missing`; 4/45 fail 45 with 04 and 05 passing; 0 fail 45 alone.
- LibreOffice fails it on 2: `411_nested_xobject_transforms`, `eq-matrix-05`.
- `ATTEMPTS.json` has no `45_char_accuracy` row; the work is booked to `04_chars_missing`.

### Shape A — Google drops the text of the engine's anchored `wps:wsp` text box (34/45)
Source .docx carries every source character; Google's export omits the text-box text.
`DocxWriter.java:9473-9481`, box emitted at :9533-9554. The hoist / VML alternatives were all
refuted on measurement (21 Dec finding; hoist attempts 3-4: 9 gain 2 lose 5 page-count refused;
1 gain 2 lose).

### Shape B — the render's per-tab U+200B is charged as an extra character (4/45)
`bank-statement-horizontal-rules-only` (39/42, N=2572, 139 `<w:tab/>` → 94.9),
`boq-horizontal-rules-only` (39/42, 1916, 117 → 94.2), `405_sheet_music_lyrics` (37/42, 289, 24 →
92.3), `391_survey_questionnaire_grid` (39/42, 474, 11 tabs → 96.1). These four pass 04 and 05
(zero tolerance) and fail only 45. `norm_text()` :370-378 documents that Google's PDF export writes
one U+200B for every `<w:tab/>` and strips it; `_glyphs()` :4539 does not.

### Shape C — the source's own text layer disagrees with what the writer wrote correctly (7/45)
`041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook`,
`eq-integral-04`, `eq-mixed-06`, `eq-inline-01`, `script-kannada-05`.

## Judgement

- Majority (34/45) is a real construct limit of the engine on the primary renderer, not a bad check.
- Shape B is a genuine instrument fault: 45 counts a zero-width space its own sibling checks define
  as not a character (`verify_google.py:4539` vs `:378`). The fix — add `\u200b\ufeff` to the
  `_glyphs` strip class — clears 4 of the 45 and makes 0 documents clean (all four still fail 2-4
  other checks). NOT LANDED 30 Dec: editing verify_google.py changes the check-code sha, which
  retires the verdict of all 244 documents ("Clean against the full current set ... scored on the
  check code in the tree"), so it cannot land without a full Google re-measure in the same run.
- Cheapest falsifier: one Drive export of `bank-statement-horizontal-rules-only`, count `\u200b` in
  the exported page text and recompute :4594 with it stripped.
