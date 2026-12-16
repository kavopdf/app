# Per-segment payment plan — the three multi-sheet Google page-count refusals

Audit date 2026-12-17. Scope: three PDF→.docx builds that LibreOffice renders 1:1 with the source but
Google renders with surplus sheets (9→12, 9→12, 10→12). Question answered: can a **per-segment (per-page)**
payment of `w:before` pay each surplus sheet separately, where a document-wide proportional shave plateaued at
one sheet on 16 Dec.

Nothing was modified except this report. No build was re-run and no renderer was driven.

## 0. Bottom line for the next run

| document | segments that must be attacked | twips that must be found **on that segment** | payable from that segment's own `w:before`? |
|---|---|---|---|
| 041122-Account_Opening_Form | page 5 (largest debt), then page 6 | 7,209 then 5,986 | **No — 0 tw of `w:before` exists on either segment** |
| Account_Opening_Form_Fillable_filled | page 5, then page 6 | 7,209 then 5,986 | **No — 0 tw** |
| Prakashan_Print_Fidelity_Handbook | page 9 | 10,955 | **No — segment holds 4,667 tw live; short 6,288** |

The per-page hypothesis is **half true**: on all three documents most overflowing segments *can* pay their own
debt in full out of their own `w:before` (5 of 7, 5 of 7, 4 of 5 segments). But on each document there is at
least one segment whose debt is large and whose `w:before` is zero or dead, and those segments are exactly the
ones a per-page `w:before` plan cannot reach. A per-page plan therefore converts "one sheet paid, plateau" into
"most sheets paid, one or two structural segments left", not into "refusal cleared".

---

## 1. Provenance — which number came from which file

| quantity | source | how |
|---|---|---|
| `written`, `extra`, `pinned`, `cellGrow`, `budget` | `<name>.budget.txt`, `BUDGET` line for that page | read verbatim, one line per page |
| Google height per page, shave demands, footer/cell gaps | same file, `AUTOPAGE` / `SHAVE` / `FOOTERGAP` / `CELLGAP` / `EVENSHAVE` / `FLOW` lines | read verbatim |
| segment boundaries, hard breaks | `<name>.docx` → `word/document.xml` | counted `<w:br w:type="page"/>`: **8 / 8 / 9** breaks → **9 / 9 / 10** segments, matching the source page counts 9 / 9 / 10 |
| `w:before` per segment | same | summed `w:pPr/w:spacing/@w:before` over the segment's paragraphs, split body / in-cell / text box |
| `w:trHeight` per table | same | summed `w:trPr/w:trHeight/@w:val`, split by `@w:hRule` |
| faces and character shares per segment | same | `w:rFonts/@w:ascii` per run, char-count weighted |
| font size per run | `<name>.docx` → `word/document.xml` + `word/styles.xml` | see §2.2 — the two account forms carry a stub size |
| per-face line box `em` | given, measured 17 Dec (Times 1.150, Arial 1.200, DejaVuSans 1.215, NotoSans 1.362, NotoSerifDevanagari 1.555) | used as given, not re-derived |

Two cross-checks that hold on every line, and that the rest of this report relies on:

* `google = exact + extra` on **all 17 `AUTOPAGE` lines** across the three files (6 / 6 / 5). So the debt of a
  segment is `written + extra − budget`, and I use exactly that.
* `writtenTw = 16,436` in **8 of the 12 `SHAVE` lines** across the three files (`16,836 − 400`; 3 + 3 + 2). The
  engine's own shave target therefore keeps a **400-twip (20 pt) headroom** under the page budget. The other 4
  (`18,510` and `18,240`, twice — account-form pages 5 and 6) exceed their own page budget and cannot be a
  post-shave height — flagged, unexplained, and not used.

---

## 2. Method

### 2.1 Debt

    debt_i = written_i + extra_corrected_i − budget_i        (twips; 20 tw = 1 pt)

Positive = the segment lays more than one page and is a surplus-sheet candidate. Negative = the segment has
slack and is an absorber.

### 2.2 Corrected extra

Per flow line the writer charges a 1.18 em box; Google lays the face's own box. Applying
`(size · face_em − 0.6485) · 20` to both the engine's number and the corrected one and taking the ratio removes
the per-line size and the line count (neither is printed in the budget files):

    R_face = (size · em_face − 0.6485) / (size · 1.18 − 0.6485)
    extra_corrected = extra_engine × Σ_faces (character share of face on that segment × R_face)

