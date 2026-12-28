# Prior art: `w:line` ≠ 240 under `w:lineRule="auto"`, Google's treatment of `exact` and `auto`, and paragraph-mark / hidden-run line-height constructs

Read-only survey of `github.com/kavopdf/app` (shallow clone), all paths relative to the repo root.
Nothing was built, converted or rendered. Every quote below is verbatim from the tree.

**Headline answers**

| Question | Verdict |
|---|---|
| 1. Has anything in `tools/p2w-bench/` measured a document with `w:line` ≠ 240 under `lineRule="auto"`? | **FOUND — yes, many times, on both renderers.** The values measured are 180, 477, 191, 119, 17, 168, 13, 1. `248` and `480` never appear anywhere in the tree. |
| 2. What does the record say about Google and `exact` / `auto` ≠ 240? | **FOUND — and the record is explicit and quantitative**: `exact` is not implemented and is charged as an em multiple; `auto` is charged as `(w:line/240) × the face's own line height` with a floor at 0.069 em. |
| 3. Any paragraph-mark run property (`w:pPr/w:rPr`) or hidden/vanish/zero-width spacer run used to pin a line height? | **FOUND — the paragraph-mark `w:sz` arm was built and MEASURED AND REFUTED on Google** (74 paragraphs, 0.0 pt of movement). `w:vanish` exists in the engine but only to hide OCR transcripts, never for line height; the record states vanish removes the advance too. No zero-width-space spacer run for line height exists. |

---

## 1. `w:line` other than 240 with `w:lineRule="auto"` — measured

### 1.1 The controlled measurement: 240/auto vs 180/auto on the same document, both renderers

`tools/p2w-bench/FINDINGS/FINDING-GOOGLE-LINE-ADVANCE-MECHANISM-16DEC-agent.md:13-15` — three Google
renders of `041122-Account_Opening_Form` differing in one attribute:

```
| **HEAD** | `line=240 lineRule=auto` | **12** | **2.70 pt** (117 of 152 gaps = 77 %) | **1.20 ×** | ...
| **arm-auto** | `line=180 lineRule=auto` | **14** | **2.08 pt** (72) and **2.02 pt** (34) = 69 % | **0.92 / 0.90 ×** | ...
| **arm-exact** | `line=180 lineRule=exact` | **21** | **20.81 pt** (72) and **20.25 pt** (53) = 77 % | **9.25 / 9.00 ×** | ...
```

Same file, `:74`:

> Google did not advance the lines by 180 twips (9.0 pt) or by 240 twips (12.0 pt) in any of the three
> renders: the two `auto` builds advance by a fixed multiple of the 2.25 pt em — **1.20 em = 2.70 pt at
> 240 twips and 0.90 em = 2.02–2.08 pt at 180 twips, exactly 0.75 × (the 180/240 ratio), so the twips
> change was honoured proportionally** — while `lineRule="exact"` with the same 180 twips produced
> **9.00 em = 20.25 pt (and 9.25 em = 20.81 pt)** …

And `:82`: "**Shows:** … that the `auto` rule scaled linearly with the twips (0.75 ×), that `exact` did
not (it multiplied by ~9 em instead)".

The arm's bytes are proved in `tools/p2w-bench/FINDINGS/16DEC-PITCH-AS-THE-BOX-IS-REFUTED-ON-GOOGLE-IN-BOTH-WRITABLE-FORMS-relay.md:51-53`:

```
HEAD       word/document.xml:  306 x 'w:line="240" w:lineRule="auto"'
arm-exact  word/document.xml:    0 x 'w:line="240" w:lineRule="auto"',  55 x 'w:line="180" w:lineRule="exact"'
arm-auto   word/document.xml:   55 x 'w:line="180" w:lineRule="auto"'
```

Same file `:154-159` — the statement of the law, and the refusal of the other rule:

