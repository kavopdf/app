# Is there ANY untried docx construct that makes Google Docs carry the TEXT of an anchored text box?

Read-only audit of `kavopdf/app` at HEAD `a11145c` (27 Dec 2026). Nothing under the repo was edited, no
engine build, nothing uploaded. Sources: `tools/p2w-bench/FINDINGS/`, `FINDINGS/`,
`tools/p2w-bench/ATTEMPTS.json`, `tools/p2w-bench/google_safe.py`, `DocxWriter.java`, and a count over
the 244 `.docx` committed in `tools/engine-verify/--help/`.

---

## 1. Answer

**No.** Every construct that keeps the text inside a floating shape is measured and refuted, and the
one thing that does put the text into Google's export — taking it out of the shape — is not a
construct on the anchor at all: it is the `wps:txbx` hoist, and that row is spent (10 of 10 attempts,
`defect-group-big:chars-missing` state `skipped`).

What the record measures is narrower than "Google drops text boxes": Google's importer turns a
`wps:wsp` text box into pixels. The text is not in the export at any size, so no arithmetic on `w:sz`
in `DocxWriter`/`PdfToWord` can put a missing size into a render that carries no text for those runs.

**One candidate is genuinely untried and it is not a construct on the anchor:** a *second copy* of the
box text in the body flow (a duplicate text layer), which is untried-and-excluded, not untried-and-open
(§3). It is a new emitter, it does not touch the anchor, and its nearest measurement in the record is a
net loss.

---

## 2. Each candidate against the record