R is nearly size-independent, which matters because of the stub size in the account forms: at em 1.555,
R(6.5 pt) = 1.3472, R(11 pt) = 1.3345, R(12 pt) = 1.3330 — a 1.1 % spread across the whole 6.5–12 pt range.

**The stub size.** In both account-form builds `word/document.xml` carries a stub size: **all 1,445** `w:sz`
values are `val="2"` (1 pt) in 041122-…, and 1,443 of 1,466 in Account_Opening_Form_Fillable_filled (the
remaining 23 are 7 pt `Arial` ×17 and 10 pt `ZapfDingbats` ×6). The real size therefore comes from
`styles.xml/docDefaults/rPrDefault` = `w:sz val="22"` → **11 pt**. That is a measured default, not a measured
per-run size. (The handbook build does carry real per-run sizes: 5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 9.0, 9.5, 10.0,
15.5, 18.5 pt.)

Face map used (low / high bracket):

| face in the document | em low | em high | basis |
|---|---:|---:|---|
| Times New Roman | 1.150 | 1.150 | measured 17 Dec |
| Arial / Liberation Serif / Liberation Sans | 1.200 | 1.200 | measured |
| DejaVu Sans | 1.215 | 1.215 | measured |
| `DejaVu-Sans-Mono` | 1.215 | 1.215 | family proxy; the mono cut was not measured separately |
| `Noto-Sans` | 1.362 | 1.362 | maps to measured NotoSans |
| `Noto-Serif-Devanagari` | 1.555 | 1.555 | measured |
| `Noto-Serif` (Latin) | 1.362 | 1.555 | **not measured**; bracketed by the two Noto measurements |
| `Effra`, `Effra-Medium`, `Webdings`, `ZapfDingbats` | 1.200 | 1.555 | **not measured**; bracketed Arial-fallback … Noto |
| `inherit` (no `rFonts`; docDefaults Calibri) | 1.200 | 1.555 | **not measured**; same bracket |

Consequence that must be read with the tables: in the two account forms **every run but 23 is `Effra` or
`Effra-Medium`**, and Effra is not in the 17 Dec measured set, so their corrected extra is a *bracket*, not a
measurement — 1.018× (Google falls back to Arial) to 1.334× (falls back to a Noto-class face) of the engine's
`extra`. I use the Arial end as the working number because Google substitutes an uninstalled face with Arial;
if the real substitution is heavier, every debt below grows by up to 31 % and **no pay/no-pay verdict in this
report changes** (checked at the high bracket for all 28 segments).

### 2.3 The shave pool — live vs dead `w:before`

`w:before` only lowers a segment's height if the thing it sits in can shrink. Measured rule from the files:

* `w:before` on **body** paragraphs — always live.
* `w:before` on **in-cell** paragraphs — live only if the row is `w:hRule="atLeast"` (or has no `w:trHeight`).
  Inside a `w:hRule="exact"` row the height is fixed, so the `w:before` there is **dead**.
* `w:before` inside `w:txbxContent` (text box) — **0 tw on every segment of all three documents** (measured), so
  it never contributes to any pool below.

That split is what turns the handbook page 9 from "short by 410" into "short by 6,288" (§5).

---

## 3. 041122-Account_Opening_Form — 9 segments, 8 hard breaks, Google renders 12