> * **`w:line` under `auto` is a proportional lever on Google** — the advance is
>   `(w:line / 240) × 1.2 × em`, so 180 correctly gave 0.92 em and 240 gives 1.20 em. It is neither
>   twips nor a bare multiple; it is a multiple scaled by `w:line / 240`.
> * **`w:line` under `exact` is not usable at any value.** Google takes the number as a font-size
>   multiple: 180 → 9.00 em → 20.25 pt a line. That alone is the 21 pages, and it means no arm may
>   write `lineRule="exact"` on a flow paragraph again.

Note the caveat the same finding records at `:84`: "**what a fourth value would do** — nothing here
was rebuilt or re-rendered." So the sweep is two points (240, 180), not a curve.

### 1.2 477/auto — a real engine document, measured in Google

`tools/p2w-bench/FINDINGS/16DEC-THE-AUTO-FLOOR-WRITES-A-LENGTH-INTO-A-MULTIPLE-16DEC-fixer.md:42`:

```xml
<w:spacing w:before="0" w:after="0" w:line="477" w:lineRule="auto"/>
```

`:54-58`:

> `w:line` under `lineRule="auto"` is **240ths of a line**, not twips. The floor is the one branch that
> writes the page's drawn *pitch* into it, so a paragraph the page drew at 23.85 pt was declared as
> **1.99 lines**.

`:105-116`, the Google measurement (same session, HEAD control beside the arm):

```
| | HEAD | arm | delta |
| pages | 2 | 2 | 0 |
| `Medicine` header y | 249.8 | **219.0** | **-30.8** |
| `Advice:` y | 343.8 | 313.0 | -30.8 |
| signature y | 778.9 | 748.1 | -30.8 |
```

> **-30.8 pt is real and it is exactly the declared difference** (477 -> 240 = 0.99 lines of a 31 pt
> line), which also settles a question the repository had been arguing both ways: Google **does**
> honour an `auto` multiple.

Related: `FINDINGS/16DEC-THE-LINE-RAISE-RULE-IS-REFUTED-BECAUSE-ONE-EM-CONSTANT-CANNOT-EXPRESS-A-FACE-16DEC-fixer.md:17`
records `300_prescription_rx` as "+45.11 pt, one 26 pt run declaring `w:line="477"` `lineRule="auto"`
(= 1.9875 lines)".

### 1.3 191/auto — the corrected value, measured

`tools/p2w-bench/FINDINGS/AUTO-SLACK-ARM-CLEARS-TWO-GOOGLE-REFUSALS-AND-COSTS-EIGHT-DOCUMENTS-16DEC-fixer.md:284-286`:

> * `300_prescription_rx` now emits `w:line="191" auto` instead of `477 auto` - **the bug is real**.
>   Google still renders 2 pages, but the last page's ink bottom falls 41.8 -> 32.3 pt, consistent
>   with this being ~31 of the 79 pt this page needs.

### 1.4 119/auto — measured, with the general scaling law stated

`tools/p2w-bench/FINDINGS/20DEC-FLOORSOLVE-THE-FLOORED-AUTO-LINE-SCALES-THE-PITCH-20DEC-fixer.md:68`:

```
<w:spacing … w:before="0" w:after="0" w:line="119" w:lineRule="auto"/>   Amount in words …
```

`:70-79`:

> **That is the defect, and it is general.** Under `lineRule="auto"` a reader advances by
> `line/240 × its own line height`, not by `line/20` pt. … For 7.5 pt type the reader's box is
> `1.15 × 7.5 = 8.6 pt = 172 tw`, and the advance is multiplied by **0.72**.

### 1.5 13/auto and 17, 168/auto — measured (LO for the first, Google for the second)

`tools/p2w-bench/FINDINGS/15DEC-LO-REFUSALS-AND-THE-NARROWED-FLOORED-LINE-Onyx-Node.md:81`:

> the floored line: 10 paragraphs written `w:line="13" w:lineRule="auto"`. LO clamps a proportional
> spacing to half a line — 7.50 pt where the pitch is 0.65 pt — +6.85 pt each, 68.5 pt in all

`tools/p2w-bench/FINDINGS/00_page_count-LO-FAITHFUL-PAGE-TEST-CLOSES-TWO-OF-THE-THREE-LO-ONLY-REFUSALS-15DEC-fixer.md:25`:

