# 27 DEC (fixer slot 21:1x IST) — `defect-group-big:gate` attempt 9/10: the DOCUMENT-LEVEL floor scope cuts the autoflow losses 6 -> 1, one document still loses

Stage B, frozen row `defect-group-big:gate`, ledger **8 -> 9 of 10**. Outcome: **reverted** — one
document loses a check (`76_devanagari_table` 45/47 -> 44/47, `47_margins`).

Tree at HEAD, engine **`60fe837710dee002`**. Before: Google **28 of 244** clean, LibreOffice **75**,
refusals **0 / 0** (gverify.py --report). Corpus 244 PDFs, 244 .docx in `/scratch/work/p2w/out`
whose `word/document.xml` equals the store's `docxml` on every document checked (415 e553e5020504,
413 a6bb26c527e5, 16_right_aligned 895387945eba) — the store is current on this engine.

## The lead this attempt took

Attempt 8/9 (25 Dec, engine f909929be1cbc03c) measured `-Dp2w.lineRule=autoflow` **plus the
per-paragraph tight guard** (`b < 0 -> write exact`) on the 44 hairline-exact Google-solo-`18_displacement`
documents: **8 became clean, 20 gained a check, 6 lost one**. Attempt 10 (pitch-scoped) was inert.
The row was reopened at 21:06 today (commit 7f2d00ec1) because two `--outcome` junk entries had
taken it 8 -> 10 and parked it.

A 27 Dec sub-agent read of the same 44 asked what separates the 8 winners from the 6 losers. Its
answer (`FINDINGS/27DEC-AGENT-…` / `gate-scope-candidates.md`): the **floor** — the guard fires when
a paragraph's drawn pitch is under one 1.15 em box. All 8 winners have `n_floor == 0` (no paragraph
of the document needs the guard at all); 5 of the 6 losers have `n_floor > 0`. So the arm becomes a
DOCUMENT-level scope: *the auto construct is written on a document only when no paragraph of that
document needs the floor — one document, one construct*.

## The change measured

No engine source change this run: the arm is the existing property `-Dp2w.lineRule=autoflow`, plus
the document-level scope applied to the arm's own bytes.

    P2W_PROPS="-Dp2w.lineRule=autoflow"  variant-convert.py /scratch/work/variant/autoflow
      -> 244 of 244 converted, 172 of 244 word/document.xml differ from the product

The scope is read from the arm bytes, not guessed: in the autoflow build a paragraph the floor
fired on is `lineRule="auto"` with `w:line != 240` (the floor branch writes
`line=before+line, before=0`). Counted over 244 documents: **146 have n_floor == 0**, 98 do not.
Scope = arm bytes when `n_floor == 0`, product bytes otherwise -> `/scratch/work/variant/scoped`.

Population: the 44 documents whose first body paragraph is hairline-exact (`w:line <= 13`,
`w:lineRule="exact"`, `w:pgMar w:top > 0`). Re-derived from today's build it is **exactly 44** and
contains all 8 winners and all 6 losers of 25 Dec. **26 of the 44 are in scope** (`n_floor == 0`).

## The measurement (Google, primary)

    gh release create p2w-scoped44-27dec ; upload the 44 scoped .docx
    python3 tools/p2w-bench/gcheck.py --tag p2w-scoped44-27dec --suffix scoped44-27dec \
        --stems-from /scratch/work/scoped44.txt --jobs 4 --build-from /scratch/work/variant/scoped
    -> measured 44 of 44, 0 refused-or-failed

Before = the committed store on this engine (`git show HEAD:benchmarks/gverify/<doc>.json`).

| on the 44, Google | HEAD (store) | scoped arm |
|---|---:|---:|
| documents clean | 0 of 44 | **8 of 44** |
| documents that GAINED a check | — | **18** |
| documents that LOST a check | — | **1** |
| documents unchanged | 25 | 25 |
| page-count refusals | 0 | 0 |

Newly clean (the same 8 as 25 Dec): `20_numbered_list_separate_column_txtpos` (gained 6 checks),
`410_form_xobject_reused`, `413_tagged_pdf_actualtext`, `414_transparency_softmask`,
`415_inline_images`, `601_fillable_admission_form` (+4), `checkbox-acroform-08` (+3),
`checkbox-blank-05` (+3). Other gainers: 304, 306, 317, 322 (+3), 335 (+3), 392, 404, 407, 411,
script-kannada-05.

**The one loss — the reason it does not land:** `76_devanagari_table` 45/47
[18_displacement, 23_line_pitch] -> 44/47 **adds `47_margins`**. It is the one document in the 44
with `n_floor == 0` that loses: its arm bytes rewrite 6 flow paragraphs (`before` 517 -> 277,
1061 -> 821), the same 240-twip box the other winners take, and the flow's accumulated upward drift
crosses a margin on it. NO DOCUMENT GETS WORSE forbids it.

The 5 other 25 Dec losers (`600_reviewed_invoice_with_annotations`, `legal-lineno-table-04`,
`magazine-2col-pullquote-spanning`, `script-gujarati-04`, `script-telugu-03`) all have
`n_floor > 0` and are now **byte-identical to HEAD and unchanged in Google**.

## What it proves

* The document-level floor scope is a real term: it turns the 25 Dec arm's 6 losses into **1** while
  keeping all 8 new cleans. Attempt 8's loss list was a mix of two mechanisms; 5 of the 6 were the
  floor, not the construct.
* What is left is ONE document and ONE check, and it is not the floor. The next attempt (10/10) has
  to name a mechanism term that drops `76_devanagari_table` without dropping the 8 — the candidates
  the sub-agent ranked are `n_floor == 0 AND source-PDF span count <= ~40` (keeps 8/8, drops 6/6,
  but also drops 16-17 of the 30 other documents) and `n_floor == 0 AND span count <= 60`. Both are
  size proxies fitted on 14 labelled documents; neither is implemented in the engine.
* If the scope lands later: Google clean **28 -> 36 of 244**, 18 documents gain a check, 0 lost.

## State at the end

`benchmarks/gverify/` and `benchmarks/gverify-lo/` restored to HEAD (`git checkout`) — the arm's
verdicts are not a claim about the product. Engine rebuilt at HEAD `60fe837710dee002`, corpus at
HEAD, `gverify.py --report`: 244 verified, **28 pass every check offered**, LO 75, refused 0/0.
Release `p2w-scoped44-27dec` kept (never delete). Row `defect-group-big:gate` **9 of 10**.
