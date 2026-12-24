# 13_text_colours — mechanism, and whether a one-edit engine change exists

**Answer: no landable one-edit change exists.** Read-only; no build, no Drive round trip.

## 1. Mechanism behind the 34 Google-only failures

`verify_google.py:5727` fails on any of three clauses: a source colour missing from the render
(`kept_cols`), a render-invented colour (`gained_cols`), or a colour whose share of the document's
characters moves more than `COLOUR_MASS_TOL = 0.10` (`verify_google.py:5683`). Google's importer
rasterises an anchored `wps:wsp` text box: its text is not in the exported PDF
(`DocxWriter.java:684-687` states this; measured 21 Dec in
`FINDINGS/21DEC-GOOGLE-DOES-NOT-EXPORT-TEXTBOX-TEXT-AT-ALL-21DEC-agent.md`). A colour carried only by
boxed text therefore disappears (set clause); a colour carried mostly by boxed text loses >10 % of its
share (mass clause). LibreOffice exports the same box text as text — hence 1 of 244 there.

Measured on the committed builds (`tools/engine-verify/--help/<name>.docx`, parsed with lxml): of the
34, **33 carry `w:txbxContent`** and **26 carry a `w:color` that occurs only inside `w:txbxContent`**
(`01_stamp_rotated_15deg_upright`: box-only `#BF0D0D`, 37 chars, `wp:anchor`=18, `txbx`=1;
`344_customs_declaration`: `#0D6626`). Of the **14** whose docx hash equals the store's
`docxml` — the measured build — **13 have a box-only colour**; the 14th, `text-held-twice-shadow-text`,
has 0 text boxes and fails in LibreOffice too (white body text, share moved 24.5 %): a real engine
defect, not this mechanism. The remaining 8 fail on mass alone: `322_mutual_fund_factsheet` box holds
348 of 464 `#666666` chars (21.8 % share lost), `policy-2col-spanning-section-heading` 44.3 %,
`69_two_col_legal_numbered_clauses` 37.5 %. The one passing document with a box-only colour,
`Prakashan_Print_Fidelity_Handbook`, has a docx hash that differs from its measured build — not a
refutation.

## 2. Candidates and what refutes each

* `DocxWriter.java:5399` `anchorBox` — emit the boxed line as flow text. Refuted by geometry: its own
  javadoc (`:5393-5397`) says the box exists where "the flow cannot be the truth"; flow text cannot
  overlap or sit at an arbitrary y, moving `18_displacement`/`26_text_overlap`/`59_shape_anchor`.
  Google also ignores `w:framePr` (`:8245-8250`).
* `DocxWriter.java:8719`/`:8734` `anchorShape` — DrawingML → VML `v:shape`. Refuted by four
  measurements: rotated VML 34/42, upright VML loses text *and* picture (21DEC finding).
* `DocxWriter.java:698` `inFootBand` (`:6185`, `:6212`, `:7198`, `:7235`) — the foot-stays-flow
  arm; extending it to boxes is the `anchorBox` candidate again.
* Inline duplicate text layer — costs `05_chars_extra`/`25_invisible_text`; measured net loss of one
  check on `600_reviewed_invoice_with_annotations` (`verify_google.py:1792-1800`).
* Colour levers (tick-tab-stop `DocxWriter.java:7378/7612`, fill `:10506`) are in-tree or refuted;
  `FINDINGS/24DEC-TWO-AGENT-READS…` records 0 patch files for the colour row.

## 3. What I would try first

Nothing lands. Least-bad is `DocxWriter.java:5399` (box → flow text), the only point where the
construct is chosen; it is refused for geometry, not for colour.

## Open questions

None. The repo's own open item: `318_court_summons_form` and `331_pid_diagram` carry verdicts one
engine behind the tree.
