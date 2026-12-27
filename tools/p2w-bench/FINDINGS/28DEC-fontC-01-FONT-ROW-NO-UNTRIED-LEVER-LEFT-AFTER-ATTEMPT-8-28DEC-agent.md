# 28 DEC — `defect-group-big:font` (8/10): after attempt 8 (the duplicate text layer) there is no untried, defensible lever left

Read-only audit of `kavopdf/app` at HEAD, 28 Dec 2026. Nothing edited, nothing built, nothing uploaded.
Sources: `benchmarks/gverify/*.json`, `tools/p2w-bench/ATTEMPTS.json`, `tools/p2w-bench/FINDINGS/`.

## Row state

`defect-group-big:font`: attempts 8 of 10, state open; history = reverted, reverted, reverted,
kept (4), reverted (5), kept (6), kept (7), reverted (8).
`10_font_sizes` fails on **9** of 244 (not 8 — attempt 5's 9 -> 8 was reverted):
Account_Opening_Form_Fillable_filled 24/47, 041122-Account_Opening_Form 26/47,
Prakashan_Print_Fidelity_Handbook 29/47, 69_two_col_legal_numbered_clauses 31/42,
400_comic_page_speech_bubbles 35/42, policy-2col-spanning-section-heading 32/42,
15_stamp_on_scanned_page 34/42, 331_pid_diagram 33/42, magazine-2col-pullquote-spanning 33/42.

## The six renderer-fault documents (the missing `w:sz` is already in the .docx, inside `w:txbxContent`)

| candidate | status | record |
|---|---|---|
| duplicate flow copy of the box runs | **MEASURED / REFUTED** — attempt 8: 8 of 24 Google page-count refusals (041122 12 for 9, Prakashan 18 for 10), 29 check-instances lost, `311_fir_police_form` 42/42 -> 41/42 | `28DEC-FONT-ATTEMPT-8-THE-DUPLICATE-TEXT-LAYER-REFUSES-8-OF-24-DOCUMENTS-28DEC-fixer.md` |
| `wps:txbx` hoist | **MEASURED x10 / CLOSED** (`defect-group-big:chars-missing` skipped) | `26DEC-CHARS-MISSING-ATTEMPT-4/5/6/8/10-…-26DEC-fixer.md` |
| any construct on the anchor: `wp:inline`, `behindDoc`, wrap, rotation, width, VML, `mc:AlternateContent`, `w:framePr` | **MEASURED / REFUTED** each | `27DEC-FONT-NO-UNTRIED-TXBX-CONSTRUCT-…-27DEC-agent.md` §2 |
| floating table `w:tblpPr` | **MEASURED as a wholesale swap, reverted** (7 worse / 1 better LO, Prakashan 10 -> 11 pages); its two named narrowings (widen the cell; convert only where the page has room below the box) are the only formally untried remnants | `21DEC-THE-FLOATING-TABLE-KEEPS-THE-TEXT-AND-MOVES-SEVEN-DOCUMENTS-21DEC-fixer.md` |
| inline, unpositioned VML `w:pict`/`v:textbox` at `left:0;top:0` | **UNTRIED as an arm** (only a marker probe); flow text by another name, same page-count exposure as attempt 8 | `27DEC-FONT-NO-UNTRIED-TXBX-CONSTRUCT-…-27DEC-agent.md` §2 |

## The three engine-fault items (041122, Fillable, Prakashan 16/19/29)

| candidate | status | record |
|---|---|---|
| `Tf` -> drawn size: emission half / glyph-field half | **MEASURED / REFUTED** (attempts 2 and 3: page-count refusals on both renderers) | `ATTEMPTS.json`; `defe10_font_sizes-01-27DEC-FONT-10-FONT-SIZES-MISSING-…-27DEC-agent.md` |
| drawn size **and** a page re-fit (row rung / line pitch / cell padding at 6 pt) | **UNTRIED**, the arm the record itself names as the next step | `FINDINGS/regression:041122-Account_Opening_Form-IS-WRITTEN-AT-ONE-POINT-22DEC-relay.md` §6; `19DEC-041122-REACHES-NINE-PAGES-THE-FIVE-ARMS-19DEC-fixer.md` |
| rounding up instead of flooring in `halfPointsDown` | NOT ATTEMPTED, refused by argument (the check floors the source side; 31 of 64 source sizes are off-grid); nearest measured variant is attempt 5's epsilon snap, REFUSED by share@5 | `verify_google.py:5593,5620`; `27DEC-FONT-ATTEMPT-5-…-27DEC-fixer.md` |

## Verdict

**No untried, defensible engine lever is left for `defect-group-big:font`**: the one item the record
called untried (the duplicate text layer) was measured and refused on attempt 8; the only formally
untried remnants are the two `w:tblpPr` narrowings and the drawn-size-plus-refit combination — all
page-count risks in a group that has lost that trade twice. The remaining 2 of 10 attempts are
attempt-limit work on `10_font_sizes`.