> written `w:line="13" w:lineRule="auto"` lays 8.557 pt where the model charges 0.650.

`tools/p2w-bench/FINDINGS/QUESTION-PAPER-AUTO-LINE-IS-LOAD-BEARING-19DEC-relay.md:10-12`:

> 35 of 70 paragraphs carry a pitch under one line box and are emitted as `w:line="17"` / `w:line="168"`
> with `w:lineRule="auto"` - 240ths of a line, which both renderers floor to their own minimum.

and `FINDINGS/QUESTION-PAPER-PAGE-PITCH-IS-A-FRACTIONAL-AUTO-LINE-19DEC-relay.md:25-27` (a live Google
render of the shipped bytes):

> `w:line="17"` is 7 percent of a line, `w:line="168"` is 70 percent. Google will not lay a line
> smaller than the glyph box, so every one of those gaps collapses to the natural box and the page
> compacts by ~5 pt per question block.

### 1.6 Other non-240 `auto` values in the record

- `w:line="440"`, `"441"`, `"521"` — the display headlines of `newspaper-2col-fullwidth-headline`
  (`FINDINGS/16DEC-THE-AUTO-FLOOR-WRITES-A-LENGTH-INTO-A-MULTIPLE-16DEC-fixer.md:95-96`).
- `w:line="288"` / `"2"` / `"1"` / `"3"` / `"10"` — appear in the corpus scans (e.g. the 1-twip
  empty-cell paragraph at `FINDINGS/16DEC-THE-EMPTY-CELL-PARAGRAPH-MARK-IS-INERT-IN-GOOGLE-AND-THE-FLOW-IS-1.75X-THE-SOURCE-16DEC-fixer.md:52`,
  though that one is `exact`).
- `tools/p2w-bench/ATTEMPTS.json:4720` (the 19 Dec page-fit attempt):
  > The WIP fit read w:line="240" w:lineRule="auto" as 240 twips; with lineRule=auto it is a multiplier
- `tools/p2w-bench/FINDINGS/22DEC-THE-FOOTERGAP-ARM-IS-RIGHT-AND-THE-PINNED-GROWTH-IS-THE-BROKEN-INSTRUMENT-22DEC-fixer.md:106`
  and `tools/p2w-bench/why-nothing-moved.md:7` carry the same reading ("Google lays its own 1.18 em box").

### 1.7 What is NOT in the record

- The strings `248` and `480` as a `w:line` value appear **nowhere** in the tree (grepped across
  `tools/p2w-bench/`, `app/`, `FINDINGS/`). There is no measured document with `w:line="248"` or
  `"480"`.
- There is **no dose-response sweep** of `w:line` under `auto` (three or more values on one document
  in one session). The record states this itself (`FINDING-GOOGLE-LINE-ADVANCE-MECHANISM-16DEC-agent.md:84`).
- `HYPOTHESES.md`, `HANDOFF.md` and `CLASS-HISTORY.jsonl` carry **no** `lineRule` text at all
  (0 matches in each). `HYPOTHESES.md:220` mentions `w:line="240"` once, as a cell-declaration
  arithmetic note, not as a lever. The evidence lives in `ATTEMPTS.json` (90 `lineRule` mentions) and
  in `FINDINGS/`.

---

## 2. What the record says about Google's treatment of `exact` and of `auto` with `w:line` ≠ 240

### 2.1 `exact` — Google does not implement it; it lays its own full line height and charges `w:before` on top

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:246-254` (the constant `GOOGLE_LINE_EM`):

```
 * THE LINE BOX GOOGLE ACTUALLY LAYS, as a multiple of the font size.
 *
 * <p>Not our declaration: Google Docs does not implement {@code lineRule="exact"}, so a flow
 * line written as {@code w:before=pitch + w:line=hairline} is laid by Google at
 * {@code pitch + its own line height} and the page runs long. Measured on
 * 41_coloured_headings_white_bg, one page: a 13 pt run's glyph box is 61.9..77.2, i.e.
 * 15.3 pt = 1.18 em. This constant is only ever used to PREDICT the overrun on a page that
 * would otherwise be refused for its page count - it is never written into the XML.
 */
