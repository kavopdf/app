# `defect-group:colour` — the next arm, 26 Dec 2026

Read-only analysis. Clone at `/scratch/work/CS` (HEAD `7063c3f`, 26 Dec margin attempt 5; engine in the tree `108b18688a15b3fc`).
No build, no conversion, no edit to the clone, no commit, no push. The corpus was fetched read-only
(`corpus-fetch.sh`, 244 PDFs) so the source side of `13_text_colours` could be read directly.

---

## The answer

**Yes — one untried lever, and it is not a flowbox variant. It is narrow: it can clear
`13_text_colours` on 1 of the 34, not on the other 33.**

**The lever:** colour a glyph by the colour mark on **its own** baseline — rank the candidate marks in
`PdfToWord.ColourWalker.colourAt()` by the across-baseline distance (`|perp|`) before the present
"earliest mark inside the tolerance band wins" rule.

* code: `app/src/main/java/com/kavopdf/app/engine/PdfToWord.java:3357` (`colourAt`), specifically
  `:3358` (`tol = max(2.5, size*0.45)`), `:3378` (`if (Math.abs(perp) <= tol)` — the band that makes
  two different lines "one baseline"), `:3415` (`if (along <= behindAlong)` — the rule that then
  prefers the *earliest* mark rather than the nearest).
* the colour reaches the run through `colourOfLine()` (`PdfToWord.java:9208`), fed by
  `applyColours()` (`PdfToWord.java:3275`), and is written as `w:color` by
  `DocxWriter.runXml()` (`DocxWriter.java:7820`).
* expected direction: the render's per-colour character counts converge on the source's
  (`#1C1C1C` 410 → ~980 chars, `#FFFFFF` 1328 → ~807), so the mass deviation recorded today as
  **+24.5 pt on `#FFFFFF`** falls inside the 10 % floor (`verify_google.py:5683`) and
  `13_text_colours` passes on `text-held-twice-shadow-text`.

**For the other 33 of the 34, every named lever is refuted.** Their `13_text_colours` failure is the
same one mechanism — Google drops the text of an anchored `wps:wsp` text box from the export — and
every construct that would put that text back into the export has been measured and refused
(table below).

---

## 1. The row's state (read, not re-measured)

* `ATTEMPTS.json` → `defect-group:colour`: **3 attempts of 6**, last `2026-12-25 04:30`, all three
  `reverted`, all three the flowbox arm (`anchorBox()` → `flowFromBox()`). Attempt 1 was reverted on
  a LibreOffice loss (`admit-card` 46/47 → 45/47, `59_shape_anchor`); attempt 2 on 12 LibreOffice
  documents worse; attempt 3 on **five Google page-count refusals** (322, 330, 400,
  magazine-2col-pullquote-spanning, Prakashan) — `FINDINGS/25DEC-FLOWBOX-AS-DEFAULT-IS-REFUTED-IN-GOOGLE-FIVE-PAGE-COUNT-REFUSALS-25DEC-fixer.md`.
* Attempt 1's own conclusion: *"`anchorBox()` is not the path the colour row is written through. Of
  the 34 documents that fail `13_text_colours` in Google, only one (admit-card) is touched by this
  arm at all."*
* `findings-group.py --key colour` → 15 items, 0 patches, `landable=True`, `closed=False`.
* `26DEC-closA-01-…-26DEC-agent.md`: own check `13_text_colours` fails on **34 of 244**; row not at
  its limit.
* `25DEC-defeA-25-…-25DEC-agent.md` line 20 names one untried arm for this row — *"route coloured
  text through `anchorAt()`/`frameOf()`"* — and marks it **weak**. That is the stamp path; it is the
  flowbox arm one call site over, and it is out of scope here by instruction.

## 2. What the check actually measures

`verify_google.py:5727`:

    checks["13_text_colours"] = (len(s_col_set), kept_cols,
        (len(s_col_set) == 0 or kept_cols == len(s_col_set)) and not gained_cols and not moved_cols, ...)

Three clauses over **text runs only**, source PDF vs Google's exported PDF:

1. **loss** — every source colour present in the render (`kept_cols == len(s_col_set)`, equality, no
   percentage floor);
2. **gain** — no render colour the source does not have (`:5649`; `#000000` tolerated where the
   source drew a blackish colour, `:5635`);
3. **mass** — no colour whose *share of the document's own characters* moves by more than
   `COLOUR_MASS_TOL = 0.10` (`:5683`, `:5725`).

So the only things an engine change can move are: which colours the exported text carries, and how
many characters each carries.

## 3. The 34, and why each one fails

