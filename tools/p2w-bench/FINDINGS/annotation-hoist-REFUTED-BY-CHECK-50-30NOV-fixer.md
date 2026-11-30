# The parked annotation patch is a trap: it fixes `t12` by breaking `50_annotation_text`

**30 Nov 2026 · fixer run · measured, both directions, on one document · nothing landed.**

## Why this file exists

The previous run's report ends with an instruction to the next run:

> **The patch is parked, not lost:** `tools/p2w-bench/FINDINGS/annotation-hoist-600-182900-a7c1.patch` ...
> Next run: apply it at minute 5, then start the pass.

**Do not do that.** The patch was measured against the `.txt` instrument only. Measured against the
`.docx` instrument, on the same document and the same build, it turns a Google check that passes into
a check that fails.

What the gate would have done with it, stated as mechanism rather than as a measurement I did not
make: `PdfToWord.java` is in both engine fingerprints, so the patch changes the fingerprint and
`regress.py --check` refuses a table measured on the old one - a full 54-minute pass is the price of
even asking. And that pass would then have shown 600 losing `50_annotation_text`, because a document
that fails a Google check is a document that got worse, and leg 3 refuses those too. **The patch could
not have landed, and the 54 minutes spent earning the right to try it would have bought a regression.**

## The measurement

Engine: `PdfToWord.java` at HEAD (`f4ce54f257d15f1c`), rebuilt twice from the same tree with only the
patch differing. Build 45-47 s, convert 3.6-3.9 s. One document:
`600_reviewed_invoice_with_annotations` - **the only document in the corpus that carries a non-empty
annotation `/Contents`**, so the blast radius is one document in both directions.

| instrument | unpatched | patched | direction |
|:--|:--|:--|:--|
| `verify_txt.py` (the `.txt`) | 7 of 8 applicable, **FAIL** `t12_word_invention` 83 surplus chars | 8 of 8 applicable, **PASS** | patch is RIGHT |
| `verify_google.py` `50_annotation_text` (the `.docx`) | source=3 carried=3, **PASS** | source=3 carried=1, **FAIL** | patch is WRONG |

The two strings the patched `.docx` loses:

    [Text]     'Rate for HSN 8536 confirmed with PO.'
    [Stamp]    'Approved'

The first is lost because the patch skips subtype `Text` outright. The second is lost because the
patch makes `drawnByAppearance()` case-insensitive, so `Approved` is now suppressed as a duplicate of
the `/AP` glyphs `APPROVED` - while `50_annotation_text` compares case-**sensitively** (`w in d_at`),
so the `.docx` holding only `APPROVED` does not carry `Approved`.

## Why this is not a bug in the patch's reasoning

The patch's argument is correct: a sticky note's words are a comment, not text on the page, and the
stamp's `/Contents` is the same words the `/AP` already drew. Both are true. The problem is that the
instrument does not agree with them:

    verify_google.py:1723-1733  annot_texts()
        for every annotation whose type is not Link and not Widget:
            its /Contents must appear verbatim in word/document.xml

    verify_google.py:1728      if a.type[1] in ("Link", "Widget"): continue

`Text` is not in that skip list. **The check's own comment says what it is for:** it replaced the
retired `50_annotations` because "every annotation /Contents the source carries must appear as text
in the engine's .docx. That is answerable, it is passable". It is answerable and passable **only while
the engine hoists everything**, which is exactly what `t12` charges as invention.

## The consequence, stated as a number

**Document 600 cannot be made clean by any engine change.** Every construct that satisfies `t12`
removes characters that `50_annotation_text` demands. This is not a hypothesis: the two tables above
are the same build, and the direction of each is the opposite of the other.

That is **1 document** blocked, out of the 166 that are open. It is small, and it is the reason this
file exists rather than a landed patch: the previous run's report told the next run to spend its first
five minutes and its whole 54-minute pass on it.

## What would settle it

A ruling, not a patch. Two options, both a check change and therefore not a fixer's to make:

1. **Narrow `annot_texts()` to the subtypes that print** - `FreeText` and `Stamp` only, with `Widget`
   `/V` already read separately at `PdfToWord.java:2531,2547`. A sticky note is not page text by the
   same argument the check itself used to retire `50_annotations`. This is the recommendation: it
   makes 50 agree with `t12`, and 600 then passes both.
2. **Retire 50 as a measurement** and keep `t12`, on the grounds that no engine output can be both.

Either way the change belongs in `verify_google.py` and needs the same falsification treatment every
other check got (`benchmarks/FALSIFY-47-RESULT.md`), not an edit to make a number improve.

## What was NOT measured

- The rest of the 47 Google checks on 600. Only `50_annotation_text` was read, because it is the one
  the patch moves and the only one that reads the `.docx` without a Google export - which this pod
  cannot obtain for a new engine (pending item 2, blocker 2026-11-28 12:15).
- Any document other than 600. Not needed: it is the only one with annotation `/Contents`.
