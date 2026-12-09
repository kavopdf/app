# Squeezing the declared height cannot fix Google's page count — measured on three documents, refuted

**09 Dec 2026 · fixer run · attempt 2 of 6 on `defect-group:page-count`**

## What was tried

The 08 Dec hairline finding (`08DEC-HAIRLINE-LINE-BOX-IS-THE-PAGE-COUNT-REGRESSION-fixer.md`)
measured that Google lays a **1.18 em** line box for a flowed line whatever `w:line` says, and that
the writer's page budget could not see that excess — so a page the writer measures as fitting
renders as two sheets. `EX-B`'s page budget (`ctx.squeeze`, in the tree at `DocxWriter.java:1433`)
already re-writes any page whose measured height exceeds the paper.

So the obvious lever: **teach the page budget what Google will lay, and let the existing squeeze
act on it.** Patch `patches/PAGE-COUNT-google-line-excess-budget-09DEC.patch`:

* `GOOGLE_LINE_EM = 1.18f` and `googleExcessTw(size, linePt)` — `(1.18 em − hairline)` in twips.
* `ctx.googleExtraTw` accumulated at the two flow-line write sites (`flowRow`, `flowFromBox`).
* the page loop's budget test driven by `writtenTw + ctx.googleExtraTw` instead of `writtenTw`,
  scoped so a page that already overran the declared budget keeps HEAD's exact path and squeeze
  factor (`googleTw = writtenTw; ctx.googleExtraTw = 0;`), plus a 1 pt (`GOOGLE_BUDGET_SLACK_TW = 20`)
  tolerance so a sub-point overrun does not rewrite a page.

The XML stays hairline; only the page budget and the squeeze factor change.

## The LibreOffice leg is clean, and that is the trap

Full corpus, 244 converted / 243 scored:

```
docx: no document got worse, and no new one joined the debt
txt : no document worse than baseline
```

`regress.py --check` refuses only on `google-safe`: `w:before-any` rises by +1/+2 on four documents —
`041122-Account_Opening_Form`, `50_invoice_coloured_total_row`, `71_invoice_space_aligned_no_rules`,
`Account_Opening_Form_Fillable_filled`. **All four are already `page_count_refused`**, so the carrier
comparison has no Google state to regress; the squeeze is firing on precisely the population the fix
targets. On the proxy alone this looks like a free win.

## Google says it is not a win — three documents, real Drive round-trip

`bash tools/p2w-bench/probe-docx.sh <doc>`, build → publish → Drive → export → score:

| document | Google before | Google after (this patch) | page count source → render |
|:--|:--|:--|:--|
| `71_invoice_space_aligned_no_rules` | refused | 37/42, **still refused** | 1 → **2** |
| `41_coloured_headings_white_bg` | 36/42, refused | 37/42, **still refused** | 1 → **2** |
| `041122-Account_Opening_Form` | refused | 23/47, **still refused** | 9 → **19** |

The squeeze did not recover the page count on either single-page document, and on the nine-page form
it made the render *worse* (19 sheets against a 9-page source). The `w:before` rise the gate counted
bought nothing in Google — the gate was right to refuse.

## Why it cannot work

The squeeze scales the **declared** height: it lowers `w:before` so that
`Σ(w:before + w:line)` comes under the paper. But Google does not lay `w:line` at all — it lays its own
1.18 em box, which the squeeze never touches. Lowering `w:before` shortens the declared sum while the
per-line height Google actually advances by stays exactly where it was, so the sheet is still
over-full. **The height that overflows is not the height the squeeze scales.**

This is the same statement the 08 Dec finding made from the other side: *"the page count needs the
declaration, not only the arithmetic."* Squeezing is arithmetic on a number Google ignores.

## What this rules out, and what it leaves

* RULED OUT: recovering Google's page count by adjusting the page budget / squeeze factor on the
  declared (hairline) height. Three documents, one made worse, none fixed.
* RULED OUT (already, 08 Dec): the same via `pitch-in-line` — Google recovered 3 of 3 but LibreOffice
  clean fell 147 → 46.
* LEFT, and the only direction the evidence supports: **declare the box Google lays** (Variant A,
  `hairlinePt → max(4, size * LINE_FACTOR)`). Measured 36/42 → 41/42 and page 2 → 1 on
  `41_coloured_headings_white_bg`. It is refused today by `google-safe` because two documents
  (`marksheet-subject-left-marks-right`, `report-2col-table-spanning-both-columns`) then discharge
  their overrun as `anchorBox` drawings. The guard the finding names — make `fitPage` /
  `BREAK_WHEN_UNFITTABLE` take the overrun before `anchorBox` does — is still unbuilt.

## Honest limits

* Three documents measured in Google, not 190. They span the two shapes the class has: single-page
  line drift (two) and a multi-page form (one), and all three refute the mechanism.
* `041122`'s "before" render count is not recorded (it was refused), so 9 → 19 is against the
  source, not against HEAD's render. Either way 19 is not the answer.
* The patch is kept at `patches/PAGE-COUNT-google-line-excess-budget-09DEC.patch` as a refuted
  reference, not as work to retry. Do not re-apply it; the Google numbers above are why.
