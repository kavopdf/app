# 25 DEC — `defect-group-big:chars-missing` attempt 2 of 10: the gap-cap-alone arm, dose-response measured in Google at two values — it clears a whole document and refuses two, so it does not land

Fixer slot 19:0x IST (25 Dec). Stage B. Frozen row `defect-group-big:chars-missing`, **attempt 2/10**.
Outcome: **reverted**. Engine back at `1d44b3a95c7de533` (docx), corpus reconverted 244/244,
`gverify.py --report`: 28 clean Google, 75 clean LO, **0 refused both**, `regress.py --check` PASS.

## The lead

`FINDINGS/25DEC-defeB-04-CHARS-MISSING-EVERY-ENGINE-CHANGE-IS-REFUTED-THE-GAP-CAP-ALONE-IS-LEFT-25DEC-agent.md`:
every engine change named in the group is refuted; the only knob left is the gap cap alone
(`-Dp2w.gapcap`, `patches/gapcap-instrument.patch`), which no attempt had recorded. The mechanism:
`gapCapTw` (120 pt) decides whether body text is written as a paragraph or as an anchored DrawingML
box, and Google rasterises the box — so the cap is the lever on `04_chars_missing`.

## The instrument (re-derived onto HEAD — the old patch no longer applies)

`DocxWriter.gapCapTw(Ctx)`:

    if (ctx.spendGaps) return GAP_CAP_SPEND_TW;
    String v = System.getProperty("p2w.gapcap");
    if (v != null && !v.isEmpty()) try { return Integer.parseInt(v.trim()); } catch (...) {}
    return GAP_CAP_TW;

No property -> byte-identical default. Built (8 s). Arm builds made with
`variant-convert.py <out>` and `P2W_PROPS="-Dp2w.gapcap=<dose>"` (which now links the OCR sidecar
and the product post-passes; `docxml` compared against the product build `/scratch/work/p2w/out`).

## Dose 1: `-Dp2w.gapcap=20000` (the spend cap) — 10 of 244 word/document.xml moved

Release `p2w-gapcap-25dec`, `gcheck.py --suffix gapcap25dec-d --jobs 4 --build-from /scratch/work/gapcap/out`:
**8 scored, 2 REFUSED**.

| document | HEAD Google | arm |
|:--|:--|:--|
| `20_numbered_list_separate_column_txtpos` | 36/42 | **42/42 — CLEAN** (+6) |
| `330_cad_drawing_sheet` | 43/47 | 45/47 (+2) |
| `331_pid_diagram` | 33/42 | 34/42 (+1) |
| `400_comic_page_speech_bubbles` | 35/42 | 36/42 (+2 gained, 1 lost) |
| `65_two_col_full_width_figure_caption` | 34/42 | 34/42 (no change) |
| `66_two_col_footnotes_bottom` | 35/42 | 40/42 (+6 gained, 1 lost) |
| `gst-invoice-horizontal-rules-only` | 32/42 | 38/42 (+7 gained, 1 lost) |
| `magazine-2col-pullquote-spanning` | 33/42 | 38/42 (+5 gained, 1 lost) |
| `Prakashan_Print_Fidelity_Handbook` | 29/47 | **REFUSED — 11 pages, want 10** |
| `newspaper-2col-fullwidth-headline` | 39/42 | **REFUSED — 2 pages, want 1** |

## Dose 2: `-Dp2w.gapcap=4000` (200 pt) — 7 of 244 moved, same two refusals

Release `p2w-gapcap4k-25dec`, `gcheck.py --suffix gapcap4k25dec --jobs 4 --build-from
/scratch/work/gapcap4k/out`: **5 scored, 2 REFUSED** — the same two documents, the same page counts.

| document | HEAD | arm (4000) |
|:--|:--|:--|
| `20_numbered_list_separate_column_txtpos` | 36/42 | **42/42 — CLEAN** (+6) |
| `330_cad_drawing_sheet` | 43/47 | 45/47 (+2) |
| `400_comic_page_speech_bubbles` | 35/42 | 35/42 (+2 gained, 2 lost) |
| `65_two_col_full_width_figure_caption` | 34/42 | 34/42 |
| `magazine-2col-pullquote-spanning` | 33/42 | 38/42 (+6 gained, 1 lost) |
| `Prakashan_Print_Fidelity_Handbook` | 29/47 | **REFUSED — 11 pages, want 10** |
| `newspaper-2col-fullwidth-headline` | 39/42 | **REFUSED — 2 pages, want 1** |

## Verdict

**Google refused 0 -> 2 at both doses.** A refusal is a document made worse and Google is primary,
so the arm does not land however many checks it gains: +1 clean document against 2 page-count
refusals. The dose-response does not separate the gain from the cost — the same two documents refuse
at 4000 and at 20000, and both are the ones whose content is already at the foot of the sheet.

This also answers the agent read's question: the gap cap is NOT inert (it clears
`20_numbered_list_separate_column_txtpos` outright and gains 20+ checks across 7 documents), so the
class is not a ruling on "nothing moves" grounds — it is refused on the refusal count alone. A
future attempt would need a discriminator that keeps the cap for the pages that gain and holds it
for the two that overflow; `pageFits`/`spendGaps` already is that predicate for the spend cap and
these two documents pass it (the spend cap itself is what refuses them here).

## Reverted state

`git checkout -- DocxWriter.java`, rebuilt, corpus reconverted 244/244 at `1d44b3a95c7de533`,
`benchmarks/gverify` and `benchmarks/gverify-lo` restored from HEAD. `gverify.py --report`:
244 verified | 28 pass every check offered | 0 refused (page count) | google 244 of 244,
libreoffice 244 of 244; clean google 28, clean libreoffice 75. `regress.py --check` PASS.
Releases `p2w-gapcap-25dec` and `p2w-gapcap4k-25dec` left in place (nothing is deleted).