Store: `benchmarks/gverify/*.json`, `13_text_colours` in `failed` → 34 records, every one stamped on
`108b18688a15b3fc`.

`tools/engine-verify/--help/<name>.docx` is the **measured** build (`word/document.xml` sha256 equals
the record's `docxml`) for **14** of the 34 (all the stamps 01–15 except 05 and 14, plus 344, 43 and
text-held-twice-shadow-text). For the other 20 the committed `.docx` is a different engine, so the
last two columns below are indicative, not measured. The source-side columns are read from the PDFs.

**33 of the 34 carry `w:txbxContent`** (only `text-held-twice-shadow-text` has none). For the 14
measured builds, 13 lose from the exported flow text exactly the colour that occurs only inside
`w:txbxContent` — the stamp ink, `#40408C` (305/312/318/352/371), `#0D6626` (344), `#BF0D0D`
(01/06/09/15), `#0D6B2E` (02/07), `#0D268C` (03/08/11), `#73081A` (04), `#B91C1C` (13) — and
`43_red_stamp_over_black_text` additionally loses `#595959`, its 63-character footer, which is in
the `.docx` with no colour at all.

The 34th, `text-held-twice-shadow-text`, is the exception: **no colour lost, no colour gained**,
fails on **mass alone** — `#1C1C1C` −27.0 pt, `#FFFFFF` +24.5 pt. The check's own comment already
records this document and its number (`verify_google.py:5678-5682`: *"One document moves 24.5 % -
text-held-twice-shadow-text, where the render paints two body paragraphs white and doubles the
heading … That is a true fire"*). It fails `13_text_colours` in **LibreOffice too**
(`benchmarks/gverify-lo/text-held-twice-shadow-text.json`), so it is an engine defect and not a
renderer difference.

### The mechanism, from the source PDF and the measured `.docx`

`text-held-twice-shadow-text` draws every body line **twice**: once in `#FFFFFF` and once in
`#1C1C1C`, 2 pt apart. Read from the PDF (`get_text("dict")`, page height 841.89):

    #FFFFFF origin [47.35, 134.35] 9.0 pt   'The extraction of reading order from multi-column …'
    #1C1C1C origin [45.35, 132.35] 9.0 pt   'The extraction of reading order from multi-column …'

The measured `.docx` writes **both** copies of those lines white (paragraphs 3–10 all `FFFFFF`), and
writes **both** copies of the heading in `#111111` where the source has one white and one `#111111`:

    source  #1C1C1C 980   #FFFFFF 807   #111111 164   #5C5C5C 164   (2115 chars)
    docx    #1C1C1C 410   #FFFFFF 1328  #111111 216   #5C5C5C 164   (2120 chars, 2 uncoloured)

That is the 24.5 pt. And the arithmetic of `colourAt()` predicts exactly this:

* `tol = max(2.5, 9.0 × 0.45) = 4.05 pt` (`:3358`);
* the two marks are 2.0 pt apart across the baseline → `|perp| = 2.0 ≤ 4.05` (`:3378`), so the white
  mark is treated as sitting **on the dark line's own baseline**;
* for a dark glyph at x = 45.35 the white mark is 2 pt *behind* along the baseline
  (`along = −2.0 ≥ −tol`), and `if (along <= behindAlong)` (`:3415`) prefers the **most-behind**
  mark — so the white mark wins over the dark mark that is at `along = 0`. Both copies take
  `#FFFFFF`.
* On the heading pair, offset (0.35, 0.20), the same rule hands `#111111` to both copies — which is
  what the `.docx` shows. So one rule explains both observed facts.

The internal note of the same document (`#FFFFFF` at y = 707.29, `#1C1C1C` at y = 370.75, 336 pt
apart) comes out **correct** — one copy of each colour — because its two marks are outside the band.
That is the lever's own control.

**Direction of the fix:** rank by `|perp|` first (prefer the mark whose baseline the glyph is
actually on), and keep the existing size/along tie-break when `|perp|` ties. Then the dark glyphs
take the dark mark and the white glyphs the white one; the render's colour shares become the
source's (`#1C1C1C` 46.3 %, `#FFFFFF` 38.2 %) against today's 19.3 % / 62.6 %, all deviations fall
under the 10 % floor, and `13_text_colours` passes. `25_invisible_text` — which this document also
fails, in both renderers — should improve for the same reason (the render stops painting visible
body text white).

**Blast radius, measured on the 244 source PDFs** (span pairs, different colours, same size,
x-overlapping, `|Δy| ≤ max(2.5, 0.45×size)`): **5 documents** —
`text-held-twice-shadow-text` (12 pairs), `041122-Account_Opening_Form` (2),
`Account_Opening_Form_Fillable_filled` (2), `350_question_paper` (2),
`38_faux_bold_italic_synthesised` (2). The last four **pass** `13_text_colours` today in both
renderers, and their pairs are incidental (a signature line beside a date; a footer; two colours at
the identical origin, which the fix leaves alone because `|perp|` ties). So the change is narrow and
the risk is 4 documents that must be measured, per `OWNERSHIP.md` §4d.

**Not measured** — this is a read, not an arm: the engine was not built, the corpus not converted,
nothing went through Google. The predicted outcome is arithmetic on the measured `.docx` plus the
source PDF; it has to be built and measured before it can be kept.

---

## 4. Levers checked and refuted

| lever | where it would change | verdict | what refutes it |
|---|---|---|---|
| `anchorBox()` → `flowFromBox()` (route an anchored box to flow text) | `DocxWriter.java:5418` / `:7099` | **REFUTED** ×3 | row attempts 1, 2, 3 (`ATTEMPTS.json`): LO 12 docs worse; then Google 5 page-count refusals (322 2 pages vs 1, 330, 400, magazine-2col-pullquote-spanning, Prakashan 11 vs 10); and only 1 of the 34 goes through `anchorBox()` at all |
| stamp path (`anchorAt()`/`frameOf()` → flow text) — the 25 Dec audit's "weak untried arm" | `DocxWriter.java:8691`/`:8714`/`:7969` | **not tried, and a flowbox variant** — excluded by instruction; same geometry objection (`DocxWriter.java:5415`, `:6118-6126`) and the same page-count cost as attempt 3 | — |
| VML `v:shape` text box instead of DrawingML `wps:wsp` | `DocxWriter.java:8740`/`:8755` (`anchorShape`, no VML path exists) | **REFUTED** | `FINDINGS/21DEC-GOOGLE-DOES-NOT-EXPORT-TEXTBOX-TEXT-AT-ALL-21DEC-agent.md` attempts 3 and 4: rotated VML 34/42 (text lost, picture kept); upright VML 34/42 (text **and** 60 of 70 shapes dropped) |
| box angle forced upright | stamp `rot` | **REFUTED** | same finding, attempt 1: 36/42 → 35/42, `35_rotation` 57 → 0, text still absent |
| box width parameter (`ringW`) | stamp box width | **REFUTED** | same finding, attempt 2: 36/42, identical to the digit |
| `w:framePr` paragraph at the line's position | — | **REFUTED** | Google ignores `w:framePr` positioning outright: `DocxWriter.java:5871`, `:6118-6126`, `:8266-8268` ("the words came out black and upright at the LEFT MARGIN") |
| inline duplicate text layer (a searchable flow copy of the box text) | would be a new emitter | **never measured; excluded** — it is the flowbox trade by another name (adds visible characters, `04/05/18/26` exposure), and the closest measurement to it is a net loss: `verify_google.py:1792-1800` (note hoisted on `600_reviewed_invoice_with_annotations` 38/44 → 37/44, failing `05_chars_extra` and `45_char_accuracy`) | — |
| `mc:AlternateContent` (DrawingML choice + VML fallback) | no such path in the writer (0 occurrences in `DocxWriter.java`) | **UNTRIED, no measurement, not proposed** — VML is already refuted here (above), and it would be a new construct with nothing measured for it |
| tick tab-stop / run-colour levers | `DocxWriter.java:7649` (`tickRunXml`), `:7633` (`tickTabTw`), `:7653` (`w:color`) | **already in the tree / refuted** | `FINDINGS/TICK-TAB-STOP-IS-THE-COLOUR-FIX-07DEC-fixer.md` (landed, closes 391 only); `24DEC-TWO-AGENT-READS…` — FILL-BOUND refuted, FILL-RETIRED refused, the `&& !cellPlaced` fill edit refuted by the 21 Dec sweep |
| recolouring the box text itself | `DocxWriter.runXml` `:7820` | **not a lever** | the box's characters are not in Google's export at all (21 Dec finding), so no colour written inside the box can satisfy any clause of `13_text_colours` |

## 5. Why the 33 cannot be cleared by any of the above

`13_text_colours` reads the colours of the **text runs in Google's exported PDF**. Google rasterises
an anchored `wps:wsp` box: its text is not in the export (21 Dec finding; `DocxWriter.java:8266`
records the same for stamps). A source colour that exists only inside a box is therefore **absent**
from the render — the loss clause fires, no matter what the engine writes inside the box — and a
colour that mostly lives in boxes loses its share of the character mass — the mass clause fires.
Both clauses are read off the same missing text, so the only lever family that could move them is
"put the box text into the export", and every construct in that family has been measured and
refused.

## 6. What the arm should be, in one line

Take attempt 4 of 6 on `defect-group:colour` as: **rank colour marks by across-baseline distance in
`PdfToWord.ColourWalker.colourAt()` (`PdfToWord.java:3357-3430`, the `|perp|` band at `:3378` and
the `along <= behindAlong` rule at `:3415`) so a glyph takes the colour of the mark on its own
baseline; measure `text-held-twice-shadow-text` (expected: `#FFFFFF` 62.6 % → 38.2 %, `#1C1C1C`
19.3 % → 46.3 %, `13_text_colours` clears in Google and in LibreOffice, `25_invisible_text` likely
with it) and the 4 other documents in the blast radius, on both renderers, before anything is kept.**

---

## Appendix — the 34 documents

Produced in this sandbox: `13_text_colours` in `failed` from `benchmarks/gverify/*.json`; source
colours from the fetched PDFs; flow colours from `tools/engine-verify/--help/<name>.docx`.

| document | docx is the measured build | w:txbxContent | source colour missing from the flow text | colour share off by >10 pt |
|---|---|---:|---|---|
| `01_stamp_rotated_15deg_upright` | yes | 1 | #BF0D0D | - |
| `02_stamp_rotated_15deg_upleft` | yes | 1 | #0D6B2E | - |
| `03_stamp_vertical_90deg` | yes | 1 | #0D268C | - |
| `04_stamp_180deg_upside_down` | yes | 1 | #73081A | - |
| `05_round_company_seal_curved_text` | no | 63 | #0D268C | #000000 +13.0 |
| `06_rect_paid_stamp_red_transparent` | yes | 1 | #BF0D0D | - |
| `07_stamp_over_table` | yes | 1 | #0D6B2E | - |
| `08_two_overlapping_stamps` | yes | 3 | #BF0D0D,#0D268C | #000000 +10.6 |
| `09_stamp_font_not_embedded` | yes | 1 | #BF0D0D | - |
| `11_stamp_with_signature_image` | yes | 1 | #0D268C | - |
| `13_stamp_non_english` | yes | 1 | #B91C1C | #000000 +12.7 |
| `14_stamp_chars_positioned_td` | no | 2 | #0D268C | - |
| `15_stamp_on_scanned_page` | yes | 1 | #BF0D0D | #000000 +100.0,#BF0D0D -100.0 |
| `305_vaccination_certificate` | no | 48 | #40408C | #000000 +17.2 |
| `312_affidavit_stamp_paper` | no | 28 | #40408C | - |
| `318_court_summons_form` | no | 31 | #40408C | #000000 +10.7 |
| `322_mutual_fund_factsheet` | no | 8 | - | #000000 +28.2,#666666 -28.2 |
| `323_credit_card_statement` | no | 13 | - | #000000 +15.4,#666666 -15.3 |
| `331_pid_diagram` | no | 25 | #666666 | #000000 +45.2,#666666 -45.2 |
| `344_customs_declaration` | yes | 1 | #0D6626 | - |
| `352_certificate_ornate_border` | no | 28 | #40408C | - |
| `371_experience_certificate` | no | 28 | #40408C | - |
| `400_comic_page_speech_bubbles` | no | 25 | - | #000000 +21.8,#666666 -21.8 |
| `43_red_stamp_over_black_text` | yes | 1 | #595959,#D91414 | - |
| `65_two_col_full_width_figure_caption` | no | 25 | #26408C,#1A7340,#CC731A,#B31A1A | #000000 +15.1,#595959 -12.8 |
| `66_two_col_footnotes_bottom` | no | 8 | - | #000000 +23.3,#595959 -23.3 |
| `69_two_col_legal_numbered_clauses` | no | 36 | - | - |
| `admit-card` | no | 5 | #8A8A8A,#1F3B63 | - |
| `delivery-challan` | no | 3 | #7A1F2B | - |
| `gst-invoice-horizontal-rules-only` | no | 5 | - | #000000 +16.1,#5C5C5C -12.2 |
| `magazine-2col-pullquote-spanning` | no | 37 | #7A1F2B | #000000 +91.4,#1C1C1C -80.5 |
| `policy-2col-spanning-section-heading` | no | 62 | - | #000000 +91.5,#1C1C1C -84.9 |
| `property-tax-receipt` | no | 3 | #0F6B62 | - |
| `text-held-twice-shadow-text` | yes | 0 | - | #1C1C1C -27.0,#FFFFFF +24.5 |
