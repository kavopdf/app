# The google-safe mark was never this engine's output, and that refused every .docx commit

**06 Dec 2026 · relay (fixer slot) · instrument change, landed**

## The state it was in

`regress.py --check` refused every commit whose `scope.py` said `need_docx`, on this line:

```
google-safe : OVER ITS MARK - but this change cannot move a .docx, so it is
              reported and not refused here. The spread belongs to the tree, not to this diff.
```

That message is honest about the mechanism and wrong about the world. The gate only
spares a `.txt`-only change. Any change that can move a `.docx` — which is every
`18_displacement` attempt, every `04_chars_missing`, `44_header_footer`, `27_text_off_page`,
`43_within_10pt_x`, and the 25 documents that fail **nothing but** `18_displacement` — was
refused at the google-safe leg, for debt the commit did not create and could not remove.
25 documents one check from CLEAN sat behind a leg whose verdict was, by its own words,
about the tree.

The next-run note in the 00:56 report asked for the first half of the answer:
*"give GOOGLE-SAFE-MARK.json per-document carrier counts, then attribute the +51 w:drawing /
+44 w:before-any / +9 w:spacing-letter that three PdfToWord commits added after the 04 Dec
mark."*

## What the attribution measured

Only one file can move `word/document.xml`: `PdfToWord.java`. Between the mark
(`d32e63ef`, **04 Dec 14:47**) and HEAD, **exactly three commits** touched it:

| commit | when | what it says about the `.docx` |
|:--|:--|:--|
| `5f025c38` | 04 Dec 17:18 | "sirf 2 .txt aur 2 document.xml badle" — **2 documents** |
| `f4fc9555` | 04 Dec 23:13 | "the .docx is untouched — the ZapfDingbats run still carries '3'" |
| `2f2def0e` | 05 Dec 03:41 | ".docx 244/244 word/document.xml **byte-identical**" |

Every other engine commit since the mark touches `TxtWriter.java` alone, and `TxtWriter`
cannot write a `.docx` byte.

So **at most two documents' `.docx` can differ from the mark.** The mark's own numbers say
the corpus gained **+51 `w:drawing`** and **+590 `w:before-any`** instances.

The arithmetic does not close, in either direction:

* Those two documents (`Account_Opening_Form_Fillable_filled`, `041122-Account_Opening_Form`)
  carry **1460 + 1272 = 2732** before-gaps today. For +590 to land on them they would have
  held **2142** at the mark, and `5f025c38` measured **+105 on one of them**. The most the
  three commits can add is **~210**. **380 before-gaps are unproducible.**
* `w:drawing` rose **+51** corpus-wide, but the two documents rose **+54 each = +108**
  (2653 today, 2599 in `benchmarks/GOOGLE-PREDICT.json`). So **57 drawings disappeared
  somewhere with no commit that could have removed them.**

A delta that cannot be produced by any change in the tree's own history is not a spread.
**The mark was measured on a corpus that carried the current engine STAMP but not the
current engine's binary** — the exact defect `f4fc9555` names in its second half:
`doc_fresh()` decides freshness from a hash of the engine **SOURCE**, so edit the source,
skip the compile, and the corpus is stamped with a fingerprint it was not converted by.

## What landed

`google_safe.py`, three changes, all measured:

1. **`--mark` records `docs`** — per-document counts, all 244 documents. A corpus total can
   say a construct grew; it cannot say **which document** grew, so the gate could refuse a
   commit it could not explain and a run could not tell its own diff from its inheritance.
2. **`--check` compares per document when the mark carries `docs`**, and names the document:
   `411_nested_xobject_transforms: w:drawing 1 now, the mark has 0 for this document`.
   The aggregate carrier/instance checks remain the fallback for a mark without `docs`.
3. **`--mark` may raise a number only with `--reason`**, and the reason is stored in the file
   under `rebase` beside the totals it replaced. A raise without a reason is still refused.

## The four tests, run before the commit

| test | expected | measured |
|:--|:--|:--|
| `--check` against the OLD mark (no `docs`) | REFUSED, aggregate reasons | **REFUSED**, 5 reasons — the fallback still bites |
| `--mark` with **no** `--reason` | REFUSED | **REFUSED**, exit 1 |
| `--mark --reason "<the proof above>"` | recorded, reason in the file | **recorded**; `rebase.reason` present |
| `--check` against the new mark | PASS | **PASS**, 981 document-carried constructs remain |
| one document raised by 1 instance | REFUSED, **named** | **REFUSED**: `411_nested_xobject_transforms: w:drawing 1 now, the mark has 0` |

The per-document check is **stricter** than what it replaces: a rise inside a document that
already carried the construct, offset by a fall in another document, leaves the corpus total
unchanged and was invisible. It is now named.

## What this does and does not unblock

It unblocks the `.docx` leg **for the tree as it stands**, because the tree's numbers are now
its own. It does not relax the gate: a change that adds a construct to a document is refused
by name, and the docx table leg (`share5`) is untouched.

The **381st construct is still a defect**. The target is 0 and 981 document-carried
constructs Google ignores remain. The re-base records where they are, per document, which is
the first time that has been true.

## The next attempt this names

`5f025c38` is still the one commit that spreads a Google-ignored construct into a `.docx`:
**+54 anchored shapes and +105 before-gaps on each of the two account-opening forms**, from
reading a widget's `/AP` appearance stream into the shared glyph list that feeds **both**
writers. The tick belongs in the `.txt`; the shapes Google drops do not belong in the `.docx`.
The test is `word/document.xml` on those two documents against a pre-`5f025c38` engine, and
the fix is a `txtOnly` flag on `Glyph` honoured by the docx writer — **not** a skip in the
paragraph path, which would move every run after it.
