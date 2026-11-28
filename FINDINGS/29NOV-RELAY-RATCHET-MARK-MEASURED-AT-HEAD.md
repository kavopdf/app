# The ratchet mark is correct at HEAD. The carried "true 212" is wrong, and the gate is not blocked.

**Run:** 29 Nov 2026, slot 03:13 IST, fixer relay.
**Engine measured:** a05b20eb05fe0fc8 (HEAD, `99fefe2a`), full corpus converted on this pod.
**Why this file exists:** the 02:22 run's handoff told the next run to "re-record `w:before-first-para`
at its true pre-change level of 212" before any engine change could land. That instruction is wrong,
and following it would have loosened the ratchet permanently by two documents. Measured, not argued.

## 1. The count at HEAD is 210, and 210 is the mark

`corpus-slice.py` built all **214** documents on this pod and stamped them for engine
`a05b20eb05fe0fc8` (`DONE - 214 documents converted, stamp written`). Then `google_safe.scan()` over
all 214 `.docx`:

| | carriers of `w:before-first-para` |
|:--|--:|
| corpus at HEAD | **210** of 214 (210 instances) |
| `GOOGLE-SAFE-MARK.json` | **210** of 214 |
| `600_reviewed_invoice_with_annotations` at HEAD | **not a carrier** (0) |

So the mark is not stale. The 02:22 run's 213 was a **post-change** number: it built its corpus with
its own patch applied. Its inference "212 is the true pre-change level" is off by two, and its
prescribed repair would have written 212 over a correct 210.

## 2. The gate is not blocked at HEAD

`regress.py --check` on this tree, **with the corpus present** (so `google-safe` actually runs):

```
docx: out of scope - scope.py proved this change cannot move it
txt : no document worse than baseline
google-safe : no construct Google ignores has spread
PASS - nothing got worse in the .txt only, and the table matches this engine.
```

The carried blocker *"Until a run deliberately re-records the mark at 212 ... no engine change can be
committed by anyone"* is false at HEAD. What is true is narrower: **a specific engine change that
spreads the construct will be refused, correctly.**

## 3. The 600 patch does spread it - by exactly one

Applied `patches/29nov-600-annotation-overlay.patch`, rebuilt `PdfToWord` (javac, 0 errors), converted
`600_reviewed_invoice_with_annotations` alone with `ConvertOne`:

| 600 | `w:before-first-para` | first two body strings | last two |
|:--|--:|:--|:--|
| HEAD | **0** | `Rate for HSN 8536 confirmed with PO.`, `Approved` | `Amount in words: ...`, `APPROVED` |
| + patch | **1** | `TAX INVOICE`, `Invoice No.` | `Rate for HSN 8536 confirmed with PO.`, `Approved` |

The patch does what it claims: the three annotation `/Contents` strings leave the head of the body and
arrive at the tail, so the page's own first paragraph (`TAX INVOICE`) becomes the document's first
paragraph. That paragraph carries a **direct** `w:before="1190"` (99.17 pt) in its `w:pPr` - so the
construct the hoist uncovers is real and is worth 99.17 pt, not the 102 pt the handoff quotes.

Gate consequence: 210 -> 211 carriers, mark 210, `google_safe` refuses. **Correctly.** The patch cannot
land as written.

## 4. The repair is to not emit the gap, not to move the mark

Google drops `w:before` at a page top (`google_safe.py`: 55.15 pt asked, 0.33 rendered). Emitting it on
the document's first body paragraph is emitting a construct Google ignores, for zero visual effect in
Google. The repair is therefore to suppress that one gap where the hoist creates it - scoped to the
hoist, so no other document's XML moves - and then the corpus stays at 210 and the patch is landable.

**Attempted and NOT completed this run.** A guard in `DocxWriter` (before the `w:sectPr` append: if
`hasOverlay(result.pages.get(0))` and the first body `<w:p>` carries a non-zero `w:before`, rewrite it
to `0`) compiles clean but **did not fire**: 600 still measured 1 carrier, first paragraph still
`w:before="1190"`. The cause was not found in the time left. The engine tree is reverted to HEAD; the
guard is not committed.

## What the next run should do

1. Do **not** re-record `w:before-first-para`. It is 210 and it is right.
2. Find why the guard did not fire - `hasOverlay()` is the suspect: confirm `PdfToWord.Page.blocks`
   still holds the annotation `Para`s (with `overlay == true`) by the time `DocxWriter` assembles the
   body, i.e. that the `addAll(annotationParas)` at `PdfToWord.java:1698` is on the same `Page` object
   `result.pages.get(0)` returns.
3. Then the full corpus pass: patch + guard should give **210 carriers** and 600's annotation words at
   the tail, and `regress.py --check` should still PASS.