| page | written | extra (engine) | extra corr. (low) | extra corr. (high) | pinned | cellGrow | budget | over/under (tw) | over/under (pt) | over corr. (tw) | over corr. (pt) | w:before body | w:before in-cell (live) | pool (live) | pays own debt? | margin (tw) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:--:|---:|
| 1 | 16,742 | 5,925 | 6,031 | 7,907 | 4 | 553 | 16,836 | 5,831 | 291.6 | 5,937 | 296.9 | 1,134 | 16,478 | 17,612 | YES | 11,675 |
| 2 | 16,778 | 3,871 | 3,940 | 5,166 | 19 | 395 | 16,836 | 3,813 | 190.7 | 3,882 | 194.1 | 3,372 | 3,826 | 7,198 | YES | 3,316 |
| 3 | 6,363 | 632 | 643 | 843 | 7 | 474 | 16,836 | -9,841 | -492.1 | -9,830 | -491.5 | 3,883 | 2,906 | 6,789 | YES | 16,619 |
| 4 | 16,807 | 4,345 | 4,423 | 5,798 | 10 | 316 | 16,836 | 4,316 | 215.8 | 4,394 | 219.7 | 3,109 | 5,471 | 8,580 | YES | 4,186 |
| 5 | 16,728 | 7,189 | 7,317 | 9,594 | 0 | 0 | 16,836 | 7,081 | 354.1 | 7,209 | 360.4 | 0 | 0 | 0 | NO | -7,209 |
| 6 | 16,716 | 6,004 | 6,111 | 8,012 | 0 | 0 | 16,841 | 5,879 | 293.9 | 5,986 | 299.3 | 0 | 0 | 0 | NO | -5,986 |
| 7 | 16,922 | 0 | 0 | 0 | 1335 | 4,108 | 16,841 | 81 | 4.0 | 81 | 4.0 | 0 | 8,358 | 8,358 | YES | 8,277 |
| 8 | 16,646 | 237 | 241 | 316 | 1013 | 3,950 | 16,841 | 42 | 2.1 | 46 | 2.3 | 1,073 | 35,509 | 36,582 | YES | 36,536 |
| 9 | 12,392 | 79 | 80 | 105 | 16 | 474 | 16,841 | -4,370 | -218.5 | -4,369 | -218.4 | 7,394 | 16,674 | 24,068 | YES | 28,437 |

Reading:

* **Debt on the 7 overflowing segments = 27,535 tw (1,376.8 pt)**; the pool on those same segments is
  **78,330 tw**. The document is not short of `w:before` — it is short of `w:before` *on the right segments*.
* **Page 5: debt 7,209 tw (360.4 pt, 42.8 % of a page).** Body `w:before` 0, in-cell 0, no tables on the
  segment (0 rows), 92 paragraphs / 11,385 characters of continuous text. **Nothing to shave.** Engine figure
  7,081; corrected 7,209–9,594.
* **Page 6: debt 5,986 tw (299.3 pt, 35.5 %).** Same profile: 77 paragraphs / 10,036 characters, 0 tw of
  `w:before` in every container, 0 rows.
* Pages 1, 2, 4, 7, 8 pay in full: 14,340 tw of debt against 78,330 tw of pool (5.5× coverage). Page 7 and 8
  are only nominally overflowing (81 tw / 46 tw ≈ 4 pt / 2 pt) — they are `cellGrow`-driven, and their in-cell
  pools (8,358 / 35,509 tw) are 100× the debt.
* Absorbers: page 3 (−9,830 tw, 491.5 pt of slack) and page 9 (−4,369 tw).
* The two unpayable segments hold **13,195 tw (659.8 pt) of debt against 0 tw of pool** — 48 % of the
  document's total debt.

## 4. Account_Opening_Form_Fillable_filled — 9 segments, 8 hard breaks, Google renders 12

| page | written | extra (engine) | extra corr. (low) | extra corr. (high) | pinned | cellGrow | budget | over/under (tw) | over/under (pt) | over corr. (tw) | over corr. (pt) | w:before body | w:before in-cell (live) | pool (live) | pays own debt? | margin (tw) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:--:|---:|
| 1 | 16,720 | 5,976 | 6,083 | 7,931 | 799 | 1,410 | 16,836 | 5,860 | 293.0 | 5,967 | 298.4 | 1,765 | 15,763 | 17,528 | YES | 11,561 |
| 2 | 16,778 | 3,871 | 3,940 | 5,166 | 19 | 395 | 16,836 | 3,813 | 190.7 | 3,882 | 194.1 | 3,372 | 3,826 | 7,198 | YES | 3,316 |
| 3 | 6,363 | 632 | 643 | 843 | 7 | 474 | 16,836 | -9,841 | -492.1 | -9,830 | -491.5 | 3,883 | 2,906 | 6,789 | YES | 16,619 |
| 4 | 16,807 | 4,345 | 4,423 | 5,798 | 10 | 316 | 16,836 | 4,316 | 215.8 | 4,394 | 219.7 | 3,109 | 5,471 | 8,580 | YES | 4,186 |
| 5 | 16,728 | 7,189 | 7,317 | 9,594 | 0 | 0 | 16,836 | 7,081 | 354.1 | 7,209 | 360.4 | 0 | 0 | 0 | NO | -7,209 |
| 6 | 16,716 | 6,004 | 6,111 | 8,012 | 0 | 0 | 16,841 | 5,879 | 293.9 | 5,986 | 299.3 | 0 | 0 | 0 | NO | -5,986 |
| 7 | 16,922 | 0 | 0 | 0 | 1335 | 4,108 | 16,841 | 81 | 4.0 | 81 | 4.0 | 0 | 8,358 | 8,358 | YES | 8,277 |
| 8 | 16,646 | 237 | 241 | 316 | 1013 | 3,950 | 16,841 | 42 | 2.1 | 46 | 2.3 | 1,073 | 35,509 | 36,582 | YES | 36,536 |
| 9 | 12,392 | 79 | 80 | 105 | 16 | 474 | 16,841 | -4,370 | -218.5 | -4,369 | -218.4 | 7,394 | 16,674 | 24,068 | YES | 28,437 |

