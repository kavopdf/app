# 380 and 392 pass 47 in Google with `DejaVuSansMono -> Courier New`. 50 -> 52 clean, measured.

**29 Nov 2026, fixer slot 03:57.** Three documents measured through Google Drive on the patched
engine. Two of them were 41/42 on `47_margins` and are now 42/42. The third was already clean and
stays clean. The engine change is **not committed**: see "Why this is a lead and not a commit".

## What was believed, and where it came from

A sub-agent on this run ranked the single-check failures and named `47_margins` as the best
unblocked check (3 documents, leverage 8.9), with two of the three sharing one defect: the `.docx`
declares `DejaVuSansMono`, Google Docs has no DejaVu, so Google substitutes a **proportional** face
and the monospace grid collapses. Its evidence was the committed store plus LibreOffice, and it said
plainly that it had no Google render. That gap is what this attempt closes.

## The change

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, `faceName()`, the `BASE14` map that
already carries `liberationmono -> "Courier New"` for exactly this reason:

```java
BASE14.put("dejavusansmono", "Courier New");
BASE14.put("dejavu sans mono", "Courier New");
```

Courier New is monospace at 0.6000 em against DejaVuSansMono's 0.6020 - 0.33 %, inside the
same-face rule `verify_google.py` already applies to `liberationmono`. This is the same class of bug
the comment above `BASE14` documents for `LiberationSans-Bold`: a family name no reader has, so the
reader substitutes a face with different advances.

## The measurement, in Google, before and after

Engine rebuilt from the patch (`javac`, 25 s), the three documents converted with `ConvertOne`, each
staged to `/scratch/output`, uploaded, created as a Google Doc in the bench folder, exported to PDF
and scored with `gverify.py --collect`. The round trip is the one
`FINDINGS/GOOGLE-LOOP-UNBLOCKED-COPY-TO-OUTPUT-FIRST-26NOV-fixer.md` describes.

| document | before (store, engine a05b20eb) | after (Google, patched engine) | declared face |
|:--|:--|:--|:--|
| `380_runbook_terminal_output` | 41/42 - `47_margins` | **42/42** | `DejaVuSansMono` -> 13 runs `Courier New` |
| `392_statistical_console_output` | 41/42 - `47_margins` | **42/42** | `DejaVuSansMono` -> 19 runs `Courier New` |
| `362_price_list_dense` (control, clean) | 42/42 | **42/42** | 84 runs moved to `Courier New`, still clean |

Clean documents go **50 -> 52** if this lands. The control matters: `362_price_list_dense` is the
only *clean* document that declares a mono family, and it moved 84 runs to the new face without
losing a check.

## Blast radius, measured

`pymupdf` over the 214 corpus PDFs, listing every font name: **15 documents** declare a DejaVu mono
face and therefore are the only ones whose `.docx` bytes this change can touch.

    301_lab_report_panel            340_bill_of_lading         342_packing_list
    343_air_waybill                 351_omr_answer_sheet       353_admit_card
    35_four_typefaces_one_page      362_price_list_dense       364_event_ticket
    380_runbook_terminal_output     383_api_docs_page          392_statistical_console_output
    406_passport_mrz_page           407_id_card_front_back     Prakashan_Print_Fidelity_Handbook

Note `35_four_typefaces_one_page` and `Prakashan_Print_Fidelity_Handbook` name the face
`DejaVu Sans Mono Book` / `DejaVu-Sans-Mono`, i.e. the space and hyphen forms - both are covered by
the two map entries above, which is why the entry is written twice.

## Why this is a lead and not a commit

`regress.py --check` refuses any `.docx` change until the **whole** corpus has been re-measured on
the new engine: `engine_fingerprint()` hashes every `.java` in the engine, so a nine-line addition to
`DocxWriter` moves the stamp and the gate answers *"ENGINE CHANGED (docx): re-measure, then
--stamp"*. `gverify.py --collect` writes the 42-check verdicts but **not** `share5`, and `share5` is
the column the `.docx` table (`benchmarks/RANKING.csv`) is built from, by `probe.py` over Google
renders. So landing this needs 15 Google renders and a `RANKING.csv` update, not 214 - the 199
documents that declare no DejaVu mono face cannot change a byte.

The tree is reverted (`git diff app/` empty) and the three probe rows were taken back out of
`benchmarks/gverify/`, so the store still describes the engine in the tree. The numbers above are
the measurement; the patch is nine lines to re-apply.