private static final float GOOGLE_LINE_EM = 1.18f;
```

`DocxWriter.java:369-373` (the `spacing()` comment):

> // The engine writes the pitch as `before` plus a hairline `line`, and LibreOffice
> // honours lineRule="exact" so the pitch is before+line - correct. Google Docs does not
> // implement exact: it lays its own full line height and charges before on top, so the
> // pitch becomes before + r*size.

Measured confirmations in `FINDINGS/`:

- `FINDINGS/22DEC-GOOGLE-SUBSTITUTES-ITS-OWN-LINE-BOX-401-TRIFOLD-BOTH-CONSTRUCTS-BREAK-LO-22DEC-fixer.md:45`
  — "implement `exact`, lays its own box at the face's natural line height, and charges `w:before` on top."
- `FINDINGS/GOOGLE-EXACT-LINEBOX-IS-2.29X-ITS-ASK-22DEC-fixer.md` (title) and
  `FINDINGS/THE-LINE-BOX-IS-1-18EM-IN-GOOGLE-11DEC-relay.md:34` — "Google does not implement exact: it lays its own line box and charges …"
- `FINDINGS/18DEC-GOOGLES-LINE-FLOOR-IS-1.16x-THE-FONT-AND-TWO-ROW-ARMS-ARE-WORSE-18DEC-relay.md:38`
  — "implement exact: it lays its own full line height and charges before on top". It has never said …"
- `FINDINGS/20DEC-THE-PER-LINE-PITCH-ERROR-IS-THE-FACES-OWN-TYPO-BOX-20DEC-fixer.md:189-191` —
  "`w:line` with `lineRule="exact"` is also out - … measured **0 of 308** exact paragraphs surviving import as exact."

The one qualification the record also carries: `ATTEMPTS.json:3339`-area (tab-separator arm) says
"lineRule=exact not implemented (it is - laid = max(exact, 1.15 x size))" — i.e. the floor form of the
same statement, measured on 7–20 pt runs.

### 2.2 `auto` with `w:line` ≠ 240 — the model in the engine's own comment

`DocxWriter.java:258-266`:

> <p>Google Docs and Word read {@code w:line} differently, and only one value of it means
> the same thing to both. Word (and LibreOffice) advance by {@code w:before + w:line/20}.
> Google advances by {@code w:before + max((w:line/240) * lineHeight(face, size), 0.069 *
> size)} - a MULTIPLE OF THE SUBSTITUTE FACE'S LINE HEIGHT with a floor at 0.069 em
> (calibrate.py: 0.9583 at 10 pt Arial, 1.049 Courier New, 1.170 Times, 1.223 Helvetica,
> 1.277 Liberation Serif).

`DocxWriter.java:294-300` — the two constructs side by side:

>   <li>{@code w:line = 1.38*size} + {@code lineRule="exact"} - the hairline above. Word and
>       LibreOffice honour it exactly; Google Docs does not implement "exact" and reads
>       {@code w:line} as 240ths of the face's line height, so it charges
>       {@code (1.38*size/240) * r * size} - quadratic in the type size.</li>
>   <li>{@code w:line="240"} + {@code lineRule="auto"} - the reader's own single line
>       height, {@code r * size}, with the remainder of the pitch in {@code w:before}.

And the 16 Dec measurement of that same law (`FINDING-GOOGLE-LINE-ADVANCE-MECHANISM-16DEC-agent.md:74`,
quoted in §1.1): `auto` scales linearly with the declared twips, `exact` multiplies the em by ~9.

### 2.3 The measured Google line box, per face, and the LibreOffice box for the same face

`tools/p2w-bench/FINDINGS/29DEC-THE-AUTO-LINE-BOX-IS-1-20-EM-AND-THE-0-5-PT-PER-LINE-RAMP-IS-MEASURED-29DEC-fixer.md:27-33`
— the file you named, `313_power_of_attorney`:

```
source PDF, consecutive body baselines   15.00 pt apart (10 pt DejaVuSerif, every line)
docx paragraph                            <w:spacing w:before="70" w:line="240" w:lineRule="auto"/>
                                          rFonts DejaVuSerif, w:sz 20 (10 pt)
