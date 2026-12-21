# The page border is joined to the form's rules, and the whole page becomes a table

**Run:** fixer, 21 Dec 2026 23:54 IST → 22 Dec 2026 02:15 IST. **Stage:** B — Google refused 0 of
244, LibreOffice refused 0 of 244, pending 177. **Row worked:** pending row 1
`regression:041122-Account_Opening_Form`, attempt 2 of 5. **Outcome: reverted**, and this file is
what the revert leaves behind.

Every number below was printed by a tool in this run. Nothing here is remembered.

---

## 1. What the source page actually is

`041122-Account_Opening_Form`, page 7 of 9, read with PyMuPDF:

* **20 horizontal rules**, all with the same extent `x = 22.80 .. 572.72` (549.9 pt), at
  y = 108.49, 125.87, 143.38, 160.92, 178.47, 195.85, 213.44, 231.02, 248.40, 265.91, 283.41,
  300.92, 318.42, 335.93, 377.38, 394.88, 412.33, 441.84, 483.34, 524.84.
* **15 vertical rules**, of which only `x = 40.94` (y 108.47..566.12) is tall enough to be a column
  edge for the table. The other fourteen are 17.4-17.5 pt tall — single-row separators.
* **one stroke rect `[0.12, 0.12, 595.40, 842.02]`** on a 595.526 x 842.14 page. That is the page
  border, and it spans the full width of the paper.

So the source's table is **2 columns (22.80..572.72) and 19 row bands (108.49..524.84)**. The
`Verification` block at y 563.6 and the notes at 675-802 are body text **below** the last rule.

## 2. What the engine's own model held — `TableDump`, page 7

```
TBL#0 ruled=true innerH=false innerV=false rows=24 cols=3
      L=0.00 R=595.53 T=0.00 B=842.02 colX=[22.80 40.94 572.72 595.53]
```

One table, covering the **whole page** — `T=0.00 B=842.02` — with a third column `572.72 -> 595.53`
= **22.81 pt = 456 twips**. That is the page's right margin. In the emitted `.docx` that column is
`grid [363, 10636, 456]` and it is empty in **all 24 rows**; rows 0 and 23 are the page's own top and
bottom margins.

## 3. Why — `PdfToWord.buildTables`, the rule-grouping test

```java
// PdfToWord.java:9519-9531 (HEAD)
for (float[] h : rules.horizontal) if (h[2] - h[1] >= 12f) hs.add(h);
...
float overlap = Math.min(first[2], h[2]) - Math.max(first[1], h[1]);
float shorter = Math.min(first[2] - first[1], h[2] - h[1]);
if (shorter > 0 && overlap >= shorter * 0.6f) { target = g; break; }
```

The page border's top and bottom strokes have extent `0.12 .. 595.40`. Overlap with a form rule
`22.80 .. 572.72` is `572.72 - 22.80 = 549.9`, and `shorter` is `549.9`, so
`overlap >= shorter * 0.6` is satisfied by a rule that is **22.7 pt wider on each side than the
table it is being joined to**. The group's `left`/`right` then become 0.00/595.53, the page's
margins become the table's first and last columns, and the page's top and bottom become row 0 and
row 23.

## 4. The patch, and what it measured

Filter, before the length tests:

```java
for (float[] h : rules.horizontal) {
    if (h[1] <= 1f && h[2] >= pageWidth - 1.5f) continue;   // a frame stroke is not a row
    if (h[2] - h[1] >= 12f) hs.add(h);
}
for (float[] v : rules.vertical) {
    if (v[0] <= 1f || v[0] >= pageWidth - 1.5f) continue;   // nor is a page-edge vertical a column
    if (v[2] - v[1] >= 6f) vs.add(v);
}
```

Built, then `TableDump` page 7 again:

```
TBL#0 ruled=true rows=22 cols=2 L=22.80 R=572.72 T=23.41 B=800.40 colX=[22.80 40.94 572.72]
```

and the emitted table: `grid [363, 10636] rows 22` — the 456-twip page-margin column is **gone**,
and the table now starts at the form's own left rule instead of the paper edge. That is the correct
model.

