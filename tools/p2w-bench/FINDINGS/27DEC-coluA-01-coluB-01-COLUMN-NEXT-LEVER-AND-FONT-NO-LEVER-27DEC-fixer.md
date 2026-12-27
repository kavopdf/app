# p2w-bench — next arm on `defect-group-big:column` (7/10) and the lever space left on `defect-group-big:font` (4/10)

Read-only audit of kavopdf/app at HEAD (27 Dec 2026). No corpus PDFs or .docx in the repo, so nothing
was measured here: every number below is either read off `ATTEMPTS.json`, the FINDINGS the entries
name, or computed from the stored verdicts in `benchmarks/gverify/*.json` and `benchmarks/gverify-lo/*.json`.

## 1. `defect-group-big:column` — the next untried, defensible arm

**Population (computed from the stored verdicts, post-attempt-7):** 42 of 244 Google records fail
`60_text_column_right_edge`; 14 of them fail it in Google only (LibreOffice passes 60 — the
independent control that the column did not move), 28 fail it in both renderers. **All 42 also fail
`18_displacement`.** The guard `_subst_explains` can only move the 14.

**Lever — drop the ±10 pt y window from the substitution guard's pairing.**
`tools/p2w-bench/verify_google.py:3138`

    cand = [sb for sb in smap.get(k, []) if abs(sb[1] - b[1]) <= 10]

Change: pair each render line with the nearest source line carrying the same exact text key
(`_key`, line 2993) at ANY baseline distance — i.e. keep `min(cand, key=lambda c: abs(c[1]-b[1]))`
(line 3161) and delete the window. Everything else in `_subst_explains` stays: `len(gcol) >= 3`
(3126), `sub >= 0.8*len(gcol)` (3130), `len(pairs) >= 3` (3164), the per-face median, the two-pair
agreement test (3237-3240), `med < SUBST_RATIO` / `abs(r0-med) <= SUBST_SPREAD` (3268) and the
predicted-edge test (3271).

**Why it is untried.** The three kept guard attempts all went AROUND the window, never through it:
attempt 5 (27 Dec) added a unique-key bypass for the widest line only; attempt 6 added the same
bypass for every line; attempt 7 lowered the per-face pair floor 3->2. In every one of them the
bypass fires only when the key is unique on the page and unique in the column, so the window still
binds for repeated text. The attempt-6 finding says so in terms: "A repeated line (a 'Total', a row
label) still convicts" (`FINDINGS/27DEC-COLUMN-ATTEMPT-6-...`), and the code comment at
verify_google.py:3149-3152 repeats it. No entry in `ATTEMPTS.json["defect-group-big:column"]`
relaxes the window.

**Why it is defensible.**
- The pairs it recovers are exact-text pairs; two lines with the same text have the same width, so a
  mis-pair between two occurrences of the same string cannot distort the ratio evidence. The
  remaining tests are untouched and still decide.
- The window is mismatched with the corpus's own displacement: all 42 remaining 60 failures also fail
  18_displacement, and the corpus census records 142 of 244 documents displaced beyond ±10 pt
  (`FINDINGS/CHARGE-FIT-MED_DY-ALL-244-20DEC-agent.md`, "beyond ±10 pt 142 docs (58.2%)").
- Check-side only: no `.docx` byte moves, and a document that passes 60 cannot move — the same
  control argument attempts 5-7 used (control: HEAD reproduces the stored failed lists 45 of 45 and
  the LO control 35 of 35).

**What it is NOT, and what the record already refutes.**
- NOT the `hit-fallback: 0 (kg_n=0)` bucket (318, 322, magazine-2col, policy-2col,
  script-gujarati-04, 14_stamp_chars_positioned_td, 311 — 7 of the 14 Google-only failures, the
  largest named bucket in the attempt-7 census). There the widest source line's text key occurs
  NOWHERE in the render column, and all 7 of those documents also fail `04_chars_missing`, so the
  render carries no evidence the widest line was drawn at all; a guard that excused it would be
  excusing a column whose widest line is absent.
- NOT a single-pair face group: measured and refuted in attempt 7 (the n=1 variant cleared 350/405
  but dropped 301 to 41/42, 318 to 34/42, 383 to 36/42, script-gujarati-04 to 32/42).
- NOT borrowing the largest face group's median: measured and refuted in attempt 6 (widest line's
  own ratio 0.857 against a group median of 1.015, spread 0.158 > SUBST_SPREAD 0.10).
- NOT the over leg: the two named over documents (balance-sheet-two-columns-of-figures,
  question-paper-marks-right-margin) have their only sufficient lever already refused — widening
  `DocxWriter.faceSubstituted` beyond DejaVu was measured and regress refused it, and the
  indent-placement variant lost `61_blank_not_filled` on 332_bom_on_drawing; the tab-stop axis was
  measured on 26 Dec (margin attempt 7, 365_recipe_card: 47_margins gained, 60 still failing)
  (`FINDINGS/defe60 leg-01-...-27DEC-agent.md` §4, §6).
