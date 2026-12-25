# Frozen-row closability audit — the 12 rows the Stage B gate still counts OPEN

Read-only audit of `kavopdf/app` at `/scratch/work/CS` (HEAD `11b0d95`).
Measured 26 Dec 2026. Engine in the tree: `108b18688a15b3fc`.

Gate re-check (`snapshot.py`, run in a throwaway copy so the repo is untouched):
**68 frozen, 12 still open, 135 deferred** — the 12 are exactly the rows below.

## Method

- Google verdict store: `benchmarks/gverify/*.json` — **244 records**, every one carries
  `failed` and `total > 0` (41–47 checks offered per document; 28 of 244 clean).
- Check registry: the 48 check ids in `tools/p2w-bench/verify_google.py`.
- **Own check** = a registry check id that (i) appears in the group's finding files and
  (ii) carries the group's own key with `_` and `-` read as the same character — the rule in
  `findings-group.py::closed_is_measured()`, and the rule the annotation precedent used
  ("the only check id that carries the group key"). Precedent file:
  `FINDINGS/26DEC-ANNOTATION-ROW-MEASURED-CLOSED-ITS-OWN-CHECK-FAILS-ON-0-OF-244-26DEC-fixer.md`.
- Group file bodies via `findings-group.py::bodies_by_topic()`; file lists via
  `findings-group.py --key <topic>`.
- Attempts: `tools/p2w-bench/ATTEMPTS.json` field `attempts`; limits `skip.py::LIMITS`
  (`defect-group-big` = 10, `defect-group` = 6).

## The table

| key | attempts/limit | own check ids | of 244 Google records failing them | closable now? |
|---|---|---|---|---|
| defect-group-big:chars-missing | 2/10 | `04_chars_missing` | **61** | no — own check still fails on 61 |
| defect-group-big:column | 3/10 | `60_text_column_right_edge`, `62_table_columns` | **56** (55 + 5, union 56) | no — own checks still fail on 56 |
| defect-group-big:encoding | 1/10 | none in the Google registry | 0 of 244, but **vacuous** (no check carries the key) | no — nothing to measure |
| defect-group-big:field | 3/10 | `51_field_values` | **3** | no — own check still fails on 3 |
| defect-group-big:font | 3/10 | `10_font_sizes` | **10** | no — own check still fails on 10 |
| defect-group-big:table | 5/10 | `62_table_columns`, `63_table_rows`, `64_table_span_across`, `65_table_span_down`, `66_table_cell_width` | **15** (5/6/1/3/8) | no — own checks still fail on 15 |
| defect-group:audit | 3/6 | none | 0 of 244, but **vacuous** | no — nothing to measure |
| defect-group:colour | 3/6 | `13_text_colours` | **34** | no — own check still fails on 34 |
| defect-group-big:header-footer | 7/10 | `44_header_footer` | **29** | no — own check still fails on 29 |
| defect-group:image | 2/6 | none | 0 of 244, but **vacuous** | no — nothing to measure |
| defect-group-big:margin | 4/10 | `47_margins` | **43** | no — own check still fails on 43 |
| defect-group-big:stamp | 1/10 | none | 0 of 244, but **vacuous** | no — nothing to measure |

No row is at its limit: the highest is header-footer at 7/10; `defect-group` rows are at 3/6
and 2/6. Route (b) closes nothing.

## Last attempt per row (ATTEMPTS.json `history[-1]`)

| key | last attempt (IST) | outcome | one line |
|---|---|---|---|
| chars-missing | 2026-12-25 19:36 | reverted | attempt 2/10 — gap-cap-alone arm, dose-response in Google, refuted on refusals |
| column | 2026-12-26 01:19 | reverted | attempt 3/10 — TXT-P2-RAISED (mergeRaisedFragments) inert on the whole corpus |
| encoding | 2026-12-24 04:15 | reverted | attempt 1 — the last t12 failure is a census gap; /ActualText substitution rule mangles the census |
| field | 2026-12-26 01:46 | reverted | attempt 3/10 — TXT-P3-JUSTIFIED refuted in Google and in the .txt gate |
| font | 2026-12-26 01:33 | reverted | attempt 3/10 — hunk 1 alone (glyph-field scaling) takes Google refusals 0→2 and LO 0→2 |
| table | 2026-12-26 01:02 | reverted | attempt 5/10 — v2 pre-table spacer with the anchored-picture gate |
| audit | 2026-12-25 10:25 | reverted | attempt 3/6 — charter carried a stale scored count; report.py's own self-check said so |
| colour | 2026-12-25 04:30 | reverted | attempt 3/6 — flowbox arm as default, five page-count refusals |
| header-footer | 2026-12-25 21:02 | kept | attempt 7/10 — shave cap gated on the block's pinned-ratio predicate: landed |
| image | 2026-12-24 01:12 | lead | attempt 2/6 — zip-clock determinism landed; "Group owns no Google check so no document goes clean from it" |
| margin | 2026-12-26 01:02 | reverted | attempt 4/10 — sz<8 border-inset with a no-rewrap guard |
| stamp | 2026-12-23 18:57 | reverted | attempt 1 — stamp-angle-in-xfrm-rot; the reason text says "LANDED" but the recorded outcome is reverted |

## Why the four "no own check" rows are not closable

`encoding`, `audit`, `image` and `stamp` have no check id in the 48-check Google registry that
carries their key (`00_audit_*`-style ids do not exist; no `*encoding*`, no `*stamp*`; the four
image checks `08_image_count`, `39_image_position`, `48_image_area`, `54_image_dpi` never appear
in the image group's files). A "0 of 244" over an empty check set is vacuous, not a measurement —
the annotation closure required a check that is offered and passes on the documents it applies to.
The image row's own last-attempt reason states the same thing: "Group owns no Google check so no
document goes clean from it."

Read the other way — counting *every* check the group's files name, not only its own — those four
groups still fail on **215 (encoding), 216 (audit), 214 (image), 216 (stamp)** of 244 documents,
so nothing about them is measurably gone either.

Supplementary (not the route asked about): the .txt store
(`tools/p2w-bench/txt/RANKING-TXT.csv`, 244 records) shows the encoding group's own txt check
`t06_encoding` failing on 0 of 244, and `t13_amount_columns` (key match for `column`) on 0 of 244.
That is a .txt-store reading, not the Google route, and the encoding row's own attempt history is
about `t12_word_invention`, which does not carry the key.

## One caveat on the store

243 of the 244 records are stamped on `108b18688a15b3fc`, the engine in the tree. One
(`two-tables-stacked-with-no-gap.json`, measured 2026-12-25T15:20:04) is on `81c4956720a09a9a` and
fails only `18_displacement`, which is no row's own check — it moves none of the counts above.

## Verdict

**None closable.** No row's own check is at 0 of 244 except the four vacuous ones, and no row is
at its attempt limit. The nearest to clean are `defect-group-big:field` (own check `51_field_values`
fails on 3 of 244) and `defect-group-big:font` (`10_font_sizes`, 10 of 244) — both need a new
engine attempt, not a re-measurement.
