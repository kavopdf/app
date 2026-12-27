# 28 DEC — `defect-group-big:font` (8/10 at the time): is any defensible arm left for attempts 9 and 10? YES — one: the `w:tblpPr` narrowing

Read-only audit by a sub-agent (28 Dec 2026, fixer slot 04:22 IST), on a depth-1 clone of
`kavopdf/app`. Nothing edited, nothing built, nothing uploaded.

## Verdict

One defensible, concretely specified arm is left — the **`w:tblpPr` narrowing**, scoped to the
upright renderer-fault documents. (Attempt 9 measured it and it was refuted: see
`FINDINGS/28DEC-FONT-ATTEMPT-9-THE-FLOATING-TABLE-WITH-BOTH-NARROWINGS-STILL-MAKES-FIVE-DOCUMENTS-WORSE-28DEC-fixer.md`.)
Attempt 10 is limit-closing only.

## The arm as specified

Re-add `DocxWriter.anchorTable()` (reverted 21 Dec, never committed), gated on the old
`tableEligible` test (rotation 0, no outline, not in a cell) **plus both narrowings** the 21 Dec
finding names (`FINDINGS/21DEC-THE-FLOATING-TABLE-...-21DEC-fixer.md:96,102`): widen the cell to the
box's declared width, and convert only where the page has room below the box.

`10_font_sizes` passes at `common >= int(len(s)*0.8)` (`verify_google.py:5571-5573`). The box-only
`w:sz` values are exactly the missing sizes, so `69_two_col_legal_numbered_clauses` (needs 1 of
{7.5, 8.0}), `policy-2col-spanning-section-heading` (1 of {6.5, 11.0, 12.5}) and
`magazine-2col-pullquote-spanning` (1 of {8.0, 9.0, 15.0}) each clear on **one** converted box;
`331_pid_diagram` and `400_comic_page_speech_bubbles` need two sizes and cannot (one floating table
per page); `15_stamp_on_scanned_page`'s single box is rotated and outlined -> excluded.
Ceiling: 9 -> 6 failures.

Risk, corrected: the 21 Dec swap added no page on `69_two_col` (1 -> 1 page, share5 17.71 -> 20.16);
Prakashan's 10 -> 11 is not one of the six.

## Census and ledger checks

* No FINDINGS file measured either tblpPr narrowing; only the wholesale swap (26 docx moved,
  7 worse / 1 better / 18 same, Prakashan 10 -> 11).
* Drawn size + re-fit: unmeasured anywhere; population exactly 2 documents (`sizePt >= 2*size`),
  measured risk LO 11/12 pages vs 9 and Google refusals 0 -> 2 (attempts 2, 3).
* `10_font_sizes` fails on **9 of 244** (confirmed). Other font checks: 34a 2, 34b 1, 34c 1
  (`305_vaccination_certificate`), 53_embedded_faces 2; 17_matched_runs 51. Group = 31 items,
  1 patch, 12 docs — correct.
* 8 attempts = 8 findings, no orphan. Two record defects: attempt 1's history entry has
  `"reason": ""`; row fields are stale (`last` "27 Dec 08:49", `outcomes` holds 5 entries).
