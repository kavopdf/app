# 25 DEC — defeB-04: every engine change named in `defect-group-big:chars-missing` is refuted; the gap-cap-alone arm is the only knob left

Agent B (read-only, no edits, no build). Question: what is the one mechanism the group's 33
findings agree on, and is there one engine change named in them that is not already refuted?

## Mechanism

The characters are in the `.docx`; the engine writes them inside an anchored DrawingML text box
(`<w:drawing><wp:anchor>…<wps:txbx><w:txbxContent>`, `DocxWriter.anchorBox()`/`anchorShape()`), and
**Google Docs rasterises that box on import**, so the text never enters the export's text layer.
`RANKING.csv` shows `chars_missing = 0` on 63 of the 65 failing documents — the loss is against the
renderer, not the file. What routes body text into boxes is the page-local `ctx.positioned` latch
(~24,920 chars / 655 lines) rather than the 120 pt gap cap (~1,469 chars).

Stated in: `04_chars_missing-REAL-WRITER-DEFECT-1115-fixer.md`,
`04_chars_missing-25_invisible_text-TXBX-IS-RASTERISED-1750-agent.md`,
`04-chars-missing-GOOGLE-RASTERISES-THE-BOX-CHECK-FIX-IS-NOT-THE-FIX-26NOV-relay.md`,
`04_chars_missing-THE-LATCH-NOT-THE-CAP-IS-THE-MULTIPLIER-0225-fixer.md`,
`22DEC-PRAKASHAN-THE-MISSING-TEXT-IS-THE-349-TEXTBOXES-22DEC-relay.md`.

## Candidate changes and their status

* Text-box hoist / `flowFromBox` (`-Dp2w.flowBox`): refuted — `04_chars_missing` attempt 2
  (07 Dec, reverted, 12 LO regressions); `defect-group:colour` attempts 1-3 (24-25 Dec, reverted,
  5 page-count refusals).
* Row-mate attach (`addRowMates`): refuted — `defect-group-big:chars-missing` attempt 1 (23 Dec,
  0 of 244 word/document.xml changed).
* `04_chars_missing-GAPCAP-PATCH-0225-agent.patch` (`spendWideGap` / `SPEND_FOOT_GAP`): no attempt
  recorded anywhere in ATTEMPTS.json, but its companion finding records it built and measured a
  no-op on all three documents tested (69, 323, 311), and it no longer applies at HEAD
  (`git apply --check` fails at `DocxWriter.java:395`).

## Answer

Every engine change named in the group is refuted — by an attempt in ATTEMPTS.json or by the
group's own measurements; `24DEC-defeA-07-…-24DEC-agent.md` judges the row DEAD.

Attempt 2 should test the **gap-cap-alone arm re-derived onto HEAD** (`-Dp2w.gapcap=20000`,
`patches/gapcap-instrument.patch`), measured in Google on `27_two_column_left_short_txtpos` plus 3
of the 21 unmeasured carriers. If inert, the class is a ruling, not a patch: 47 of 64 boxes are
stamps.
