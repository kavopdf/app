# 18_displacement, attempt 99: the spacer's exact line declared at Google's 2.65 pt floor knee

31 Dec 2026 · fixer run (slot 17:00 IST) · built, converted, measured in Google on 20 of the 119
documents it moved · **REFUTED as landable, REVERTED**

## 1. What was known before this attempt

Attempt 94 (31 Dec, same day) rendered a synthetic probe in Google and measured the law the
engine's spacer model gets wrong:

    Google charges an exact line box at   max(2.65 pt, 2.29 x declared pt)
      line 69 tw -> 7.59 pt     line 47 tw -> 5.17 pt     line 1 tw -> 2.65 pt

`DocxWriter.java:10433` (and the SPACER_SPEND_FRAC = 0.70 block at `:10522`) carries the old law
`2.5873 * max(L/240, 0.06) pt` - 21.6 % of the declaration, **10x low**. So a spacer today is
charged

    before (0.7G, honoured 1:1) + 2.29 x line (0.3G) = 0.7G + 0.687G = 1.387G

i.e. 39 % more than the gap G the page drew, on every document that has a table spacer.

## 2. The change (one expression, one constant)

The gap is delivered most exactly when the declared line sits at the floor's knee. Let the
declared line be x and the rest of the gap go to `w:before`:

    Google charge - G  =  max(2.65, 2.29x) - x
    x <= 23 tw (1.15 pt):  2.65 - x          -> minimum +1.5 pt at x = 23 tw
    x >= 23 tw:            1.29x             -> grows

23 twips is the largest declaration Google still charges at its 2.65 pt floor.

    private static final int SPACER_LINE_KNEE_TW = 23;      // DocxWriter.java, by SPACER_FOLD_MIN_TW
    ...
    if (foldLine > SPACER_LINE_KNEE_TW && spacerTw > SPACER_LINE_KNEE_TW) {
        foldLine = SPACER_LINE_KNEE_TW;
        foldBefore = spacerTw - foldLine;
    }

`before + line` still equals `spacerTw` to the twip, so a reader that honours the declaration
(LibreOffice, Word) lays the byte-identical page: the change is **LibreOffice-neutral by
construction**.

## 3. Build and measurement

* engine `a6f07d1f32c9e7ec`, built in 8 s; corpus converted 244/244 in 4.6 min
* **119 of 244** `word/document.xml` moved
* release `p2w-att99-spacerknee-31dec`, suffixes `att99knee1`, `att99knee2`
* **20 of the 119 measured in Google** (10 per call, 3.5 min per 10) before the run's clock ran out

| document | before | after | delta |
|---|---:|---:|---|
| `68_journal_wide_table_spanning` | 40/42 | **42/42** | **CLEAN** (-18_displacement, -59_shape_anchor; med_dy 54.9 -> 1.0) |
| `390_wide_data_appendix` | 44/47 | 43/47 | **+59_shape_anchor** (med_dy 11.1 -> 7.0) |
| `374_org_chart` | 41/42 | 40/42 | **+59_shape_anchor** |
| 17 others | same | same | median dy fell on 8 (373 22.2->10.7, 36 9.2->5.6, 56 13.4->-1.3, 80 33.0->28.6, 600 97.8->94.7, 30 1.3->0.7, boq 16.7->14.3) |

## 4. Why it is refused

Two documents got worse (`59_shape_anchor`), so `regress.py --check` would refuse. It is the same
rock attempt 90 hit on `306_clinical_protocol_synopsis`, and attempt 94's sub-agent searched 26
numeric and 13 boolean features and found **no docx-visible or source-visible predicate** that
separates the documents that lose `59_shape_anchor` under a spacer shift from those that keep it:
the loser depends on a per-run Google dy, not on a byte. So the family cannot be scoped from the
.docx.

## 5. What this run did add to the record

* The 2.65 pt knee is the **most accurate dose** in the spacer family: it cuts Google's
  over-charge from 0.387G to a constant +1.5 pt while leaving LibreOffice untouched.
* It is a **measured gain on 68_journal_wide_table_spanning** (two checks cleared, med_dy 54.9 ->
  1.0), the first document in this family to go clean from the spacer term alone.
* The refutation is now precise: the blocker is not the dose (attempt 90 tried 1 twip, this tried
  23) but `59_shape_anchor`, which no predicate predicts.

## 6. State after the revert

engine `7e2fef3ec862abd5`, corpus reconverted 244/244, store restored (`benchmarks/gverify`,
`benchmarks/gverify-lo`), `regress.py --check` **PASS**, Google clean **45** of 244, LibreOffice
clean 79, refused 0/0 on both renderers.