**Blast radius, measured:** `word/document.xml` moved on **50 of 244** documents — among them
`60_page_border`, `352_certificate_ornate_border`, `311_fir_police_form`, `312_affidavit_stamp_paper`,
`318_court_summons_form`, `admit-card`, `bank-statement-5-pages`, `property-tax-receipt`,
`Prakashan_Print_Fidelity_Handbook`.

**`regress.py --check` REFUSED it**, on two independent grounds:

1. `49 document(s) have NO measurement of the bytes this change produces` — a 43-minute
   `score-slice.py` pass was not available in this run's remaining budget.
2. `google-safe` caught a construct **spreading**:
   `62_two_col_newsletter_pull_quote: w:drawing 19 now, the mark has 6`,
   `wp:anchor 19 now, the mark has 6`, `w:before-any 38 now, the mark has 33`;
   `bank-statement-5-pages: w:before-any 714 now, the mark has 674`.

Point 2 is the reason this is a revert and not a "needs more measurement". A `w:drawing`/`wp:anchor`
count rising from 6 to 19 is content becoming a floating object, and
`FINDINGS/21DEC-GOOGLE-DOES-NOT-EXPORT-TEXTBOX-TEXT-AT-ALL-21DEC-agent.md` says Google does not
export text box text at all. **Google is primary.** A change that frees a page's lines from a false
table and then lets them be placed as anchored drawings is a change that loses text in the render
that matters. Narrowing the filter further (only apply it when a page frame exists in *both*
dimensions, i.e. page-edge verticals are present too) is the next thing to try, and it must be
measured on `62_two_col_newsletter_pull_quote` and `bank-statement-5-pages` first.

**Not landed. Reverted.** Engine rebuilt at HEAD, corpus reconverted (244/244, engine
`bd92cc904b0c3beb`), `regress.py --check` → `PASS - nothing got worse in both formats, and the table
matches this engine.`

## 5. What row 1 still needs, in the order the measurements point

* The phantom 456-twip column (§3) is one of `62_table_columns`, `65_table_span_down`,
  `66_table_cell_width`. It cannot be fixed by this filter alone without the google-safe spread.
* The table still swallows the intro paragraph and the whole `Verification` + notes block as rows 1,
  22 and 23 — the **form's own frame** `[22.8, 23.41, 572.72, 800.40]` has the same effect as the
  page border did, and it is *not* at the page edge, so the filter above correctly leaves it alone.
  Row 22 alone is `w:trHeight 4060` = 203 pt holding 258 words in **one** paragraph with
  `w:line="20" w:lineRule="exact"` (1 pt). The source's whole ruled block is 416.35 pt on one page;
  the emitted table is 757.2 pt across 24 rows.
* `score-slice.py` on this engine is the gate for any of it.

## 6. Two pod-level facts this run paid for

* **`JAVA_TOOL_OPTIONS` must not be replaced.** The pod sets
  `JAVA_TOOL_OPTIONS=-XX:CompressedClassSpaceSize=64m -XX:ReservedCodeCacheSize=64m`. Overriding it
  with a bare `-Xmx600m` (as the 21 Dec relay finding recommends) makes the JVM fail to start:
  `Error occurred during initialization of VM / Could not allocate compressed class space:
  1073741824 bytes`. The flag that works is the pod's own plus the heap:
  `-XX:CompressedClassSpaceSize=64m -XX:ReservedCodeCacheSize=64m -Xmx700m`. `corpus-convert.py`
  with `--force -j 1` and the bare override printed `244 converted in 2.1 min` while converting
  nothing at all — every `out/*.docx` kept its previous bytes. With the flags preserved the same
  command converts 244 in 4.0 min at `-j 2`.
* **`ConvertAll` is not the pipeline.** `corpus-convert.py` runs `_merge_carriers`,
  `_merge_baselines`, `_page_fit`, `_rowgap` and `_linebox` on every `.docx` after `ConvertAll`
  (`corpus-convert.py:466-490`). A raw `java ConvertAll corpus out` produces a **different
  document**, so a hash list or a grid read from a raw conversion is not a measurement of what the
  pipeline ships. This run made that mistake once and caught it before recording anything.
