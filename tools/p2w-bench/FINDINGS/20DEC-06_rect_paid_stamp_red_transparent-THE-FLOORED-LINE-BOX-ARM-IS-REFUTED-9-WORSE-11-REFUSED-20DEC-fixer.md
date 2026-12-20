# THE FLOORED LINE BOX ARM IS REFUTED — 9 WORSE, 11 REFUSED, 6 BETTER. REVERTED, NOT LANDED.

**Run:** fixer, 20 Dec 2026, slot 20:58 IST. **Stage B** — Google refusals 0 of 244, LibreOffice
refusals 0 of 244, pending 185 at the start of the run.
**Row worked:** `pending.py` row 1, `regression:06_rect_paid_stamp_red_transparent`, attempt **4 of 5**.
**Engine in the tree at the end of the run:** `52aee07e3fb0f26f` — the change below was **reverted**
in the run that made it, which is what hard rule 4d requires.

Every number here is a render, not an estimate: 63 documents converted by the arm, uploaded to the
GitHub release `p2w-arm-linefloor-20dec-fixer`, rendered through Drive with `gcheck.py --allow-foreign`
and scored by `gverify.collect()` — the same instrument `--report` reads. The arm's records were
**removed from `benchmarks/gverify/`** afterwards (restored from a byte backup taken before the run),
because a record stamped with the tree engine for bytes the tree does not emit is the misattribution
`gcheck.py` warns about. The arm's numbers live in this file and in
`tools/p2w-bench/ARM-LINEFLOOR-20DEC.csv`.

---

## 1. The arm, exactly as it was built

`DocxWriter.java:412`, the floor clause inside `spacing()`'s auto branch. HEAD:

```java
int lineOut = 240;
if (b < 0) {
    lineOut = (int) Math.max(1L, (long) beforeTw + lineTw);
    b = 0;
```

The arm, gated so arm and HEAD are the SAME compiled classes and differ by one property
(`-Dp2w.lineFloor=1`; absent = HEAD):

```java
    lineOut = (int) Math.max(Math.round(Math.max(1f, size) * TWIPS_PER_PT), (long) lineOut);
```

This is `FINDINGS/20DEC-ROW1-THE-10.66PT-ENTERS-ABOVE-THE-TABLE-IN-THREE-STEPS-20DEC-fixer.md`
section 5c, verbatim. It fires only where the floor already fires.

**What it does on row 1, measured in the emitted XML** (`06_rect_paid_stamp_red_transparent`,
`w:line` under `lineRule="auto"`, the six floored paragraphs P7–P12):

    HEAD  119, 141, 140, 120, 159, 101
    ARM   150, 170, 160, 170, 159, 170

## 2. How far it reaches

68 of 244 documents carry a floored line (`tools/p2w-bench/floored-line-narrowing-set.csv`). Converting
those 68 with the arm changed **63** of them by `word/document.xml` sha256; 5 came out byte-identical.

## 3. The measurement — Google, all 63 changed documents

| | documents |
|---|---:|
| **worse** (lost a check) | **9** |
| **refused** (page count changed — STAGE A regressed) | **11** |
| same check count | 37 |
| better (gained a check) | 6 |

The nine that lost a check: `05_round_company_seal_curved_text` 36→35, `46_chart_coloured_labels_body_text`
41→40, `50_invoice_coloured_total_row` 40→39, `70_magazine_drop_cap_photo_caption` **42→41** (a clean
document made unclean), `bus-timetable-station-left-times-right` 41→40, `checkbox-mixed-07` 41→40,
`checkbox-ticked-06` 40→39, `eq-integral-04` 30→29, `table-of-contents-dot-leaders` 39→38.

The eleven refusals — every one of them a document that is **page-count clean today**:

    041122-Account_Opening_Form        Account_Opening_Form_Fillable_filled
    12_stamp_across_page_break         Prakashan_Print_Fidelity_Handbook
    78_mixed_english_devanagari_line   bank-statement-horizontal-rules-only
    eq-fraction-03                     legal-pleading-us-01
    legal-pleading-us-02               newsletter-3col-header-footer
    script-tamil-01

The six that gained a check: `353_admit_card` 42→43, `academic-paper-ieee-2col-abstract` 38→39,
`admission-form-labels-left-boxes-right` 39→40, `brochure-3col-with-sidebar-box` 39→40,
`gst-invoice-with-qr-code` 43→44, `price-list-2col-dense-right-aligned` 40→41.

