# The auto construct, scoped to the page: page count fixed, LO score untouched, one document CLEAN

**08 Dec 2026 · fixer run 13:57 · attempt 1 on `[page-count]`, the 191 refused documents**

## What was in hand

Two stale patches (`FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch`,
`0002-revert-the-27nov-pitch-rung.patch`) were checked against HEAD first. Neither applies: HEAD
already carries `rungRepairs()` (`DocxWriter.java:112`) and `ROW_RUNG_MAX_ROWS = 10` (`:73`), which
is patch 0001's whole idea, landed and refined. Both were left in place, unapplied.

## The lead

`FINDINGS/191-PAGE-COUNT-CAUSE-AND-THE-GATE-THAT-BLOCKS-THE-FIX-08DEC-agent.md` measured the cause
and then measured both document-wide fixes as REFUTED: `autoflow` at median **-4.96** on 183 of 233
documents, `pitch-in-line` at median **-25.18** on 48 of 49. Both fix Google and wreck LibreOffice,
because every page pays for the pages that were in danger.

That file's own recommendation was the untried one: **scope the construct instead of switching it.**
This run built that.

## The change

`DocxWriter.java`, three pieces, no document-wide switch:

* `GOOGLE_LINE_EM = 1.18f` (`:170`) - the line box Google lays, measured on 41_coloured_headings
  (13 pt run, glyph box 61.9..77.2 = 15.3 pt). Prediction only; never written into the XML.
* `googleLineExcessTw(size)` (`:4274`) - `(1.18 em - hairline)` in twips, accumulated per page into
  `ctx.googleExtraTw` at the two flow-line write sites (`:4029`, `:4936`).
* In the page loop (`:1433`): if the page's own written height **plus** the excess Google will lay
  exceeds the paper, that ONE page is rewritten in the existing `auto` construct
  (`ctx.autoPage`). A page that clears the test is not touched - not one byte.

The `auto` transform is the one the 191 finding verified as pitch-preserving in LibreOffice
(`before' = before + line - 1.15 em`, so LO's advance is still `before + line`), which is why
`pitch-in-line` was not used: moving the pitch into `w:line` drops the first line's offset and that
is the -25.

## Measured

**LibreOffice, full corpus, 244 converted / 243 scored** (`benchmarks/p2w.py --force`):

```
share5 moved this run:        0 of 243   (not one document, up or down)
docx carrying the construct:  121 of 244
vs 15 Nov baseline:           69 improved, 64 worse   (unchanged from HEAD)
share5 <= 1.0 (99%):          127
```

121 documents were rewritten in the XML and **not one moved a LibreOffice pixel.** That is the whole
point of the scoping: the construct changes only bytes that LibreOffice already lays the same way.

`regress.py --check` (full corpus, both formats): **PASS - nothing got worse in both formats.**

**Google, real Drive round-trip** (`probe-docx.sh`, upload -> convert -> export -> score):

| document | before | after | page count |
|:--|:--|:--|:--|
| `19_hanging_indent_txtpos` | 2 pages, refused | **42/42 PASS** | 2 -> 1 |
| `41_coloured_headings_white_bg` | 36/42, 6 checks failing | **41/42** | 2 -> 1 |
| `365_recipe_card` | 34/42, refused | 34/42, refused | 2 -> 2 |

`19_hanging_indent_txtpos` is the first document this corpus has had CLEAN in Google since the
measurer erased the clean count (`00-CLEAN-COUNT-ERASED-BY-THE-MEASURER-08DEC-agent.md`).
On `41_`, `01_page_count`, `23_line_pitch`, `44_header_footer`, `32_stroke_lines` and
`55_orientation_mix` all pass now; `18_displacement` is the one left.

## What it does not fix, and that is a finding

`365_recipe_card` is still two pages: its second page is a table row and an image, not accumulated
line drift, so the line box is not its lever. That is the stamp/table family the 191 finding already
separated out (16 of the 191 are stamp documents, `01_stamp_rotated_15deg_upright` measured 2 pages
either way under every construct). It needs its own attempt.

## Honest limits

* Google was measured on **3** of the 244 documents. The corpus-wide Google number needs
  `refresh-all.sh`; the LibreOffice leg covered all 244 and moved nothing.
* `GOOGLE_LINE_EM = 1.18` is one face on one document. Where a face's real box is under 1.18 the
  test over-predicts and a page is rewritten that did not need to be - which costs nothing in LO
  (measured: 0 moved) but is not free in principle.
* The `.txt` gate `regress-txt-gate.sh` **FAILS on clean HEAD as well** (identical output with the
  change stashed: `magazine-2col-pullquote-spanning` 29/35 rows intact -> 27/35). Pre-existing, not
  caused here, and not fixed here.
