# 18_displacement, attempt 92 (31 Dec 2026): the DejaVu faces on the auto-floor line — REFUTED

**Answer in one line:** attempt 89's fractional auto-floor line is right for the DejaVu faces too, and
it does clear `18_displacement` outright on one document (`361_product_catalogue_grid`, n_out 32 -> 0),
but a 24 % shrink of the line box on 13 pt DejaVuSans compresses the page enough to push text past
the paper (`27_text_off_page`) on two others — 375 lost a check, 390 lost two. Google clean 44 -> 44.
Reverted.

## 0. Where the run started

Stage C (refusals 0/0 both renderers; `snapshot.py` CLEAR; Google clean 44 of 244, LibreOffice 77,
`.txt` 243 of 244 at its goal). `classpick.py` suggested `18_displacement` (192 documents). Engine
`9a9320bcf5d05b07`. `selfcheck.py`: 221 tools, 0 broken.

## 1. The construct

Attempt 89 (landed, `d3d5ece23`) fixed the floor branch of `DocxWriter.spacing()`: when the pitch is
under one auto box the branch writes `w:line = pitchTw` with `lineRule="auto"`, and a reader advances
`(w:line/240) x r_face x size` — so the line advances `pitch x r_face x size / 12`, not the pitch.
The fix writes `w:line = 240*pitchTw/(r_face*size*20)`. Its face table (`autoFloorFaceEm`) named only
Arial and Times New Roman (1.1499 em).

Attempt 92 widened `autoFloorFaceEm` to the two DejaVu faces whose Google box is measured —
DejaVuSans 1.215 em (attempts 86/88), DejaVuSerif 1.2002 em (attempt 55) — with the same guards
(pitch 0.90-1.15 em, size >= 10 pt) and a **relative** correction bound (25 % of the pitch) because
the 20-twip bound is the Arial measurement: on the DejaVu faces the correction is `12/(r*size)` of the
pitch (24 % at 13 pt, 51 % at 20 pt, 62 % at 26 pt), so the 20-twip bound excludes every DejaVu line.
The 25 % bound admits 13 pt DejaVuSans and excludes 20 pt and 26 pt (where attempt 89b's 23 pt
headline loser lives).

## 2. The measurement — 8 of 244 `word/document.xml` moved, all 8 rendered in Google and LO

release `p2w-att92-dvfloor-31dec`, suffix `att92dvfloor`.

| document | before | after | note |
|---|---|---|---|
| 361_product_catalogue_grid | 40/42 (18_displacement, 59_shape_anchor) | 41/42 (27_text_off_page) | n_out 32 -> 0, 18 and 59 both CLEARED, gained 27 |
| 375_attendance_register | 44/47 | 43/47 | gained 27_text_off_page; n_out 360 -> 360, med 4.3 -> 10.6 |
| 390_wide_data_appendix | 44/47 | 42/47 | gained 27_text_off_page and 59_shape_anchor; n_out 402 -> 401, med 11.1 -> 6.4 |
| 341_shipping_manifest | 46/47 | 46/47 | n_out 274 -> 284 (worse), med 20.8 -> 15.2 |
| 381_incident_report_timeline | 46/47 | 46/47 | n_out 60 -> 53, med 13.5 -> 8.7 |
| 370_offer_letter | 46/47 | 46/47 | n_out 24 -> 24, med 9.1 -> 8.7 |
| 305_vaccination_certificate | 39/47 | 39/47 | n_out 33 -> 35, med 14.4 -> 12.2 |
| 323_credit_card_statement | 42/47 | 42/47 | n_out 70 -> 69, med 26.6 -> 24.5 |

Google clean **44 -> 44**; refused 0/0 both renderers; no document became clean.
`27_text_off_page` fires only beyond the PAPER (verify_google.py:6913), i.e. the renderer drew text
the source did not have outside the sheet.

## 3. What it proves

* The floor-line construct is the right law for the DejaVu faces on `18_displacement` itself: 361's
  whole displacement (n_out 32, med_dy 4.9) is that one paragraph's line box, and it goes to n_out 0.
* The side effect is the page model: a 13 pt DejaVuSans floor line at HEAD advances 1.26 x the pitch
  in Google; corrected it advances 1.00 x, which moves everything below it up by up to 3.7 pt a line
  and puts text past the paper on two of the three 13 pt documents (375, 390). A narrower dose or a
  document scope would have to exclude exactly the documents that gain 27 — not a mechanism.
* The 20 pt and 26 pt cases (312, 300) stay out of the arm: the correction there is 51 % and 62 % of
  the pitch.

## 4. What this leaves

* 47 documents are one check from clean, all on `18_displacement`.
* Sub-agent findings this run (both filed in FINDINGS/):
  `18_d300-residual-01-...-31DEC-agent.md` (300's residual is the 26 pt `Rx` paragraph's
  `w:line=477 auto` +45.10 pt against the signature paragraph's -34.82 pt) and
  `18_dFOLD-DOSE-01-...-31DEC-agent.md` (no spacer-fold dose works; the >301 twip gap floor is the
  scope that landed at 91b). New this run: `SPACER-FOLD-BELOW-301.md` (no docx-visible predicate
  separates 29_dot_leaders from the three fold losers; the gap is the only cut with a mechanism) and
  `334-DATED-GAP-MECHANISM.md` (334's gap solve is correct — 5644 tw — and the emitted 4938 tw is a
  400-tw `shaveToFit` payment plus the squeeze ladder, because the auto-rewritten page's ledger
  over-reads by 1621 tw).
* Stage D: `round.py --claim-fixer` stood down on a FREE slot whenever origin had moved ROUND.json
  (a release commit always does): the retry's `git rebase origin/main` conflicted on ROUND.json,
  aborted, and the fallback `pull --rebase` conflicted again — measured this run at 09:04 IST, the
  claim had to be made by hand with `git reset --hard origin/main`. Fixed: the fallback now aborts
  the failed rebase, takes origin's ROUND.json as the base, puts this run's claim stamp back on top,
  resets onto origin/main, re-attaches `main` (a detached HEAD made `git push origin main` push the
  old branch and be rejected), commits and pushes. Also fixed: `git add -- <list>` staged NOTHING
  when one name in the list was absent (PROGRESS.md is absent), and 2>/dev/null hid it. Tested in a
  throwaway clone against a local bare remote: claim now succeeds against a moved origin.
