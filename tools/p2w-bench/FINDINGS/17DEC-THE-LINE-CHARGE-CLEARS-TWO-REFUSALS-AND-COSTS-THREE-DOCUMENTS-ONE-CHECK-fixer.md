# 17 Dec — the body-line Google charge clears 2 of the 7 refusals and costs 3 documents one check each. The gate refused it, so it is NOT landed.

Fixer slot 12:17 IST, 17 Dec 2026 (claimed after recovering a dead 10:57 claim). STAGE A,
`00_page_count`, attempt 119. Engine at HEAD `cc26032089ec6e51` throughout; every engine build in
this write-up was reverted and the corpus reconverted to HEAD's bytes (`0 of 244 word/document.xml`
differ, `regress.py --check` PASS).

## The live numbers, copied from the tools

    gverify.py --report
      244 verified | 13 pass every check offered | 224 fail at least one | 7 refused (page count)
      refused (page count), both gates: google 7 of 244, libreoffice 0 of 244
    classpick.py
      suggest : 00_page_count   because : STAGE A: google 7 refused, libreoffice 0 refused

## 0. The seven are facts about today's bytes, re-measured through Drive this run

Every one of the seven was uploaded to Drive, converted to a Doc and exported, on the bytes in
`out/` built from the tree:

| document | source | Google, this run | still refused |
|:--|--:|--:|:--|
| `041122-Account_Opening_Form` | 9 | 12 | yes |
| `Account_Opening_Form_Fillable_filled` | 9 | 12 | yes |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 12 | yes |
| `330_cad_drawing_sheet` | 1 | 2 | yes |
| `eq-matrix-05` | 1 | 2 | yes |
| `itr-computation-with-slab-table` | 1 | 2 | yes |
| `script-devanagari-heavy-08` | 1 | 2 | yes |

The two controls, which attempt 105/117 broke, are **clean on HEAD**: `300_prescription_rx` 1 page,
`bank-statement-horizontal-rules-only` 1 page.

## 1. The defect, read out of the code and quoted

`Ctx.googleExtraTw` is documented as *"the sum of {@link #googleLineExcessTw} over the page's flow
lines"* (`DocxWriter.java:1907`). It was summed at exactly two sites:

    6010   if (!ctx.autoPage) ctx.googleExtraTw += googleLineExcessTw(size);   // tabbed-field para
    6974   if (!ctx.autoPage) ctx.googleExtraTw += googleLineExcessTw(b.size); // ticked checkbox para

`fitPage` (`:1675`), which every ordinary body line goes through, charged nothing. So the page's
Google estimate was short by one line box per body line — and every arm that decides whether to
rewrite a page is gated on that estimate crossing the budget.

Measured on `script-devanagari-heavy-08`: the model's page 1 declares 11461 tw (573 pt) and claims
5375 tw of slack; Google's own render puts the last body line at 812.8 pt and flows the final
paragraph onto page 2 — 896 pt of content on a page the model called 573 pt.

## 2. Attempt A — the abandon rule is right, and was not the defect

