# `defect-group-big:field` (3/10) — the three documents, the remaining answers, and whether a narrow arm is left

Read-only audit, 27 Dec 2026. Nothing edited, nothing built, nothing uploaded.
Sources: `kavopdf/app` HEAD cloned 27 Dec (`git clone --depth 1`); corpus fetched with
`tools/p2w-bench/corpus-fetch.sh` into `/scratch/work/p2w/corpus` (**244 PDFs, 244 scored in
`benchmarks/RANKING.csv`, 0 missing**); the engine's measured `.docx` for the three documents are the
ones in `tools/engine-verify/--help/`; store numbers from `benchmarks/gverify/*.json` (Google leg)
and `benchmarks/gverify-lo/*.json` (LibreOffice leg), both stamped 27 Dec on engine
**`dc5072e4a11656a6`**; row state from `tools/p2w-bench/ATTEMPTS.json`; readings from
`tools/p2w-bench/FINDINGS/27DEC-FIELD-NO-UNTRIED-LEVER-…-27DEC-agent.md` and
`…/27DEC-fielB-01-DEFECT-GROUP-BIG-FIELD-HAS-NO-LEVER-ATTEMPT-LIMIT-WORK-27DEC-agent.md`.

**Row state.** `ATTEMPTS.json` → `defect-group-big:field`: `attempts: 3`, `state: open`,
`last_attempt: 2026-12-25T20:16Z`. The single recorded attempt is 3/10 (26 Dec,
`TXT-P3-JUSTIFIED`, the justified word-gap split) — **reverted**: 26 of 244 docx moved, Google
6 checks gained and 20 lost, one Google-clean document lost (`checkbox-mixed-07` 42/42 → 40/42).
So this row has spent 3 of 10 and has never had a *kept* attempt.

---

## 1. The three documents and their remaining failing answers

### 1.1 The store, as it stands (Google leg, 27 Dec)

| document | Google | failed | med_dy | docxml sha256 (short) | LibreOffice leg |
|---|---:|---|---:|---|---|
| `601_fillable_admission_form` | 38/42 | 17_matched_runs, 18_displacement, 23_line_pitch, **51_field_values** | 105.3 | `3d345e0f6096…` | 42/42 |
| `checkbox-acroform-08` | 39/42 | 17_matched_runs, 18_displacement, **51_field_values** | 98.7 | `b73ace932288…` | 41/42 (14_filled_shapes) |
| `Account_Opening_Form_Fillable_filled` | 24/47 | 23 checks incl. **51_field_values** | −38.7 | `53ce828842e9…` | 28/47 (51_field_values among them) |

`51_field_values` in the LibreOffice store (which keeps the per-check numbers, the Google store does
not): 601 **source 3 / render 3, ok**; checkbox **6 / 6, ok**; Account **142 / 112, FAIL** — with
`widgets` 11 / 13 / 352 and `empty` 8 / 7 / 210, i.e. **asked = 3 / 6 / 142**. Those are exactly the
denominators the 26 Dec Google detail reports, so the two legs are asking the same 3 + 6 + 142
questions.