| candidate | status | measured result (file) |
|---|---|---|
| `wp:inline` instead of `wp:anchor` | **TRIED — refuted** | `<wp:anchor>` → `<wp:inline>` on all 74 anchors of `65_two_col_full_width_figure_caption`: render chars 1305 (unchanged), 35/42 → **32/42**, and **page 1 → 2**. `FINDINGS/ANCHORED-TEXT-BOX-TEXT-IS-INVISIBLE-TO-GOOGLE-04DEC-fixer.md` row 3; same table in `FINDINGS/txbx-01-TEXTBOX-HOIST-PROVEN-AND-CENSUS-04DEC-fixer.md` §1 ("still 1305 chars, and added a page"). The writer emits **0** `wp:inline` today (0 of the 244 `.docx`). |
| `behindDoc` flip / different anchor type | **TRIED — refuted** | `behindDoc="1"` → `"0"` on all 74 anchors: identical 1305 chars, identical 35/42 (`ANCHORED-TEXT-BOX-TEXT-IS-INVISIBLE…04DEC`, row 2). Every one of the corpus's 13,983 `wp:anchor` elements already carries `behindDoc="1"` (same file §2). |
| different wrap (`wp:wrapNone`→`wp:wrapSquare`, `bodyPr wrap="none"`→`"square"`) | **TRIED — refuted** | 4 controlled Google renders on `80_gstin_pan_cin_ifsc_table`: moving the anchors to the previous paragraph (B), moving a box to y=300 pt (D), and the wrap + `behindDoc` swap (E) all leave 155 of 168 words, the same 13 missing; only emitting the same three texts as `<w:p>` (C) gives 168/168. `FINDINGS/21DEC-GOOGLE-DROPS-THE-THREE-FLOATING-TEXT-BOXES-AND-THE-SAME-TEXT-AS-A-PARAGRAPH-SURVIVES-21DEC-fixer.md`. |
| box rotation / angle / box width | **TRIED — refuted** | `05_round_company_seal_curved_text`: angle forced upright 36/42 → 35/42, text still absent; box width `ringW` re-measured, 36/42 to the digit. `tools/p2w-bench/FINDINGS/21DEC-GOOGLE-DOES-NOT-EXPORT-TEXTBOX-TEXT-AT-ALL-21DEC-agent.md` attempts 1 and 2. |
| `mc:AlternateContent` with a VML fallback | **TRIED — refuted** (by hand-edited probe; the writer has no such path) | `mc:AlternateContent` + `mc:Fallback` VML `<v:textbox>` on all 25 boxes: 1305 chars, 35/42 — Google takes the `mc:Choice` (DrawingML) and discards the text. `ANCHORED-TEXT-BOX-TEXT-IS-INVISIBLE…04DEC` row 4; `txbx-01` §1. `26DEC-colour-next-arm-agent.md` §4 still lists it "UNTRIED, no measurement, not proposed" because 0 occurrences exist in `DocxWriter.java` — the 04 Dec probe is the measurement that closes it. |
| `w:framePr` | **TRIED — refuted** | Google ignores frame positioning outright: the paragraph is drawn as ordinary body text at the left margin. `tools/p2w-bench/google_safe.py` IGNORED entry; `tools/p2w-bench/FINDINGS/10DEC-THE-REFUSAL-IS-THE-UNCHARGED-TABLE-ROW-HEIGHT-16-OF-16-STILL-REFUSED-fixer.md` ("THE FRAME ARM: LibreOffice honours framePr, GOOGLE DOCS DOES NOT"); shipped as 3.53.5 and broke every stamp (`LESSONS.md:10-14`). 0 `w:framePr` in the writer today. |
| `v:textbox` (VML) instead of DrawingML | **TRIED — refuted** | `21DEC-GOOGLE-DOES-NOT-EXPORT-TEXTBOX-TEXT-AT-ALL…21DEC-agent.md`: rotated VML 34/42 (text lost, picture kept); upright VML 34/42 (**text and 60 of 70 shapes dropped**, images 70 → 10). One nuance kept in the record: a bare **inline** `w:pict`/`v:shape`/`v:textbox` at `left:0;top:0` with no page-relative margins *did* put `VMLPROBEMARKER` into the export — that is the only probe in the corpus where a shape's text reached Google, and it is an inline, unpositioned shape, i.e. flow text by another name. |
| floating table (`w:tblpPr`) instead of a shape | **TRIED — refuted as a wholesale swap, Google leg not measured** | Five Google probes: the text **is** kept (V1–V5, Δx −0.2 pt, Δy +0.3 pt), rotation ignored, one per page, last-in-body dropped by LibreOffice. Built (`DocxWriter.anchorTable()`, engine `b39e93d11eba7402`), 26 `.docx` moved: **WORSE 7, BETTER 1, SAME 18** on the LibreOffice leg, `Prakashan` 10 → **11 pages**; reverted. `FINDINGS/21DEC-THE-FLOATING-TABLE-KEEPS-THE-TEXT-AND-MOVES-SEVEN-DOCUMENTS-21DEC-fixer.md`. Its two named narrowings (widen the cell so the line cannot wrap; convert only where the page has room below the box) are untried. |
| same runs a second time in the body (hidden / white / `w:vanish`) | **UNTRIED** | `tools/p2w-bench/FINDINGS/26DEC-colour-next-arm-agent.md` §4: "inline duplicate text layer (a searchable flow copy of the box text) — **never measured; excluded** … the closest measurement to it is a net loss". See §3. |
| "any other route that survives Google's import" — the hoist (box text emitted as flow paragraphs) | **TRIED ×10 — row skipped** | `defect-group-big:chars-missing`, `ATTEMPTS.json` state `skipped`, 10 of 10. Attempt 4: 32 of 244 docxml moved, Google 5 page-count refusals (322, 330, 331_pid, eq-matrix-05, magazine-2col); attempt 8 (single-line scope): 119 checks gained, 13 lost, 3 refusals; attempt 10 (page-fit fallback): clears Prakashan in Google, two refusals left. Findings `26DEC-CHARS-MISSING-ATTEMPT-4/5/6/8/10-…-26DEC-fixer.md`. The hoist is the *only* family that puts the text into the export, and it is closed on the record. |

