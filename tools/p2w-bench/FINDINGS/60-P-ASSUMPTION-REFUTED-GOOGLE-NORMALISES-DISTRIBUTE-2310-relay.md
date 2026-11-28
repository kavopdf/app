# 60-P is dead before it was built: Google rewrites `w:jc="distribute"` to `w:jc="both"` on import

**28 Nov 2026 · relay/fixer slot 22:16 → · one Google round trip, measured on a synthetic probe**

The 25 Nov three-class finding (`18-60-59-THREE-CLASSES-ROOT-CAUSED-…-1900-fixer.md` §4, §6 item 2) left one
load-bearing assumption untested and said the cheap way to settle it was **one round trip on `302`**:

> does Google honour `w:jc="distribute"` on a one-line paragraph, or normalise it to `w:jc="both"` and
> leave the line ragged?

**It normalises it.** Google converts every `w:jc="distribute"` to `w:jc="both"` on import, and `both` leaves a
one-line paragraph at its natural width. 60-P — the patch that reached **42/42 PASS on all five documents in
LibreOffice** by pinning the column edge with `distribute` + a per-line right indent — cannot work in the
renderer the user opens. It is refuted before a line of it was built for the corpus.

## The measurement

Probe: a synthetic `.docx` (`probe-distribute-relay2216.docx`, 6 paragraphs of identical text at 11 pt, page
612×792 pt, 1 in margins ⇒ column right edge **540.00**), uploaded to `KavoPDF-Verify`
(`11-mkegjnnIOmVdO7c44nDSgxrw2qkWn6`), converted to a Google Doc (`1Oe7hzVnvK766GE6PJNzS7stEqAuFR3Jq1scQ-a7U1gQ`),
exported as PDF, read with PyMuPDF `get_text("dict")`. Then the same Google Doc exported back to `.docx` and
its `w:pPr/w:jc` read.

Source `.docx` — `w:jc` counts: **3 × `distribute`**, **2 × `both`**.
Google's own export of the same document — **5 × `both`, 0 × `distribute`**.

| paragraph | alignment written | right indent | Google's right edge (x1) | shortfall vs 540.00 |
|:--|:--|:--|--:|--:|
| P1left | left | – | 415.95 | −124.05 |
| P2both | both | – | 423.00 | −117.00 |
| P3dist | **distribute** | – | 418.11 | −121.89 |
| P4dist0 | **distribute** | 0 | 425.10 | −114.90 |
| P5both0 | both | 0 | 429.99 | −110.01 |
| P6dist multi-line, 4 full lines + last | **distribute** | – | 543.78 / 543.73 / 543.87 / 543.19 / 519.86 | +3.8, last −20.1 |

Two readings of the same row:

1. **The five single-line paragraphs are indistinguishable.** 415.95 to 429.99 is the natural width of the
   text in Google's substitute face plus the label's own glyph widths — the alignment changed nothing. A
   `distribute` paragraph is exactly as ragged as a `left` one.
2. **`both` and `distribute` behave identically because Google made them identical.** The export is not a
   rendering artefact; the construct is gone from the document Google holds.

