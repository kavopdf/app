# 18_displacement — which refuted arms predate today's engine

Read-only: clone at /scratch/work/app (HEAD 43a98a0, engine **2adf93eb9e144e04**). Nothing modified or pushed.

## How the engine was decided

- Today's stamp: the engine fingerprint of HEAD computed by `regress.engine_fingerprint("docx")` (sha256 of `engine/*.java` minus `TxtWriter.java`) = **2adf93eb9e144e04**; same as `truthnow.py` ("engine 2adf93eb9e144e04", "CURRENT") and as the 28 Dec manifest re-record (`574084365`, 2026-12-28 07:37 UTC, "re-recorded after a full build on 2adf93eb9e144e04").
- `tools/p2w-bench/TRUTH-LAST.json` is **stale**: it still says `"engine": "dc5072e4a11656a6"`, `"at": "2026-12-27 12:17 UTC"`.
- Per-attempt engine: each history entry carries no hash, only `changed.last_engine_commit` (a commit subject). I matched each subject to its commit and computed that commit's docx fingerprint; the commit dates agree with the entry's `at` (IST). The class's `last_engine` `d891234b6` = fingerprint 64b0ff96fafdab9b.
- **All 20 entries are older than today's engine** — none is 2adf93eb9e144e04. The last attempt (23 Dec 07:21) sits on 64b0ff96fafdab9b.
- Counter-check: the *state* is not stale. All 244 `benchmarks/gverify/*.json` records carry a `docxml` equal to today's `benchmarks/DOCX-HASHES.json`, so 206 failing / 53 solo / 30 clean is current by byte proof. The 53 solo records themselves were measured on dc5072e4a11656a6 (50) and a4814b5246bc0114 (3).

## Engine commits since the last attempt (18, `d891234b6` 22 Dec 19:21 UTC)

Docx-changing (14): `c7f719a07` 23 Dec 11:49:52, `2449c5171` 23 Dec 13:04:19, `6ba32cd79` 23 Dec 19:36:50, `a4720e876` 25 Dec 12:02:00, `74430aba9` 25 Dec 15:33:06, `5fff33114` 26 Dec 05:26:06, `eae504669` 26 Dec 09:33:38, `cf23002d7` 26 Dec 11:59:35, `46c5b58b7` 26 Dec 22:35:00, `e62d3309d` 27 Dec 03:18:46, `dabb102b0` 27 Dec 13:50:00, `5401f395f` 27 Dec 18:52:03, `81331a4ec` 27 Dec 20:52:32, `71701eaa7` 28 Dec 00:34:34.
TxtWriter-only (4, docx fingerprint unchanged): `7e51a9136` 24 Dec 14:06:38, `0aec4aac0` 25 Dec 13:49:07, `45f4cc867` 26 Dec 17:44:35, `870690bea` 26 Dec 19:59:01.
`git log --since=2026-12-23` prunes `c7f719a07` and `2449c5171` (out-of-order dates); they are listed from the unsorted log.
Since the last build manifest committed before the 23 Dec attempt (at `55341e022`), **168 of 244 docx changed, 37 of them inside today's 53 solo-18 set.**

## Table — last 20 attempts

| # | Date (as recorded) | Construct changed | Outcome | Engine measured on | Same as today? |
|---|---|---|---|---|---|
| 1 | 20 Dec 10:04 | cell slack `GOOGLE_CELL_SLACK_TW=40` | kept | 76ea28c21e01ef34 (`f8e22bf28`) | No |
| 2 | 20 Dec 11:27 | spacer `w:line` spend 0.70→1.00 (`SPACER_SPEND_FRAC`) | reverted | a252139c6eb989ca (`50b05f463`) | No |
| 3 | 20 Dec 11:51 | spacer hairline 20 tw (1 pt) at dose 1.00 | reverted | a252139c6eb989ca | No |
| 4 | 20 Dec 11:51 | page-top narrowing (spacer first flow keeps 0.70) at dose 1.00 | reverted | a252139c6eb989ca | No |
| 5 | 20 Dec 11:51 | dose 1.00 + 40 tw hairline | reverted | a252139c6eb989ca | No |
| 6 | 21 Dec 07:39 | read-only class split from `benchmarks/gverify` (no engine change) | lead | 52aee07e3fb0f26f (`6179d975b`) | No |
| 7 | 21 Dec 10:36 | spacer floor / `w:trHeight` 260→250 probe (362_price_list_dense) | reverted | 52aee07e3fb0f26f | No |
| 8 | 21 Dec 13:24 | rowgap arm behind `P2W_ROWGAP=1` | lead | 52aee07e3fb0f26f | No |
| 9 | 21 Dec 13:43 | `P2W_ROWGAP_TRIM` sweep | reverted | 52aee07e3fb0f26f | No |
| 10 | 21 Dec 13:43 | `P2W_ROWGAP_ONLY` per-table scope | lead | 52aee07e3fb0f26f | No |
| 11 | 21 Dec 19:57 | rowgap default ON (61 of 244 docxml move) | reverted | 52aee07e3fb0f26f | No |
| 12 | 21 Dec 20:02 | `P2W_ROWGAP_TRIM` {0,10,20,30} on the 5 worst | reverted | 52aee07e3fb0f26f | No |
| 13 | 21 Dec 20:02 | construct gate: `<w:tbl>` count feature probe | reverted | 52aee07e3fb0f26f | No |
| 14 | 22 Dec 01:14 | `insideH` → `w:pBdr` | reverted | bd92cc904b0c3beb (`ec8a8f768`) | No |
| 15 | 22 Dec 01:19 | `insideH`→`w:pBdr` + spacer `w:before` 172→55 | reverted | bd92cc904b0c3beb | No |
| 16 | 22 Dec 04:10 | spacer `w:line` spend, 3 arms (73_marksheet) | reverted | bd92cc904b0c3beb | No |
| 17 | 22 Dec 08:14 | body line box `w:line=13 exact` → 1.18 em | lead | bd92cc904b0c3beb | No |
| 18 | 22 Dec 10:13 | linebox tier 2 (dead code implemented) | kept | bd92cc904b0c3beb | No |
| 19 | 22 Dec 10:31 | tier 2 + top-margin ceiling, full corpus | reverted | bd92cc904b0c3beb | No |
| 20 | 23 Dec 07:21 | rewind census on 7 solo documents (no engine change) | reverted | 64b0ff96fafdab9b (`d891234b6`) | No |