engine's model (AUTO_LINE_EM 1.15)        before 3.50 pt + 1.15 × 10 pt = 15.00 pt  = the source pitch
Google (benchmarks/gverify/313_power_of_attorney.json, out_runs)
                                          dy 3.82, 4.32, 4.82 … 12.82 — exactly +0.50 pt per line
⇒ Google's own line box                    3.50 + L = 15.50  ⇒  L = 12.00 pt = **1.20 em**
```

`:35-37`: "the advance is right for LibreOffice (which honours the exact pitch the engine solved) and
**0.5 pt a line loose in Google**". `:46-48`: "the engine's auto line box is a constant 1.15 em while
Google lays the face's own box — 1.20 em on DejaVuSerif at 10 pt. That is a per-face quantity".

`tools/p2w-bench/FINDINGS/20DEC-THE-PER-LINE-PITCH-ERROR-IS-THE-FACES-OWN-TYPO-BOX-20DEC-fixer.md:174-182`
— the two-renderer table, which is the direct answer to "is `w:line` a per-renderer knob":

```
| renderer | box it lays for DejaVu Serif | evidence |
|:--|--:|:--|
| Google | **1.2002** (typo + lineGap) | the measured 0.50 pt/line step on `310` and `313`, matched exactly in §2 |
| LibreOffice | **1.1641** (win / hhea) | `DejaVuSerif.ttf` read with fontTools on this pod: win 1901/483 = 1.1641, typo 1.1556+0.492+0.410 = 1.2002 |

