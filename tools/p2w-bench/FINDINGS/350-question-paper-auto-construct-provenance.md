# 350_question_paper: which commit introduced the per-page auto line construct

Read-only git investigation. Repo HEAD: 5c28e9bf9 (2026-12-19 08:59:12 +0000).
Note: the prescribed `--depth 400` clone was not deep enough (its shallow boundary landed at
207aaef, 18 Dec 10:44). I ran `git fetch --unshallow` (read-only, no push) to reach 8-10 Dec.

## (a) The commits

| commit | date (UTC) | what it did |
|---|---|---|
| 6fc88ecea | 2026-12-08 09:09:53 | INTRODUCED the per-page auto construct on FLOW paragraphs: `spacing(beforeTw, lineTw, size, autoFlowLines() \|\| ctx.autoPage, ctx.newPage)` (6fc88ecea:DocxWriter.java:4037, :4939) + the page test that sets `ctx.autoPage` |
| 7fe79a039 | 2026-12-08 11:24:03 | reverted 6fc88ecea ("cost 92 documents") |
| 1b676f5e0 | 2026-12-09 01:43:57 | INTRODUCED the fractional floor: `lineOut = beforeTw + lineTw` with `lineRule="auto"` (DocxWriter.java:368-373) |
| e3d0ac784 | 2026-12-09 12:54:18 | re-landed the per-page flag on top of the floor |
| e46dc8b21 | 2026-12-10 01:11:40 | **the arrival that made 350_question_paper emit it**: `ctx.autoPage = keepAuto` in the squeeze ladder, `keepAuto = autoRewrote` (blame DocxWriter.java:3172-3173, :3190) |
| 474c56497 | 2026-12-14 18:51 | reverted the narrowing f4fba2ddf, restoring e46dc8b21's `keepAuto = autoRewrote` (the form in the tree today) |

## (b) Before / after for a sub-box paragraph

Before (tree at e46dc8b21^): rewrite writes auto, then `ctx.autoPage = false` (e46dc8b21^:1486),
then the ladder's shortest-page rule (`if (w < bestWritten)`, e46dc8b21^:1543) replaces the auto
page with the shorter exact one. Emitted:
`<w:spacing ... w:before="0" w:after="0" w:line="17" w:lineRule="exact"/>` - 17 twips = 0.85 pt,
which both readers honour.
After: `<w:spacing ... w:before="0" w:after="0" w:line="17" w:lineRule="auto"/>` - under auto the
same 17 is 240ths of a line (0.0708 line); both renderers floor it, so the 0.85 pt gap is lost.

## (c) The ctx.autoPage decision

No dedicated function. It is inline in `documentXml(...)` (DocxWriter.java:2357):
reset :2482, rewrite arm :2656-2670, take-back :2834/:2858, ladder :3172-3190.
Threshold: `pageBudgetTw = round(ph*20) - PAGE_ROUNDING_TW(2)` (:2483, :584); the modelled Google
excess is `googleExtraTw += googleLineExcessTw(size)` only when `!ctx.autoPage` (:6295, :7259),
GOOGLE_LINE_EM = 1.18 (:212), `googleLineExcessTw` (:6603-6606).