## The 14 refuted arms that must be re-measured on 2adf93eb9e144e04

1. #2 spacer `w:line` spend — `81331a4ec` "the ASCENT box for the one-sheet form scope … `spacing()` takes the ascent (0.905 em) out of `w:before`" rewrote the very branch it measured.
2. #3 hairline 20 tw floor — same `spacing()` rewrite (`81331a4ec`), so the dose was measured against a function that no longer exists.
3. #4 page-top narrowing — the page-first-line rule lives in that same `spacing()` and the page-1 top gap gained the "attempt-4 topGap rule" in `74430aba9`.
4. #5 dose 1.00 + 40 tw hairline — same `spacing()` rewrite plus `a4720e876` "border-inset scoped to w:sz>=8" (9 of 244 docx changed) moving the cell inset the hairline sits in.
5. #7 spacer floor / `trHeight` probe — the cell runs that set row height now carry per-span `w:sz` (`e62d3309d`) and per-piece faces (`5401f395f`, `71701eaa7`).
6. #9 rowgap trim sweep — the row heights it trades against are now written with per-span sizes and faces (`e62d3309d`, `5401f395f`, `71701eaa7`).
7. #11 rowgap default ON — 25 LibreOffice regressions were measured on rows that three later font commits rewrote; 168 of 244 docx have changed since the 22 Dec manifest.
8. #12 `P2W_ROWGAP_TRIM` on the 5 worst — same cell-geometry commits plus the border-inset scope (`a4720e876`).
9. #13 `<w:tbl>` feature probe — the probe's discriminator is untouched, but the 61-document population it split is not today's.
10. #14 `insideH` → `w:pBdr` — `a4720e876` re-scoped cell borders to `w:sz>=8`, the same border rule this arm rewrites.
11. #15 `insideH`→`pBdr` + spacer `w:before` 172→55 — its sole blocker was the footer band, since capped by `74430aba9` "FOOTERGAP shave cap gated on the pinned-ratio predicate" and `5fff33114` "the FOOTERGAP shave cap may not leave the page over budget".
12. #16 spacer `w:line` spend (73_marksheet) — `spacing()` rewritten (`81331a4ec`) and 73_marksheet_subject_marks_grade is one of the 37 solo-18 documents whose docx changed.
13. #19 linebox tier 2 + ceiling — the line box was re-derived for the form scope (`81331a4ec`) and the flow budget capped (`74430aba9`, `5fff33114`).
14. #20 rewind census — the census reads the engine's own writes, and the engine's output changed on 168 of 244 documents since the manifest it was taken against.

(Leads #6, #8, #10, #17 are also stale but were never called refuted.)

## Ranked recommendation

**Re-measure #15 (22 Dec 01:19, `insideH`→`w:pBdr` + spacer `w:before` 172→55) first.** It is the only refuted arm in the history that brought a solo-18 document to the threshold — `n_out` 196 → **4 of budget 11**, `med_dy` 11.1 → −1.2 — and its single named blocker was "a 211pt run that is the page footer emitted as the last BODY paragraph (no word/footer1.xml in the package)". The footer band is exactly what two kept engine commits since rewrote (`74430aba9`, `5fff33114`), the border rule it edits was re-scoped (`a4720e876`), and its target document table-with-no-header-row is one of the 37 solo-18 documents whose docx is no longer the one measured.