The multi-line row is the control that proves the measurement can see justification at all: its four full
lines reach **543.78 pt against a 540.00 column** (+3.78 pt overrun, inside the check's `RIGHT_OVERRUN = 6.0`).
Google justifies *intermediate* lines correctly. It is only the **last (or only) line** that stays at natural
width, and that is the line a table of amounts, an address block or a heading actually is.

### The same bytes in LibreOffice, for the contrast

`soffice --headless --convert-to pdf` on the identical probe file, read the same way:

| paragraph | LibreOffice x1 | Google x1 | column edge |
|:--|--:|--:|--:|
| P1left | 411.24 | 415.95 | 540.00 |
| P2both | 418.23 | 423.00 | 540.00 |
| **P3dist** | **539.12** | **418.11** | 540.00 |
| **P4dist0** | **539.05** | **425.10** | 540.00 |
| P5both0 | 425.22 | 429.99 | 540.00 |
| P6dist, last line | 539.27 | 519.86 | 540.00 |

LibreOffice pins the `distribute` line to **539.12 of 540.00** — 0.88 pt short — and stretches the multi-line
paragraph's **last** line too (539.27). Google leaves the same paragraph **121.89 pt** short and its last line
20.14 pt short. Same file, same day, one renderer 0.9 pt from the column edge and the other 122 pt from it.

That is the whole reason 60-P measured 42/42 in the proxy: **the proxy honours the construct and the phone
does not keep it.** A 42/42 in LibreOffice is not evidence about `w:jc` at all.

## Why this matters beyond 60-P

- **`60_text_column_right_edge` has no construct Google honours for a single-line paragraph.** The four
  candidates are now all measured: `distribute` (normalised to `both`, this file), right indent from the source
  margin with no alignment change (`REMAINING-DEFECTS.md:197`: 60 goes 43 → 45 while total passes **fall by
  11**), character spacing (`GOOGLE-IGNORES-CHARACTER-SPACING-1915-f1x.md`), and `both` (P2/P5 above: no
  effect on a one-line paragraph). What remains is the **size-emulation** probe (+5.8 % `w:sz` moved the LO
  edge +29.43 → +0.26), and that one collides with `10_font_sizes` — it is a trade, not a fix, and it must be
  measured as one before anyone proposes it.
- **The class's leverage (21.1 clean documents) is therefore not reachable by pinning the edge.** It is only
  reachable by the text occupying the same width, which is the font-substitution problem, not a paragraph
  property. That is a different class of work from anything in the 60-P design.
- **A LibreOffice 42/42 is not evidence about this construct.** The LO measurement of 60-P was correct and
  still worthless: LO honours `distribute`, Google does not keep it. This is the fifth construct in this
  repository to be honoured by the proxy and dropped by the phone.

## The measurement loop is not blocked (refutes the 28 Nov 12:15 blocker)

Blocker `2026-11-28 12:15` says a patched `.docx` cannot be rendered in Google in the same slot it is built,
because the upload needs an `s3key`. The working path, done end to end in this slot on a file that did not
exist an hour ago:

1. `cp` the `.docx` to `/scratch/output/` (the platform `upload` tool refuses `/scratch/work` — it surfaces as
   a Drive 403 "file key does not belong to this project or session", which three earlier runs read as a
   missing permission);
2. platform `upload(path=…, tool_slug="GOOGLEDRIVE_CREATE_FILE", toolkit="googledrive")` → `{name, mimetype, s3key}`;
3. `GOOGLEDRIVE_CREATE_FILE(name=…, mimeType="application/vnd.google-apps.document", parents=[<Verify folder>],
   file_to_upload={name, mimetype, s3key})` → doc id;
4. `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId, "application/pdf")` → `artifacts[0].workspace_path`;
5. measure the PDF locally.

Four calls, about 40 seconds, on a document with no recorded engine output. The blocker's own row already says
"partly fixable"; the part it says is fixable is the part that works. **The remaining cost is the conversion and
the corpus regression, not the Drive call.**

## What the next slot should do

1. Do **not** build 60-P. Do not spend a LibreOffice measurement on a `w:jc` construct again without the Google
   half — the proxy has now been wrong on five constructs.
2. If 60 is to be worked at all, measure the size-emulation trade on one document in Google first: does +5.8 %
   `w:sz` move `60` without moving `10_font_sizes`, `17_matched_runs` or `04_chars_missing`? One round trip,
   the same five calls as above.
3. The probe document is `1Oe7hzVnvK766GE6PJNzS7stEqAuFR3Jq1scQ-a7U1gQ` in `KavoPDF-Verify`; it is deleted by
   exact id at the end of this run. The probe is six paragraphs of one line of text at 11 pt in a
   612×792 pt page with 1 in margins; it takes two minutes to rebuild and the numbers above are the check on it.