Reading: identical to §3 from page 2 onward (same segment bodies, same debts, same pools). Only page 1 differs:

* Page 1 debt 5,967 tw (298.4 pt); body `w:before` 1,765 tw, in-cell 15,763 tw, pool 17,528 tw → payable.
* Page 1 `pinned = 799` tw against a `cellGrow` of 1,410 tw: 799 tw of row growth that the row's own height
  cannot absorb. A `w:before` shave inside those rows may not lower the row at all, so **up to 799 tw of a
  5,967-tw page-1 shave can be lost** — the effective payment may be as low as 5,168 tw.
* Pages 5 and 6 are byte-for-byte the same debt problem as §3 (0 tw pool, 13,195 tw of debt).

## 5. Prakashan_Print_Fidelity_Handbook — 10 segments, 9 hard breaks, Google renders 12

| page | written | extra (engine) | extra corr. (low) | extra corr. (high) | pinned | cellGrow | budget | over/under (tw) | over/under (pt) | over corr. (tw) | over corr. (pt) | w:before body | w:before in-cell (live) | pool (live) | pays own debt? | margin (tw) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:--:|---:|
| 1 | 8,500 | 2,779 | 3,225 | 3,591 | 544 | 593 | 16,836 | -5,557 | -277.9 | -5,111 | -255.6 | 6,683 | 1,695 | 8,378 | YES | 13,489 |
| 2 | 4,395 | 920 | 1,072 | 1,212 | 597 | 1,014 | 16,836 | -11,521 | -576.0 | -11,369 | -568.5 | 2,506 | 906 | 3,412 | YES | 14,781 |
| 3 | 4,068 | 2,448 | 2,849 | 3,262 | 0 | 0 | 16,836 | -10,320 | -516.0 | -9,919 | -495.9 | 3,883 | 0 | 3,883 | YES | 13,802 |
| 4 | 7,622 | 1,207 | 1,408 | 1,467 | 94 | 814 | 16,836 | -8,007 | -400.4 | -7,806 | -390.3 | 4,565 | 6,606 | 11,171 | YES | 18,977 |
| 5 | 14,814 | 1,924 | 2,243 | 2,535 | 418 | 3,918 | 16,836 | -98 | -4.9 | 221 | 11.1 | 2,415 | 20,648 | 23,063 | YES | 22,842 |
| 6 | 2,676 | 1,207 | 1,407 | 1,559 | 0 | 0 | 16,836 | -12,953 | -647.6 | -12,753 | -637.6 | 2,550 | 0 | 2,550 | YES | 15,303 |
| 7 | 16,533 | 5,955 | 6,712 | 7,294 | 399 | 399 | 16,836 | 5,652 | 282.6 | 6,409 | 320.4 | 8,539 | 584 | 9,123 | YES | 2,714 |
| 8 | 16,386 | 1,860 | 2,142 | 2,404 | 4710 | 7,269 | 16,836 | 1,410 | 70.5 | 1,692 | 84.6 | 1,094 | 9,314 | 10,408 | YES | 8,716 |
| 9 | 20,028 | 6,801 | 7,763 | 8,400 | 0 | 1,278 | 16,836 | 9,993 | 499.6 | 10,955 | 547.8 | 1,517 | 3,150 + 6,197 dead | 4,667 | NO | -6,288 |
| 10 | 15,252 | 1,376 | 1,596 | 1,782 | 2113 | 3,572 | 16,836 | -208 | -10.4 | 12 | 0.6 | 3,809 | 5,009 | 8,818 | YES | 8,806 |