Related but not a lever on this question: `w:drawing`, `wp:anchor`, `w:w`, `w:spacing`,
`w:position`, `w:jc=distribute` are all on `google_safe.py`'s IGNORED list; `w:vanish` **is**
honoured (it hides the run) but the run's characters do not reach the export — the eight OCR scans
went 38/41 → 41/41 in both renderers when their transcript was vanished, and `05_chars_extra` read
source 0 / render 569 before and passed after, so a vanished run contributes no characters to the
export (`FINDINGS/20DEC-THE-SCANS-OCR-TRANSCRIPT-WAS-DRAWN-ON-TOP-OF-THE-SCAN-EIGHT-DOCUMENTS-CLEAN-20DEC-fixer.md`).

---

## 3. The one untried thing, and what it would touch

**Not a construct on the anchor: a duplicate text layer.** Keep the `wps:txbx` shape exactly as it is
and write the same runs a second time as ordinary body runs (`<w:r><w:t>` at the same `w:sz`), in a
form Google exports. The box's copy is discarded by Google and kept by LibreOffice, so Google's export
ends up with the text exactly once (no `05_chars_extra`) while LibreOffice renders the box as before.

- **Where it would be emitted:** `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`
  - hook: the 14-argument `anchorShape(...)` at **:8917**, immediately before `int id = ctx.shapeSeq++;`
    at **:8966** — the same site the refuted hoist used (`txbx-01` §2.1);
  - the box is written at **:9029** (`<wps:txbx><w:txbxContent>` inside `anchorShape`);
  - the flow-text path it would duplicate into is `DocxWriter.flowParagraph` at **:7730** and the run
    emitter `DocxWriter.runXml` at **:7817**, whose `w:sz` write is at **:7916**
    (`halfPointsDown(run.sizePt)`);
  - the existing precedent for "the foot stays text" is `inFootBand` at **:698** (comment at :684-697).
  - No VML path and no `mc:AlternateContent` path exists in the writer to build on.
- **Population (counted this run):** the directory `/scratch/work/p2w/out` is not in the clone and not
  on this pod (`FINDINGS/21DEC-NO-ANCHORED-DRAWING-PROPERTY-SEPARATES-THE-TWO-59-LOSSES-21DEC-explore.md`
  §1 says the same), so the count was taken over the **244 `.docx` committed in
  `tools/engine-verify/--help/`**:
  - **52 of 244** carry at least one `<w:txbxContent>`; **1432** boxes in total; all 52 carry them
    inside a `<wp:anchor>`; **0** carry `<wp:inline>`; **0** carry `mc:AlternateContent`.
  - Heaviest: `Prakashan_Print_Fidelity_Handbook` 349, `Account_Opening_Form_Fillable_filled` 192,
    `041122-Account_Opening_Form` 189, `05_round_company_seal_curved_text` 63,
    `policy-2col-spanning-section-heading` 62, `academic-paper-ieee-2col-abstract` 51,
    `305_vaccination_certificate` 48, `60_page_border` 47, `magazine-2col-pullquote-spanning` 37,
    `69_two_col_legal_numbered_clauses` 36.
  - The **6 renderer-fault documents of this row** carry 186 boxes between them:
    `policy-2col-spanning-section-heading` 62, `magazine-2col-pullquote-spanning` 37,
    `69_two_col_legal_numbered_clauses` 36, `400_comic_page_speech_bubbles` 25, `331_pid_diagram` 25,
    `15_stamp_on_scanned_page` 1.
  - Caveat, stated rather than smoothed: 84 of the 244 committed `.docx` are not the bytes the stored
    `benchmarks/gverify/*.json` verdicts were taken on (word/document.xml sha256 differs), so 52 is a
    proxy for the current build. It agrees with the repo's own census — "documents with `w:txbxContent`
    text boxes: 52" (`21DEC-NO-ANCHORED-DRAWING-PROPERTY-…-21DEC-explore.md`) — and the 21 Dec
    floating-table finding counted 51 of 243 carrying `wps:txbx` inside `wp:anchor`.

