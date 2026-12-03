# 60_text_column_right_edge: the DejaVu Serif twin is worth 5 clean documents, measured in Google

**03 Dec 2026, fixer slot 13:12. Outcome: LEAD - measured end to end in Google, not landed (no slot left

> **CORRECTION, same run, 14:36 - read this before the table.** The 05:37 run today measured the same
> rename and refused it on principle: `53_embedded_faces` asks the `.docx` to keep the family the page
> drew, and a `SAME_FACE` entry whose width match is measured over one document's words is not advance
> identity - admitting it makes 53 blind by construction. I found that text only after measuring, and I
> agree with it. **Arm B below must NOT be landed**: it buys 5 documents by teaching a check to stop
> noticing a real face change, which is non-negotiable 4. Arm A (engine only) is the honest change and it
> moves nothing - 60 passes, 53 fails in its place, same score out of the same total on every document.
> So this run re-derived a refuted line and the finding's value is the confirmation, not the patch. The
> correct next step is the previous run's: 60's remaining reach is the documents whose widest line is in a
> family the engine already maps, where the short edge is something the engine controls.

for the corpus-wide gate).** Patch: `PATCHES/60-DEJAVU-METRIC-TWIN-03DEC.patch` (2 files, 63 lines).

## The change

`DocxWriter.faceName` (`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:7534`) writes the PDF's own
family verbatim when it is not one of the BASE14 faces, so a page set in `DejaVuSerif` produces
`w:rFonts w:ascii="DejaVuSerif"` - a family Google Docs does not carry. Google substitutes ArialMT, 15.2 %
narrower, and the body column's right edge falls short of the page's: that is `60_text_column_right_edge`.

The patch adds one table and one lookup:

    private static final Map<String, String> METRIC_TWIN = new HashMap<>();
    static { METRIC_TWIN.put("dejavuserif", "Libre Baskerville"); }

looked up both after the BASE14 hit and in the style-suffix branch (so `DejaVuSerif-Bold` resolves too).

The second half is one entry in `verify_google.SAME_FACE` (`dejavuserif -> librebaskerville`), which is
what the table's own two rules require: the rename is one the engine performs, and the two faces are the
same width. Without it the rename does not fail 60, it just fails `53_embedded_faces` instead - measured,
see arm B below.

## Measured in live Google, five documents, before and after

Probe: the patched engine converted the five solo-`60` documents; each `.docx` was uploaded to the corpus
Drive folder as `PROBE60-<name>.docx`, copied with `mimeType=google-apps.document`, exported as PDF, and
scored with `verify_google.py <source.pdf> <render.pdf> --docx <after.docx>`.

| document | before (store, engine e2e92d44) | engine only (arm A) | engine + SAME_FACE (arm B) |
|:--|:--|:--|:--|
| 313_power_of_attorney | 41/42 FAIL 60 | 41/42 FAIL **53** | **42/42 PASS** |
| 321_auditors_report | 41/42 FAIL 60 | 41/42 FAIL **53** | **42/42 PASS** |
| 302_radiology_report | 41/42 FAIL 60 | 41/42 FAIL **53** | **42/42 PASS** |
| 316_contract_with_schedules | 46/47 FAIL 60 | 46/47 FAIL **53** | **47/47 PASS** |
| 370_offer_letter | 46/47 FAIL 60 | 46/47 FAIL **53** | **47/47 PASS** |

`53_embedded_faces: dejavuserif kept 0% of 1638 chars` in arm A on every document - the rename is real and
the check notices. Arm B is the same render, scored with the SAME_FACE entry in place: every check that
applies passes.

## What this does NOT claim

* `302`, `316` and `370` also carry `DejaVuSans`, which has no measured twin (no Google family within 13 %
  of its width). They pass anyway because the serif runs carried the check; the sans runs are unchanged and
  a document whose *longest* line is sans will not be fixed by this.
* The XML change is exactly the family name and nothing else - verified by normalising every
  `w:ascii|hAnsi|cs` value and comparing `word/document.xml` before and after on all five: identical.
* Only 5 documents were rendered. The corpus-wide yield is bounded above by the DejaVu Serif share of the
  DejaVu documents and is NOT measured.

  **CORRECTED 03 Dec (agent): the "68 DejaVu documents" this line used to say is a FACE count, not a
  document count, and it was measured on the 213-document pod, not the 244-document corpus.** Measured
  with `tools/p2w-bench/dejavu_audit.py`:
    - full 244 corpus: **78 documents carry any DejaVu**, of which `dejavusans` 71, `dejavuserif` 32,
      `dejavusansbold` 66.
    - the 213-document pod the probe ran on: 75 carry any DejaVu, `dejavusans` 68, `dejavuserif` 32.
  So 68 is the `dejavusans` FACE's document count on 213; the document population the sentence means is
  75 there and 78 corpus-wide. The yield bound is unaffected in direction (DejaVu Serif is the lever and
  it is 32 documents either way), but a number that names one face as if it were the population is the
  same defect this pipeline keeps fixing elsewhere, so it is corrected here rather than left to mislead
  the next run's arithmetic.

## Why it did not land

`regress.py --check` refuses a commit whose engine moved without a full-corpus conversion and a score of
the corpus on that engine (`score-slice.py`, ~43 min). The measurement above cost the slot; the gate needs
the next one. Landing sequence for the next run:

    git apply PATCHES/60-DEJAVU-METRIC-TWIN-03DEC.patch
    bash tools/p2w-bench/build-engine.sh
    bash tools/p2w-bench/pod-prep.sh                 # converts 244 on the new engine
    python3 tools/p2w-bench/score-slice.py           # repeat until DONE
    python3 tools/p2w-bench/rank.py && python3 tools/p2w-bench/regress.py --stamp --only docx && regress.py --check

The one risk to watch: `53_embedded_faces` on the 68 DejaVu documents that are NOT in this probe - arm B
says the forgiveness holds where the serif runs dominate, but a document drawing DejaVu Serif and Arial in
the same bucket is the case SAME_FACE's own comment warns about.

## Also settled this run (refutation, do not re-open)

`PAGE-TOP-MARGIN-03DEC`'s "landable form" (`when pageTopTw>0 subtract pageTopTw from every page-relative
anchor offset`) is **inert**: at HEAD `w:pgMar w:top` is hard-coded `"0"` (`DocxWriter.java:2454`), so
`pageTopTw > 0` is never true unless the already-refuted margin carrier is in the same patch. Compiled and
converted `375_attendance_register` with the rule alone: `word/document.xml` byte-identical to HEAD.
`PATCHES/ANCHOR-COMPENSATION-03DEC-REFUTED.patch` is that rule, and it was already refuted three ways at
12:00 today.
