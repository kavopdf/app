# A claim is not an attachment — two arms built and measured, neither landable

23 Dec, fixer slot. Row worked: `txt:eq-inline-01` (pending row 2). Both arms are recorded in
`ATTEMPTS.json` as `lead`, not as moved documents, because neither was committed.

## The defect, verified in the tree

`PdfToWord.toParagraphs()` has two passes over the page's lines:

1. a **claim** pass (~line 5700) that walks every line `a`, finds a field `b` on the same baseline
   in another column, and writes `b.mate = true`;
2. a **grouping** pass (~line 5790) that skips every line with `mate` set
   (`if (line.mate) continue;`), because a mate is supposed to be emitted by the paragraph it was
   attached to.

The attachment is `addRowMates(group, line)`, and its guard read:

    if (group.size() != 1 || line.rowMates == null) return;

So a claim made by a line that then **joins an existing group** is never attached. The line stays
marked, the grouping pass skips it, and the text is written nowhere — not as a row field, not as its
own paragraph. The model loses it before either writer sees it.

Measured on `eq-inline-01`: three source lines are dropped — `= u2`, `+ 2as, which is`,
`m/k, so a stifler` — 27 non-space characters, and the `.txt` half reads
`t01_word_accuracy` 92.3 % against a 99 % floor.

## Arm 1 — release the claim (`b.claimed`), measured, REFUSED

Change: the claim pass sets `b.claimed` instead of `b.mate`; `mate` is set only where `addRowMates`
really attaches. An unattached claim leaves the line free, and it is written as its own paragraph.

    .txt   eq-inline-01  2060 -> 2324 chars, t01_word_accuracy 92.3 -> 100.0   PASS
    txt gate (full corpus, 244)  PASS - 1 improved (400_comic_page_speech_bubbles rows 14 -> 15), 0 worse

**Refused by `google_safe.py`.** The released line is emitted by `DocxWriter` through the anchored
path — `if (ctx.positioned || containerOf(ctx.curShapes, b) != null) anchorBox(...)` — so it becomes a
`wps:txbx` text box, which is the construct Google drops:

    eq-inline-01: w:drawing 16 now, the mark has 15 for this document
    eq-inline-01: wp:anchor 16 now, the mark has 15 for this document

Trading "the model skipped the line" for "the line is in a box Google drops" is not a fix. Only 4
documents changed bytes in this arm (`041122-Account_Opening_Form`,
`Account_Opening_Form_Fillable_filled`, `eq-inline-01`, `table-across-page-break-repeated-header`),
so the blast radius was landable; the construct census is what stopped it.

## Arm 2 — attach the mate to the row it was claimed for, CLEAN, blocked on measurement

Change, one line:

    - if (group.size() != 1 || line.rowMates == null) return;
    + if (line.rowMates == null || !isRow(group)) return;

`isRow(group)` is the question the doc comment actually asks — "a paragraph that already flows over
several baselines is prose, and a field from another column belongs beside its own line". A group
standing on one baseline is a row however many fields it already holds, so a line joining a row now
brings the mates it claimed, and the text stays in the **flow** where both renderers lay it.

    regress.py --check
      google-safe : no construct Google ignores has spread        <- arm 1's failure is gone
      txt         : no document worse than baseline
      debt ratchet: 170 frozen, no document joined or deepened
      REFUSED on one clause only: ENGINE CHANGED - re-measure, then --stamp

Blast radius, measured with `corpus-changed.py --record`: **161 of 244 .docx changed bytes**. The gate
will not let an engine change commit while a single changed document has no verdict on the engine in
the tree, and 161 documents is 161 Google renders — about 483 Drive calls, more than one slot.

## What the next run should do with this

Arm 2 is the right fix and is one line. It is blocked by measurement cost, not by evidence:

1. apply the one-line guard change in `PdfToWord.addRowMates`;
2. `bash tools/p2w-bench/build-engine.sh && python3 tools/p2w-bench/corpus-convert.py --ensure -j 4`;
3. measure the 161 moved documents on Google — `probe.py` per document, or publish them to a probe
   branch and run the `refresh-google.py` loop in slices;
4. `regress.py --check` then `--stamp`, and commit only if no document is worse.

Do not re-run arm 1: it is measured and its failure is the construct census, not the idea.

## Unproven

No Google render was made of any arm. Arm 2's Google effect is unmeasured in both directions — it may
improve many of the 161 (the text is in the flow, where Google lays it) and it may displace rows. That
is exactly what the 161 renders are for.
