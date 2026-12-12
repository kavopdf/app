# THE REWRITE RESERVE: right diagnosis, wrong shave — 300 goes 2→1 page in Google and the LibreOffice leg refuses it

**Run:** fixer, 12 Dec 2026, slot claimed 08:56 IST. **Engine measured:** tree `73963ce9cfcf57b9`
(unchanged at the end of this run — the change below was measured, refused by the gate, and reverted).

## What was tried

One change, in `DocxWriter.java` next to `int fitReserveTw = ...` (`p2w.fitreserve`, default 96):

```java
if (autoRewrote) fitReserveTw = Math.max(fitReserveTw, googleExtraTwSeen);
```

A page the rewrite already fired on has had `ctx.googleExtraTw` zeroed (line 2045) and, because
`if (!ctx.autoPage)` guards the two accumulation sites (`DocxWriter.java:5205`, `:6136`), the
excess is never re-accumulated. So the rewritten page is charged the writer's 1.15 em box on every
line while Google lays its own taller one, and the only reserve left to catch the difference is the
flat 96 tw (4.8 pt). The change makes the reserve the page's own measured Google excess, paid out of
the page's own gaps by the existing `shaveToFit()`.

## What it proved, measured on Google's own renderer

Every number below is a real Drive round trip: `upload` → `GOOGLEDRIVE_CREATE_FILE` with
`mimeType=application/vnd.google-apps.document` in the `KavoPDF-Verify` folder
`11-mkegjnnIOmVdO7c44nDSgxrw2qkWn6` → `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` to PDF → page count.

**Control.** `300_prescription_rx`, HEAD's `.docx`, **2 pages** on Google — the stored refusal
reproduces. Page 1 ends at 836.4 of 841.9 pt.

**The reserve is the lever, and 96 tw is far too small:**

| `-Dp2w.fitreserve` | model's written height | Google pages | page 1 ends at |
|--:|--:|--:|--:|
| 96 (default) | 16664 tw = 833.2 pt | **2** | 836.4 |
| 1040 (52 pt) | 15796 tw = 789.8 pt | **2** | 793.0 |
| 2000 | 14836 tw = 741.8 pt | **2** | 830.9 |
| 2400 (120 pt) | 14436 tw = 721.8 pt | **1** | 820.8 |
| the change (`googleExtraTwSeen` = 2751) | 14085 tw = 704.3 pt | **1** | 803.2 |

LibreOffice renders **all six** at one page, so only Google can tell these apart. Note 1040 still
gives 2 pages while page 1 ends at 793.0 — **the extra page is not simple bottom-of-page overflow**:
Google moves the last paragraph (its `w:before` is 1371 tw = 68.6 pt) as a whole, so the page must
end roughly 68.6 pt + two lines above the paper edge, not merely inside it.

**Also measured, and it does not work:** raising `AUTO_LINE_EM` (`-Dp2w.autoEm`) from 1.15 to
1.18, 1.22 and 1.28 on the same document leaves Google at **2 pages in all three**. The line-box
term alone is not the defect on this page.

## Why it was reverted — the gate said so, with numbers

The change moves **83 of 244** `word/document.xml` (all 244 `.docx` bytes differ only in
`docProps`). The LibreOffice leg was re-measured on the full corpus (243/243, `score-slice.py`,
`rank.py`), and `regress.py --check` **REFUSED**:

```
debt ratchet: 40 document(s) move the debt and are NOT justified in this commit
  18_centred_heading_left_body_txtpos   0.66 -> 60.96   DEEPENED
  21_form_labels_x60_values_x300_txtpos 1.49 -> 89.65   DEEPENED
  24_address_block_indents_txtpos       0.01 -> 86.12   DEEPENED
  31_times_body_arial_headings          4.28 -> 75.69   DEEPENED
  316_contract_with_schedules           2.60 -> 74.22   DEEPENED
  ... 35 more
REFUSED. This commit would land a regression or an unmeasured engine.
```

The cause is `shaveToFit()`, which takes the page's **largest** `w:before` — up to 137 pt here. On a
page whose largest gap is the top margin that translates the whole body upward and guarantees
displacement; the file's own comment at `DocxWriter.java:2356-2368` already says so for
`shaveLastGap()` vs `shaveToFit()`.

This is the **second** time this family has been measured and refused: `ATTEMPTS.json` records
2026-12-11 17:21 reverted — "judged a rewritten page on its own height (judgedExtraTw=0 when
autoRewrote) instead of the stale googleExtraTwSeen, and paid GOOGLE_UNDERCOUNT_TW out of the last
body gap". My arm differs in which number it pays (the page's own excess, not a constant) and the
outcome is the same: **the reserve is the right size, the shave is the wrong subject.**

## What this settles, and what the next run should do

* **Settled:** a rewritten page's missing reserve is worth up to 137 pt and the flat 96 tw cannot
  catch it. `-Dp2w.fitreserve` alone is a one-document lever: 2400 fixes `300` and would move every
  page within 120 pt of the paper.
* **Settled:** `-Dp2w.autoEm` 1.18/1.22/1.28 does **not** fix `300` on Google.
* **Settled:** the shave must not be `shaveToFit()` on these pages — it moves the body and 40
  documents deepen the debt.
* **Open, and this is the next attempt:** pay the same reserve out of a subject that cannot displace
  the body — `shaveLastGap()` (the last paragraph's own absolute gap), or by writing the reserve as
  a smaller `w:pgMar/@w:bottom` on the rewritten page so the flow is not re-laid at all. The number
  to hit is 2400 tw on `300_prescription_rx`; anything below it is measured to stay at 2 pages.
* **Tried second, and it returns 0 — do not rebuild it blind:** paying the reserve through
  `shaveLastGap(pg, wantLast)` on the same page pays **nothing**. Instrumented at
  `-Dp2w.debugFlow=1`: `autoRewrote=true extra=2751 fitReserve=96 written=16664 budget=16836`, so
  `wantLast = 16664 − (16836 − 2751) = 2579`, and `shaveLastGap` returned **0**. The reason is that
  it reads the **last** `w:before` on the page (`DocxWriter.java:966-978`) and this page's last
  paragraph is the trailing shape-carrier — `<w:p>` with `w:before="0" w:line="1" w:lineRule="exact"`
  — so `val == 0` and it exits. The footer's real gap (1371 tw = 68.6 pt) is the **last non-zero**
  `w:before`, one paragraph earlier. Any next attempt has to say which gap it means; the helper's
  "last gap" is not the footer on a page that ends with a carrier paragraph.
* The 21 Google refusals, measured 12 Dec 00:42–01:01 on `73963ce9cfcf57b9`, are 18 documents of
  `source=1 → Google=2` plus `59_landscape_mixed_portrait` (2→3), `041122-Account_Opening_Form`
  (9→12), `Account_Opening_Form_Fillable_filled` (9→12) and `Prakashan_Print_Fidelity_Handbook`
  (10→13). LibreOffice refuses 7.

## Reproducing the Google measurement without a corpus upload

The documented single-document path works end to end on this pod and costs four calls:
`cp <docx> /scratch/output/` → `upload(toolkit="googledrive", tool_slug="GOOGLEDRIVE_CREATE_FILE",
path=<that file>)` → `GOOGLEDRIVE_CREATE_FILE(mimeType="application/vnd.google-apps.document",
parents=["11-mkegjnnIOmVdO7c44nDSgxrw2qkWn6"], file_to_upload={name,mimetype,s3key})` →
`GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(mimeType="application/pdf")` → count pages in
`artifacts[0].workspace_path`. Every Google number in this finding came from that loop.