`eq-matrix-05` fires the rewrite, lands the page at 8324 of 16836, and is then taken back by
`if (pinnedOnlyRewrite && autoTw <= writtenTw && gaveTw <= 0)` (`:2714`, "the rewrite paid
nothing"). Built with `-Dp2w.abandon=0` and measured through Drive:

| arm | Google pages | p1 ink bottom | p2 ink bottom |
|:--|:--:|--:|--:|
| HEAD | 2 | 801.0 | 205.5 |
| abandon disabled | **2** | 826.0 | **386.0** |

Still refused, and more content on the spilled sheet. **The abandon rule was correct here.**
Refuted.

## 3. Attempt B — the charge, unscoped: one cleared, two made much worse

`-Dp2w.linecharge=1`, the charge at the top of `fitPage`:

| document | Google HEAD | Google arm |
|:--|--:|--:|
| `script-devanagari-heavy-08` | 2 | **1** (p1 ink 716.5) |
| `eq-matrix-05` | 2 | 2 |
| `041122-Account_Opening_Form` | 12 | **14** |
| `Prakashan_Print_Fidelity_Handbook` | 12 | **19** |
| `76_devanagari_table` | 1 | 1 |

Refuted as a document-wide arm. The two that got worse are the multi-sheet sources, which is the
same split the engine's own `docSourcePages` note records (`:265`): a one-sheet source has no break
to displace.

## 4. Attempt C — the charge scoped to one-sheet sources: 7 → 5 refusals, and the gate refuses it

Scope `docSourcePages == 1`. 24 of 244 documents' `word/document.xml` change. Every one of the 24
was uploaded to Drive, converted and exported on the arm's bytes:

    24 of 24 render at their source page count  -> no document became refused
    eq-matrix-05            2 -> 1   CLEARED
    script-devanagari-heavy-08  2 -> 1   CLEARED
    041122 / Fillable / Prakashan / 330 / itr   unchanged (multi-sheet, or bytes identical)

    gverify.py --report  (after collecting all 24 and re-measuring the LO leg, 244 of 244 on the tree)
      243 verified | 14 pass every check offered | 224 fail at least one | 5 refused (page count)
      refused (page count), both gates: google 5 of 243, libreoffice 0 of 244

**And then the gate:**

    regress.py --check
      docx: 3 document(s) fail MORE of Google's 42 checks than the committed results:
        76_devanagari_table      3 -> 4 failing
        script-mixed-indian-07   5 -> 6 failing
        script-telugu-03         6 -> 7 failing
      REFUSED. There is no override.

So the arm is a trade of 2 refusals for 3 documents each losing one Google check, and the gate's rule
("no document gets worse") refuses it. It was **not landed**, and the 24 records it wrote were
restored to their committed state (`git checkout -- benchmarks/gverify benchmarks/gverify-lo`) after
the engine and the corpus were reverted to HEAD.

## 5. Attempt D — the two obvious narrowings do not separate them

Both applied and measured on the same five documents, `-Dp2w.linecharge=1`:

* the excess taken against the line the paragraph **declares** (`boxPt - lineTw`) instead of against
  the hairline;
* the charge moved **after** `fitPage`'s `ctx.inColumn` early return, so a table cell's line is not
  charged the body excess on top of `cellGrowTw`.

`extra` came out **identical to the digit** on all five (6916 / 11220 / 7372 / 5434 / 9364), so
neither is where the over-charge comes from. Refuted as a discriminator.

## 6. Why the two families cannot be told apart from the writer

    document            written   extra    written+extra   budget   Google really spills?
    deva (cleared)       12791    5434       18225          16836        yes
    eq-matrix (cleared)   8447    9364       17811          16836        yes
    76_devanagari_table  12447    6916       19363          16836        NO
    script-mixed-07      10004   11220       21224          16836        NO
    script-telugu-03      9793    7372       17164          16836        NO

All five read `written + extra > budget`, and the model has no term that separates the three Google
does not spill from the two it does. The charge is not too big in general — the relay's per-face
probe (`THE-GOOGLE-LINE-BOX-IS-PER-FACE-...-17DEC-relay.md`) measured NotoSerifDevanagari at
**1.555 em** against this engine's one constant `GOOGLE_LINE_EM = 1.18` — it is too big on the
documents whose content is carried by something other than hairline-plus-before body lines, and
nothing in `fitPage` knows which line is which.

## What the next attempt must be

Not another dose and not another scope. Two things, in this order:

1. **Charge the face's own box**, from the measured per-face table, instead of `GOOGLE_LINE_EM` —
   the constant is wrong in both directions and every arm is calibrated to it.
2. **Make the trigger read the page's own ink.** The five documents above are separable in Google by
   whether the last ink lands on the paper, and that is a fact the writer already measures
   (`ctx.pageInkBottomPt`, `:1998`, set at `:3558`) but never uses in this test. A charge that fires
   only where the page's own ink plus the charge crosses the paper is the shape that could land.

Neither is a patch this run could build, measure on both renderers over 244, and land inside its
window. Recorded as attempt 119 on `00_page_count`, not as a success.

## Reproduce

    python3 tools/p2w-bench/corpus-convert.py --ensure -j 6
    python3 tools/p2w-bench/gverify.py --report | head -4
    P2W_PROPS="-Dp2w.linecharge=1" python3 tools/p2w-bench/corpus-convert.py --force -j 6
    python3 tools/p2w-bench/regress.py --check
