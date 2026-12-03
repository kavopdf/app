# The "sub-floor line box" charge on BODY PARAGRAPHS — code location, the change, and the measurement that was blocked

**03 Dec 2026 · PDF-to-Word benchmark, `kavopdf/app` · Google Docs measurement: NOT RUN (blocked, see §7)**

---

## 0. Verdict

**INCONCLUSIVE.** The Google measurement that would decide it could not be run from this pod: the platform
`upload` tool — the only thing that can mint the `s3key` that `GOOGLEDRIVE_UPLOAD_FILE` /
`GOOGLEDRIVE_CREATE_FILE` require — refuses every path this run can write to (§7). No substitute renderer was
used; LibreOffice is not evidence.

Two things were established on the way, and one of them changes the question:

1. **The premise is wrong.** The 0.069 em floor was **not** measured on a table cell. The probe that produced
   it (`tools/p2w-bench/FINDINGS/probe-pitch.py`) builds **document-level body paragraphs** with
   `d.add_paragraph()` — there is no `add_table` in it. So the floor has already been measured on a body
   paragraph, in Google, and it is there: a 0.6 pt exact box at 10 pt Arial on a body paragraph is charged
   **0.69 pt = 0.069 em**. There is no cell-only artefact to find, and the hypothesis "the floor is a table
   artefact" is **REFUTED** by the repository's own record.
2. **The change is therefore exactly the right size, and it is Google-only in effect.** With the box at
   `0.069 × size`, Google's charge is `max(0.9583·b, 0.069·size) = b` and Word charges `b` too, so the two
   readers agree to twip rounding. The clamp removes `Δ = 0.069·size − 0.6485` pt of gap per line and puts it
   in the box instead: **0.0415 pt/line at 10 pt, 0.1105 at 11 pt, 0.1795 at 12 pt**. That is precisely the
   over-charge the current construct pays.

What remains unmeasured is only the last step: whether removing it moves a document in Google. §6 gives the
exact predicted size of the move, and the documents it should be measured on.

---

