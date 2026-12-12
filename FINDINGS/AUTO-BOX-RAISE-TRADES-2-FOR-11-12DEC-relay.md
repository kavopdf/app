# The auto box raise trades 2 refusals for 11 - measured on all 185 auto-construct documents

12 Dec 2026 · relay slot, claim 20:22 IST (a claim that never beat, released by the 45-minute rule)
· engine in the tree `30b5fab92ee3657c` · **Stage A**: Google refused **20** of 244, LibreOffice
refused **7** of 244.

Row taken: `[page-count] 363_warranty_card` (pending row 238). Two attempts, both measured on the
full corpus and on every document whose bytes moved, through Drive. **Neither landed.**

## What the numbers are

`363_warranty_card` is 1 page in the source, **1 page in LibreOffice**, **2 pages in Google**. The
engine's own model, at HEAD:

    AUTOSCOPE box=0 cellGrow=1035 total=0
    AUTOPAGE exact=15681 google=18666 extra=2985 budget=16836 auto=16465
    FLOW page=1 flowTw=15862 budgetTw=16836 overTw=-974

The writer knows Google overruns it by 1830 twips and rewrites the page into the auto construct. It
still answers two pages. The surplus is 16 words on Google's page 2 - an overflow, not a break.

## The sweep that found the lever, per document, through Drive

`-Dp2w.autoEm=N` (the box the auto construct takes out of `w:before`), 363, one Drive round trip each:

| box | Google pages |
|---:|:--|
| 1.15 (HEAD) | **2** - 145 of 161 words on page 1, page 1 ends y 438.4 |
| 1.30 | **2** |
| 1.45 | **1** - 161 of 161 words, content y 41.3 .. 815.4 against the source's 50.1 .. 785.5 |
| 1.60 | **1** |
| 1.75 | **1** |

So the lever is real and the threshold is between 1.30 and 1.45. The same sweep on 390, 330, 341
moved nothing at 1.75, because their auto construct covers one or two paragraphs of the page.

## Attempt 1 - the box raised on the whole corpus. 2 fixed, 11 broken.

All 244 documents converted at `-Dp2w.autoEm=1.45`; 185 of them differ in `word/document.xml`
(the auto-construct set, matching the 185 the 06:55 run counted); all 185 rendered through Drive
(`GOOGLEDRIVE_UPLOAD_FROM_URL` straight to a Google Doc, exported, page-counted), 0 failures.

| | |
|---|---|
| fixed (was refused, now the right count) | **2** - `363_warranty_card` 1, `59_landscape_mixed_portrait` 2 |
| broken (was right, now one page more) | **11** - `05_round_company_seal_curved_text`, `305_vaccination_certificate`, `312_affidavit_stamp_paper`, `352_certificate_ornate_border`, `361_product_catalogue_grid`, `370_offer_letter`, `371_experience_certificate`, `52_one_cm_margin_wide_body`, `60_page_border`, `80_gstin_pan_cin_ifsc_table`, `academic-paper-ieee-2col-abstract` |
| still refused | 15 |

Net **-9**. Not landable: a document gets worse. This is the same trade the 06:55 run measured at
1.30 (9 fixed, 2 broken), so the trade is not a property of the value - it is a property of the lever.

## Attempt 2 - the box raised only where the paragraph can pay it. The same 2 for the same 12.

Hypothesis: the breakage is the floor. When `before + line < box` the remainder floors at zero and
the pitch moves into `w:line`, and Google then lays that line at `(w:line/240) * r * size` - 6.7
percent taller at 10 pt on a 1.277-em face. So the box was raised to 1.45 **only** for a paragraph
whose own `before + line` covers it, leaving every other paragraph byte-identical to HEAD.

Result over the same 185 documents: **2 fixed, 12 broken** - the 11 above plus
`product-catalogue-code-left-price-right`. The scoping changed nothing.

## Why it failed, in one line

**The box does not decide the page - the rewrite does.** `370_offer_letter`'s XML at HEAD is the auto
construct (`w:line="240" w:lineRule="auto"`, before 124/320/94/290...); in the patched build it is
the exact construct (`w:line="13" w:lineRule="exact"`, before 287/515/289/518...) - the auto rewrite
was **abandoned and the exact bytes restored**. A bigger box makes the rewritten page's own sum
legitimately shorter, and the abandon guard reads that as "the rewrite paid nothing":

```java
if (pinnedOnlyRewrite && autoTw <= writtenTw && gaveTw <= 0) {
    pg.setLength(0); pg.append(exactXmlBefore); ...
```

The guard was added on a real measurement (`76_devanagari_table` went 12.47 -> 58.83 on the
LibreOffice leg when a rewrite paid nothing). It cannot tell "shorter because the box is truthful"
from "shorter because nothing was paid", and until it can, **no value of `AUTO_LINE_EM` can be
landed** - raising it fixes the pages where the rewrite survives and reverts the rewrite on the pages
where it does not.

## What the next run should do

1. **Fix the guard, not the box.** The question the guard asks is "does the auto page describe a
   taller page than the exact page it replaced", and with a raised box the honest answer is no for a
   page that fits. The discriminator that would work is the one the guard's own comment already uses
   for `76`: whether the rewrite moved the LibreOffice share@5. Compute the page's two heights with
   the same box, or compare the emitted bytes' own geometry, not `spacingTw` across two constructs.
2. Only then re-run this sweep. `363_warranty_card` is a **proven 2 -> 1** at 1.45 and
   `59_landscape_mixed_portrait` a proven 3 -> 2; both are reproducible in one Drive round trip each.
3. Do not re-run the corpus-wide box sweep: it is done, twice, with the same answer.

## Instrument notes

* The Drive route that works on this pod, no platform `upload` call: put the `.docx` on a branch,
  `GOOGLEDRIVE_UPLOAD_FROM_URL(mime_type="application/vnd.google-apps.document")` converts it
  straight to a Doc, then `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` to PDF. 185 documents, 2
  `run_program` calls at concurrency 10, 0 failures. The only errors were 3 `workspace_path` reads
  that needed one retry.
* `-Dp2w.debugFlow=1` prints `AUTOPAGE exact= google= extra= budget= auto=` for every page the model
  rewrites - that line is how the model's own view of Google's height is read without a render.
* The evidence files: `exp/12dec/` on branch `exp/12dec-relay` (control + variants + the 185 docx of
  each build). The renders are not kept - they cost 65 MB a build and the page counts are in the
  attempt records.
