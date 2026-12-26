# Can t08_line_order on legal-pleading-us-02 be fixed inside TxtWriter.java only?

**Verdict: YES — and the fix is a TxtWriter-only ordering guard, not a PdfToWord change.**
All paths relative to repo root (`app/` = `app/src/main/java/com/kavopdf/app`).

## Answer to the question as asked (row reassembly)

Yes, TxtWriter has its own row/line assembly step, and it runs only on the `Result` model.

- `TxtWriter.appendPara(...)` — `app/.../engine/TxtWriter.java:1446`.
  Its row loop is at `:1475`; the join test is `sameRow` at `:1506-1508`
  (`|ly - rowY| <= ROW_TOL * max(rowSize, lsize) && pad > rowEnd`, `ROW_TOL = 0.5f` at `:83`);
  rows are flushed by `emitRow(...)` at `:1439` (called at `:1510` and `:1541`).
- The join is computable from the writer's own inputs: `Para.lineY`, `Para.lineX`,
  `Para.lineSize` and `Para.lines` are all on the model (`PdfToWord.java:163-170`), and TxtWriter
  already finds its own page gutter from `lineX` alone in `pageOrderByColumn`
  (`TxtWriter.java:784`; the gap/gutter fit is `:830-847`, guards `:851, :869, :941, :946, :974, :1020-1022`).
- **But the loop at `:1475` walks one `Para`'s lines**, so a row torn into two `Para`s by a
  PdfToWord gutter cut is not rejoined today; that is the same limitation recorded in
  `FINDINGS/TXT-RESIDUAL-ATTRIBUTED-05DEC-agent.md` §4 ("It only ever sees one `Para`").

## What actually fails on this document (measured, not assumed)

I re-ran the t08 rule against the committed output
(`benchmarks/corpus-extra/legal-pleading-us-02.pdf` vs `tools/engine-verify/--help/legal-pleading-us-02.txt`):
`verify_txt.py` reports `t08_line_order source=18 txt=17`, and the single unmatched partner is
**not a torn row** — it is the notary block on page 2:

- source order (baselines): `Subscribed and sworn to before me this 11th day of March, 2024.` (y=364),
  `_______________________________` (y=412), `Notary Public, State of Illinois` (y=436)
- `.txt` order: `Notary Public, State of Illinois` (emitted after margin line-number **16**),
  then line-numbers 17..25, then `Subscribed…`, then the underscore rule.
- the `.docx` written from the same `Result` has the model order right
  (`Subscribed…`, `___`, `Notary Public` — the last three body blocks of `word/document.xml`).

So the inversion is created inside TxtWriter, by **`hoistLastPara(...)` — `TxtWriter.java:738-762`**,
called from `pageOrder` (`:731`). It takes the model's last paragraph (`Notary Public`, `top = 436`)
and re-inserts it before the first paragraph in the run whose `top > 436` (`:751-756`) — which,
because the margin line-number paragraphs share the same run and the same y ladder, is line number
17 (top = 460). That is exactly the observed landing point.

## The rule I would write (TxtWriter-only, no PdfToWord change)

In `hoistLastPara`, after `:747` (`if (Float.isNaN(top) || top <= 0f) return blocks;`):

> A last paragraph that the model already placed BELOW the paragraph before it is not a paragraph
> the model parked at the end — the model order and the page agree, so nothing may move.
> Only hoist when the last paragraph's own `top` is strictly above its predecessor's:
> `if (!Float.isNaN(prev.top) && prev.top > 0f && top >= prev.top) return blocks;`

(Here `prev = (PdfToWord.Para) blocks.get(last - 1)`; `:750` already guarantees `last - 1` is a
`Para` in the same run.)

On legal-pleading-us-02: `prev` = `___` (top 412), `top` = 436 → 436 >= 412 → no hoist → the .txt
keeps `Subscribed… (364) → ___ (412) → Notary Public (436)`, the bucket-12 sequence matches the
source 18/18, `t08_line_order` passes. Because the change is confined to `TxtWriter.java`, no
`.docx` byte can move: `PdfToWord.writeTxt(result,out)` calls `TxtWriter.write`, and the `.docx`
path never calls it.

## Caveats

- `tools/engine-verify/--help/` is the committed corpus store and `tools/p2w-bench/variant-convert.py:139`
  records it as 55 of 244 stale against the gverify store (docx). The `.txt` I measured still
  reproduces the live failure exactly (`t08_line_order 18 vs 17`; `tools/p2w-bench/txt/CENSUS-TXT.csv:205`),
  so the failing pair is corroborated, but the fix has not been built or measured — per the brief
  I changed no file and ran no corpus.
- The 23 Dec diagnosis in `FINDINGS/23DEC-THE-TXT-LEG-IS-THREE-DOCUMENTS-FROM-ITS-TARGET-23DEC-fixer.md`
  ("one inversion, at the top of page 1 … heading vs `1`, a 3.3 pt tie") is not the pair t08 charges
  on this `.txt`: the top-of-page-1 number/heading pair sorts by baseline (both `origin_y = 76.0`,
  tie broken by x, `1` at x=56 first), which is the same order the `.txt` writes, and the heading
  is a matched partner in bucket 12. The charged inversion is the notary block. Flagging this because the earlier note points the next run at
  `blocksInReadOrder`, which is not where the failure is.
- `FINDINGS/TXT-RESIDUAL-REBASED-05DEC-fixer.patch` (the 24 Dec attempt 1 that made this check pass)
  is a `PdfToWord` change — `proseGutter` / `markerBand` applied to `starts` around
  `PdfToWord.java:1298` — which is why it moved 22 `.docx` and lost 7 Google checks
  (`FINDINGS/24DEC-THE-COLUMN-PATCH-LOSES-SEVEN-GOOGLE-CHECKS-AND-TWO-CLEAN-DOCUMENTS-24DEC-fixer.md`).
  Attempt 3 (`FINDINGS/TXT-P2-RAISED.patch`) is a different, inert `PdfToWord` patch
  (`mergeRaisedFragments` / `isRaisedFragment`, 0 of 244 `.txt` bytes changed). Neither is needed
  for this fix.