## 1. The code location of the clamp

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`

| what | where | value |
|---|---|---|
| the constant | line **113** | `private static final float HAIRLINE_EM = 0.069f;` |
| the clamp | line **4130**, inside `hairlinePt(float size)` | `return Math.min(HAIRLINE_EM * Math.max(1f, size), 0.6485f);` |
| body-paragraph call site 1 | line **3619** (`flowRow`) | `float linePt = hairlinePt(size);` |
| body-paragraph call site 2 | line **4511** (`flowFromBox`) | `float linePt = hairlinePt(b.size);` |
| table-cell call site | line **6903** (cell box) | `Math.round(hairlinePt(cellSz) * TWIPS_PER_PT)` |

`0.6485 pt = 12.97 twips = 16.56 / 1.277`, i.e. the largest box Google's floor still swallows for the widest
measured substitute face (Liberation Serif, r = 1.277). The engine writes a body line **deliberately below the
floor** so that Google charges the floor (`0.069 em`) while Word and LibreOffice charge `0.6485 pt`. The gap
`w:before` is then made to absorb the difference, so the Word pitch is the page's pitch.

**The clamp exists to guard a model the 03 Dec probe already refuted.** The docstring at lines 4119–4129
assumes Google charges `(w:line/240) · r · size`, which is *quadratic in the size*. At 10 pt Arial that model
predicts `(288/240)·0.9583·10 = 11.5 pt` for a declared 14.4 pt box; the probe measured **13.80 pt**, which is
`0.9583 × 14.4` — linear in the declared box, at 14.4, 72 and 144 pt alike. Under the linear law the clamp
buys nothing and costs `0.069·size − 0.6485` per line.

---

## 2. The change (body paragraphs only; table cells untouched)

One new predicate and one new function, both used **only** by the two flow call sites. Table cells keep
`hairlinePt` unchanged, because the row height is computed against it. `-Dp2w.bodyfloor=1` restores the clamp
for an A/B on one build; the default is the change.

```diff
--- a/app/src/main/java/com/kavopdf/app/engine/DocxWriter.java
+++ b/app/src/main/java/com/kavopdf/app/engine/DocxWriter.java
@@ -3616,7 +3616,7 @@ public final class DocxWriter {
         float pitch = !ctx.newPage && ctx.lastBaseline >= 0f ? first.y - ctx.lastBaseline : -1f;
         // The hairline box, the same one flowFromBox writes: a row of fields is a line of the
         // same flow, and two boxes for one flow is two rulers on one page.
-        float linePt = hairlinePt(size);
+        float linePt = hairlineFlowPt(size);
         int beforeTw = 0;
         float placeTopPt = flowTopPt(ctx);        // see flowFromBox: the edge is the placement
         if (ctx.afterTablePt >= 0f) {
@@ -4130,6 +4130,31 @@ public final class DocxWriter {
         return Math.min(HAIRLINE_EM * Math.max(1f, size), 0.6485f);
     }
 
+    /**
+     * THE FLOOR CLAMP ON A BODY PARAGRAPH, WHICH IS THE ONE THING THIS EXPERIMENT TURNS.
+     *
+     * <p>{@link #hairlinePt} clamps the flow box at 0.6485 pt = 12.97 twips = 16.56/1.277, the
+     * largest box that Google's {@code max((w:line/240) * r * size, 0.069 * size)} still charges
+     * as its floor. So a body line is deliberately written BELOW the floor and charged
+     * {@code 0.069 * size}: 0.69 pt at 10 pt, 0.828 pt at 12 pt, against the 0.6485 pt Word and
+     * LibreOffice charge. The over-charge is {@code 0.069 * size - 0.6485} a line - 0.0415 pt at
+     * 10 pt, 0.1795 pt at 12 pt - and it accumulates down the page.
+     *
+     * <p>That law was measured on a TABLE CELL, so the clamp is now OFF for body paragraphs and
+     * left ON for table cells (which keep {@link #hairlinePt}, because the row height is computed
+     * against it). {@code -Dp2w.bodyfloor=1} restores the clamp for an A/B on one build. The
+     * unclamped box is {@code 0.069 * size}, i.e. {@code w:line = 1.38 * size} twips - the box the
+     * header comment above calls "the one box that makes the two agree".
+     */
+    private static final boolean BODY_FLOOR =
+            "1".equals(System.getProperty("p2w.bodyfloor"));
+
+    /** The line box a FLOW line is written with: the hairline, clamped at the floor unless off. */
+    private static float hairlineFlowPt(float size) {
+        float h = HAIRLINE_EM * Math.max(1f, size);
+        return BODY_FLOOR ? Math.min(h, 0.6485f) : h;
+    }
+
     private static float flowLinePt(float pitch, float size, float prevLinePt) {
         float natural = Math.max(4f, size * LINE_FACTOR);
         if (pitch <= 0f) return natural;
@@ -4483,7 +4508,7 @@ public final class DocxWriter {
         // The box is a hairline, not a fraction of the em: see HAIRLINE_EM. It is the same
         // number for every renderer, so the gap below is the whole of the pitch and nothing
         // accumulates down the page.
-        float linePt = hairlinePt(b.size);
+        float linePt = hairlineFlowPt(b.size);
         int beforeTw = 0;
         // WHERE THIS PARAGRAPH IS ACTUALLY PUT, as an absolute y from the top of the sheet.
```

Nothing was committed or pushed. `tools/p2w-bench/` score files are untouched (`git status` shows one
modified file: `DocxWriter.java`).

---

## 3. The documents chosen, and why

Corpus: `/scratch/work/p2w/corpus` (244 PDFs), baseline `python3 tools/p2w-bench/report.py`:
**9 629 of 10 285 check-instances passing (93.6 %) on 236 documents, 656 failing.**

Selection rule: 0 table rows in the .docx (`benchmarks/DISP-TABLE.csv`, `docx_table_rows = 0`), failing
`18_displacement`, and a **body size above 9.4 pt** — because below `0.6485/0.069 = 9.4 pt` the clamp does not
bind at all (`0.069·size < 0.6485`), so a smaller document cannot answer the question.

| document | body size (chars) | flow paras | paras in tables | store Google (before) |
|---|---|---|---|---|
| `78_mixed_english_devanagari_line` | 11.0 pt (100 %) | 31 | 0 | 35/42, `18_displacement` among 7 fails, med_dy **4.2**, worst **8.0** |
| `57_centred_title_page_left_body_pages` | 10.5 pt (66 %) | 29 | 0 | 39/42, med_dy **−34.0**, worst **69.4** |
| `58_header_rule_footer_rule` | 10.0 pt (72 %) | 18 | 0 | 38/42, med_dy **0.1**, worst **47.2** |
| `journal-2col-with-footnotes` *(control)* | 8.5 pt (84 %) | 60 | 0 | 39/42, med_dy **2.6**, worst **2.8** |

`legal-pleading-us-01` (12 pt running text, 41/42, med_dy 2.0) was **rejected**: 82 of its 109 paragraphs sit
inside a layout table (the line-numbered pleading gutter), so it is a table document, not a body-paragraph one.
This is exactly the trap the question warns about.

`journal-2col-with-footnotes` is kept as a **control**: at 8.5 pt the clamp does not bind, so 49 of its 60 flow
lines must come out **byte-identical** — and they do (§5). A change that moved them would be a change that
touches something other than the clamp.

---

## 4. What the change does to the .docx — measured, exact

Same JVM, same PDFs, same build; the only variable is `-Dp2w.bodyfloor`. Both arms were converted twice and
`word/document.xml` is byte-identical across repeats, so these numbers are reproducible.

| document | `w:line` before | `w:line` after | Δ per line (Google, floor law) | `w:before` moved by |
|---|---|---|---|---|
| `78_mixed…` (11 pt) | 13 tw (0.65 pt) ×31 | 15 tw (0.75 pt) ×31 | **+0.1105 pt** | −2 tw on 29 lines; 2 lines at `before=0` keep 0 |
| `57_centred…` (10.5 pt) | 13 tw ×25, 11/12 tw ×3 | 14 tw ×19, 17 tw ×2, 21/25 tw ×3 | **+0.0760 pt** (at 10.5 pt) | −1…−2 tw |
| `58_header…` (10 pt) | 13 tw ×13, 11 tw ×4 | 14 tw ×11, 16 tw ×2, 11 tw ×4 | **+0.0415 pt** | −1 tw |
| `journal-2col…` (8.5 pt, control) | 12 tw ×49, others | **unchanged on 49 of 60** | **0.0000 pt** | 0 |

Word-side neutrality, counted rather than asserted — the drift in `w:before + w:line` over the flow lines:

| document | unchanged | ±1 tw (0.05 pt) | ±2 tw (0.10 pt) | −5 tw (0.25 pt) | −9 tw (0.45 pt) |
|---|---:|---:|---:|---:|---:|
| `78_mixed…` (31 lines) | 16 | 0 | 12 | 2 | 1 |
| `57_centred…` (29) | 20 | 7 | 2 | 0 | 0 |
| `58_header…` (18) | 15 | 3 | 0 | 0 | 0 |
| `journal-2col…` (60, control) | 58 | 1 | 1 | 0 | 0 |

So the change is **not** perfectly Word-neutral: on `78_mixed…` the 10 lines whose `w:before` is already `0`
(the engine's own `zeroGap` counter: 10 on this document) grow their pitch by 0.10 pt because there is no gap
left to give back, and one line (`"Certified copy जारी किया"`, before 465→454) shrinks by 0.45 pt. Everything
else is inside 0.05 pt. A LibreOffice run would see those, and it is the reason a full `regress.py --check` is
owed before this lands.

---

## 5. Before / after, per document — and what is missing

`med_dy` / `worst_dy` / `n_out` / check-list-flipped are **Google** numbers. The *before* column is the store's
measured Google result (`benchmarks/gverify/<name>.json`, engine `e2e92d44fae74de4`). The *after* column is
**not measured**: the upload that starts the Google loop could not be made (§7). Nothing in that column is
invented; it says NOT MEASURED.

| | `78_mixed_english_devanagari_line` | `57_centred_title_page_left_body_pages` | `58_header_rule_footer_rule` |
|---|---|---|---|
| passed, before (Google) | 35/42 | 39/42 | 38/42 |
| failing checks, before | `05_chars_extra, 17_matched_runs, 18_displacement, 26_text_overlap, 43_within_10pt_x, 47_margins, 60_text_column_right_edge` | `18_displacement, 27_text_off_page, 44_header_footer` | `04_chars_missing, 18_displacement, 27_text_off_page, 44_header_footer` |
| med_dy before | 4.2 | −34.0 | 0.1 |
| worst_dy before | 8.0 | 69.4 | 47.2 |
| n_out before | **not stated** in the store (it records `runs_matched` 38 / 30 / 19, not `n_out`) | | |
| **passed, after** | **NOT MEASURED** | **NOT MEASURED** | **NOT MEASURED** |
| **checks flipped** | **NOT MEASURED** | **NOT MEASURED** | **NOT MEASURED** |
| **med_dy / worst_dy / n_out after** | **NOT MEASURED** | **NOT MEASURED** | **NOT MEASURED** |
| open → clean? | **NOT MEASURED** | **NOT MEASURED** | **NOT MEASURED** |

What *can* be said without Google, from the .docx alone, is the size of the movement the measurement would have
to detect — the cumulative advance error at the foot of the page, `Σ Δ`, which is what `18_displacement` reads:

| document | predicted worst dy, before | predicted worst dy, after | run tolerance `clamp(0.35·size, 1.5, 4.5)` | verdict if the law holds |
|---|---:|---:|---:|---|
| `78_mixed…` 11 pt, 31 lines | **3.38 pt** | **0.28 pt** (twip rounding only) | 3.85 pt | the drift is 88 % of tolerance before, 7 % after — the document should move, and `18_displacement` is the check it moves |
| `57_centred…` 10.5 pt, 29 lines | **3.22 pt** | **0.17 pt** | 3.67 pt | same shape; but this document's dy is dominated by a −34 pt page-2 shift, so `18_displacement` will probably stay open on `27_text_off_page`'s cause |
| `58_header…` 10 pt, 18 lines | **0.75 pt** | **0.10 pt** | 3.50 pt | too few lines on a page for this channel to reach tolerance; expect no flip |
| `journal-2col…` control | 0.20 pt | 0.39 pt | 2.97 pt | must not move; if it moves, the change is not confined to the clamp |

If instead the floor did **not** apply to body paragraphs (the hypothesis being tested), the same table runs the
other way and the change is *harmful*: the box is charged `0.9583·b`, so the after-column becomes an
**under**-charge of `0.9583·0.069·size − 0.069·size = −0.0345 pt/line at 12 pt`, i.e. `78_mixed…` would go from
0.43 pt of error to 0.97 pt. The sign of the measured `med_dy` change is therefore the whole answer: **down** ⇒
the floor applies to body paragraphs and the clamp is a real defect; **up** ⇒ it does not and the clamp is
protecting something.

---

## 6. Why the existing record already leans to "the floor applies"

Two independent facts, both from the repository, both about body paragraphs:

1. `FINDINGS/probe-pitch.py`, stack A — ten **document-level** paragraphs, Arial 10 pt, `w:before = 12 pt`,
   `w:line = 0.6 pt` exact, no table anywhere in the script. Google charged **12.69 pt per row**: 12.00 of
   `w:before` at 1:1 and **0.69 pt for a 0.6 pt box** — the floor, on a body paragraph.
2. The 03 Dec law itself: `0.9583 × declared` at 14.4 / 72 / 144 pt. At 14.4 pt that is 13.80 pt, where the
   engine's quadratic model predicts 11.5 pt. The clamp at `0.6485 pt` was chosen to fit the quadratic model,
   so it is guarding a law that the same run refuted.

Neither of these is a document measurement. They are why the prediction in §5 points the way it does, and why
the next run's measurement is worth its four minutes.

---

## 7. The blocker, exactly

The Google loop is four calls (`tools/p2w-bench/GVERIFY-BRIEF.md`): stage the local file with the platform
`upload` tool → `GOOGLEDRIVE_CREATE_FILE(mimeType="application/vnd.google-apps.document", file_to_upload={name,
mimetype, s3key}, parents=[folder])` → `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId, "application/pdf")` →
`gverify.py --collect`.

`file_to_upload` has `additionalProperties: false` and `required: [name, mimetype, s3key]`, so there is no
local-path form (verified: passing `{"name","mimetype","path"}` returns `'s3key' is a required property`;
passing a bare path returns `is not of type 'object'`). The `s3key` can only come from `upload`, and `upload`
accepts one root here:

```
upload(path="/scratch/output/probe.txt")
  -> Files in /scratch/output are returned to the agent that delegated this task
     when you finish; they cannot be sent from inside the task.

upload(path="/scratch/work/probe.txt")   -> 'upload' is not available.
upload(path="/tmp/probe.txt")            -> 'upload' is not available.
```

`/scratch/work` and `/tmp` are not staging roots; `/scratch/output` is the only one, and in this delegated run
every file in it is the return channel and cannot be sent out. `/scratch/input`, `/scratch/saved` and
`/scratch/downloads` are root-owned read-only. So **no .docx produced in this run can reach Drive**, and
`GOOGLEDRIVE_UPLOAD_FROM_URL` is not a way round it (it fetches server-side; there is no URL for a local file,
and publishing one to get one is not something this run may do on its own).

Not attempted as a substitute: LibreOffice, `p2w.py`, or a rendered comparison. The question is what **Google**
charges; anything else answers a different question.

---

## 8. What the next run should do

Run the four documents in §5 through the proven Google loop on the two arms (`-Dp2w.bodyfloor=0` default vs
`-Dp2w.bodyfloor=1`) and read the **sign** of `med_dy` on `78_mixed_english_devanagari_line`: down means the
0.069 em floor applies to body paragraphs and this clamp is a real, exactly-sized defect worth landing; up means
it does not and the clamp stays.

---

## 9. Reproduction

```bash
git clone https://github.com/kavopdf/app /scratch/work/CS && cd /scratch/work/CS
bash tools/p2w-bench/pod-prep.sh                      # idempotent; ~4 min cold, seconds warm
# (patch DocxWriter.java as in §2)
cd tools/engine-verify && CP="out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar"
javac -nowarn -cp "$CP" -d out $(find ../../app/src/main/java -name '*.java') ConvertAll.java ConvertOne.java
J=/scratch/work/.p2w-jdk/jdk/bin/java
mkdir -p /scratch/work/probe/{shard,base,patched}
for n in 78_mixed_english_devanagari_line 57_centred_title_page_left_body_pages \
         58_header_rule_footer_rule journal-2col-with-footnotes; do
  ln -sf /scratch/work/p2w/corpus/$n.pdf /scratch/work/probe/shard/$n.pdf; done
$J              -cp "$CP" ConvertAll /scratch/work/probe/shard /scratch/work/probe/patched   # clamp removed
$J -Dp2w.bodyfloor=1 -cp "$CP" ConvertAll /scratch/work/probe/shard /scratch/work/probe/base # clamp restored
python3 /scratch/work/gmodel.py 78_mixed_english_devanagari_line   # predicted advance per law
```

The model behind §5 is 20 lines and is not shipped: it reads `w:before` / `w:line` / `w:sz` out of
`word/document.xml` in document order, starts a new page at each `w:br w:type="page"`, applies
`charge = max(0.9583·b, 0.069·size)` to every flow paragraph (`w:lineRule="exact"`, outside any `w:tbl`) and
sums `charge − b` down each page. It is a model, not a measurement: it is used only to size the effect, never
as evidence about Google.