Reading:

* Correcting the line box **creates two new overflowing segments** that the engine calls fitting:
  page 5 flips from −98 tw to **+221 tw**, page 10 from −208 tw to **+12 tw**. So the handbook has **5**
  overflowing segments after correction, not 3.
* **Page 9 is the whole problem.** `written` alone (20,028 tw) is already **3,192 tw over** the 16,836 budget
  before any line-box correction; corrected debt is **10,955 tw (547.8 pt, 65.1 % of a page)**, the largest in
  any of the three documents.
* Page 9's pool: body 1,517 tw + in-cell **3,150 tw live** = **4,667 tw**. Its other **6,197 tw of in-cell
  `w:before` sits inside one `w:hRule="exact"` row of 9,006 tw** (2 cells, 52 paragraphs, 1,550 characters — a
  code listing plus notes), where it cannot shorten the row. **Short 6,288 tw (314.4 pt).**
* Page 7: debt 6,409 tw, pool 9,123 tw → pays with 2,714 tw to spare.
* Page 8: debt 1,692 tw, pool 10,408 tw → pays easily; but note `pinned = 4,710` tw against `cellGrow = 7,269`,
  so a large part of that pool may be pinned in practice.
* Absorbers, in order of slack: page 6 (−12,753), page 2 (−11,369), page 3 (−9,919), page 4 (−7,806),
  page 1 (−5,111).

---

## 6. Which segments produce the surplus sheets, and which absorb

**Self-overflowing segments (debt > 0 after correction):**

| document | overflowing segments | count | Google's surplus sheets |
|---|---|--:|--:|
| 041122-Account_Opening_Form | 1, 2, 4, 5, 6, 7, 8 | 7 | 3 |
| Account_Opening_Form_Fillable_filled | 1, 2, 4, 5, 6, 7, 8 | 7 | 3 |
| Prakashan_Print_Fidelity_Handbook | 5, 7, 8, 9, 10 | 5 | 2 |

**Absorbing segments (debt < 0 — slack):** account forms: page 3 (−9,830) and page 9 (−4,369).
Handbook: page 6 (−12,753), 2 (−11,369), 3 (−9,919), 4 (−7,806), 1 (−5,111).

**The counts do not close, and I could not close them.** Two models, both computed from the same budget lines:

1. *Independent spill.* The 8 / 8 / 9 hard breaks mean every segment starts its own sheet, so
   sheets = Σ ceil(google / budget). Account form: 6 `AUTOPAGE` pages × 2 sheets + pages 3, 7, 9 × 1 = **15**.
   Handbook: 8 + 5 = **13**. Google rendered **12** and **12**. The model over-predicts by 3 and 1.
2. *Cascade.* A segment pays a sheet only if its debt exceeds the next segment's slack
   (`slack = max(0, budget − google)`). Account form payers: 1 (next slack 0), 4 (0), 5 (0), 6 (0), 7 (0), 8
   (next 4,369 → absorbed), 2 (next 9,830 → absorbed) = **6**; excluding the two sub-400-tw cases (7: 81 tw,
   8: 46 tw, below the engine's own 400-tw headroom) = **4**. Handbook payers: 7, 8, 9 (5 → absorbed by page 6's
   12,753 slack; 10 is the last page) = **3**. Both over-predict by **exactly one** sheet.

So the honest statement is: **7, 7 and 5 segments self-overflow, Google adds 3, 3 and 2 sheets, and these files
contain no per-page Google-side output that would let me say which specific segments pay them.** The
cascade model's consistent +1 residual is recorded as an unexplained offset, not as a result.

What *can* be asserted, and is what the next run should act on: the segments whose debt is large **and** whose
live pool is zero or short are the ones a per-page `w:before` plan cannot close — pages 5 and 6 in both account
forms, page 9 in the handbook. Every other overflowing segment is payable from its own pool, so a per-segment
shave should clear them; whether that removes 3 sheets, 2 sheets or 1 sheet is precisely the part I cannot
measure from these files.

---

## 7. The single highest-value per-page change, per document

### 041122-Account_Opening_Form — page 1, shave **5,937 tw = 296.9 pt**