So the tree's flat 1.15 is wrong for Google on this face by +0.0502 em and wrong for LibreOffice by
-0.0141 em **in the opposite direction**. One `w:before` value cannot be right for both
```

`:189-195` — what is left after the carrier is refused:

> * The **carrier** is the problem, not the box. `w:before` is out. `w:line` with `lineRule="exact"` is
>   also out …
> * So the next attempt on class (iii) must first find an attribute **Google honours and LibreOffice
>   does not**, or one whose value differs per renderer. That is the opposite of the usual rule in this
>   repo ("no construct Google ignores"), and it is worth saying plainly: for this class the pipeline
>   needs the mirror image, and **no such attribute has been measured yet.**

`FINDINGS/23DEC-18-DISPLACEMENT-MECHANISM-CENSUS-THE-FACE-BOX-LEVER-CLOSES-4-NOT-44-23DEC-subagent.md:392-400`
— the per-face table read from the clones with fontTools:

```
| face (clone) | typo box | win box | hhea box | delta vs 1.15 (em) | pt/line @10 pt |
| DejaVuSerif | **1.2002** | 1.1641 | 1.1641 | **+0.0502** | **+0.502** |
| DejaVuSans / DejaVuSansMono | 1.2002 | 1.1641 | 1.1641 | +0.0502 | +0.502 |
| LiberationMono (Courier New) | 1.0698 | **1.1328** | **1.1328** | **−0.0172** | **−0.172** |
| LiberationSans (Arial) | 1.0884 | 1.1172 | 1.1499 | −0.0001 | −0.001 |
| LiberationSerif (Times New Roman) | 1.0591 | 1.1074 | 1.1499 | −0.0001 | −0.001 |
```

`:409`: "`AUTO_LINE_EM = 1.15` is almost exactly **LiberationSans's hhea box, 1.1499**". Its ceiling
verdict: the face-box lever reaches **4 documents** of 44.

### 2.4 `probe-face-em.py` — what it is and what it does NOT do

`tools/p2w-bench/probe-face-em.py:1-27`:

> `probe-face-em.py` - measure a face's single line height as a multiple of its font size, on this pod.
> … METHOD, the same one the table's comment describes: two adjacent paragraphs per face, each
> `w:line="240" w:lineRule="auto"` with `w:before="0" w:after="0"`, both at `w:sz` 40 (20 pt).
> The renderer lays one line of the face; the distance between the two paragraphs' first text
> baselines IS that line height.

It renders with **`soffice`** only (`:91`: `subprocess.run(["soffice", "--headless", "--convert-to", "pdf", …]`)
— so it measures the **LibreOffice** box, not Google's. Its paragraph builder (`:66-70`) hardcodes
`w:line="240" w:lineRule="auto"`; it never varies the value. No Google-side equivalent of this probe
exists in the tree.

### 2.5 The 29 Dec state of the knob

`tools/p2w-bench/LAST-MESSAGE.md:24-25`:

> `AUTO_LINE_EM` (1.15 em) became `autoLineEm(face, size)`: **1.2002 for DejaVuSerif at size >= 9.5 pt**,
> 1.15 elsewhere.

`:44-46`:

> the three Google gains lose 18_displacement in LibreOffice (the face box is 1.2002 in Google and
> 1.1641 in LO, and `w:before` is one number both honour 1:1). That is the same wall the 20 Dec finding
> measured, not a dose error, so no further dose of this arm should be built.

`:62-64`: "The auto-box family is refused on the shared `w:before` carrier — the next attempt needs a
different construct, not a new dose."

---

## 3. Paragraph-mark run properties and hidden spacer runs

### 3.1 The paragraph-mark `w:pPr/w:rPr` with `w:sz` — built, measured, REFUTED on Google

`tools/p2w-bench/FINDINGS/16DEC-THE-EMPTY-CELL-PARAGRAPH-MARK-IS-INERT-IN-GOOGLE-AND-THE-FLOW-IS-1.75X-THE-SOURCE-16DEC-fixer.md:61-65`:

> The engine already knows a paragraph's natural line height follows the paragraph mark
> (`DocxWriter.java` writes `<w:pPr><w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr>` on the anchor
> carrier paragraph — `eq-matrix-05` body paragraph 20 carries exactly that). So the arm was: give every
> empty-cell paragraph the same 1 pt paragraph mark, which would make Google lay 1.18 × 1 pt ≈ 1.2 pt
> instead of 1.18 × 10 pt ≈ 11.8 pt. **74 paragraphs across the four documents** got it.

`:89-91`:

> A 74-paragraph change that moves Google's own export by 0.0 pt is not a small effect. **Google does not
> read the paragraph mark's `w:sz` when it lays an empty paragraph.** The arm is refuted, and it is
> refuted on the renderer that decides the class.

`:93-104` — the second form (an empty 1 pt **run** instead of the mark) was also built and measured:

> If Google reads the tallest *run* rather than the paragraph mark, an empty `<w:r>` carrying
> `<w:rPr><w:sz w:val="2"/></w:rPr>` would do what the paragraph mark did not. …
> Identical again. **So Google charges an empty paragraph nothing at all, in either construct**

Recorded in `tools/p2w-bench/ATTEMPTS.json:557` (`paraMarkOnePt`):

> paraMarkOnePt: every w:pPr carrying w:line="1" w:lineRule="exact" with no pPr/rPr gets
> `<w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr>`, so a collapsed paragraph declares a 1pt
> paragraph mark instead of inheriting the document default. Built (engine 921a8c9819f06ce9), 53 of 244
> word/document.xml changed, corpus reconverted. Measured through Google Docs via gpage.py on all nine
> refusals … identical to HEAD on all nine, 0 of 9 cleared. Google already collapses an empty paragraph
> and does not charge it the paragraph mark size … Closes the collapsed-paragraph-mark-size family.

Also `ATTEMPTS.json:585`: "carrier-line hypothesis built and REFUTED: w:sz=2 on the paragraph mark of
every degenerate exact-line paragraph … gives 2 pages -> 2 pages both variants; the line box comes from
the run's size, not the paragraph mark".

The only place the paragraph-mark rPr is written by the engine is the **anchor carrier paragraph**
(`w:sz=2` / `w:szCs=2`), i.e. a drawing anchor, not a line-height device. Two findings cite it:
`FINDINGS/16DEC-THE-EMPTY-CELL-PARAGRAPH-MARK-IS-INERT-…-16DEC-fixer.md:62` and
`FINDINGS/04_chars_missing-25_invisible_text-TXBX-IS-RASTERISED-1750-agent.md:249`.

### 3.2 `w:vanish` — present in the engine, but only for OCR transcripts

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:8059-8074`:

> The same, with the run marked {@code w:vanish} when it is a scanned page's OCR text.
> … {@code w:vanish} keeps every character in the file and draws none of them, which is
> what the page did.

Written at `DocxWriter.java:8092` (`if (hidden) sb.append("<w:vanish/>");`). It is the OCR-transcript
switch only; no finding, attempt or probe uses vanish to size a line box. `ATTEMPTS.json:3339` (the
tab-separator arm) states the relevant fact:

> Google honours no control that separates them (w:spacing and w:w both measured ignored; w:position
> ignored; **w:vanish removes the advance too**).

### 3.3 Zero-width space — used as a tab/anchor artefact, and it is NOT zero-advance

- `FINDINGS/05_chars_extra-TABS-ARE-ZERO-WIDTH-SPACES-2350-relay.md:8`: Google's PDF export writes
  "`U+200B` ZERO WIDTH SPACE for every `<w:tab/>` in the .docx" — an export artefact, not an engine
  construct.
- `FINDINGS/RIGHT-TAB-STOP-INERT-04DEC-agentA.md:11-16` — the crucial caution for a zero-width spacer
  run:
  > The tab character is converted to a **zero-width space (U+200B) that still advances like a space** —
  > 3.06 pt at 11 pt, 2.78 pt at 10 pt Arial … The cost is one check: `18_displacement` regresses on 313
  > and 321 because the appended run is set at the document default 11 pt and raises line height.
- The nearest thing to a zero-width *height* spacer in the record is not a run but an empty paragraph:
  `FINDINGS/08DEC-FILL-CAUSES-ROWS-1-2-7-8-AND-THE-SPACER-PAYS-GOOGLE-WITHOUT-MOVING-TEXT-fixer.md:71`:
  > The same content height can be bought with a **zero-width trailing paragraph** of the deficit's
  > height instead

### 3.4 "spacer run"

The phrase occurs twice in the tree (`FINDINGS/22DEC-THE-PAGE-TOP-GAP-IN-THE-MARGIN-CHARGES-A-GAP-GOOGLE-GAVE-FREE-fixer.md:124`,
`FINDINGS/18_displacement-ELEVEN-NON-RULED-IS-THREE-FAULTS-CENSUS-2354-fixer.md:128`) and in both it
means a **run of the experiment** ("the 07 Dec spacer run"), not a run of text. The engine's spacer is
an empty **paragraph** (`w:sz=2` mark, `w:line` carrying 30 % of the gap via `SPACER_SPEND_FRAC = 0.70`,
`DocxWriter.java:58`). There is no hidden-run line-height spacer in the record.

---

## 4. Bottom line for the question you are actually asking

The record already answers "is `w:line` a per-renderer knob?" — and the answer it gives is **yes for
Google and no for the pair**: under `lineRule="auto"`, Google's advance is
`w:before + (w:line/240) × faceLineHeight(face, size)` with a 0.069 em floor
(`DocxWriter.java:258-262`; measured 240 → 1.20 em and 180 → 0.90 em on the same document, 16 Dec;
measured 477 → 240 giving exactly −30.8 pt, 16 Dec). That is a genuine linear lever on Google. But
the same `w:line` and the same `w:before` are read by LibreOffice against a *different* face box
(1.1641 vs 1.2002 em on DejaVuSerif), which is why every dose of this family has been refused
(`20DEC-…-TYPO-BOX`, `LAST-MESSAGE.md:44-46`). The paragraph-mark and hidden-run routes have both
been measured and are closed: Google does not read the paragraph mark's `w:sz` for an empty
paragraph, an empty 1 pt run changes nothing, and `w:vanish` removes the advance too.

Nothing in the tree has ever measured `w:line="248"` or `"480"`, and no dose-response sweep of the
`auto` value exists — the two points measured in one session are 240 and 180.
