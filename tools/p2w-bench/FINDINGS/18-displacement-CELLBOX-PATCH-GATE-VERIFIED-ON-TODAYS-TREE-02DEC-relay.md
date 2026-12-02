# The single-line cell-box patch applies to today's HEAD, builds, converts the corpus, and passes both content legs — it is blocked only by the score pass

**02 Dec 2026, relay/fixer slot 14:29.** HEAD `2d7332b40254490c`; patched docx engine `ffff788a45e8e14f`.

## What I believed, and what I measured

`FINDINGS/18-DISPLACEMENT-SINGLE-LINE-CELL-BOX-FOOT-02DEC-relay.md` (00:14) measured the patch in
Google on one document (41/42 -> 42/42, byte-identical to a Google-verified hand probe) and in
LibreOffice on six (3 FAIL -> PASS, 0 PASS -> FAIL). It was written on an earlier engine and never
landed, so the open question was whether it still applies to today's tree and whether it is
gate-clean.

| step | command | result |
|:--|:--|:--|
| applies | `git apply --check tools/p2w-bench/patches/18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC.patch` | clean (the five older line-box patches do NOT apply; this one does) |
| builds | `build-engine.sh` | `engine built - ConvertAll ready (54s)` |
| converts | `corpus-convert.py --ensure -j 4` | 214 of 214 `.docx`, 0 failed, engine `ffff788a45e8e14f` |
| gate | `regress.py --check` | **docx: no document got worse, and no new one joined the debt**; **google-safe: no construct Google ignores has spread**; txt out of scope by `scope.py` |
| refusal | same call | only `ENGINE CHANGED (docx): table measured on 2d7332b4, the tree is ffff788a` -> needs a RANKING.csv scored on `ffff788a`, ~28 min of `score-slice` |

So the patch is not blocked by a regression and not blocked by a Google-unsafe construct. It is
blocked by the one thing a 45-minute remainder cannot buy: a full-corpus LibreOffice score pass on
the new engine. Nothing in the tree was committed with the engine change.

## The yield is narrower than the class size, and this is the part the next run needs

The patch fires only where `rowParts <= 1 && cellBoxTw * 2 < rowTwHere`. Counting the emitted
`<w:spacing>` pairs in the converted corpus (`before>100` and `line>100` twips = a half-row box):

| document | spacings | half-row boxes |
|:--|--:|--:|
| `74_balance_sheet_indented_subitems` | 48 | **30** |
| `341_shipping_manifest` | 305 | 1 |
| `306_clinical_protocol_synopsis` | 101 | 1 |
| `320_balance_sheet_statutory` | 88 | 0 |
| `325_demat_holdings_statement` | 81 | 0 |
| `342_packing_list` | 52 | 0 |
| `303_discharge_summary` | 43 | 0 |

Five of the seven `18_displacement`-solo documents I sampled carry **no** half-row box, so this patch
cannot move them. The construct is real and Google-proven, but "18_displacement is worth 48.3 clean
documents" is not the patch's yield; on this sample it is a handful. **The next run should land it
because it is free once the score pass is paid, not because it closes the class.**

## What would prove this wrong

- A `regress.py --check` on `ffff788a45e8e14f` after a full `score-slice` that reports any document
  worse than the `2d7332b4` table (the content legs already say none is).
- A Google render of a document where the patch fires that fails a check its HEAD row passes.

## Carried correction

`HANDOFF.md`'s `next` still tells the next run that **`59-C` (worth 15.1 clean) is the largest
unlanded move**. That was falsified on 29 Nov
(`FINDINGS/29NOV-RELAY-THREE-CARRIED-CLAIMS-RE-VERIFIED-AND-ONE-FALSIFIED.md` §1): the `_box_moved`
it describes no longer exists in that form. Do not open it as written.

## CORRECTION, 02 Dec 18:56 (later the same day)

**"The next run should land it because it is free once the score pass is paid" is withdrawn.** The
blast radius in this file was counted on a seven-document sample; measured against the whole corpus,
the patch changes `word/document.xml` on **67 of 214** documents, not a handful. See
`FINDINGS/18-DISPLACEMENT-CELLBOX-MOVES-67-DOCUMENTS-NOT-A-HANDFUL-02DEC-fixer.md` for the
revert/apply measurement and the list. Do not land it on the one-document Google proof: it needs a
Google sample of the documents it actually moves.