Largest debt on a segment that holds enough `w:before` to pay it (engine 5,831 tw; corrected 5,937–7,813).
It must come from the **16,478 tw of in-cell `w:before`** (164 in-cell paragraphs, 100.5 tw = 5.0 pt each):
body `w:before` on this segment is only 1,134 tw over 83 paragraphs (13.7 tw = 0.7 pt each), so at most 1,134
tw can come from body without going negative. Spread evenly over the in-cell paragraphs the change is
**36.2 tw = 1.8 pt per paragraph, i.e. 36 % of each cell's top padding.**

Risk to that page's other content: **structural risk low, typographic risk moderate.** The page carries 7 rows,
all `hRule="atLeast"`, Σ 1,677 tw, and `pinned = 4` tw — only 4 tw of row growth the rows cannot absorb, so the
rows will genuinely shrink by the shaved amount and nothing reflows to another page. What moves is every label
in every cell: 1.8 pt closer to its cell top. `cellGrow` is 553 tw, so the shave (5,937 tw) is ~10× the page's
growable row content — the padding, not the text, is what pays.

*This change alone does not clear the document:* pages 5 and 6 hold 13,195 tw of debt with 0 tw of pool.

### Account_Opening_Form_Fillable_filled — page 1, shave **5,967 tw = 298.4 pt**

Same reasoning (engine 5,860 tw; corrected 5,967–7,931). Pool 17,528 tw = body 1,765 + in-cell 15,763 over
201 in-cell paragraphs (78.4 tw = 3.9 pt each) → **29.7 tw = 1.5 pt per in-cell paragraph, 38 % of padding.**

Risk: `pinned = 799` tw against `cellGrow = 1,410` tw. 799 tw of row growth is already unabsorbable, so a
`w:before` shave inside those rows can be swallowed without lowering them: **the effective payment may be only
5,168 tw and the segment can stay ~800 tw short** even after the full shave. This page is also 12 rows and
2,672 tw of `atLeast` heights (vs 7 rows / 1,677 tw in §7.1), so there is more row structure to disturb.

### Prakashan_Print_Fidelity_Handbook — page 7, shave **6,409 tw = 320.4 pt**

Page 9 has the bigger debt (10,955 tw) but cannot pay it (§5), so the highest-value *payable* change is page 7:
6,409 tw out of a 9,123-tw pool (70.3 %), leaving 2,714 tw. Of that pool, 8,539 tw is body `w:before` over 38
paragraphs (224.7 tw = 11.2 pt each) and only 584 tw is in-cell, so **the shave is a leading cut: 168.7 tw =
8.4 pt removed from the space above each of the 38 paragraphs.**

Risk to that page's other content: **low.** The segment holds 1,268 body characters + 255 in-cell characters,
3 rows totalling 570 tw of `atLeast` height, `pinned = 399` tw, `cellGrow = 399` tw — the page is sparse
(a section break / heading page), there is no reflow risk, and no paragraph needs more than 168.7 tw of the
224.7-tw average to keep a positive gap. The visible cost is that headings sit 8.4 pt closer to the text above.

**Page 9 is the one page in all three documents with no per-page `w:before` answer.** It needs 10,955 tw and its
live pool is 4,667 tw (short 6,288 tw = 314.4 pt). The only lever on that segment with enough magnitude is its
single `hRule="exact"` row of 9,006 tw (450.3 pt), which would have to come down by ≥ 6,288 tw to 2,718 tw —
and that row holds 52 paragraphs / 1,550 characters, so shrinking it clips or overflows the cell. **Risk: high,
and not a `w:before` change.** I did not test whether the row's content fits at 2,718 tw.

---

## 8. Rule (document-agnostic) and where it does not work

    For each segment i of a build:
      debt_i  = written_i + extra_corrected_i − budget_i
      pool_i  = Σ w:before over body paragraphs on i
              + Σ w:before over in-cell paragraphs on i whose row is hRule="atLeast" or has no trHeight
      (w:before inside hRule="exact" rows and inside w:txbxContent counts as 0)

      if debt_i > 0 and pool_i ≥ debt_i + 400:      pay it from segment i's own pool, proportionally
      if debt_i > 0 and pool_i <  debt_i + 400:      do not shave segment i; it needs a different mechanism
                                                     (row height, cell padding inside atLeast rows, or
                                                      re-breaking the segment)

    Never spread a shave across the whole document: the 16 Dec result (one sheet, then plateau) is what a
    proportional document-wide shave produces when the per-segment requirement is what matters.

