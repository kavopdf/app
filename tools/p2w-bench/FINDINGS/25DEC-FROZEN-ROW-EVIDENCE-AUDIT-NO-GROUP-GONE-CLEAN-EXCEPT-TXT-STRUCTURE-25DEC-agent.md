# Are any of the 17 open frozen rows held open by stale evidence?

Read-only audit. Engine in the tree: `f909929be1cbc03c` (docx), `c52bbfc6bc21f98f` (txt).
Source of truth for "clean": `benchmarks/gverify/*.json`, records stamped `f909929be1cbc03c`
(212 of 244 current; 32 records are on an older engine and were not counted).

Headline numbers from the pipeline's own tools on the tree engine:

- `gverify.py --report`: 212 verified, 28 pass every check offered, 184 fail at least one.
- `gverify.py --matrix`: Google 28 of 212 current pairs pass every check; LibreOffice 74 of 244.
- `snapshot.py`: 68 frozen, 19 open (the 17 defect-group rows below plus
  `regression:332_bom_on_drawing` and `regression:333_datasheet_spec_tables`).

## Table

"docs named" = corpus documents (the 244 in benchmarks/RANKING.csv) whose name appears in the
group's finding files. "tool's 12-cap" = the subset `findings-group.py --key` prints (build()
caps files and docs at 12). "on tree engine" = named docs whose Google record is stamped
`f909929be1cbc03c`. "clean in Google" = empty `failed` and `total` > 0. "live fail on group-named
check" = named docs on the tree engine whose failing checks intersect the check ids the group's
files name.

| key | kind | attempts/limit | items (files) | docs named | tool's 12-cap | on tree engine | clean in Google | live fail on group-named check |
|---|---|---|---|---|---|---|---|---|
| annotation | defect-group-big | 1/10 | 24 | 15 | 8 | 13 | 0 | 13 |
| chars-missing | defect-group-big | 1/10 | 34 | 129 | 12 | 117 | 13 | 104 |
| column | defect-group-big | 2/10 | 71 | 170 | 12 | 149 | 15 | 134 |
| encoding | defect-group-big | 1/10 | 48 | 80 | 12 | 73 | 11 | 62 |
| field | defect-group-big | 2/10 | 39 | 76 | 10 | 71 | 2 | 69 |
| font | defect-group-big | 1/10 | 28 | 87 | 12 | 74 | 2 | 72 |
| ledger | defect-group-big | 9/10 | 93 | 140 | 12 | 122 | 14 | 108 |
| measurement | defect-group-big | 6/10 | 572 | 244 | 6 | 212 | 28 | 184 |
| table | defect-group-big | 3/10 | 261 | 244 | 10 | 212 | 28 | 184 |
| text-position | defect-group-big | 8/10 | 362 | 244 | 9 | 212 | 28 | 184 |
| audit | defect-group | 3/6 | 17 | 52 | 11 | 41 | 1 | 40 |
| colour | defect-group | 3/6 | 15 | 77 | 12 | 64 | 0 | 64 |
| header-footer | defect-group-big | 4/10 | 21 | 94 | 12 | 82 | 15 | 66 |
| image | defect-group | 2/6 | 14 | 57 | 12 | 45 | 1 | 43 |
| margin | defect-group-big | 1/10 | 21 | 112 | 11 | 98 | 0 | 98 |
| stamp | defect-group-big | 1/10 | 22 | 95 | 11 | 86 | 10 | 76 |
| txt-structure | defect-group | 3/6 | 2 | 4 | 2 | 4 | 2 | 0 |

## Verdict

No row's whole group has gone clean in the Google store: 16 of the 17 name documents that are on
the tree engine and still fail a check the group's own files name. Examples: `annotation` names
`303_discharge_summary` (46/47, fails `18_displacement`); `margin` names
`01_stamp_rotated_15deg_upright` (38/42, fails `04_chars_missing`, `13_text_colours`,
`18_displacement`, `59_shape_anchor`).

One row is the exception in the sense asked about: `defect-group:txt-structure`.

- It has 2 items (`TXT-T16-MODAL-EDGE-PROSE-06DEC-agent.patch` and
  `23DEC-T16-PROSE-EDGE-CLEARS-TWO-BREAKS-THREE-ROWS-23DEC-fixer.md`) naming 4 documents:
  `315_gazette_notification`, `magazine-2col-pullquote-spanning`,
  `62_two_col_newsletter_pull_quote`, `400_comic_page_speech_bubbles`.
- The check those files name is `t16_columns` (a .txt structure check from
  `txt-structure.py`), which is not in the Google check set at all — so the group names no Google
  check id.
- Attempt 3 landed as commit `7e51a9136`: `315_gazette_notification` t16 FAIL (alternation 17) ->
  PASS (2), `magazine-2col-pullquote-spanning` FAIL (11) -> PASS (3), gate PASS, rows intact
  unchanged. `STRUCTURE-LAST.json` now counts `t16_columns: 4` (was 7), `fail: 26` of 244 measured.
- In the Google store on the tree engine: `315_gazette_notification` 42/42, `failed: []`;
  `62_two_col_newsletter_pull_quote` 42/42, `failed: []`.
- The other two named documents still fail Google checks — `magazine-2col-pullquote-spanning`
  33/42 (fails `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`,
  `18_displacement`, `43_within_10pt_x`, `44_header_footer`, `45_char_accuracy`,
  `60_text_column_right_edge`) and `400_comic_page_speech_bubbles` 35/42 (fails
  `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `18_displacement`,
  `45_char_accuracy`, `59_shape_anchor`) — but none of those is a check the group's files name.
- The `.txt` store is current on the tree engine (`FRESH.json`: txt engine `c52bbfc6bc21f98f`,
  244 documents, 2026-12-25T03:57) and `RANKING-TXT.csv` gives all four documents `failed: 0`.

So the row's own defect is gone from the documents its files name; it is kept open because the
group's files are neither removed nor refuted, and its own check (`t16_columns`) still fails on
4 documents that its files do not name (they are named in files that land in the `column` and
`gate` groups, per `24DEC-AGENT-TABLE-TXT-READ.md`: `65_two_col_full_width_figure_caption`,
`68_journal_wide_table_spanning`, `report-2col-table-spanning-both-columns`, `eq-mixed-06`,
`Prakashan_Print_Fidelity_Handbook` — 5 named vs 4 counted, which the committed files do not
reconcile).

Method notes: read-only; no engine build, no corpus conversion. Group membership and doc names
were recomputed with `findings-group.py`'s own `topic_of`/`_is_pointer_stub` rules but without
its 12-file/12-doc truncation; document matching is by literal corpus-name presence in the
group's file bodies. Attempts/limits from `skip.py --status`.