## 4. Verdict, and why it is not a trade to argue about

Two independent rules refuse this arm, and neither admits a trade:

1. **Hard rule 4d (19 Dec):** no document may get worse on any check, on either renderer, and there is
   no exception for a change that also improves something else. **9 documents got worse.**
2. **The final order, stage A:** a refusal is not a measurement error — it means Google renders the
   document at a different number of pages than the source has. Refusals are **0 of 244 today** and this
   arm takes them to **11**. Stage A outranks every gain.

So the arm was **reverted in this run**, the engine was rebuilt, the corpus re-converted (244 documents,
engine `52aee07e3fb0f26f`) and `regress.py --check` prints **PASS**.

## 5. What this proves, beyond "it did not work"

* **The floored line box IS load-bearing for the page count.** 11 of 63 changed documents changed page
  count. Whatever the right box is, a change to it is a page-count arm and must be measured as one —
  the 20 Dec finding's own warning ("every table that follows prose") is now a measured fact.
* **The direction of the error is not uniform.** 6 documents gained a check on the same edit that cost 9
  one. That is the signature of a box that is too small on some pages and already right on others, i.e.
  the floored box is not a single constant away from correct — consistent with section 5 of the 20 Dec
  finding, which could not separate the `w:line` charge from the paragraph gap.
* **`w:line` under `lineRule="auto"` is read in 240ths of a line by the reader and in TWIPS by the
  engine** (`spacingTw()`; the note at the LO excess payer says so). HEAD's floor writes a twips number
  into a 240ths field — 101 twips becomes 101/240 = 0.42 of a line. The arm raises that to 170/240 =
  0.71. **Neither is one line.** A correct floor has to be expressed in the field's own unit, which
  means `240 * pitch_pt / (r * size_pt)` with the face's own `r` — and the engine's `loFaceEm()` table
  holds only six faces. That is the next arm's shape, and it must not be built as a constant either.

## 6. What the next attempt must not rebuild

* **Do not rebuild this arm.** 63 documents, 9 worse, 11 refused, measured, reverted. It is spent.
* Do not re-derive the row-1 localisation: the 20 Dec finding's section 4 (three `w:before` values,
  221 twips, 37/42 → 39/42) is measured and stands.
* Do not treat "42→41" as noise: `70_magazine_drop_cap_photo_caption` was a clean document and the arm
  made it unclean. That is the one number in this table that is a document getting worse in the sense
  the user cares about.

## What this is not

This is **not** a landed patch. No engine change is in the tree: it was reverted in this run. What the
run bought is a measured refutation with a full-corpus byte census and a per-document before/after, which
is the only thing that stops the next run from spending a slot rebuilding the same 63 documents.

---

## 7. THIS IS THE THIRD REFUTATION OF THE SAME LEVER — the record, so it is not built a fourth time

The 20 Dec finding that named this arm (section 5c) did not know the arm had already been measured
twice. Both are in `FINDINGS/` and both say the same thing this run measured:

| when | the variant | measured | landed? |
|:--|:--|:--|:--|
| 15 Dec | the floored line as a **full line** | clears 3 LO refusals, **makes 6 Google ones** | no — `THE-FLOORED-LINE-ARM-CLEARS-THREE-LO-REFUSALS-AND-MAKES-SIX-GOOGLE-ONES-15DEC-fixer.md` |
| 16 Dec | the floor's **unit** corrected (twips → 240ths) | **improves 9, worsens 2** by 0.19 | no — `16DEC-THE-FLOORED-LINE-IS-A-FULL-LINE-IN-GOOGLE-AND-NEGATIVE-BEFORE-IS-REFUTED-16DEC-fixer.md` |
| 20 Dec (this run) | the floor at **one em** (`p2w.lineFloor=1`) | **9 worse, 11 refused, 6 better** of 63 changed | no — reverted in the run that made it |

Three variants, three trades. The lever is a page-count and line-box lever with no setting that
improves Google without costing another document, and each measurement cost a slot. **A fourth run
must not build a fourth variant without first answering what these three proved wrong** — which is
that the floored box is not a single constant, a single unit conversion, or a single em away from
correct, and that changing it moves page count on one document in six.