Three things this rule is built on, all measured here: `google = written + extra` (17/17 lines); the engine's
own 400-twip headroom (`writtenTw = 16,436` on 8/12 `SHAVE` lines); and the fact that `w:before` inside an
`hRule="exact"` row cannot shorten it (handbook page 9: 6,197 tw dead).

**Where it does not work — stated plainly, not as a parameter choice.** The rule is stated without naming any
document, and it pays most segments in all three builds, but it **cannot clear either account-form build**:
in both, two segments carry 13,195 tw of debt against a measured pool of exactly **0 tw** (no body `w:before`,
no in-cell `w:before`, no tables, no text boxes — 92 and 77 paragraphs of continuous text). No choice of shave
size, spread or order changes that. Those two builds need a mechanism that does not exist in `w:before` at all
(smaller charged line box, a font substitution that lowers the face em, or re-breaking the segment's text).
The rule does clear the handbook except for its page 9, which fails on the same test (pool 4,667 tw <
10,955 + 400 tw) for a different reason — its pool is dead inside an exact-height row.

---

## 9. What I did NOT measure

1. **No Google Docs render and no per-page Google output.** Sheet attribution in §6 is inference from the
   engine's per-page model only. I did not observe which segments Google actually broke.
2. **The `Effra` / `Effra-Medium` line box.** Not in the 17 Dec measured set. All corrected extras for the two
   account-form builds are a 1.018×–1.334× bracket around the engine's `extra`, not a measurement.
3. **Real per-run font size in the two account-form builds.** `word/document.xml` carries `w:sz val="2"` on
   all but 23 of the 2,911 `w:sz` occurrences; I used the 11 pt `docDefaults` value. Per-segment sizes for those builds are therefore *not
   measured* (the handbook's are).
4. **Per-line layout.** `extra_corrected` is the given formula applied with a character-share weight over the
   segment's faces. I did not measure line counts, line breaks, kerning, glyph advances or hyphenation, and the
   budget files print no per-line data.
5. **How much of a segment's `w:before` the engine will actually give back.** `shaveGapThatCanPay` /
   `shaveLastBodyGap` refuse partial payment (the `SHAVE over=… left=0` lines), but the threshold is not stated
   in these files. My "pay only if pool ≥ debt + 400" uses the 400-twip headroom, which is inferred from
   `writtenTw = 16,436`, not documented.
6. **Whether the engine's shave can reach in-cell `w:before` at all.** The only evidence is a single `CELLGAP`
   line (handbook page 10: `grow=2113 paid=0`), i.e. the mechanism exists and paid nothing there. If in-cell
   `w:before` is not shaveable, then *only* the body column counts, and the verdicts change as follows —
   account forms: pages 1 (1,134 tw vs 5,937), 2 (3,372 vs 3,882), 4 (3,109 vs 4,394) and 7 (0 vs 81) become
   **NO**, page 8 (1,073 vs 46) stays YES, so only 1 of 7 overflowing segments would be payable; handbook:
   page 8 (1,094 vs 1,692) becomes **NO**, pages 5 (2,415 vs 221), 7 (8,539 vs 6,409) and 10 (3,809 vs 12) stay
   YES, page 9 stays NO. Both readings are in every table: "w:before body" is the conservative pool, "pool
   (live)" is the one used throughout.
7. **The relation between `SHAVE over=` and the measured debt.** It is not `written + extra − (budget − 400)`
   (page 1: `over=10,675` vs 6,231 by that formula) and it is not stable across documents (handbook page 7:
   `over=435` on a 6,052-tw debt). Not reconcilable from these files; I used the debt, never `SHAVE over=`.
8. **The 400-twip headroom's origin**, and why account-form pages 5 and 6 print post-shave heights (`18,510`,
   `18,240`) larger than their own budgets (16,836 / 16,841). Flagged as inconsistent, not explained.
9. **Text-box content height.** `w:txbxContent` holds 4,937 characters on account-form page 3 and 3,966 on
   handbook page 2, with 0 tw of `w:before`; I counted its characters (they enter the face shares) but I did not
   model its height contribution.
10. **The source PDFs.** Not provided, so the 9 / 9 / 10 source page counts are taken from the brief, and
    LibreOffice's 1:1 render is taken as given, not re-run.
11. **Whether page 9 of the handbook's content fits inside a 2,718-tw row** (the only lever big enough for that
    segment). Not tested.
