# 26 DEC — `defect-group-big:header-footer`, attempt 9/10: the multi-page section-footer hoist CLEARS `44_header_footer` on all 4 documents it touches and costs `04_chars_missing` + `05_chars_extra` on the same 4. REVERTED.

**Run:** fixer, 26 Dec slot 04:00 IST · **Row:** `defect-group-big:header-footer`, frozen ·
**Outcome: reverted** · **Stage:** B — Google refused **0 of 244**, LibreOffice refused **0 of 244**;
snapshot **12 of 68 frozen rows still open**.

## The lever

The 26 Dec agent read (`26DEC-headerfooter-next-arm-agent.md`) named the one untried arm on this
row: widen `footPart()` (which turns a single-page running foot into a section footer) to
multi-page documents, with a per-page measured foot band. Attempts 1–7 were all shave-cap variants.

## The change built

`footPartMulti(xml, pageHeightTw, ctx)` in `DocxWriter.java`, called from the writer before the
`result.pages.size() != 1` early return (`foldTopGapIntoMargin` NOT touched):

* split the body at the `<w:br w:type="page"/>` paragraphs into pages (top-level `w:p` spans);
* per page: the last paragraph with flow text is the foot candidate; require
  `w:before >= 0.04 * pageHeightTw`, something with flow text above it, and a non-empty
  digit-normalised text key;
* require the key is the SAME on every page (a repeating running foot);
* remove every foot paragraph from the body, emit one `word/footer1.xml` from the last one with
  its `w:before` zeroed, add `w:footerReference` and set `w:footer` to
  `pageHeightTw - footBottomTw` (`ctx.footBottomPt` of the last page, the same measurement the
  single-page code uses), with the same guards (body-box bottom above the footer top, foot band
  ≥ 0.90 of the sheet, not the only user of a face).

Engine `68e2e26dceefaf72`, corpus converted 244/244, **4 of 244 `word/document.xml` moved**.

## Measured — Google (primary), all 4 moved documents

`gcheck.py --tag p2w-footpart-multi-26dec --suffix fpm26a`, 4 of 4 scored, **0 refused**:

| document | HEAD | this arm | gained | lost |
|---|---|---|---|---|
| `form16-part-b` | 44/47 | 43/47 | `44_header_footer` | `04_chars_missing`, `05_chars_extra` |
| `gst-invoice-multipage-item-table` | 44/47 | 43/47 | `44_header_footer` | `04_chars_missing`, `05_chars_extra` |
| `mutual-fund-statement` | 42/47 | 41/47 | `44_header_footer` | `04_chars_missing`, `05_chars_extra` |
| `table-across-page-break-repeated-header` | 44/47 | 43/47 | `44_header_footer` | `04_chars_missing`, `05_chars_extra` |

Refusals 0 → 0. Clean 28 → 28. **Every one of the 4 loses a net check → reverted.**

## What it proves about the row (now 9/10)

* The hoist **does** clear `44_header_footer` on every multi-page document it touches — 4 of 4, no
  refusals, no page-count change. The construct is right for the check.
* The cost is the footer part itself: the words moved into `word/footer1.xml` are not in Google's
  export text layer, so the same text reads as **missing** (`04_chars_missing`) and the body loses
  it as **extra** (`05_chars_extra`). This is the same reason `verify_google.py:4345-4351` records
  no header part being emitted.
* So the next lever on this row must keep the foot text in the body AND on its page — e.g. a body
  paragraph placed by a measured per-page `w:before` instead of by the flow, rather than a footer
  part.
* **Do not re-spend**: the multi-page footer hoist (this attempt), and the seven shave-cap variants.

## Reverted state

    git checkout HEAD -- DocxWriter.java benchmarks/gverify benchmarks/gverify-lo
    build-engine.sh -> engine 108b18688a15b3fc; corpus-convert --ensure -> 244 at 108b
    regress.py --check -> PASS; gverify.py --report -> 0 refused both gates, 28 Google clean

## Artifacts

    release   p2w-footpart-multi-26dec (4 .docx)
    ledger    ATTEMPTS.json defect-group-big:header-footer attempt 9/10, reverted