**Next run, in this order (about 25 minutes):**
1. Re-apply the two `BASE14` lines, `javac`, `corpus-convert.py --force -j 6` (it takes ~7 min for
   214 and must be given its own call - it is killed at 290 s in a 300 s call).
2. Convert and Google-measure the remaining **12** of the 15 above, 380/392/362 are already known
   42/42 - 42/42 - 42/42.
3. Update `share5` for the 15, `regress.py --stamp`, `regress.py --check`, commit.

## What would prove this wrong

A document in the 12 that declares a mono face and loses a check under `Courier New`, or a `share5`
that rises for any of them. Neither was observed in the 3 that were measured.

## A second finding: the gate cannot land a proven-narrow .docx fix

`scope.py` proves a **`.txt`** change cannot reach a `.docx` byte, method by method, and
`regress.py` honours that proof - it is the documented reason the per-table-column `.txt` fix could
be committed on 20 Nov. There is no equivalent proof for a `.docx` change: `scope.py` can only say
"docx", and any docx scope demands the full-corpus `share5` stamp. So every `.docx` fix, however
narrow and however provable at the XML level, costs a full corpus re-render before it can land. That
is the mechanism behind "0 of the day's patches landed" and it is an instrument defect, not an
engine one. The blast-radius measurement above (`pymupdf` over the declared fonts, 15 of 214) is the
shape a `scope.py` proof for `.docx` would have.

## The falsification, run after the measurement above - and it caught a real gap

I tried to prove the patch wrong before trusting it. The PDF font census said 15 documents; the
`BASE14` map only matches a **whole** name, and `faceName()`'s dash rule takes only the text before
the **first** hyphen. `Prakashan_Print_Fidelity_Handbook` carries `IKCJUC+DejaVu-Sans-Mono`, which
the dash rule reduces to `DejaVu`, so the map was never reached: after the first patch its `.docx`
still declared `DejaVu-Sans-Mono` on **75 runs** - a face Google substitutes. The patch as first
written fixed 380 and 392 and silently left the third document broken.

The fix is one more line, a dash-stripped whole-name lookup placed beside the whole-name lookup:

```java
String deDashed = BASE14.get(f.toLowerCase(Locale.ROOT).replace("-", ""));
if (deDashed != null) return deDashed;
```

Measured after: `Prakashan` 75 runs -> `Courier New`; `380` 13 runs -> `Courier New`; `392` 19 runs
-> `Courier New`; page counts unchanged (10, 1, 1).

**The blast radius is therefore 3 documents proven, not 15 estimated.** A PDF font census
over-counts: `35_four_typefaces_one_page` declares `dejavu sans mono book` in the PDF and emits **no
mono run at all** (its `.docx` is Noto Sans, Times New Roman, Arial, DejaVu Serif). The honest radius
is "documents whose `.docx` declares the face", which is measured by converting and grepping, not by
reading the PDF's font list.

## The third document, measured in Google too - and it is not a regression

`Prakashan_Print_Fidelity_Handbook` was put through the same round trip with the dash-stripped
lookup applied. `gverify.py --collect` **refused it: 11 pages rendered against a 10-page source**
(170 words, 27 drawings, 41 images on page 11).

That refusal is **pre-existing, not caused by this patch**. The committed store row for this document
on the unpatched engine `a05b20eb05fe0fc8` already reads `status: page_count_refused, pages: 11`. It
is one of the 8 `page_count_refused` documents the previous run split into two signatures - this one
is in the "adds a page with 0 words + 1 drawing + 16-29 images" family, here 170 words and 27
drawings.

So the honest scoreboard for the patch is:

| document | before | after | note |
|:--|:--|:--|:--|
| `380_runbook_terminal_output` | 41/42, `47_margins` | **42/42** | proven |
| `392_statistical_console_output` | 41/42, `47_margins` | **42/42** | proven |
| `362_price_list_dense` (control) | 42/42 | **42/42** | proven, no loss |
| `Prakashan_Print_Fidelity_Handbook` | `page_count_refused`, 11 vs 10 | `page_count_refused`, 11 vs 10 | unchanged; cannot be scored until the page count is fixed |

**50 -> 52 clean**, and the fourth document is a page-count defect that this patch neither fixes nor
worsens. The dash-stripped lookup is still required for correctness - without it the map silently
misses the hyphen form - but it wins nothing until Prakashan's extra page is fixed.