---

## 4. What could make it worse

1. **`05_chars_extra` / `45_char_accuracy`.** The closest thing ever measured to a second text copy is
   the annotation note hoist on `600_reviewed_invoice_with_annotations`: 38/44 → **37/44**, gaining
   `50` and losing `05_chars_extra` and `45_char_accuracy` (`tools/p2w-bench/verify_google.py:1792-1800`,
   quoted in `26DEC-colour-next-arm-agent.md` §4). A duplicate layer is the same risk: wherever Google
   does export the box's copy after all (the VML marker probe, `21DEC-…-21DEC-agent.md`), the text
   arrives twice.
2. **Layout cost of an invisible run.** `w:vanish` hides a run and does not remove it from the flow:
   the four scans `hand-note-ruled-01`, `scan-form-clean-05`, `scan-form-shadow-06`, `scan-tilted-08`
   each got **worse by 0.06–0.35 share5** purely from the layout the vanished runs still occupy
   (`FINDINGS/20DEC-6179D975B-IS-THE-SCAN-REGRESSION-AND-MEASURE1-CANNOT-SEE-IT-fixer.md`). A second
   copy placed in the flow moves every line below it.
3. **Page count — the trade this class has already lost twice.** Every arm that put box text into the
   flow added page-count refusals: hoist attempt 4, Google refusals 0 → **5**, including two of this
   row's own six documents (`331_pid_diagram`, `magazine-2col-pullquote-spanning`, both "2 pages for
   1"); attempt 8, three refusals; the floating table, `Prakashan` 10 → 11 pages. Two of the six
   target documents are already recorded refusals under this family.
4. **`25_invisible_text`** if the second copy is white (the check counts a run whose colour matches the
   fill under it, `verify_google.py:6830`), and **`26_text_overlap` / `28_clipped_at_edge`** if it
   lands on the box — the failure mode the 04 Dec naive hoist measured (33/42 against 35/42, four new
   failures) and the 21 Dec finding names ("the inline copy is drawn on top of the box").
5. **Scope.** The change is not document-scoped: it rewrites the flow of all 52 text-box documents
   (1432 boxes), the same population whose hoist already regressed 12–13 documents on the LibreOffice
   leg, and the gate (`regress.py --check`) refuses any document worse by any amount.
6. **It cannot clear the other 3 of the 9.** `041122-Account_Opening_Form`,
   `Account_Opening_Form_Fillable_filled` and Prakashan's 16.0/19.0/29.0 are engine-fault
   (`PdfToWord.GlyphCollector.processTextPosition`, `PdfToWord.java:2302-2308`, the `Tf`-vs-drawn-size
   field) and both halves of that patch are already built, measured and reverted
   (`tools/p2w-bench/FINDINGS/defe10_font_sizes-01-27DEC-FONT-10-FONT-SIZES-MISSING-SETS-ENGINE-AND-RENDERER-NO-UNTRIED-LEVER-27DEC-agent.md`;
   `ATTEMPTS.json` `defect-group-big:font` attempts 2 and 3). A duplicate layer on the 6 renderer-fault
   documents can at best move 6 of the 9, and `10_font_sizes` is a set-coverage check needing 80 % of
   the source sizes.

---

## 5. Bottom line for the font row

`defect-group-big:font` is at 5 of 10 attempts with 9 documents failing `10_font_sizes`. Six of them
fail because their `w:sz` sits in `w:txbxContent` and Google's import carries no text for those runs.
There is **no untried docx construct that changes that** — the construct space around the anchor is
exhausted by measurement (`wp:inline`, `behindDoc`, wrap, position, angle, width, VML, VML fallback
through `mc:AlternateContent`, `w:framePr`, floating table), and the only family that carries the text
(hoist, in all ten measured scopes) is closed on page count. The single untried item is a duplicate
text layer in the flow, which is not a construct on the text box, is recorded as "never measured;
excluded", and whose nearest measurement is a net loss of one check.
