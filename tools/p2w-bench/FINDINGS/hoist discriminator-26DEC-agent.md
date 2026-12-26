# 26 DEC — agent read: is there a stored number that separates the hoist's 5 refusals from its 8 gainers?

Agent (Explore), 26 Dec 2026, read-only. Nothing built, nothing edited.

## Answer: no stored field separates them

Tested every numeric field in `benchmarks/gverify/*.json` (passed, total, nfailed, pages/want,
med_dy, worst_dy, med_dx, n_out/runs_matched, budget, worst_pt, worst_over_tolerance),
`GOOGLE-PAGES.json`, `GOOGLE-PREDICT.json`, and failed-check membership over the 5 refused
(322_mutual_fund_factsheet, 330_cad_drawing_sheet, 331_pid_diagram, eq-matrix-05,
magazine-2col-pullquote-spanning) and the 8 gainers. Every field overlaps: worst_pt 12.78-400.85
refused vs 84.56-301.05 gained; med_dx -0.7 (magazine, refused) sits inside the gainers' range;
`04_chars_missing`, `18_displacement` and `45_char_accuracy` fail on 5/5 refused and 8/8 gained.

## The one number to take before the next build

The room left on the page below its lowest ink:

    pageBudgetTw - round(pageInkBottomPt * 20)

already computed at `DocxWriter.java:3090` and `:3242`, clamped against `PAGE_ROOM_MIN_TW = 1531`
(`:1735`; measured 330_cad_drawing_sheet at 254 tw against 406_passport_mrz_page at 2614 tw).
`pageInkBottom()` is `:5053`, set per page at `:3910`; `ctx.budgetTw` is `:2580`.
The `-Dp2w.debugFlow` probe prints it only on the last sheet and only when
`writtenTw <= pageBudgetTw` (`:3241-3246`), so a per-page probe is what is needed.

Caveat: the room test is a measured necessary condition on one pair (330 vs 406), not a proven
sufficient one on these 13.