- NOT an engine lever: §6 of the same finding is a measured "no untried engine lever" for the under
  leg (`w:w`/`w:spacing` ignored by Google; declaring the drawn face breaks the guard's 80 % test at
  3130; bumping `w:sz` to the next half-point moves every non-half-point run corpus-wide and does
  nothing on these documents, whose sizes are all exact half-points).

**Second-ranked, smaller alternative (named refusal, untried):** `04_stamp_180deg_upside_down` has
gcol=2 and refuses at verify_google.py:3126 (`len(gcol) < 3`) with `pairs < 3` (3164) behind it —
one document, and the guard would rest on two lines.

**Honest gap.** The recorded census (attempt 7 finding) accounts for 11 of the 14 Google-only
failures by refusal point; 3 of them (28_value_overflows_cell_txtpos, 332_bom_on_drawing,
406_passport_mrz_page) fall in its unanalysed "the rest" bucket, and the yield of the window lever
on the 14 is unmeasured — it must be measured on the 14 Google exports before it is read as a gain.

## 2. `defect-group-big:font` — no untried engine lever left

**No lever left.** 4 of 10 attempts spent; the 4th (per-span `w:sz` in a single-paragraph table cell)
is KEPT. The 9 documents still failing `10_font_sizes` in Google (stored verdicts, engine
dc5072e4a11656a6) split exactly into two owners, and both are closed on the record:

**(a) 3 engine-fault — `041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`, and
Prakashan's 16.0/19.0/29.0.** All trace to one expression: the engine takes the `Tf` operand, not the
drawn size (`PdfToWord.GlyphCollector.processTextPosition`). Both halves of that patch were built,
measured and reverted — attempt 2 (the emission half: `drawnPt()` and its three emission sites) made
both Account forms page-count refusals in LibreOffice (041122 11 pages against the source's 9,
Fillable 12 against 9; LO refusals 0->2, which Stage A forbids outright) and cost script-tamil-01
`25_invisible_text` (40/47 -> 39/47); attempt 3 (the glyph-field scaling line alone) moved exactly 2
of 244 and both are refused by Google too (12 pages against 9).

**(b) 6 renderer-fault — `69_two_col_legal_numbered_clauses`, `400_comic_page_speech_bubbles`,
`policy-2col-spanning-section-heading`, `15_stamp_on_scanned_page`, `331_pid_diagram`,
`magazine-2col-pullquote-spanning`.** The `w:sz` is already in the .docx and every run carrying the
missing size sits inside `w:txbxContent`; Google's import does not carry the text of a floating
drawing (DocxWriter.java:684-697 records the mechanism), so no size arithmetic in DocxWriter or
PdfToWord can add a size to a render that carries no text for those runs.

**The last size construct is either already in the tree or cannot pay.**
- Per-span sizes in a flow line is NOT a new lever: `PdfToWord.runsOf` (PdfToWord.java:6507) already
  splits a line's glyphs into runs by size (key includes `Math.round(g.size * 4f)`), and falls back to
  one run at `line.size` only when the rebuild does not reproduce `line.text` (6549-6563). Repairing
  that fallback would add only `script-devanagari-heavy-08`'s 19.0 pt — and that document already
  PASSES `10_font_sizes` after attempt 4. It clears none of the 9.
- Rounding instead of flooring (`DocxWriter.halfPointsDown`, DocxWriter.java:11313) cannot reach
  Prakashan's 15.999756/18.999756/28.999512 without emitting sizes the source set does not contain —
  31 of the corpus's 64 distinct source sizes are off the half-point grid (verify_google.py:5573) —
  so it can only lose sizes on documents that pass today.
- The only construct that could reach the 6 renderer-fault documents is not a size lever at all: stop
  emitting an anchored `wps:txbx` and flow the text (the narrow instance is `DocxWriter.inFootBand`,
  DocxWriter.java:698). It rewrites text placement corpus-wide (Prakashan alone 349 `w:txbxContent`,
  12,042 of 356,054 chars), is a page-count risk, and is owned by `04_chars_missing` /
  `44_header_footer`; it is untried but cannot be claimed defensible under "no document gets worse"
  without a 244-document Google re-measurement.
- The only agent question still open on this row (`defeB-06`, HANDOFF.md:62, status running, no
  finding file) is the blast radius of the cell lever that attempt 4 has already landed — it cannot
  open a new lever.

**Conclusion:** the font row's remaining 6 attempts are attempt-limit work on `10_font_sizes`; the
defect is split across the renderer and a page-count trade the group has already lost twice
(`FINDINGS/defe10_font_sizes-01-...-27DEC-agent.md`, §"Decision question").