I reproduced the asked set from the corpus with PyMuPDF (`page.widgets()`, `/V` walked up the
`/Parent` chain, ink = ≥3 dark px at the check's own 2 pt inset / 160 px target): **asked 3 / 6 / 142,
valued 3 / 6 / 14** — the record's numbers exactly. Valued widgets: 601 `category` (General),
`enclosed_1`, `enclosed_2` (both `/AS /Yes`); checkbox `member_name`, `membership_no` and four
`cb_*` boxes; Account 14 fields (9 text, 5 `chk_p1_*`), **all on page 1**.

### 1.2 What the check actually grades (so the cause can be attributed)

`tools/p2w-bench/verify_google.py` **:1879-2123**. Per source widget: `declared = field_value(...)`
:2065, `s_dark, s_box = field_ink(...)` :2066 (the **source's** ink bbox), `drawn = s_dark >=
FIELD_MIN_DARK` :2068, and then

* `if drawn:` :2076-2081 — `r_dark = field_dark(rp, s_box)` :2077 → **ink** = the render has
  ≥ `max(3, 0.30·s_dark)` dark px **inside the source's own ink bbox**; **text** = every source word
  *that contains a letter* is a substring of some render word inside the rect. A tick contributes the
  source word `3`, which has no letter, so **the text gate is vacuous for every tick**.
* `else:` :2082-2096 — only here, and only here, is the `.docx` fallback `want in f_docx` asked
  (:2091-2092). **A drawn field is never compared against the `.docx`.**

That is why `ink=False text=False` on a drawn field means "the render has neither the ink nor the
words inside the source rectangle", and never "the value is not in the `.docx`".

### 1.3 601_fillable_admission_form — 2 of 3 asked answers fail

| answer | check detail (26 Dec Google run) | source rect | source ink bbox | s_dark | cause |
|---|---|---|---:|---:|---|
| `category` | `ink=False text=False` | (258.0, 249.0)–(539.0, 264.0) | (260.0, 251.0)–(311.0, 262.0) | 244 | **(a) y position** |
| `enclosed_1` | `ink=False text=True` | (48.0, 327.0)–(57.0, 336.0) | (50.0, 329.0)–(54.5, 334.0) | 523 | **(a) y position — not (b)** |

**`category` — cause (a).** The value is emitted and its y is decided by flow. Paragraph 9 of 19 in
the measured `.docx` is `<w:spacing w:before="507" w:line="13" w:lineRule="exact"/>` carrying
`Category`, a tab, and `General` in `w:sz w:val="30"` (15 pt) — one paragraph, not a positioned
object. The 27 Dec record's arithmetic (pgMar top 1230 tw = 61.5 pt, the engine's own
`GOOGLE_LINE_EM = 1.18`, `DocxWriter.java:251-254`) puts that paragraph's top at **341.0 pt**; the
source span is **244.9–265.5** (rect top 249.0) and the measured Google render puts `General` at
**341.6–358.4** — **96.7 pt low**, of which ~81.5 pt is the accumulated line-box overrun of the eight
paragraphs above (each declared as an 11–13 tw "exact" hairline that Google does not implement and
charges a full line box) and ~15 pt is the 15 pt glyph's own ascent. I re-derived the same model
independently: **p9 top = 341.04 pt**, and it reproduces the five Google render lines the 26 Dec run
measured (168.2 / 202.9 / 237.5 / 272.2 / 306.8 pt) to **≤1.5 pt** (my 166.69 / 201.58 / 236.47 /
271.36 / 306.25). `text=False` follows the same way: the model leaves **no paragraph band at
251–262 pt**, so no render word falls inside the rect.

**`enclosed_1` — also cause (a); the ZapfDingbats face is a second, separate defect that this check
does not see.** The 27 Dec record calls this "not a position defect … Google substitutes the face, so
the digit `3` draws where a tick was". Three numbers say otherwise:

* the run is identical to the one that **passes**. Paragraph 12 and paragraph 13 are the same
  construct: `w:rFonts w:ascii="ZapfDingbats"`, `w:sz w:val="18"` (9 pt), `w:t` = `3`, then
  `Class X marksheet` / `Class XII marksheet` (Arial 8 pt). `enclosed_1` is p12, `enclosed_2` is p13.
  `enclosed_2` **passes** `51_field_values` with the same substituted face, the same code, the same
  size and s_dark 513 against 523. A face substitution cannot discriminate between two identical
  runs.
* the ink gate is a **dark-pixel count inside the source ink bbox**, not a shape match
  (`field_dark`, :2033-2043, clips the *render* to `s_box`). For `enclosed_1` it needs
  `max(3, int(0.30 × 523)) = 156` dark px inside the 4.5 × 5 pt box (50.0, 329.0)–(54.5, 334.0).
* the tick paragraph is **~123 pt below that box**: the validated model puts p12 at top **451.92**
  (bottom 462.54) and p13 at **481.94**. At 329–334 pt the render has **no paragraph band at all**
  (p8 ends 315.69, p9 starts 341.04 — an empty 25 pt gap). At 349–354 pt — `enclosed_2`'s box — p9's
  band (341.04–358.74) sits over it, and p9's text starts at `w:ind w:left="960"` = 48 pt, so the
  word `Category` at 8 pt covers x 50–54.5. **`enclosed_2` passes on `Category`'s ink, and
  `enclosed_1` fails because nothing is in its box.**

So the tick's *character* is irrelevant to `51_field_values`: the text gate is vacuous (`3` has no
letter), and the ink gate reads a box the tick never reaches. The face substitution is real — it is
what makes the `.docx` carry a `3` where the page draws a tick, and it is why `t12_word_invention`
charged 2 invented characters on 601 — but it is not what fails `51_field_values` here.
`enclosed_2`'s pass is an accident of `Category`'s displaced band, which means this check has one
"answer" on 601 that passes for a reason unrelated to the tick.

### 1.4 checkbox-acroform-08 — 2 of 6 asked answers fail

| answer | check detail | source rect | source ink bbox | s_dark | cause |
|---|---|---|---:|---:|---|
| `member_name` | `ink=False text=False` | (185.0, 112.9)–(465.0, 130.9) | (188.0, 116.8)–(280.0, 126.1) | 319 | **(a) y position** |
| `membership_no` | `ink=False text=False` | (200.0, 142.9)–(380.0, 160.9) | (203.0, 146.8)–(273.0, 154.2) | 235 | **(a) y position** |

**Neither value is lost.** `docx_flat()` over the measured `word/document.xml` returns
`Sundar V. Raghavan` and `LM-2017-33842` verbatim as `<w:t>` in paragraphs 4 and 5, each a single
paragraph `Full name:<tab>Sundar V. Raghavan` / `Membership number:<tab>LM-2017-33842`, both
`w:before="587" w:line="13" w:lineRule="exact"`, `w:ind w:left="1400"`, pgMar top 827 tw = 41.35 pt.
The two source rows are 30 pt apart (rect tops 112.9 and 142.9). The model puts p4 at top **166.3 pt**
and p5 at **207.4 pt** — 39–50 pt low, i.e. one to two field rows below their rectangles; the 27 Dec
record's own model quotes **178.1 pt against 127.0 declared (+51 pt)** (my figure is exactly one
10-pt line box lower, so the two models differ by one box — the direction and the magnitude agree).
`med_dy 98.7` over the whole page is in the store. `text=False` therefore means "no render word
inside the source rectangle", not "absent from the docx": the `.docx` fallback at :2091-2092 is inside
the `else` and is never asked for a drawn field. The LibreOffice leg keeps both (6/6, ok) because it
honours `lineRule="exact"`.

### 1.5 Account_Opening_Form_Fillable_filled — 28 of 142 asked answers fail

| what the repo records | value |
|---|---|
| Google detail (26 Dec re-measure) | `51_field_values: 28 of 142 answers are not inside their field's rectangle (state=asked)` |
| answers named in the record | **`txt_p1_Date` (ink=True text=False); `txt_p1_Branch_Name` (ink=True text=False)** |
| the other 26 | **not stated anywhere in the repo** |
| cause | **(c) the 1-pt `w:sz w:val="2"` split — not (a) and not (b)** |

The full 28 are **not recoverable read-only**: the check prints `f_bad[:8]` only
(`verify_google.py:2119-2122`) and the 26 Dec record kept two names plus an ellipsis; the Google
export PDF for this document is not in the repo, and `field_ink` / `field_words` need that render.
That is the one number this audit cannot supply.

The cause is recorded and I confirmed it in the bytes. The measured `.docx` carries
`<w:sz w:val="2"/>` **1,766 times** (the 26 Dec record counted 1,585 on the older engine) and the
values are **fragmented into separate paragraphs**, not merely moved:

| valued widget | `/V` | what the `.docx` holds |
|---|---|---|
| `txt_p1_Date` | `12/01/2000` | paragraphs 5–12: `12/D`, `01/2D`, `000M`, `M`, `Y`, `Y`, `Y`, `Y` |
| `txt_p1_Branch_Name` | `jalapur` | paragraph 18: `jalapur` (intact) |
| `txt_p1_Branch_Code` | `89` | paragraph 20: `89` (intact) |
| `txt_p1_Customer_ID` | `hsjw862` | paragraphs 36–37: `hsjw` + `862` |
| `txt_p1_1_Name` | `Gautam` | `Gautam` absent from the flattened text; `autam` present once (split across runs) |
| `txt_p1_Account_No`, `txt_p1_CKYC_No`, `txt_p1_PF_NO` | `8469164578494949`, `jsw246444946`, `726bwksii` | present |

`ink=True text=False` on the two named answers is exactly this signature: the render still puts ink
inside the source ink bbox (330 and 226 dark px → thresholds 99 and 67), but the words inside the
rectangle are the fragments, so the alpha-token test fails. The document is 9 pages, fails 23 of 47
checks, and `med_dy −38.7`; the two font arms that would address the `w:sz=2` split were built and
refused on the `defect-group-big:font` row (attempt 2, 25 Dec: emission half alone, LO refusals
0 → 2; attempt 3, 26 Dec: hunk 1 alone, Google refusals 0 → 2, 12 pages against 9).

---

## 2. Is there an UNTRIED narrow engine arm left after attempts 1–3?

### (i) Emitting U+2713 instead of the ZapfDingbats code for widget-appearance glyphs

**What the repo already does with the face (grep, this tree).**

| place | what it does | mapping 0x33 → U+2713? |
|---|---|---|
| `PdfToWord.java:3039-3046` `isDingbatFace()` | normalises the `/BaseFont` name (subset prefix and punctuation stripped) and returns `n.contains("dingbat")`; **Symbol is deliberately excluded** (Annex D names its codes) | no |
| `PdfToWord.java:2970-3030` `txtTextOf()` | a line with a dingbat-face glyph **contributes nothing to the `.txt`**; the `.docx` is built from `runs`/`boxes`, which this never touches | no |
| `PdfToWord.java:2985-2996` (comment) | states 0x33 → U+2713 *is* the correct character and gives both measured reasons it was not taken | — |
| `PdfToWord.java:2483, 2588, 3281` | comments only (the tick is read from the `/AP /N`, `readAnnotationAppearances()`, and snapped to the label's baseline) | no |
| `verify_txt.py:1715-1740` | the **face** rule: `table is None` and the name matches `dingbat` → the span contributes no character | no |
| `verify_txt.py:1002, 1723, 1571` | comments/notes on the same rule; `verify_txt.py:3383` forgives surplus `X`, `\u2713`, `\u2714` up to `_drawn_mark_budget` | no |
| `verify_google.py:5470` | the same forgiveness list for `05_chars_extra` (`x`, `\u2713`, `\u2714`) | no |

`grep -rn "ZapfDingbats\|2713"` over `app/src/main/java/com/kavopdf/app/engine/*.java` returns only
the name test and comments; **there is no code→Unicode table in the tree today.** A 193-entry
`ZAPF_DINGBATS` table plus a `SYMBOL` table was built on 5 Dec as "variant B" and **refuted and
reverted**: on the `.txt` leg it left `601` `t12_word_invention` at 2 invented (still FAIL), created
`t07_symbol_counts` 0/0 → **0/2** on 601 and 723/723 → **723/728** on Account, and it re-opens a
content loss because Word renders a symbol-font run **by code** (`PdfToWord.java:2995-2996`;
`FINDINGS/T12-ZAPFDINGBATS-TICK-05DEC-agent.md` §2).

**Population.** Measured by me over the 244 PDFs (every xref scanned for `/BaseFont`):

| face named anywhere in the file | documents | which |
|---|---:|---|
| ZapfDingbats | **3** | `041122-Account_Opening_Form`, `601_fillable_admission_form`, `Account_Opening_Form_Fillable_filled` |
| Symbol | **1** | `Prakashan_Print_Fidelity_Handbook` (page text, not appearance ink) |
| Wingdings | **0** | — |
| **any of the three** | **4 of 244 (1.6 %)** | — |
| drawing one in page text | **3** | 601, Account (ZapfDingbats), Prakashan (Symbol) |
| carrying a **ZapfDingbats run in the emitted `.docx`** | **2** | 601: 2 runs `3` + 2 runs `" "`; Account: **5** runs `3` → **7 tick runs** |

`041122-Account_Opening_Form` names the face but has **0 valued widgets** and 0 ZapfDingbats runs in
its docx; `Prakashan`'s Symbol is page text. So the arm's whole reach is **2 documents and 7 runs**.

**Which checks it could move.**

| check | could a U+2713 emission move it? | why |
|---|---|---|
| **51_field_values** | **No** | ink is a dark-pixel count inside the **source's** ink bbox (:2077 → `field_dark`, :2033-2043). A different glyph changes ink at the *render's* position, and 601's tick paragraph is modelled 123 pt below its box. The text gate is vacuous for a tick (`3` has no letter). The symmetry proof: `enclosed_2` is the identical run and passes. Account's five `chk_p1_*` ticks are the same case (`words=['3']`). |
| `t07_symbol_counts`, `t12_word_invention` (`.txt`) | **No — measured 5 Dec** | the `.txt` leg of the same idea: 601 t12 2 → 2 (FAIL), t07 0/0 → 0/2 (new FAIL); Account t07 723/723 → 723/728. If the face stays ZapfDingbats, `txtTextOf()` still drops the glyph and the `.txt` is byte-identical; if the face changes to a text face, those failures come back. |
| `05_chars_extra` | **No** | a `✓` is already forgiven by the drawn-mark budget (:5460-5478). |
| `17_matched_runs`, `18_displacement` | **No** | the source's own word inside the tick rect is `3` (the appearance ink is in `get_text`), so a render carrying `✓` matches no better than one carrying `3`. |
| `53_embedded_faces` | unchanged | the face list is the same. |

**Verdict on (i): untried as a `.docx` arm, and it cannot move the check.** It also costs something:
in a ZapfDingbats run a U+2713 is a missing glyph in Word and LibreOffice (5 Dec finding), and in a
text-face run the `.txt` gate re-charges it.

### (ii) The floating-table (`w:tblpPr`) route

The construct is measured, not assumed: `FINDINGS/21DEC-THE-FLOATING-TABLE-KEEPS-THE-TEXT-AND-MOVES-SEVEN-DOCUMENTS-21DEC-fixer.md`
— five Google probes, text kept, Δy **+0.3 pt** at `tblpY=150 pt`, Δx −0.2 pt, and three measured
limits: **upright only**, **one floating table per page** (V5: the second stacks at x=99.8, Δx
−350.2), never the last block in the body. It was built as `DocxWriter.anchorTable()` and **reverted
21 Dec** (26 docx moved, 7 worse / 1 better of 26 moved); **no `w:tblpPr` is written anywhere in the
tree today** — `DocxWriter.java:9569` only records the refusal in a comment. `18-displacement-RELAY-CENSUS-27NOV-relay.md` R16: a floating table re-wraps the page's text around it (file 01's
BILL TO shoved x 64 → 528).

Per-page widget counts, measured (PyMuPDF `page.widgets()`, all 244 PDFs; the only three documents
with any widget):

| document | widgets | per page | valued widgets | **placements needed** | per-page limit |
|---|---:|---|---:|---:|---|
| `601_fillable_admission_form` | 11 | p1: 11 | 3 | **3** (all p1) | 1 |
| `checkbox-acroform-08` | 13 | p1: 13 | 6 | **6** (all p1) | 1 |
| `Account_Opening_Form_Fillable_filled` | 352 | p1: 111, p2: 75, p3: 87, p4: 30, p5: 2, p9: 47 | 14 | **14** (all p1) | 1 |

Every valued widget in the corpus is on **page 1** of its document (confirmed independently here:
all 3 / 6 / 14 are `p1`). So the float route needs 3, 6 and 14 placements on a single page against a
measured limit of one, and it would re-wrap the form's own answer rows around the float.

**Verdict on (ii): not an arm. The population closes it.**

### Nothing else in the schema

`w:before`/`w:after`, `w:line`, `w:ind`, `w:tab`, `w:sz`, `w:snapToGrid`, `w:docGrid` are all
flow-relative; the four absolute constructs are `w:framePr` (Google ignores it — `google_safe.py`
`IGNORED[0]`, and R16 counts 0 in 213 emitted files), `w:tblpPr` (above), `wp:anchor`/`wps:txbx`
(45 of 45 box-carrying documents fail `04_chars_missing` — Google returns pixels with no text layer,
and it is already the engine's own escape hatch, `DocxWriter.anchorBox` :5433-5470) and `w:position`
(`google_safe.py:81-83`, "Google ignores w:position"). And `w:before` is charged 1:1 by *both*
renderers (`google_safe.py` "w:before-any"), so a rect-pin computed from the source rect would need
two different numbers for the two legs: it would trade one Google answer for two LibreOffice ones
(601 and checkbox both pass `51_field_values` in `gverify-lo` today).

---

## 3. Verdict

**Attempt 4/10 on `defect-group-big:field` is attempt-limit work: there is no untried, defensible
narrow arm, and I recommend no attempt.** The three failing documents fail `51_field_values` because
of the *class* construct, not a field construct: on 601 the value's paragraph is 96.7 pt low
(paragraph 9 top 341.04 pt modelled, 341.6 pt measured) and **both** of its failing answers —
`category` and `enclosed_1` — are y-position failures, the tick's ZapfDingbats face being a real but
check-invisible second defect (the text gate skips a letterless `3`, and `enclosed_2`, an identical
run, passes on `Category`'s ink); on checkbox-acroform-08 both values are present verbatim in the
`.docx` and displaced 39–51 pt; on Account_Opening_Form_Fillable_filled 28 of 142 asked answers fail
on the 1-pt `w:sz w:val="2"` split (1,766 occurrences; the date as eight fragments, `hsjw862` as
`hsjw`+`862`). Every class-level fix is already measured and refused — autoflow (8 clean gained, 12
lost), first-line ink ascent, `autoEm=1.20` (20 clean lost), `autoEmFace` (5 refusals), the 1.18-em
line box (LO-refuted), pitch-scoped autoflow (inert), and the 041122 font arms (attempts 2 and 3 of
the font row, refused in both renderers). The two remaining construct-shaped ideas are closed by
measurement: a U+2713 emission reaches **2 documents and 7 runs** and cannot move an ink gate that
clips the render to the source's own 4.5 × 5 pt ink bbox (and re-opens the 5 Dec `.txt` refutation),
and the floating table is capped at **one per page** against 3 / 6 / 14 placements all on page 1. The
row closes the only way left: its attempt limit (10), or a landable change to the flow-paragraph
hairline construct that does not lose the documents the auto-box arms lost — which is the
`18_displacement` row's work, not this one's.

---

## Method notes and what is not in the repo

* Corpus: `bash tools/p2w-bench/corpus-fetch.sh` → 244 PDFs, manifest agrees.
* Asked/valued sets, per-page widget counts, source ink bboxes and s_dark: PyMuPDF 2.3 / MuPDF
  1.28.7, the check's own `FIELD_INSET = 2.0`, `FIELD_PX_TARGET = 160`, dark = gray < 200, exactly as
  `verify_google.py:1945-2043`. My asked counts (3 / 6 / 142) and valued counts (3 / 6 / 14) match the
  LibreOffice store's `51_field_values.detail` and the 27 Dec population table.
* The paragraph-band model is `top = pgMar.top + w:before`, `height = 1.18 × largest w:sz`, both from
  `DocxWriter.java:247-263`. It is **validated**, not assumed: it reproduces 27 Dec's 341.0 pt for 601
  p9 and the five measured Google render lines (≤1.5 pt), and the LibreOffice leg (which honours
  `exact`) is why the same documents pass there.
* **No Google export PDF for these three documents is in the repo**, so no render coordinate in this
  file is re-measured: the 341.6–358.4 pt for `General` and the five render lines are the 26 Dec
  record's; everything else labelled "modelled" is the validated model. The one conclusion that rests
  on the model rather than a Google measurement is the `enclosed_1`/`enclosed_2` asymmetry — but it is
  the only explanation consistent with two identical runs getting two different verdicts.
* The full list of the 28 failing Account answers is **not stated** in the repo and cannot be
  reconstructed read-only (no render); the record names two.

## Open questions

* The 26 answers beyond `txt_p1_Date` and `txt_p1_Branch_Name` on
  `Account_Opening_Form_Fillable_filled` — they need one Google round trip with `f_bad[:8]` lifted to
  the whole list, or the export PDF. Nothing in the repo holds them.
* Whether Google's `w:tblpPr` one-per-page limit is a limit on *tables with text* or on anchored
  tables generally (the 21 Dec V5 probe is the only measurement). It does not change the verdict here,
  because even one placement per page cannot serve 3 / 6 / 14 answers on page 1.
* Whether a U+2713 in a *text* face renders in Google at all (it would be a substituted face on the
  LibreOffice/Word side too) — unmeasured, and it cannot move `51_field_values` either way.
